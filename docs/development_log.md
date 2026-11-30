# Registro de desarrollo

## Step 1 — Preparación gráfica

- Se creó un entorno virtual local con Python 3.11 y se instaló Pygame 2.6.1.
- Se implementó una ventana de 1200 × 800 con un círculo de prueba y un ciclo limitado a 60 cuadros por segundo.
- La simulación y los controles se reservan para las etapas posteriores.
- Comprobaciones: `pip check` y compilación de `main.py` sin errores; el ciclo gráfico procesó un evento de cierre usando el controlador de video simulado de SDL.
- Pendiente: confirmar visualmente la apertura, actualización y cierre de la ventana real desde VS Code. La prueba simulada no verifica la pantalla real.
- La primera instalación falló por falta de acceso de red; se instaló correctamente al habilitar el acceso a PyPI.
- El usuario confirmó que la ventana real se abrió y cerró correctamente.

## Step 2 — Escenario e interfaz inicial

- Se dibujaron el fondo, el suelo, el proyectil, el objetivo y una cuadrícula de referencia, junto a un panel de condiciones iniciales.
- La escala es de 12 píxeles por metro; el origen físico está en la posición de lanzamiento y el eje vertical de pantalla crece hacia abajo.
- Los valores del panel son ejemplos estáticos. El movimiento, los cálculos y los controles interactivos se implementarán en etapas posteriores.
- Se verificó la compilación y el dibujo del escenario con el controlador de video simulado de SDL; también se procesó un evento de cierre. Falta la comprobación visual de la ventana real.
- La captura del usuario confirmó que se muestra el escenario; se corrigió el orden de dibujo para que el suelo no cubra las etiquetas de distancia horizontal. Falta verificar visualmente esa corrección.
- La siguiente captura confirmó que las etiquetas de 0 a 50 m son visibles.

## Step 3 — Física básica

- Se añadió `physics.py` con componentes de velocidad, posición, velocidad instantánea, tiempo de vuelo, altura máxima, alcance y detección del objetivo al aterrizar. El modelo admite alturas iniciales mayores o iguales a la altura de aterrizaje.
- La demostración automática usa tiempo transcurrido y ecuaciones analíticas; dibuja la trayectoria y muestra los valores previstos y el resultado. El objetivo se alcanza si el aterrizaje queda a un metro o menos de su centro.
- La altura gráfica del centro del círculo se desplaza por su radio para que repose visualmente sobre el suelo; los cálculos físicos permanecen en metros.
- Se verificaron casos conocidos, ángulos, gravedad, altura, entradas inválidas y límites del objetivo mediante `unittest`; se dibujaron inicio, vuelo y aterrizaje con SDL simulado. Pendiente comprobación visual del movimiento real.
- Los controles, obstáculos y niveles adicionales se implementarán en etapas posteriores.
- El usuario confirmó que observó el movimiento del proyectil.

## Step 4 — Interacción

- Se creó `game.py` para gestionar los estados Ready, Launching, Success y Failed, el contador de intentos y los límites de los ajustes.
- Se añadieron botones de ángulo y velocidad, Launch y Reset. Reset restaura los valores iniciales y los intentos; durante el vuelo se bloquean ajustes y nuevos lanzamientos.
- Las pruebas unitarias verifican las transiciones, el bloqueo de lanzamientos simultáneos, el éxito y los límites. Las siete pruebas de física y juego pasaron; se renderizaron los estados con SDL simulado.
- Pendiente comprobar visualmente y con el ratón los controles en la ventana real. Obstáculos, niveles adicionales y sugerencias corresponden a etapas posteriores.
- El usuario confirmó el lanzamiento exitoso y el funcionamiento de Reset.

## Step 5 — Educación y niveles

- Se añadieron cinco configuraciones en `levels.py`, mensajes educativos, avance tras completar cada desafío, pared, cambio de gravedad y plataforma elevada.
- La pared se comprueba analíticamente a lo largo de su anchura como colisión de un punto, independientemente de los cuadros. La predicción mostrada supone ausencia de obstáculos y se identifica así en el nivel de la pared.
- Se verificaron soluciones para todos los niveles con gravedad terrestre y se añadieron pruebas de colisión, avance y cambio de gravedad. Pendiente la revisión visual e interactiva de los niveles reales.
- Con gravedad baja la trayectoria puede salir del área visible; la comparación se realiza mediante los valores previstos y lanzamientos separados. El asistente de sugerencias corresponde al Step 7.
- Corrección: la variable del bucle de la cuadrícula sobrescribía la altura inicial al dibujar. Se cambió su nombre para que la representación y la lógica usen la misma altura, y se añadió una prueba gráfica de inicio y aterrizaje para alturas de 0 y 5 m.
- El usuario confirmó visualmente la finalización del último nivel después de la corrección.

## Step 6 — Pruebas y refinamiento

- Se añadieron controles de teclado, unidades y nombres de los cuerpos para la gravedad, aviso cuando el proyectil sale del área visible y corrección de la etiqueta de lanzamiento en la plataforma.
- Se ampliaron las pruebas para aterrizaje a una altura distinta, colisión descendente con la parte superior de la pared y una solución de cada nivel. Las 13 pruebas pasaron, además de la compilación y `pip check`.
- Dos errores iniciales en las nuevas pruebas (una combinación de lanzamiento fuera de la tolerancia y una comprobación colocada en el caso equivocado) se corrigieron y se volvieron a ejecutar.
- Una prueba limitada con SDL simulado dibujó 100 cuadros de una trayectoria lunar en 0,087 s; no mide rendimiento ni accesibilidad en una ventana real.
- Pendiente verificar los nuevos controles e indicadores en la ventana real. La trayectoria puede salir del área visible y la colisión usa un proyectil puntual.
- El usuario confirmó el funcionamiento del teclado.

## Step 7 — Physics Assistant

- Se añadió `assistant.py`: busca combinaciones enteras disponibles, calcula el alcance y descarta las que chocan con la pared. Entre soluciones válidas prioriza el menor cambio respecto a los ajustes actuales: 1 m/s equivale a 5 grados; en empates prefiere menor error de aterrizaje.
- Se incorporó el botón Hint y la tecla H. Antes de tres lanzamientos se muestra orientación; después se puede mostrar una combinación numérica. Los cambios de parámetros o un nuevo lanzamiento limpian la pista.
- Se verificaron soluciones con las reglas del juego en los cinco niveles y en las tres gravedades, además de un objetivo imposible y la revelación gradual. Las 16 pruebas pasaron; la pista también se dibujó con SDL simulado.
- Pendiente comprobar el botón y la legibilidad en la ventana real. La búsqueda usa incrementos enteros y la misma aproximación de proyectil puntual del juego.
- El usuario confirmó que el botón y la tecla funcionan.

## Step 8 — Preparación para GitHub

- Se amplió el README en inglés con el propósito, las funciones, la instalación, los controles, el modelo físico, el asistente, la estructura y las limitaciones.
- Se verificaron las 16 pruebas y las dependencias. Se revisaron los archivos que se incluirán y se buscaron patrones comunes de credenciales; no se encontraron coincidencias. El entorno virtual y los archivos temporales de Python están excluidos mediante `.gitignore`.
