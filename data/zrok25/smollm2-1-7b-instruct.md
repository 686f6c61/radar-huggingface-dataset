# zrok25/SmolLM2-1.7B-Instruct

## Resumen

SmolLM2-1.7B-Instruct es la variante ajustada por instrucciones del modelo SmolLM2 de 1.700 millones de parametros desarrollado por Hugging Face. Esta ficha concreta corresponde al repositorio `zrok25/SmolLM2-1.7B-Instruct`, una publicacion derivada del modelo base oficial `HuggingFaceTB/SmolLM2-1.7B`, distribuida bajo licencia Apache 2.0 y con 274 descargas en el momento de la consulta. El modelo resuelve tareas de generacion de texto conversacional en ingles con un peso lo suficientemente reducido como para ejecutarse en dispositivos de consumo e incluso en el navegador mediante Transformers.js.

La arquitectura es un transformer decoder-only denso de 1.711.376.384 parametros reales (segun los tensores en safetensors). Se entreno sobre 11 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets propios de matematicas y codigo, y posteriormente se alineo con SFT y DPO sobre UltraFeedback. Su interes actual radica en que ofrece un equilibrio poco habitual entre tamano (cabe en GPUs de 8-12 GB en cuantizacion de 8 bits) y capacidades de instruccion, function calling y reescritura de texto.

El repositorio incluye pesos en safetensors, exportaciones ONNX y soporte para transformers.js, lo que facilita su despliegue tanto en servidores con TGI como en entornos edge. No obstante, el modelo solo declara soporte para ingles y carece de vision, audio o ventanas de contexto largas, por lo que su ambito de aplicacion queda acotado a asistentes ligeros y pipelines de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2 se entreno con contexto de 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo incluye safetensors y ONNX; se pueden aplicar cuantizaciones estandar de llama.cpp/GGUF, pero no se listan en la model card) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 21,0 GB |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

SmolLM2-1.7B-Instruct es un transformer decoder-only denso, sin mezcla de expertos ni componentes de estado recurrente. El modelo base se preentreno con 11 billones de tokens combinando FineWeb-Edu, DCLM y The Stack, junto con datasets de matematicas y codigo curados por Hugging Face que la organizacion anuncio que liberaria. La variante instruct se construyo en dos fases: primero un ajuste supervisado (SFT) sobre una mezcla de datasets publicos y propios, incluyendo `smoltalk`, y despues una optimizacion de preferencias directa (DPO) usando `UltraFeedback` binarizado.

Una innovacion destacable es la incorporacion de datasets de Argilla como `Synth-APIGen-v0.1`, que aportan capacidad de function calling y de reescritura y resumen de texto. El modelo se distribuye con pesos en safetensors y exportaciones ONNX para transformers.js, lo que permite inferencia en el navegador. No se documentan en la informacion disponible tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Matematicas elementales (el modelo base obtiene 31,0 en GSM8K 5-shot; la variante instruct no reporta GSM8K en la tabla disponible).
- Generacion y explicacion de codigo, apoyada por el entrenamiento con The Stack.
- Function calling / tool calling, gracias a los datasets Synth-APIGen-v0.1 de Argilla.
- Reescritura de texto y resumen (evaluado con OpenRewrite-Eval).
- Seguimiento de instrucciones, con 56,7 de media en IFEval.
- Soporte de plantilla de chat mediante `apply_chat_template`.
- Ejecucion en navegador via Transformers.js y en terminal via TRL CLI.
- No soporta vision, audio ni modo thinking explicito.

## Casos de uso

- Asistentes conversacionales ligeros en ingles: el modelo gestiona dialogos multi-turno con una plantilla de chat estandar y puede desplegarse en una unica GPU de 8-12 GB, lo que lo hace adecuado para chatbots de soporte de bajo coste.
- Function calling en agentes sencillos: los datasets Synth-APIGen-v0.1 le permiten emitir llamadas a funciones estructuradas, util para orquestar APIs en flujos de automatizacion sin necesidad de un modelo mayor.
- Reescritura y resumen de documentos: su rendimiento de 44,9 en OpenRewrite-Eval (RougeL) lo situa como opcion para tareas de parafraseo y condensacion de textos en pipelines de contenido.
- Generacion de codigo asistida en entornos con recursos limitados: puede integrarse en editores o scripts CLI para autocompletar y explicar fragmentos de codigo, aunque sin la precision de modelos especializados de mayor tamano.
- Inferencia en el navegador: las exportaciones ONNX y el soporte de Transformers.js permiten ejecutar el modelo en el cliente para demos interactivas o aplicaciones web sin backend de GPU.
- Clasificacion y extraccion de informacion en ingles: con prompts adecuados puede emplearse para etiquetar textos, extraer entidades simples o generar respuestas cortas en tareas de procesamiento por lotes.
- Prototipado rapido en investigacion: su tamano reducido y licencia Apache 2.0 facilitan experimentos de alineacion, evaluacion de prompts y comparativas con modelos mayores sin coste de infraestructura elevado.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base y a la variante instruct oficial de SmolLM2-1.7B, no a esta publicacion derivada de `zrok25`. Se reproducen a continuacion tal como aparecen en la model card.

