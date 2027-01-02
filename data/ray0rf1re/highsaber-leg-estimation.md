# ray0rf1re/highsaber-leg-estimation

## Resumen

HighSaber leg estimation es un modelo neuronal muy pequeno (2.813 numeros en total) desarrollado por el usuario ray0rf1re para estimar la posicion de caderas, espalda y pies a partir unicamente de las posiciones de cabeza y manos en una grabacion de realidad virtual. Es el componente que mueve los avatares en el visor de repeticiones de HighSaber, una herramienta de analisis de partidas de Beat Saber. El problema que resuelve es la reconstruccion del cuerpo completo en escenarios de VR donde solo se rastrean tres puntos (cabeza y dos manos).

La red tiene cinco capas (26 -> 24 -> 24 -> 24 -> 23 -> 15) con activacion tanh y conexiones residuales, y se complementa con reglas deterministas en JavaScript que generan la pisada. Se entreno con 1.879 grabaciones (14,9 horas a 60 Hz) combinando datos de VRMotion (Beat Saber, Blade & Sorcery y tenis de mesa) con el CMU motion capture database.

Es relevante como ejemplo de modelo minimo especializado: ocupa apenas unos kilobytes, se ejecuta en JavaScript sin dependencias y consigue errores de 5,1 cm en pies y 2,5 cm en caderas sobre Beat Saber, una mejora sustancial frente a su version anterior de una sola capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) de 5 capas con tanh y conexiones residuales, mas modulo de reglas para la pisada |
| Parametros totales | 2.813 numeros (en doble precision, fichero de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: el modelo trabaja sobre secuencias temporales a 60 Hz; en el README se indica que necesita la grabacion completa porque las medias miran hacia delante y hacia atras |
| Tipos de cuantizacion | No disponible (pesos en doble precision, tamano despreciable) |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | GPL 3.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas implementaciones equivalentes en JavaScript (`model.mjs`, `src/`) y en NumPy (`legs.py`) |

Capas de la red segun la model card: 26 -> 24 -> 24 -> 24 -> 23 -> 15, mas `elbow.weight` (3 x 10). Entrada: 26 numeros de cabeza y manos. Salida: 15 numeros para caderas, espalda y pies.

## Arquitectura y entrenamiento

La red es un MLP de cinco capas con activacion `tanh` despues de cada capa salvo la ultima, y conexiones residuales en las capas que tienen el mismo numero de entradas y salidas. Para garantizar simetria izquierda-derecha, la red se invoca dos veces: una sobre la persona y otra sobre la persona reflejada en un espejo, y la salida final es la media de ambas. Sobre esta estimacion se aplican reglas deterministas (en la version JavaScript) que generan la pisada: un pie tras otro, sin deslizamiento, con modos de salto y caminata en el modo `advanced`. Las coordenadas estan en metros con x a la derecha, y hacia arriba y z hacia delante (convencion de Unity); las rotaciones son cuaterniones (x, y, z, w).

El entrenamiento uso 1.879 grabaciones (14,9 horas a 60 Hz): 23 de Beat Saber procedentes de VRMotion (2,6 horas, 50 % de peso en cada paso de entrenamiento), 23 de Blade & Sorcery (2,2 horas, 15 %), 20 de tenis de mesa (2,4 horas, 15 %) y 1.813 del CMU motion capture database (112 personas, 7,6 horas, 20 %). Aproximadamente un quinto de las tomas (en CMU, un quinto de las personas) se reservo para la evaluacion y un decimo para seleccionar entre cuatro redes. Los pesos de codo (`elbow.weight`, 30 numeros) provienen de la primera version del proyecto, ajustada con CMU y bailes de AIST++.

## Capacidades

- Estimacion de la posicion de caderas, espalda y pies a partir de posiciones y rotaciones de cabeza, mano izquierda y mano derecha.
- Generacion de pisada con reglas deterministas: alternancia de pies, sin deslizamiento, con modos adicionales de salto y caminata en `advanced`.
- Invariancia izquierda-derecha mediante la doble inferencia con reflejo y promedio.
- Procesamiento de secuencias a 60 Hz con salida alineada con cada instante de la grabacion.
- Implementacion completa en JavaScript sin dependencias (`model.mjs`, `src/`) y parte aprendida en NumPy (`legs.py`), equivalente hasta 1e-14 en pruebas sobre un movimiento sintetico de 12 segundos.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Renderizado de avatares en visores de repeticiones de VR: se puede alimentar `Motion` con la pose de cabeza y manos a 60 Hz para que el avatar mueva caderas, espalda y pies al reproducir una partida de Beat Saber, que es exactamente el proposito original del modelo.
- Analisis de telemetria de Beat Saber: a partir de los datos de seguimiento de un reproductor, se obtienen posiciones aproximadas de caderas y pies para estudiar postura y desplazamiento durante las canciones.
- Prototipado en navegador: la implementacion en JavaScript sin dependencias permite ejecutar la inferencia en cliente dentro de una web que reproduzca grabaciones de VR.
- Integracion en pipelines de Python con NumPy: `legs.py` permite calcular caderas, espalda y colocacion de pies en lote sobre las 60 muestras por segundo de una grabacion.
- Visualizacion y depuracion de capturas de movimiento: al combinar el modelo con las reglas de pisada se obtiene una animacion de cuerpo completo a partir de datos parciales de seguimiento.
- Desarrollo de herramientas de investigacion sobre reconstruccion de cuerpo: el modelo sirve como referencia ligera (2.813 pesos) para comparar contra redes mayores en tareas de head-and-hands body estimation.

## Benchmarks y rendimiento

Evaluacion sobre grabaciones no vistas, antes de aplicar reglas de pisada, con longitudes para una persona de 1,7 m de altura hasta los ojos:

| Conjunto | Pies, antes | Pies, ahora | Caderas, antes | Caderas, ahora | Giro de pies, antes | Giro de pies, ahora |
|---|---|---|---|---|---|---|
| Beat Saber (5 tomas) | 7,9 cm | 5,1 cm | 4,7 cm | 2,5 cm | 12,4 grados | 12,1 grados |
| Blade & Sorcery (5 tomas) | 23,1 cm | 13,4 cm | 16,9 cm | 7,6 cm | 31,1 grados | 22,8 grados |
| Tenis de mesa (4 tomas) | 14,3 cm | 7,6 cm | 12,1 cm | 4,1 cm | 33,0 grados | 14,9 grados |
| CMU (personas no vistas) | 20,6 cm | 17,7 cm | 12,4 cm | 9,3 cm | 18,2 grados | 18,0 grados |

Las metricas son la distancia media desde la posicion real. La version "antes" es un modelo de una sola capa y 435 numeros. Una sola capa entrenada sobre las mismas grabaciones nuevas obtiene 6,1 cm en pies para Beat Saber, por lo que la mejora se atribuye tanto a los datos como al incremento de tamano. Con las reglas de pisada de la version JavaScript, los pies en Beat Saber quedan a 8,3 cm de la realidad (9,5 cm antes).

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (2.813 numeros en doble precision, repo de 0,0 GB); no requiere GPU.
- GPU recomendadas: ninguna. Cualquier CPU o incluso un entorno JavaScript en navegador es suficiente.
- Cabe en GPU de consumo: si, e incluso en microcontroladores o dispositivos sin GPU.
- Opciones de despliegue: ejecucion directa en Node.js con `model.mjs` (sin dependencias) y en Python con NumPy y safetensors (`legs.py`). No aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponible de forma explicita. Se indica que la salida se produce a 60 muestras por segundo; en pruebas sobre 12 segundos sinteticos las versiones JavaScript y Python coinciden hasta 1e-14.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Error en pies (Beat Saber) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HighSaber leg estimation | 2.813 numeros | 26 numeros de cabeza y manos | Caderas, espalda, pies | 5,1 cm (8,3 cm con reglas) | GPL 3.0 | Hugging Face |
| Version anterior de HighSaber | 435 numeros | 26 numeros de cabeza y manos | Caderas, espalda, pies | 7,9 cm (9,5 cm con reglas) | GPL 3.0 | Integrada en el proyecto |
| Red de una capa sobre los mismos datos | No disponible | 26 numeros de cabeza y manos | Caderas, espalda, pies | 6,1 cm | No disponible | Resultado reportado en la model card |

No se dispone de informacion sobre otros modelos comparables de estimacion de cuerpo a partir de cabeza y manos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y calidad de datos: VRMotion no indica cuantas personas distintas contiene, por lo que una misma persona puede aparecer tanto en entrenamiento como en evaluacion, lo que puede inflar las metricas.
- Error de estimacion: es una estimacion, no una medida fiable de la postura real; la model card desaconseja explicitamente usarlo para medir como estaba una persona o con fines medicos.
- Pisada: el modelo genera pasos mas frecuentes que los jugadores reales, que en su mayoria permanecen quietos. Las reglas de pisada no se aprenden, son deterministas.
- Dependencia de la secuencia completa: las medias internas miran hacia delante y hacia atras, por lo que se necesita la grabacion entera y no funciona en modo streaming en tiempo real.
- Orientacion de pies: el giro de los pies es la magnitud mas incierta (errores de 12 a 23 grados).
- Generalizacion: los errores en Blade & Sorcery (13,4 cm en pies) y en personas no vistas de CMU (17,7 cm) son bastante mayores que en Beat Saber, el dominio dominante en el entrenamiento.
- Licencia: GPL 3.0, lo que impone obligaciones de copyleft si se integra en un producto distribuido; cualquier uso comercial debe cumplir las condiciones de la GPL.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/highsaber-leg-estimation
- Dataset VRMotion: https://huggingface.co/datasets/strfysy/VRMotion
- CMU motion capture database: http://mocap.cs.cmu.edu
- AIST++: https://google.github.io/aistplusplus_dataset/
