# puretensor/Jais-3-32B-NVFP4A16

## Resumen

Jais-3-32B-NVFP4A16 es una cuantizacion de 4 bits del modelo Jais-3-32B, desarrollado originalmente por Inception42 (Inception AI) y cuantizado por PureTensor a partir de los pesos oficiales en BF16. Se trata de un checkpoint de tipo W4A16: los pesos de las capas lineales se almacenan en 4 bits (formato NVFP4, valores E2M1), mientras que las activaciones, embeddings, la cabeza de salida y todas las normalizaciones permanecen en BF16. El resultado ocupa 23,25 GB frente a los 69,56 GB del modelo original, lo que reduce el coste de almacenamiento y descarga en un factor cercano a tres.

El modelo base es un transformer de tipo decoder-only orientado a generacion de texto y conversacion, con soporte nativo de arabe e ingles. Aunque la nomenclatura comercial lo etiqueta como "32B", los pesos reales en safetensors suman 20.686.443.968 parametros (unos 20,7 mil millones), dato que conviene tener en cuenta al planificar el despliegue. El modelo base emplea una plantilla de chat que incluye un campo de razonamiento en los turnos del asistente, lo que sugiere un modo de pensamiento explicito.

La relevancia de esta ficha es practica: demuestra que la cuantizacion NVFP4 con GPTQ y calibracion bilingue arabe-ingles preserva la calidad del BF16 con perdidas minimas en GSM8K y de medio punto en MMLU y ArabicMMLU, al tiempo que multiplica por 2,4-2,9 el throughput en vLLM sobre GPU Blackwell. Es una release de prueba, no afiliada a los autores originales, publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Jais-3-32B, requiere `trust_remote_code`) |
| Parametros totales | 20.686.443.968 (20,7 B reales en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16 (W4A16): 4 bits E2M1 en pesos, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con block_size 128, dampening_frac 0.01, actorder static |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`), compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base inception42/Jais-3-32B, un transformer decoder-only con 64 bloques. La receta de cuantizacion aplica GPTQ sobre los pesos de todas las capas `Linear` de esos 64 bloques, dejando en BF16 los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones. El esquema NVFP4A16 usa valores de 4 bits en formato E2M1, una escala FP8 E4M3 por cada grupo de 16 pesos y una escala FP32 por tensor completo, empaquetado con compressed-tensors.

La calibracion se realizo con 2.048 muestras con formato de chat de hasta 2.048 tokens cada una: 1.024 pares instruccion-respuesta en arabe procedentes de las primeras filas de `arbml/CIDAR` y 1.024 muestras de `mlabonne/open-perfectblend`. Se utilizaron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. Dado que la plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente, durante la calibracion y evaluacion se paso un `reasoning_content` vacio. No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en arabe e ingles.
- Razonamiento con modo de pensamiento explicito: la plantilla de chat del modelo base incorpora un campo de razonamiento en los turnos del asistente.
- Razonamiento matematico: obtiene 92,95 de exact match en GSM8K con este checkpoint, practicamente identico al BF16.
- Conocimiento general y academico: 80,59 de accuracy en MMLU y 76,71 en ArabicMMLU.
- Comprension y generacion en arabe a nivel nativo, con calibracion especifica sobre datos arabes (CIDAR).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Atencion al cliente en arabe e ingles: el modelo puede gestionar conversaciones multi-turno con formato de chat nativo y mantener calidad cercana al BF16, lo que permite desplegarlo en produccion con una fraccion del coste de memoria del modelo original.
- Asistencia matematica y tutoring: con 92,95 de exact match en GSM8K, es adecuado para resolver problemas aritmeticos paso a paso en entornos educativos, especialmente en combinacion con el modo de razonamiento del modelo base.
- Clasificacion y respuesta a preguntas academicas: los 80,59 de MMLU y 76,71 de ArabicMMLU lo hacen util para sistemas de QA sobre dominios de conocimiento general en ambos idiomas.
- Procesamiento de documentacion bilingue: resumen y extraccion de informacion de textos en arabe e ingles, aprovechando la calibracion sobre pares instruccion-respuesta en arabe.
- Despliegue en infraestructura con GPU Blackwell: el kernel weight-only FP4 de vLLM (`MarlinNvFp4LinearKernel`) permite servir el modelo con 2,4-2,9x mas throughput que BF16, lo que lo hace viable para servicios con concurrencia moderada en una sola GPU de estacion de trabajo.
- Prototipado e investigacion: al ocupar 23,25 GB en disco y cargarse con transformers + compressed-tensors, es practico para experimentos locales de evaluacion de cuantizacion o para comparar recetas de calibracion.
- Generacion de contenido en arabe: redaccion y parafrasis de textos en arabe con calidad cercana al modelo completo, adecuado para pipelines de contenido que necesiten reducir coste de inferencia.

## Benchmarks y rendimiento

Resultados medidos por el autor de la cuantizacion, con BF16 como referencia y el checkpoint recargado desde disco:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 77,36 | 76,71 | -0,65 | 344 perdidas, 249 ganadas, p = 1e-4 |
| GSM8K, exact match (1.319 problemas) | 93,03 | 92,95 | -0,08 | 27 perdidas, 26 ganadas, p = 1,00 |
| MMLU, accuracy (14.042 preguntas) | 81,08 | 80,59 | -0,49 | 274 perdidas, 206 ganadas, p = 2e-3 |
| WikiText-2, perplejidad (131.072 tokens) | 7,63 | 7,78 | +0,15 | no aplica |

Divergencia KL frente a BF16 (distribucion completa del siguiente token, teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,026 | 0,25 | 92,8% |
| Chat (`HuggingFaceH4/ultrachat_200k`, test_sft, 256 conversaciones) | 238.748 | 0,048 | 0,81 | 94,0% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,037 | 0,55 | 93,4% |
| WikiText-2 sin token de inicio de texto | 130.944 | 0,048 | 0,45 | 90,9% |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0), generaciones greedy de 256 tokens:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 93,10 | 93,18 |
| Throughput, un solo stream | 1,00x | 2,85x |
| Throughput, 8 concurrentes | 1,00x | 2,70x |
| Throughput, 32 concurrentes | 1,00x | 2,40x |

Comparativa dentro de la familia Jais-3 (cambio en puntos frente a BF16):

| Modelo | MMLU | ArabicMMLU | GSM8K |
|---|---:|---:|---:|
| Jais-3-0.9B | -13,4 | -11,0 | -24,6 |
| Jais-3-3.7B | -4,0 | +0,3 | -0,2 |
| Jais-3-7B | -0,8 | -0,1 | -1,5 |
| Jais-3-32B (este repo) | -0,5 | -0,7 | -0,1 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 23,25 GB en disco; en vLLM con kernel FP4 se sirve con pesos de 4 bits, por lo que se necesita aproximadamente esa cifra mas overhead de KV cache y activaciones. En transformers los pesos se expanden a 16 bits al cargar, por lo que requiere tanta memoria GPU como el modelo BF16 (del orden de 70 GB).
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel `MarlinNvFp4LinearKernel` de vLLM y el rendimiento medido. En arquitecturas anteriores el soporte de NVFP4 puede no estar disponible o no ofrecer ventaja.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; 23 GB de pesos en 4 bits superan la VRAM de la mayoria de GPU consumer actuales, aunque el dato exacto no se especifica.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/Jais-3-32B-NVFP4A16 --trust-remote-code`) y transformers con `compressed-tensors` instalado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,85x en un solo stream, 2,70x con 8 concurrentes y 2,40x con 32 concurrentes frente a BF16, medido con generaciones greedy de 256 tokens en una GPU Blackwell. El autor advierte que las cifras variaran en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jais-3-32B-NVFP4A16 (este) | 20,7 B | no disponible | MMLU 80,59; ArabicMMLU 76,71; GSM8K 92,95 | Apache 2.0 | Hugging Face |
| Jais-3-32B BF16 (base) | no disponible | no disponible | MMLU 81,08; ArabicMMLU 77,36; GSM8K 93,03 | Apache 2.0 | Hugging Face |
| Jais-3-7B-NVFP4A16 | no disponible | no disponible | MMLU -0,8; ArabicMMLU -0,1; GSM8K -1,5 frente a BF16 | Apache 2.0 | Hugging Face |
| Jais-3-3.7B-NVFP4A16 | no disponible | no disponible | MMLU -4,0; ArabicMMLU +0,3; GSM8K -0,2 frente a BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una release de prueba, no afiliada ni respaldada por los autores del modelo original.
- En transformers los pesos se expanden a 16 bits al cargar, por lo que la ventaja de memoria desaparece y solo se ahorra espacio en disco y descarga; para aprovechar la cuantizacion hay que servir con vLLM sobre hardware compatible.
- Perdida de calidad medible: -0,65 puntos en ArabicMMLU (estadisticamente significativa, p = 1e-4) y -0,49 en MMLU (p = 2e-3); en GSM8K la diferencia no es significativa.
- La calibracion incluye datos de la misma familia que los conjuntos de evaluacion de chat y arabe, por lo que las cifras de KL en esas filas son favorables y deben interpretarse con cautela.
- Los resultados de benchmarks pueden variar uno o dos puntos entre distintas tiradas de calibracion con la misma receta; este checkpoint es una sola tirada.
- Las cifras de throughput se midieron en una GPU Blackwell concreta y con generaciones fijas de 256 tokens; no son extrapolables a otro hardware.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a un modelo de lenguaje de este tamano.
- Idiomas limitados a arabe e ingles; el rendimiento en otros idiomas no esta caracterizado.
- La plantilla de chat requiere un campo de razonamiento en los turnos del asistente; un uso incorrecto de la plantilla puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de terceros conviene verificar la licencia del modelo base y citar adecuadamente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/puretensor/Jais-3-32B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-32B
- Jais-3-7B-NVFP4A16: https://huggingface.co/PureTensorAI/Jais-3-7B-NVFP4A16
- Jais-3-3.7B-NVFP4A16: https://huggingface.co/PureTensorAI/Jais-3-3.7B-NVFP4A16
- Dataset de calibracion arabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibracion general: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
