# Xylolabs/ETA0-preview-27B-1204-MLX-3bit

## Resumen

ETA0-preview-27B-1204-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal ETA0-preview-27B-1204, desarrollado por Xylolabs a partir del checkpoint base publicado por OpenMOSS-Team. El modelo original es un derivado afinado de Qwen3.8-27B que continua el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. El resultado es un modelo de 27.356.728.560 parametros orientado a tareas de imagen-texto-a-texto, con soporte conversacional y de llamadas a herramientas.

La relevancia de esta version concreta reside en su estrategia de cuantizacion: emplea Full-Hessian OBS combinado con refit de escalas y sesgos por Gauss-Seidel, y preserva las 333 tensores de la torre de vision `qwen3_5_vision` en BF16 sin perdida. Con un tamano de repositorio de 14,6 GB, el modelo queda por debajo de 4,5 bits por peso, lo que lo hace viable en equipos Apple Silicon con memoria unificada limitada, a costa de una degradacion medible pero acotada en calidad.

El modelo mantiene la licencia Apache 2.0 heredada del modelo base y esta pensado para ejecutarse con `mlx-lm` 0.32.2 o superior en hardware Apple. Su ventana de contexto configurada alcanza los 262.144 tokens, si bien el autor advierte que el limite configurado no equivale a una evaluacion del comportamiento real en todas las longitudes de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), vision tower `qwen3_5_vision` de 27 capas |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 3 bits MLX (esta version); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 bits, torre de vision en BF16 sin perdida |

## Arquitectura y entrenamiento

El modelo base ETA0-preview-27B-1204 es un transformer multimodal derivado de Qwen3.8-27B mediante el linaje ETA0-preview-27B. Su entrenamiento parte del checkpoint step6000 de ETA0-preview-27B y continua durante 1.575 pasos adicionales empleando datos de tool calling en formato XML; el checkpoint publicado corresponde a `hf-step-0001575`. La configuracion declara `Qwen3_5ForConditionalGeneration` y version de Transformers 5.12.1, e incluye 18 shards de pesos Safetensors junto con configuracion, tokenizer, processor y chat template. El autor advierte explicitamente que se trata de una release de entrenamiento continuado y que las puntuaciones del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.

Esta version de Xylolabs aplica una cuantizacion de 3 bits sobre los pesos de texto mediante Full-Hessian OBS con refit de escalas y sesgos por Gauss-Seidel, mientras que los 333 tensores de 27 capas de la torre de vision se conservan en BF16 sin perdida. La model card reporta que la cuantizacion queda por debajo de 4,5 bits por peso y que el modelo conserva capacidad de tool calling en XML. El detalle de la composicion del dataset de entrenamiento, el numero total de tokens y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con chat template y processor incluidos en el repositorio.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) gracias a la torre de vision preservada en BF16.
- Tool calling y function calling, con entrenamiento especifico en datos de tool calling en formato XML.
- Razonamiento multi-paso y uso en agentes, derivado del entrenamiento de llamadas a herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.
- Capacidad de codigo y matematicas: no documentada de forma especifica en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana configurada de 262.144 tokens, adecuada para historiales extensos de tickets y documentacion de soporte.
- Agentes con herramientas en produccion: el entrenamiento especifico en tool calling XML permite integrar el modelo en flujos donde debe emitir llamadas estructuradas a APIs, con validacion del formato de salida.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas y responder en texto sobre ellos.
- Asistencia en escritorio para desarrolladores en Mac: al ejecutarse con `mlx-lm` en Apple Silicon, sirve como asistente local para resumir codigo, redactar documentacion o explicar fragmentos sin enviar datos a la nube.
- Prototipado rapido en equipos con memoria limitada: la variante de 3 bits (14,6 GB) permite desplegar un modelo de 27B en estaciones de trabajo Apple con memoria unificada moderada, reservando las variantes de 6 y 8 bits para equipos con mas RAM.
- Analisis de imagenes en pipelines internos: la torre de vision en BF16 sin perdida permite tareas de descripcion de imagenes o respuesta visual a preguntas donde la fidelidad del encoder visual es critica.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados por el autor permiten usar este modelo como referencia para medir el impacto de la cuantizacion de 3 bits frente a 4, 6 y 8 bits en tareas de texto y chat.

## Benchmarks y rendimiento

Los datos disponibles corresponden a metricas de fidelidad de cuantizacion medidas contra la referencia BF16 completa en GPU (control self-KL de 0,000000), no a benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3 bits | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |
| MLX 4 bits | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| MLX 6 bits | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| MLX 8 bits | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14,6 GB de pesos en 3 bits, mas overhead de runtime, cache KV y buffers de activacion; con contexto largo el consumo de memoria crece de forma significativa.
- Hardware objetivo: Apple Silicon con `mlx-lm` 0.32.2 o superior; el formato MLX no es compatible con GPUs NVIDIA o AMD de forma nativa.
- GPU dedicadas tipo A100, H100 o RTX 4090: no aplicables a este formato; para esas plataformas habria que usar el checkpoint BF16 original o reconvertir los pesos.
- Cabe en equipos consumer Apple con memoria unificada de 24 GB o superior, con margen limitado; se recomienda 32 GB o mas para contextos extendidos.
- Opciones de despliegue: `mlx-lm` (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-3bit (este) | 27,36B | 262.144 | MLX 3 bits, 14,6 GB | Apache 2.0 | Menor huella, mayor degradacion (Chat KL 0,410) |
| ETA0-preview-27B-1204-MLX-4bit | 27,36B | 262.144 | MLX 4 bits, 17,4 GB | Apache 2.0 | Mejor equilibrio calidad/tamano (Chat KL 0,216) |
| ETA0-preview-27B-1204-MLX-6bit | 27,36B | 262.144 | MLX 6 bits, 23,4 GB | Apache 2.0 | Calidad cercana a BF16 (Chat KL 0,057) |
| OpenMOSS-Team/ETA0-preview-27B-1204 (BF16) | 27,36B | 262.144 | Safetensors BF16, 18 shards | Apache 2.0 | Referencia sin cuantizar; requiere mucha mas memoria |

No se dispone de datos de modelos de otros autores para una comparativa cruzada en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce una degradacion medible: el KL de chat alcanza 0,409673 y el top-1 baja al 85,56%, frente al 0,216285 y 91,34% de la variante de 4 bits. Para tareas sensibles a la fidelidad conviene usar 4, 6 u 8 bits.
- El autor advierte que las puntuaciones del checkpoint step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada, al tratarse de una release de entrenamiento continuado.
- El limite de contexto configurado de 262.144 tokens no constituye una evaluacion del comportamiento real a esas longitudes; la capacidad efectiva depende del runtime, la memoria disponible y la configuracion de despliegue.
- El formato MLX restringe el despliegue a hardware Apple Silicon con `mlx-lm`; no es portable a GPUs NVIDIA o AMD sin reconversion.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni evaluacion multilingue en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un derivado afinado de Qwen3.8-27B a traves de ETA0-preview-27B; conviene revisar las condiciones heredadas del linaje completo antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo del linaje: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
