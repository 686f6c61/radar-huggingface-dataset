# Xylolabs/ETA0-preview-27B-1204-MLX-6bit

## Resumen

ETA0-preview-27B-1204-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs para ejecución en Apple Silicon mediante `mlx-lm`. El modelo base es un derivado ajustado de Qwen3.8-27B que continúa el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML.

La relevancia de esta versión concreta radica en que permite ejecutar un modelo de 27B parámetros con capacidad imagen-texto en equipos Apple Silicon con memoria unificada, manteniendo la torre de visión (`qwen3_5_vision`, 333 tensores de 27 capas) en BF16 sin pérdida, mientras el resto de pesos se cuantiza con OBS/GPTQ a 6 bits. El repositorio ocupa 23,4 GB y declara una ventana de contexto configurada de 262.144 tokens.

La ficha describe tanto la cuantización MLX como el modelo base subyacente, ya que la model card incluye la información completa de ETA0-preview-27B-1204.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), con torre de visión `qwen3_5_vision` de 27 capas |
| Parametros totales | 27B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | MLX 6-bit (OBS/GPTQ); el autor publica también versiones 3-bit, 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 18 shards en el modelo base; torre de visión en BF16 sin pérdida |

## Arquitectura y entrenamiento

El modelo base ETA0-preview-27B-1204 es un derivado ajustado de Qwen3.8-27B a través de ETA0-preview-27B. Su entrenamiento continúa desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales usando datos de tool calling en formato XML; el checkpoint publicado corresponde a `hf-step-0001575`. La configuración declara `Qwen3_5ForConditionalGeneration`, versión de Transformers 5.12.1 y un límite de contexto de 262.144 tokens.

La versión MLX-6bit aplica cuantización OBS/GPTQ a 6 bits sobre los pesos del modelo base, preservando los 333 tensores de la torre de visión `qwen3_5_vision` (27 capas) en BF16 sin pérdida. Según las métricas del autor frente a la referencia BF16, la cuantización 6-bit obtiene una KL de 0,001779 en WikiText-2 (top-1 del 97,98 %), KL de 0,057379 en chat (top-1 del 96,24 %) y KL de 0,002524 en held-out (top-1 del 98,19 %). No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión dedicada.
- Tool calling / function calling en formato XML, reforzado específicamente en los 1.575 pasos adicionales de entrenamiento.
- Razonamiento multi-paso y uso en agentes, derivado de la capacidad de tool calling.
- Ventana de contexto configurada de 262.144 tokens.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agentes con tool calling en local: el modelo fue entrenado específicamente con datos XML de tool calling, por lo que es adecuado para orquestar llamadas a funciones en flujos de agente ejecutados en Apple Silicon sin depender de la nube.
- Asistentes multimodales de escritorio: al soportar entrada de imagen y texto con la torre de visión en BF16, puede analizar capturas, documentos escaneados o diagramas en aplicaciones locales de macOS.
- Atención al cliente automatizada: la ventana de 262.144 tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos.
- Análisis de documentos largos con imágenes: combinación de contexto largo y capacidad visual para extraer información de informes, facturas o manuales técnicos.
- Prototipado de pipelines de visión-lenguaje en investigación: la cuantización 6-bit con KL baja (0,001779 en WikiText-2) permite iterar en un portátil Apple Silicon con fidelidad cercana al BF16.
- Generación de código asistida con contexto de repositorio: el contexto de 262.144 tokens admite incluir múltiples ficheros y documentación en la ventana de entrada.
- Despliegue en entornos con memoria limitada: el autor ofrece variantes 3-bit (14,573 GB) y 4-bit (17,382 GB) para equipos con menos memoria unificada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98 % | 0,057379 | 96,24 % | 0,002524 | 98,19 % | 33/33, 6/7 | XML tool-call OK |
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34 % | 0,409673 | 85,56 % | 0,093208 | 88,63 % | 32/33, 7/7 | Por debajo de 4,5 bits por peso; para uso con memoria limitada |
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54 % | 0,216285 | 91,34 % | 0,027406 | 93,90 % | 32/33, 7/7 | - |
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47 % | 0,033274 | 97,48 % | 0,000532 | 98,68 % | 33/33, 6/7 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,4 GB de pesos para la versión 6-bit; se necesita memoria adicional para el contexto KV y la torre de visión en BF16.
- Plataforma: exclusivamente Apple Silicon, ya que el formato es MLX y requiere `mlx-lm` 0.32.2 o superior.
- GPU recomendadas: no aplica a GPU NVIDIA/AMD; requiere chips Apple (M-series). No se especifican modelos concretos de chip en la información disponible.
- Cabe en equipos Apple Silicon con al menos 32 GB de memoria unificada para la versión 6-bit; las variantes 4-bit (17,382 GB) y 3-bit (14,573 GB) reducen el requisito.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 o superior) y la guía de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-6bit (este) | 27B | 262.144 tokens | MLX 6-bit, safetensors | Apache-2.0 | Hugging Face (Xylolabs) |
| ETA0-preview-27B-1204 (base) | 27B | 262.144 tokens | BF16, safetensors (18 shards) | Apache-2.0 | Hugging Face (OpenMOSS-Team) |
| ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 tokens | MLX 4-bit, 17,382 GB | Apache-2.0 | Hugging Face (Xylolabs) |
| ETA0-preview-27B-1204-MLX-8bit | 27B | 262.144 tokens | MLX 8-bit, 29,704 GB | Apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es una versión de vista previa ("preview") y un release de entrenamiento continuado: las puntuaciones de evaluación del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluación separada.
- El límite de contexto configurado de 262.144 tokens no constituye una evaluación del comportamiento en todas las longitudes; la capacidad real de servicio depende del runtime, la memoria disponible y la configuración de despliegue.
- La cuantización 6-bit introduce divergencia respecto al BF16 (KL de 0,057379 en chat, top-1 del 96,24 %), lo que puede afectar a tareas sensibles a la precisión.
- El recuento de parámetros de 27B no está verificado según la propia plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Restricción de plataforma: solo funciona en Apple Silicon con `mlx-lm`; no es desplegable en GPU NVIDIA/AMD sin reconversión.
- No se especifican idiomas soportados, sesgos conocidos ni riesgos de alucinación en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el fichero `LICENSE` del repositorio y las obligaciones de atribución al modelo base.
- El modelo base es un derivado ajustado de Qwen3.8-27B; los pesos han sido modificados mediante entrenamiento adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (checkpoint step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
