# rohitdotgg/TinyRealm-45M

## Resumen

TinyRealm-45M es un modelo de mundo (world model) interactivo de 45 millones de parámetros desarrollado por Udgam Labs. No es un modelo de lenguaje: dado un estado inicial y una secuencia de acciones de control, genera el siguiente fotograma de un entorno visual imaginado, sin motor de juego ni geometría explícita. Cada píxel procede del modelo, que actúa como simulador neuronal accionable.

El modelo empaqueta cuatro mundos distintos (Red-Rock Canyon, Neon Skyway, Aurora Fjord y Volcanic Trench) en un único grafo ONNX de 92,4 MB en float16, a resolución de 256 × 256. Está diseñado para ejecutarse íntegramente en el navegador mediante WebGPU y ONNX Runtime Web, a unos 20 fotogramas por segundo en la GPU del usuario, sin servidor. Es relevante porque demuestra que un world model accionable con memoria temporal puede caber en un único fichero y desplegarse en cliente.

La arquitectura combina difusión con rectified flow, un transformador con caché KV de 12 capas y 8 cabezas que mantiene memoria de los últimos 16 fotogramas, y un decodificador de imagen. El modelo se distribuye con licencia Apache 2.0 y semillas de memoria inicial por mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model accionable; difusión con rectified flow sobre transformador con caché KV (12 capas, 8 cabezas, dimensión 64) y decodificador de imagen |
| Parametros totales | 45 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 fotogramas de memoria (caché KV de 1040 tokens: 16 × 65) |
| Tipos de cuantizacion | float16 (único formato publicado) |
| Idiomas soportados | no disponible (modelo visual, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, float16); ficheros de semilla KV en float16 crudo |
| Resolucion de salida | 256 × 256, RGB, canales primero |
| Pasos de denoising | 3 |
| Acciones de control | 5 dimensiones: steer, pitch, throttle, boost, strafe |
| Mundos incluidos | 4 (Red-Rock Canyon, Neon Skyway, Aurora Fjord, Volcanic Trench) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

TinyRealm-45M es un modelo de difusión condicionado por acción que genera el siguiente fotograma a partir de ruido gaussiano estándar y un vector de acción de 5 dimensiones. Internamente usa rectified flow con 3 pasos de denoising, integrando en un solo grafo ONNX el modelo de mundo, la actualización de memoria y el decodificador. La memoria se implementa como una caché de atención de claves y valores de forma [12, 1, 8, 1040, 64] (12 capas, 8 cabezas, 16 fotogramas de 65 tokens, 64 dimensiones), que se realimenta fotograma a fotograma para mantener coherencia temporal.

El entrenamiento se realizó sobre escenas 3D construidas específicamente para cada uno de los cuatro mundos: la model card muestra comparativas entre fotogramas reales de esas escenas y los generados por el modelo para las mismas secuencias de teclas. La evaluación de fidelidad a las acciones emplea un modelo inverso de dinámica (inverse dynamics model) entrenado sobre las escenas reales, que predice las teclas pulsadas a partir de pares de fotogramas consecutivos; se compara el rendimiento sobre fotogramas de TinyRealm frente a escenas reales y frente a un control con teclas barajadas. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste por refuerzo.

## Capacidades

- Generación de vídeo interactivo condicionado por acción: produce el siguiente fotograma a partir de un estado de memoria y un vector de control.
- Simulación de cuatro entornos distintos con un único conjunto de pesos, seleccionables mediante la semilla KV correspondiente.
- Memoria temporal de 16 fotogramas, suficiente para mantener coherencia visual a corto plazo durante maniobras sostenidas.
- Control continuo en cinco ejes (dirección, cabeceo, acelerador, boost y desplazamiento lateral), con rangos definidos por el autor.
- Inferencia en cliente a través de WebGPU en Chrome y Edge, y en Python mediante ONNX Runtime.
- Ejecución sin servidor: el grafo completo (modelo, actualización de memoria y decodificador) está contenido en un único fichero ONNX.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de texto, visión general o audio.

