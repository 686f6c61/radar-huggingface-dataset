# ziphell/birefnet-lite-512-mix

## Resumen

`ziphell/birefnet-lite-512-mix` es una versión cuantizada en formato ONNX de un modelo de segmentación de primer plano y matting (extracción del canal alfa) de 512×512 píxeles. Lo publica el usuario `ziphell` y deriva de `studioludens/birefnet-lite-512`, que a su vez es una reexportación ONNX de `ZhengPeng7/BiRefNet_lite`. El modelo resuelve el problema de separar el sujeto del fondo generando una máscara alfa a partir de una imagen RGB, con un coste de inferencia muy reducido.

La aportación concreta de esta ficha es la cuantización mixta: los pesos de las capas MatMul se almacenan en 4 bits (`MatMulNBits`/QOperator) y los de las convoluciones en int8 con QDQ, tras un plegado de constantes y poda de inicializadores no usados. El resultado es un único fichero ONNX de 45,7 MiB que, según el autor, mantiene una IoU de 0,993 frente a la referencia fp32 en una imagen de retrato de prueba.

Es relevante porque demuestra un caso de uso de cuantización agresiva para visión por computador en el navegador: el autor indica funcionamiento con ONNX Runtime 1.31.1 en CPU nativa y con `onnxruntime-web` sobre WASM, sin necesidad de GPU. La licencia MIT de toda la cadena permite reutilización comercial manteniendo los avisos de copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de segmentación/matting (BiRefNet lite), exportada a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de imagen 1×3×512×512) |
| Tipos de cuantizacion | Peso-only mixta: MatMul en 4 bits (`MatMulNBits`/QOperator), Conv en int8 con QDQ |
| Idiomas soportados | No aplicable (modelo de imagen); no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (un fichero: `onnx/model_mix_matmul4_convint8.onnx`, 47.956.127 bytes) |
| Entrada | `input_image`, float32, `[1, 3, 512, 512]`, RGB, NCHW, normalización ImageNet, reescalado 1/255 |
| Salida | `output_image`, float32, `[1, 1, 512, 512]` en logits (aplicar sigmoid para el matte) |
| Libreria de inferencia | `onnxruntime` |
| Tamaño del repo | 0.0 GB (según Hugging Face); fichero de 45,7 MiB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es `BiRefNet_lite` de ZhengPeng, una variante ligera de la familia BiRefNet, pensada para segmentación de alta resolución y matting de primer plano. La model card de esta versión no documenta el detalle interno de bloques ni los datos de entrenamiento: no indica número de tokens, composición del dataset, ni si se empleó RLHF o DPO. No se han publicado datos de entrenamiento en la información disponible.

La innovación técnica de esta versión es exclusivamente la cuantización: los pesos de las capas MatMul pasan a 4 bits y los de las convoluciones a int8 con QDQ, después de plegar constantes y podar inicializadores no utilizados. El grafo resultante contiene dos nodos de entrada/salida (input_image/output_image) y un fichero único. La validación reportada por el autor compara con el modelo fp32 `studioludens/birefnet-lite-512` sobre una imagen de retrato, obteniendo una IoU de máscara de 0,993 (referencia fp32 = 1,0), ejecutando con ONNX Runtime 1.31.1 en CPU nativa y en `onnxruntime-web` WASM.

## Capacidades

- Generación de máscara alfa de primer plano (matting) a 512×512 píxeles.
- Extracción de recortes de sujeto (background removal) a partir de una imagen RGB.
- Salida en logits que requieren sigmoid para obtener el canal alfa, y reescalado posterior a las dimensiones de la imagen original.
- Inferencia en CPU mediante ONNX Runtime, incluyendo WASM en navegador.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión descriptiva ni audio.

## Casos de uso

