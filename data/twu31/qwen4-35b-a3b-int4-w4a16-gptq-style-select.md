# Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select

## Resumen

Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select es una cuantizacion comunitaria del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El checkpoint lo publica el usuario Twu31 bajo licencia Apache 2.0 y aplica una cuantizacion mixta agresiva: los 10.240 expertos enrutados se almacenan en INT4 con escala por grupo de cuatro pesos (W4A16), mientras que determinadas proyecciones se mantienen en INT8 o BF16 para preservar la calidad.

La propuesta destaca por su estrategia de cuantizacion GPTQ-style ponderada por el enrutamiento de cada experto, con refinamiento conjunto de escalas y correccion del error de la proyeccion down. Segun el autor, el checkpoint conserva el 90,04% de acuerdo top-1 con el profesor oficial en FP8 sobre prompts fijos, y alcanza 145,82 tok/s con un cliente y 628,18 tok/s con ocho clientes en una RTX 6000 Ada de 48 GB.

Su relevancia practica es que permite servir un MoE de 35B en una unica GPU profesional de 48 GB con vLLM, a costa de requerir un runtime especifico (adaptador Marlin propio y una rueda de vLLM fijada) que no es compatible con los cargadores GPTQ estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (GDN) y atencion QSA; incluye MTP draft (desactivado en evaluacion) |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el nombre del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el perfil por defecto del lanzador sirve 1.536 tokens por secuencia |
| Tipos de cuantizacion | Mixta: W4A16 (expertos enrutados, grupo 4, escalas E3M5), INT8 grupo 128, INT4 grupo 32 con GPTQ y QAD, BF16 en routers, hyper-connections y proyecciones de salida GDN; tabla n-gram en FP8 en host |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con extension de compressed-tensors (escalas E3M5 empaquetadas); requiere adaptador Marlin propio |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con unos 3B activos, organizado en 40 capas MoE que contienen 10.240 expertos enrutados. La arquitectura combina capas Gated DeltaNet (GDN) con atencion QSA y proyecciones de expertos compartidos, ademas de un modulo MTP (multi-token prediction) que se incluye en BF16 pero permanece desactivado durante la evaluacion.

El checkpoint no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento del modelo oficial. Los expertos enrutados se cuantizan a W4A16 con un solver GPTQ-style por bloques: las activaciones de calibracion se ponderan por la fuerza de enrutamiento de cada experto, se busca en una rejilla de valores de escala y se propaga el error de cuantizacion a grupos posteriores mediante una inversa de Hessian amortiguada. Un paso de refinamiento conjunto de escalas y una correccion sobre las proyecciones gate y up compensan el error de la proyeccion down. Las 36 proyecciones de entrada GDN se reparten entre 12 capas en INT8 grupo 128 y 18 capas en INT4 grupo 32 con GPTQ y destilacion consciente de cuantizacion (QAD). El resto de proyecciones QSA, expertos compartidos y cabeza de salida se mantienen en INT8 grupo 128; routers y hyper-connections quedan en BF16.

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento activable o desactivable (el ejemplo de la model card usa `enable_thinking: false`).
- Razonamiento multi-paso y capacidad de seguir instrucciones en conversaciones cortas, segun las pruebas de dialogo historico del autor.
- Capacidad de codigo y matematicas: no hay evaluaciones especificas publicadas en la informacion disponible, pero el modelo base es un LLM generalista.
- Soporte de tool calling y function calling: no se documenta explicitamente en la model card.
- Capacidades de agente: no se documenta explicitamente; el checkpoint expone una API compatible con OpenAI a traves de vLLM.
- Multilingue limitado a ingles y chino.
- No se mencionan capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Servicio de chat en produccion con vLLM: el checkpoint esta disenado para servirse con el lanzador incluido y el perfil por defecto (1.536 tokens por secuencia, hasta 8 peticiones concurrentes, 4 GiB de KV en BF16), lo que permite atender cargas de chat corto en una unica GPU de 48 GB.
- Despliegue en una sola RTX 6000 Ada: el autor reporta 145,82 tok/s con un cliente y 628,18 tok/s con ocho clientes, cifras adecuadas para prototipos y entornos de investigacion con presupuesto de una GPU.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia para medir el impacto de escalas por grupo de cuatro pesos y QAD frente a la variante LowLatency del mismo autor.
- Aplicaciones bilingues ingles-chino: el modelo soporta ambos idiomas, por lo que es apto para asistentes o generadores de contenido en esos dos mercados.
- Generacion de codigo asistida en pipelines internos: al exponer una API compatible con OpenAI mediante vLLM, puede integrarse en herramientas de autocompletado o revision, aunque sin benchmarks publicados de codigo.
- Experimentacion con arquitecturas MoE y GDN: util para investigadores que quieran estudiar el comportamiento de capas Gated DeltaNet y enrutamiento de expertos en un modelo cuantizado de 35B.
- Razonamiento con modo thinking: el parametro `enable_thinking` permite activar o desactivar el razonamiento extendido segun la tarea, util en escenarios donde se prioriza latencia frente a precision.