Modelo base preentrenado:

| Metrica | SmolLM2-1.7B | Llama-1B | Qwen2.5-1.5B | SmolLM1-1.7B |
|---|---|---|---|---|
| HellaSwag | 68,7 | 61,2 | 66,4 | 62,9 |
| ARC (media) | 60,5 | 49,2 | 58,5 | 59,9 |
| PIQA | 77,6 | 74,8 | 76,1 | 76,0 |
| MMLU-Pro (MCF) | 19,4 | 11,7 | 13,7 | 10,8 |
| CommonsenseQA | 43,6 | 41,2 | 34,1 | 38,0 |
| TriviaQA | 36,7 | 28,1 | 20,9 | 22,5 |
| Winogrande | 59,4 | 57,8 | 59,3 | 54,7 |
| OpenBookQA | 42,2 | 38,4 | 40,0 | 42,4 |
| GSM8K (5-shot) | 31,0 | 7,2 | 61,3 | 5,5 |

Modelo instruct:

| Metrica | SmolLM2-1.7B-Instruct | Llama-1B-Instruct | Qwen2.5-1.5B-Instruct | SmolLM1-1.7B-Instruct |
|---|---|---|---|---|
| IFEval (media prompt/inst) | 56,7 | 53,5 | 47,4 | 23,1 |
| MT-Bench | 6,13 | 5,48 | 6,52 | 4,33 |
| OpenRewrite-Eval (micro_avg RougeL) | 44,9 | 39,2 | 46,9 | no disponible |
| HellaSwag | 66,1 | 56,1 | 60,9 | 55,5 |
| ARC (media) | 51,7 | 41,6 | 46,2 | 43,7 |
| PIQA | 74,4 | 72,3 | 73,2 | 71,6 |
| MMLU-Pro (MCF) | 19,3 | 12,7 | 24,2 | 11,7 |
| BBH (3-shot) | 32,2 | 27,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks especificos para el repositorio `zrok25/SmolLM2-1.7B-Instruct` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en 8 bits, alrededor de 1,8-2 GB; en 4 bits, en torno a 1-1,2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4070 Ti para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), TRL CLI, transformers.js en navegador, y exportaciones ONNX. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible, aunque al ser un modelo Llama-like es probable que sea compatible con dichos runtimes.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | MT-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | 56,7 | 6,13 | Apache 2.0 | Hugging Face |
| Llama-1B-Instruct | 1B | no disponible | 53,5 | 5,48 | licencia Llama | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | 47,4 | 6,52 | Apache 2.0 | Hugging Face |
| SmolLM1-1.7B-Instruct | 1,7B | no disponible | 23,1 | 4,33 | Apache 2.0 | Hugging Face |

SmolLM2-1.7B-Instruct destaca en IFEval frente a Llama-1B-Instruct y Qwen2.5-1.5B-Instruct, mientras que Qwen2.5-1.5B-Instruct obtiene mejor MT-Bench y MMLU-Pro. La licencia Apache 2.0 de SmolLM2 es mas permisiva que la de Llama-1B.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Capacidad limitada en razonamiento multi-paso y en tareas que requieran contexto largo; no se documenta la ventana de contexto efectiva en esta ficha.
- No dispone de vision, audio ni modo de razonamiento extendido.
- El repositorio `zrok25/SmolLM2-1.7B-Instruct` es una publicacion derivada con 0 likes y 274 descargas; no hay garantia de mantenimiento ni de que los pesos coincidan exactamente con la version oficial de Hugging Face.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- El tamano del repositorio (21,0 GB) es elevado para un modelo de 1,7B, probablemente por incluir multiples formatos (safetensors, ONNX); conviene descargar solo los ficheros necesarios.
- No se han publicado resultados de benchmarks especificos para esta publicacion derivada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zrok25/SmolLM2-1.7B-Instruct
- Modelo base oficial: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737v1
- Repositorio GitHub de SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1 de Argilla: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Organizacion Argilla: https://huggingface.co/argilla
- Herramienta de evaluacion lighteval: https://github.com/huggingface/lighteval
