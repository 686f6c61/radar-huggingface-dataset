# Xylolabs/Ora-BF16-MLX-8bit

## Resumen
Ora-BF16-MLX-8bit es una cuantizacion de 8 bits del modelo Ora-BF16 de Amazon FAR, realizada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX. Ora es un modelo vision-lenguaje-accion (VLA) de aproximadamente 9.000 millones de parametros, construido sobre Qwen3.5-9B, que combina razonamiento en lenguaje natural con el control de dos brazos roboticos a 30 Hz. Esta version emplea cuantizacion afin de 8 bits con `group_size=64` en todos los tensores excepto el codificador de vision, que conserva sus 333 tensores en BF16 junto con los archivos del tokenizador de acciones.

El interes de esta ficha radica en que representa una via practica para desplegar un modelo VLA de gran tamano en hardware Apple sin renunciar apenas a precision: con 10,460 GB de pesos, mantiene un acuerdo top-1 del 98,64 % frente al modelo original en BF16. Para desarrolladores de robotica e investigadores que trabajan en Mac con Apple Silicon, es una alternativa directa al modelo base cuando el entorno no dispone de aceleracion FP8 o NVFP4. El modelo se publico el 20 de diciembre de 2026 y acumula 50 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje-accion derivado de Qwen3.5-9B; no disponible el detalle de capas y cabezas |
| Parametros totales | 9B, segun el modelo base Ora (no verificado en el recuento de parametros de este repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con `group_size=64`; variantes publicadas en 6, 4 y 3 bits; formato alternativo NVFP4 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base, Ora-BF16 de Amazon FAR, parte de Qwen3.5-9B y se exporta en BF16 junto con el procesador de camara y los tokenizadores de texto y de acciones. La modalidad declarada es `image-text-to-text`, y la familia de etiquetas `qwen3_5` confirma su filiacion con el transformer Qwen3.5; el detalle exacto de configuracion (numero de capas, dimensiones y mecanismo de atencion) no se especifica en la informacion disponible.

La cuantizacion aplicada por Xylolabs es afin de 8 bits con `group_size=64` sobre los tensores del LLM, dejando intactos los 333 tensores del codificador de vision y los archivos del tokenizador de acciones. El repo ocupa 10,6 GB, y la model card reporta que la evaluacion de 8 bits se realizo en FP16 para preservar las escalas float16, mientras que las variantes de 6, 4 y 3 bits se evaluaron en BF16. No hay datos publicados sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO; la model card original anuncia que el paper, el codigo de entrenamiento y la infraestructura de RL llegaran proximamente.

## Capacidades
- Generacion de texto y razonamiento multimodal a partir de imagenes y texto, con la modalidad declarada `image-text-to-text`.
- Prediccion de acciones roboticas: emite tokens de accion a traves del tokenizador de acciones para controlar dos brazos roboticos a 30 Hz.
- Razonamiento verbalizado previo a la accion, combinando justificacion en lenguaje con salida de control.
- Procesamiento de imagenes mediante un codificador de vision conservado en BF16 sin cuantizar.
- Uso conversacional (`conversational` en las etiquetas) con prompts de imagen y texto.
- Ejecucion nativa en Apple Silicon mediante MLX, con API de despliegue en `mlx_vlm`.
- Capacidades multilingues: no disponibles en la informacion del repo.
- Soporte de tool calling o function calling: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso
- Despliegue de politica de control robotico en estaciones con Mac con Apple Silicon: el modelo puede ejecutarse con `mlx_vlm` y generar acciones a 30 Hz, lo que permite prototipar control de dos brazos en un portatil o Mac Studio sin GPU Nvidia y sin reentrenar.
- Investigacion en robica en entornos academicos con presupuesto limitado: al caber en 10,46 GB de pesos y mantener un acuerdo top-1 del 98,64 % con BF16, sirve para experimentos reproducibles sobre models VLA sin disponer de A100 o H100.
- Integracion en sistemas de captura y evaluacion en laboratorio: el modelo procesa imagenes de una escena y emite una descripcion junto con la siguiente accion, lo que resulta util para anotar trayectorias y comparar politicas en bucle abierto.
- Imitacion y aprendizaje por demostracion fuera de linea: los arquitectos que necesitan pares (imagen, accion) de alta calidad pueden usar este checkpoint casi sin perdida frente a BF16 para generar datos o validar politicas antes de entrenar modelos mas pequenos.
- Prototipado de agentes encarnados que verbalizan su razonamiento: la combinacion de texto y accion en un mismo modelo permite registrar el plan en lenguaje y la accion emitida, algo util en estudios de interpretabilidad y supervision humana.
- Evaluacion comparativa de cuantizaciones: en un flujo de investigacion se puede contrastar esta variante de 8 bits con las de 6, 4 y 3 bits, y con las versiones GGUF y NVFP4, para elegir el compromiso entre precision y tamanio antes de fijar la politica en produccion.
- Demos academicas de vision-lenguaje-accion en linea: una aplicacion de demostracion en Mac puede recibir una imagen de la escena y devolver la accion siguiente, replicando en local la demo alojada en Hugging Face Spaces.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad de la cuantizacion respecto a BF16, medidas en PyTorch sobre los splits WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512), no benchmarks estandar de MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