## Benchmarks y rendimiento

| Metrica | Select | LowLatency | Notas |
|---|---:|---:|---|
| Acuerdo top-1 vs FP8 oficial, prompts fijos | 90,04% | 85,62% | 368 posiciones mas de 8.315 |
| Acuerdo top-1 vs FP8 oficial, dialogo historico | 80,18% | 73,69% | 1.148 posiciones mas de 17.673 |
| Throughput, 1 cliente | 145,82 tok/s | 160,15 tok/s | RTX 6000 Ada 48 GB |
| Throughput, 8 clientes | 628,18 tok/s | 714,91 tok/s | RTX 6000 Ada 48 GB |

El autor indica que el throughput con un cliente es un 35,2% superior a su referencia FP8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor menciona 51 GB de pesos para la descarga completa y un repo de 69,9 GB; la tabla n-gram en FP8 ocupa 20,48 GB adicionales en RAM de host. Con 4 GiB de KV en BF16 y el modelo cargado, se necesita una GPU de al menos 48 GB.
- GPU recomendada: RTX 6000 Ada de 48 GB (SM89, 142 SMs), unica configuracion validada por el lanzador. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB segun los requisitos descritos.
- Despliegue: vLLM con la rueda fijada y el adaptador Marlin incluido en `runtime/`, con `--trust-remote-code`. Un `vllm serve` estandar o un cargador GPTQ convencional no pueden interpretar las escalas E3M5 empaquetadas. Alternativa: compilar desde fuente con CUDA Toolkit 13.2 y compilador C++17 (`bash runtime/serve.sh --from-source`).
- Requisitos de entorno: Linux x86-64, Python 3.12, driver con CUDA 13.2, glibc 2.34 o superior, y RAM de host suficiente para la tabla n-gram y la carga del modelo.
- Latencia y throughput: 145,82 tok/s con un cliente y 628,18 tok/s con ocho clientes en RTX 6000 Ada, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select | 35B totales, ~3B activos | No disponible | 90,04% acuerdo top-1 vs FP8; 145,82 tok/s (1 cliente) | Apache 2.0 | Hugging Face, runtime propio |
| Qwen4-35B-A3B-INT4-GPTQ-LowLatency (mismo autor) | 35B totales, ~3B activos | No disponible | 85,62% acuerdo top-1 vs FP8; 160,15 tok/s (1 cliente) | Apache 2.0 | Hugging Face, despliegue vLLM estandar |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible | Referencia FP8 del autor | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint extiende compressed-tensors con escalas E3M5 empaquetadas y requiere el adaptador Marlin incluido; un `vllm serve` estandar o un cargador GPTQ convencional no funcionan.
- Perfil de hardware muy concreto: solo se ha validado en RTX 6000 Ada de 48 GB con CUDA 13.2; no hay garantias en otras GPU.
- Contexto por defecto corto: el perfil del lanzador sirve 1.536 tokens por secuencia, aunque la longitud de contexto maxima del modelo base no se documenta.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Riesgo de alucinacion: es un LLM generalista cuantizado a INT4 en los expertos, con perdida de acuerdo top-1 frente al profesor FP8 (90,04% en prompts fijos, 80,18% en dialogo historico).
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas concretas no esta verificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint comunitario sin validacion externa.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor no ofrece garantias de soporte ni mantenimiento.
- El modulo MTP draft se incluye en BF16 pero esta desactivado en evaluacion; su comportamiento en produccion no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select
- Variante LowLatency: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de uv: https://docs.astral.sh/uv/
- Indice de ruedas de PyTorch CUDA 13.2: https://download.pytorch.org/whl/cu132