## Casos de uso

- Demostraciones interactivas en navegador: integrar el modelo en una web con WebGPU para ofrecer un entorno navegable sin backend, aprovechando los ~20 fps y el peso de 92,4 MB del grafo.
- Investigación en world models: usar los cuatro mundos y las semillas KV como banco de pruebas reproducible para estudiar coherencia temporal y fidelidad a acciones en modelos pequeños.
- Prototipado de videojuegos sin motor: validar mecánicas de control y sensación de juego generando fotogramas de forma neuronal antes de construir arte o geometría definitivos.
- Evaluación de modelos inversos de dinámica: emplear las salidas del modelo como entrada para comprobadores de acciones y comparar su precisión frente a escenas reales.
- Educación y divulgación: ilustrar el funcionamiento de la difusión con rectified flow y de las cachés KV en un caso visual con recursos mínimos.
- Pruebas de despliegue en el borde: medir latencia y consumo de memoria de un modelo de difusión en GPUs de consumo y en navegadores, como referencia para pipelines de inferencia en cliente.
- Generación de clips condicionados: producir secuencias de 128 fotogramas con patrones de control fijos (por ejemplo, crucero sostenido) para crear material de comparación visual.

## Benchmarks y rendimiento

La model card describe una evaluación con un modelo inverso de dinámica sobre vuelos retenidos (10 por mundo, 128 fotogramas cada uno) en los cuatro mundos, comparando los fotogramas de TinyRealm con las escenas reales y con un control de teclas barajadas. Sin embargo, la información proporcionada se interrumpe antes de incluir las cifras resultantes.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa 92,4 MB en float16; cada semilla KV añade 25,6 MB. La huella total en memoria es del orden de cientos de MB, apta para GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome o Edge; en Python, una GPU compatible con ONNX Runtime (CUDA o similar) o incluso CPU para pruebas lentas.
- Cabe en GPUs de consumo: sí, por el reducido tamaño del modelo; el rendimiento reportado es de unos 20 fps en la GPU del usuario dentro del navegador.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (navegador), ONNX Runtime en Python, y cualquier runtime compatible con ONNX (opset 17).
- Latencia y throughput: ~20 fotogramas por segundo en navegador con WebGPU según el autor; no se detallan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyRealm-45M | 45 M | 16 fotogramas | 256 × 256, 4 mundos | Apache 2.0 | ONNX, WebGPU, Python |
| Modelos de mundo tipo GameNGen (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de difusión de vídeo de gran escala (referencia) | no disponible | no disponible | no disponible | no disponible | servidor |

No se dispone en la información proporcionada de datos verificables de parámetros, contexto o rendimiento de alternativas comparables; la comparativa anterior solo señala categorías de referencia sin cifras.

## Limitaciones y advertencias

- Modelo visual de mundo simulado: no es un modelo de lenguaje ni un generador de vídeo general; solo produce fotogramas de los cuatro mundos entrenados.
- Memoria limitada a 16 fotogramas: la coherencia a largo plazo puede degradarse en secuencias prolongadas.
- Resolución fija de 256 × 256 y único formato float16; no se publican otras cuantizaciones.
- Dependencia de semillas KV específicas por mundo: no se documenta cómo generar nuevos mundos ni ampliar el conjunto.
- Riesgo de deriva visual y de acumulación de errores al realimentar la memoria fotograma a fotograma.
- La evaluación de fidelidad a acciones depende de un modelo inverso de dinámica entrenado sobre las escenas reales; no se publican métricas numéricas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de las escenas y activos asociados en el repositorio.
- Repositorio con pocas descargas (21) y creado recientemente; madurez y soporte de la comunidad limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitdotgg/TinyRealm-45M
- Space de demostración: https://huggingface.co/spaces/udgamlabs/TinyRealm-45M
- Código en GitHub: https://github.com/udgamlabs/tinyrealm
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/tinyrealm