- Eliminación de fondo en el navegador: el modelo es un fichero ONNX de 45,7 MiB ejecutable con `onnxruntime-web` (WASM), por lo que permite recortes de imagen de forma privada en el cliente sin enviar la foto al servidor.
- Generación de imágenes de producto en catálogos: se aplica sigmoid a los logits, se reescala la máscara al tamaño original y se compone el producto sobre fondo blanco o transparente en pipelines de procesamiento por lotes.
- Fotomontaje y edición en aplicaciones escritorio: integración en herramientas de edición como modelo local de matting, con coste de CPU reducido al estar cuantizado.
- Recorte de avatar en perfiles y aplicaciones de RRSS: preprocesado RGB a 512×512 con normalización ImageNet, inferencia y rescalado del matte al tamaño del avatar deseado.
- Purga de fondos en conjuntos de datos para entrenamiento de modelos de visión: separación automática de sujeto y fondo en lotes para extraer recortes o generar máscaras de apoyo.
- Extracción de sujetos en vídeo o fotografía estructura por fotograma: al ser una inferencia de 512×512 y ejecutable en CPU, encaja en procesos donde no hay GPU disponible.
- Aplicaciones con requisitos de privacidad o dispositivos de bajos recursos: la licencia MIT y la ausencia de dependencias de GPU facilitan su despliegue en entornos locales o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación reportado por el autor es la comparación frente a la versión fp32 `studioludens/birefnet-lite-512` en una imagen de retrato de prueba:

| Metrica | Valor | Referencia |
|---|---|---|
| IoU de máscara (imagen de retrato, prueba del autor) | 0,993 | 1,0 (fp32 `studioludens/birefnet-lite-512`) |
| Tamaño del fichero | 47.956.127 bytes (45,7 MiB) | No disponible |
| Runtime validado | ONNX Runtime 1.31.1 (CPU nativa y `onnxruntime-web` WASM) | No disponible |

No se han publicado resultados de benchmarks estandarizados (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo de imagen) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: validada con ONNX Runtime 1.31.1 en CPU nativa y en WASM de navegador; no requiere GPU.
- VRAM estimada: no disponible (no hay datos de consumo de memoria GPU en la información proporcionada).
- GPU recomendadas: no aplica ni está documentado; el modelo está orientado a ejecución en CPU.
- Cabida en GPU consumer: no disponible; no documentado.
- Opciones de despliegue: ONNX Runtime (CPU nativa), `onnxruntime-web` (WASM). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ONNX de visión).
- Latencia y throughput: no disponibles; el autor no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion / formato | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ziphell/birefnet-lite-512-mix` | BiRefNet lite reexportado | MatMul 4-bit + Conv int8, ONNX (45,7 MiB) | 512×512 | MIT | Hugging Face (0 descargas, 0 likes) |
| `studioludens/birefnet-lite-512` | BiRefNet lite reexportado | ONNX, sin cuantizar | 512×512 | MIT | Hugging Face |
| `ZhengPeng7/BiRefNet_lite` | BiRefNet lite original | Pesos originales (no especificado en la información) | No disponible | No disponible en la información | Hugging Face |

Los datos de parámetros, tamaño de contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta los datos de entrenamiento ni los sesgos, por lo que no se puede evaluar el sesgo del modelo en la información disponible.
- El propio autor reporta una única validación cualitativa/cuantitativa sobre una imagen de retrato; no hay evidencia de rendimiento en textos, objetos pequeños, pelo fino u otros escenarios de matting.
- El modelo está limitado a entradas de 512×512 píxeles: las imágenes de mayor resolución deben redimensionarse antes de la inferencia y la máscara resultante reescalarse, lo que puede degradar los bordes.
- La salida son logits, no una máscara en rango [0,1]: es obligatorio aplicar sigmoid y, si procede, un umbral de binarización; omitirlo produce resultados incorrectos.
- La normalización de entrada es específica (ImageNet mean/std, reescalado 1/255, NCHW): cualquier preprocesado distinto invalida el resultado.
- La cuantización 4-bit de MatMul y int8 de Conv introduce pérdida de precisión no cuantificada más allá de la prueba única reportada.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, pero los avisos de copyright de `LICENSE` deben viajar con cualquier copia (Studio Ludens V.O.F. y ZhengPeng).
- El repositorio tiene 0 descargas y 0 likes, y se publicó el 2026-12-24: no hay evidencia de uso en producción ni mantenimiento por parte del autor.
- No es un modelo generativo de texto: no debe usarse para tareas de lenguaje, razonamiento, tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ziphell/birefnet-lite-512-mix
- Modelo base de la cuantización: https://huggingface.co/studioludens/birefnet-lite-512
- Modelo original: https://huggingface.co/ZhengPeng7/BiRefNet_lite
