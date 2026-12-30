# ray0rf1re/highsaber-leg-estimation

## Resumen

HighSaber leg estimation es un modelo de regresión lineal publicado por el usuario ray0rf1re que estima la posición de caderas, espalda, piernas y pies a partir de la posición y orientación de la cabeza y las dos manos. Nace como componente del visor de repeticiones de HighSaber, una aplicación orientada a Beat Saber y realidad virtual, donde hace falta reconstruir el movimiento completo del avatar cuando solo se registran headset y mandos.

Técnicamente es un modelo mínimo: dos matrices de pesos en precisión doble (`body.weight` de 15 × 27 y `elbow.weight` de 3 × 10, 435 parámetros en total) que se aplican sobre 27 entradas derivadas de cabeza y manos. Sobre esa predicción lineal se añaden reglas procedurales que generan los pasos, una pierna tras otra, sin deslizamiento, y que en modo `advanced` incorporan saltos y caminata. Los pesos se distribuyen en safetensors y se acompañan de una implementación completa en JavaScript sin dependencias y de la parte aprendida en NumPy.

Su relevancia es acotada pero clara: resuelve la interpolación de cuerpo entero en replays de VR con un coste computacional despreciable y sin necesidad de GPU, a cambio de aceptar que es una aproximación y no una medición biomecánica fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal por minimos cuadrados (matrices `body.weight` 15 × 27 y `elbow.weight` 3 × 10) con reglas procedurales para la generacion de pasos |
| Parametros totales | 435 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (depende de la ventana completa de la grabacion; las medias se calculan con acceso a toda la secuencia) |
| Tipos de cuantizacion | No disponible (pesos almacenados en precision doble; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (precision doble), mas implementaciones en JavaScript (`model.mjs`, `src/`) y Python/NumPy (`legs.py`) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal ajustada por mínimos cuadrados sobre todos los instantes de las grabaciones de entrenamiento. La matriz principal `body.weight` (15 × 27) proyecta 27 valores derivados de la posición y orientación de cabeza y manos —en metros con x derecha, y arriba, z adelante, y rotaciones como cuaterniones x, y, z, w— hacia 15 salidas correspondientes a caderas, espalda y posición objetivo de cada pie. Una segunda matriz `elbow.weight` (3 × 10) complementa la estimación. Sobre estas salidas se aplica una capa de reglas que secuencia los pasos (un pie después del otro, sin deslizamiento) y que, en modo `advanced`, añade saltos y caminata.

Los datos de entrenamiento provienen de dos fuentes: aproximadamente 300 grabaciones de boxeo, esgrima, baile, alcance, lanzamiento y paso de la base de datos de captura de movimiento de CMU, y alrededor de 350 coreografías de 24 personas del dataset AIST++ (Google, CC BY 4.0), derivado de la AIST Dance Video Database. Solo se distribuyen los coeficientes ajustados, no las grabaciones originales. No se documenta uso de RLHF, DPO ni ajuste posterior de ningún tipo.

## Capacidades

- Estimación de posición de caderas, espalda, piernas y pies a partir de cabeza y manos.
- Generación de pasos procedurales secuenciales sin deslizamiento de pies.
- Modo `advanced` con saltos y caminata.
- Salida a 60 momentos por segundo en la implementación Python.
- API en JavaScript (`Motion` con método `at(t)` que devuelve pies como x, z, yaw, up, pitch) y en Python (`LegEstimator` con acceso a `left_foot` y `right_foot`).
- Equivalencia numérica verificada entre las versiones JavaScript y Python: en un movimiento sintético de 12 segundos ambas coinciden en inclinación de caderas, espalda y posición de pies con una diferencia inferior a 1e-14.
- No soporta tool calling, no tiene capacidades de lenguaje, visión, audio ni razonamiento simbólico.

## Casos de uso

- Visor de replays de Beat Saber: reconstruir el avatar completo en la repetición cuando el registro solo contiene pose de headset y mandos, que es exactamente el escenario para el que se diseñó.
- Visualización de sesiones de realidad virtual: animar avatares en aplicaciones sociales o de entrenamiento donde solo se captura cabeza y manos, con coste de cómputo nulo en cliente.
- Análisis de rendimiento en videojuegos de ritmo: derivar una aproximación de la postura de piernas y caderas para métricas de movimiento en partidas de Beat Saber.
- Reconstrucción de movimiento a partir de datasets de captura parcial: completar secuencias de baile o esgrima cuando faltan marcadores de tren inferior, como paso previo a visualización o estudio.
- Prototipado de animación procedural en motores como Unity: usar el estimador como capa base sobre la que aplicar IK o correcciones artísticas en tiempo real.
- Formación y docencia en animación y captura de movimiento: ilustrar cómo un modelo lineal de 435 parámetros combinado con reglas puede generar locomoción plausible a partir de señales escasas.
- Integración en pipelines de investigación de motion retargeting: servir de línea base ligera para comparar métodos más complejos de estimación de cuerpo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se registró error frente a pies reales durante el ajuste, por lo que no se reporta ninguna métrica de precisión. El único dato cuantitativo publicado es la coincidencia entre las implementaciones JavaScript y Python, inferior a 1e-14 en un movimiento sintético de 12 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; los pesos ocupan cientos de bytes (435 parámetros en doble precisión).
- GPU recomendadas: ninguna; el modelo está pensado para ejecutarse en CPU, incluido navegador mediante JavaScript.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, así como en dispositivos móviles.
- Opciones de despliegue: ejecución directa en Node.js (`node example.mjs`), en Python con NumPy y safetensors (`python example.py`), o embebido en el visor web de HighSaber mediante `model.mjs`.
- Latencia y throughput: no se publican cifras, pero el coste por fotograma se limita a dos productos matriciales de tamaño 15 × 27 y 3 × 10 más la lógica de pasos, lo que permite mantener 60 actualizaciones por segundo sin dificultad en hardware muy modesto.
- Restricción relevante: el modelo necesita la grabación completa, ya que las medias empleadas miran tanto hacia adelante como hacia atrás; no está diseñado para inferencia estrictamente causal en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HighSaber leg estimation | 435 | Secuencia completa | Regresion lineal + reglas procedurales | GPL-3.0 | Hugging Face (ray0rf1re/highsaber-leg-estimation) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible modelos directamente comparables de estimación de tren inferior a partir de cabeza y manos con este perfil de tamaño y licencia.

## Limitaciones y advertencias

- Es una estimación: cabeza y manos no determinan de forma unívoca la posición de los pies, por lo que no debe emplearse para medir cómo estaba realmente colocado alguien ni para fines médicos.
- No se registró error frente a pies reales durante el ajuste y no se publica ninguna métrica de precisión.
- Ninguna de las grabaciones de entrenamiento procede de Beat Saber; los datos más cercanos son baile y esgrima, lo que introduce un sesgo de dominio respecto al uso declarado.
- Requiere la grabación completa para funcionar, ya que los promedios empleados tienen en cuenta tanto el pasado como el futuro de la secuencia; no es apto para inferencia causal en tiempo real.
- Los giros de los pies son la salida con mayor incertidumbre según el propio autor.
- Licencia GPL-3.0: cualquier obra derivada o integración distribuida debe cumplir las obligaciones copyleft de la GPL, lo que puede condicionar su uso en productos propietarios.
- Sin datos de idiomas, cuantización ni pipeline declarados en el Hub; el repositorio tiene 0 descargas y 0 likes, sin evidencia pública de validación por terceros.

## Enlaces

- [Hugging Face: ray0rf1re/highsaber-leg-estimation](https://huggingface.co/ray0rf1re/highsaber-leg-estimation)
- [CMU Motion Capture Database](http://mocap.cs.cmu.edu)
- [AIST++ Dataset](https://google.github.io/aistplusplus_dataset/)