| Repo | Bits | Grupo | Tamanio | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64 % |
| Ora-BF16-MLX-6bit | 6 | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06 % |
| Ora-BF16-MLX-4bit | 4 | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75 % |
| Ora-BF16-MLX-3bit | 3 | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76 % |

## Requisitos de hardware
- VRAM o memoria unificada estimada para inferencia: como minimo el tamanio de los pesos, 10,460 GB, mas margen para activaciones y cache del codificador de vision; no se detalla el peor caso de memoria, que sera sensiblemente mayor con imagenes grandes y secuencias largas.
- Ejecucion en Apple Silicon: disenado para Mac con chip M de Apple con suficiente memoria unificada; una configuracion de 16 GB resulta justa y de 24 GB o mas da margen operativo. No se indican modelos concretos de chip.
- GPU recomendadas: no disponibles en la informacion del repo; al ser formato MLX, el objetivo es Apple Silicon y no hay cifras para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente; no se aportan datos sobre GPUs Nvidia porque este repo es MLX. Para ese caso existen las variantes GGUF y NVFP4 del mismo modelo.
- Opciones de despliegue: MLX con la libreria `mlx_vlm` (comando `python -m mlx_vlm.generate`), y, en otras plataformas, las cuantizaciones GGUF y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles. La model card solo indica la frecuencia de control objetivo de 30 Hz para el modelo Ora en su conjunto, sin desglose por hardware ni por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-MLX-8bit | 9B | no disponible | Mean KL 0,000518; Top-1 98,64 % frente a BF16 | Apache 2.0 | MLX, safetensors, 10,460 GB |
| Ora-BF16-MLX-4bit | 9B | no disponible | Mean KL 0,040135; Top-1 89,75 % | Apache 2.0 | MLX, safetensors, 5,968 GB |
| Ora-BF16 (base) | 9B | no disponible | Referencia BF16 | Apache 2.0 | Transformers, BF16 |

No se dispone de comparativas frente a otros modelos VLA de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion, aunque pequena en 8 bits; los datos de fidelidad se midieron en PyTorch con un procedimiento propio y no sustituyen a evaluaciones de tarea sobre el robot o entornos de simulacion.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion en la descripcion de escenas ni sobre el comportamiento del modelo en idiomas distintos del que se uso en el entrenamiento.
- El contexto maximo no se especifica, lo que impide planificar tareas largas con garantias; conviene validar la ventana real en el entorno de ejecucion.
- El alcance de la licencia Apache 2.0 cubre el modelo y permite uso comercial, pero el repo indica un archivo `NOTICE` con modificaciones de Xylolabs que debe revisarse al redistribuir.
- No se aportan datos de entrenamiento, composicion del dataset ni politicas de seguridad; en aplicaciones reales de robotica conviene anadir capas de control y limites mecanicos independientes del modelo.
- Las capacidades de tool calling, modo thinking y agentes multi-paso no estan documentadas; no deberian asumirse.
- La ausencia de benchmarks de tarea (MMLU, HumanEval, GSM8K o equivalentes de robotica) limita la comparacion objetiva con otras alternativas.
- El repo tiene un uso muy bajo (50 descargas, 0 likes) y la propia model card anuncia que el paper, el codigo de entrenamiento y la infraestructura de RL estan por publicar, por lo que los detalles tecnicos del modelo base pueden cambiar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Modelo base Ora-BF16: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variante 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio upstream: https://github.com/amazon-far/Ora
- Sitio del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Repositorio Xylolabs relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
