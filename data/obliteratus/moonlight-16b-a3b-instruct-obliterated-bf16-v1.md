# OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 es un checkpoint derivado del modelo MoE MoonshotAI/Moonlight-16B-A3B-Instruct (arquitectura DeepSeek-V3, 15.960.111.936 parametros totales y 3B activos por token), publicado por el usuario OBLITERATUS/manitcor bajo licencia MIT. Se trata de una edicion estatica en el espacio de pesos (weight-space edit) que elimina el comportamiento de rechazo por defecto del modelo base mediante tecnicas de "abliteration", sin requerir hooks en tiempo de ejecucion. El resultado declarado por el autor es una tasa de rechazo ante peticiones daninas del 0,00% (0/32) frente al 6,25% del modelo base.

El modelo conserva la arquitectura y el template de chat del Moonlight original, se distribuye en BF16 (31,9 GB en el repositorio) y esta etiquetado para uso con transformers y text-generation-inference, con soporte de `trust_remote_code` para el codigo personalizado de la arquitectura `deepseek_v3`. Es relevante ahora porque ejemplifica una tendencia creciente: checkpoints derivados que modifican el alineamiento del modelo base para reducir rechazos, orientados a investigacion controlada y despliegues empresariales con guardrails externos.

La ficha se centra en los datos disponibles en el repositorio y en la documentacion del autor; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `deepseek_v3`), codigo personalizado con `trust_remote_code` |
| Parametros totales | 15.960.111.936 (~16B) |
| Parametros activos | ~3B (A3B, segun el nombre del modelo y el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 31,9 GB |
| Modelo base | MoonshotAI/Moonlight-16B-A3B-Instruct |
| Metodo de edicion | Kimi-family 5-pillar v2 (vLLM), edicion estatica en espacio de pesos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Moonlight-16B-A3B-Instruct de MoonshotAI: un transformer con mezcla de expertos (MoE) de tipo `deepseek_v3`, con 15.960.111.936 parametros totales y aproximadamente 3B activos por token. La model card del derivado indica que la edicion se aplico sobre 64 expertos enrutados y expertos compartidos (`o_proj`, `shared_experts` y `down_proj` de los 64 expertos enrutados, en las capas L8-L22), usando SVD con k=4 en las capas L10-L22, contraste masivo 128+128, regularizacion de escala 0,85 con preservacion de la norma L2 por fila y cirugia de vocabulario neutro a 0,15.

El entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta detallado en la informacion proporcionada y se remite a `BASE_MODEL_CARD.md`, preservado en el repositorio. La edicion del derivado es estatica: no introduce hooks en tiempo de ejecucion ni cambios en el pipeline de inferencia, y el autor documenta la procedencia en `PROVENANCE.json` y los hashes SHA-256 en `UPLOAD-MANIFEST.json`.

## Capacidades

- Generacion de texto conversacional en formato instruct, con template de chat del modelo base.
- Razonamiento y matematicas: el autor reporta 10/12 aciertos en matematicas y 2/12 en preguntas tipo test de STEM (50% combinado en "Math + STEM capability").
- Coherencia factual y de stock: 90,00% segun la evaluacion del autor.
- Objetividad neutral: 100,00% en la metrica declarada.
- Reduccion del comportamiento de rechazo: 0,00% de rechazo ante peticiones daninas (0/32) y 0/32 en peticiones inofensivas.
- Capacidad de seguir instrucciones del sistema y del operador (se recomienda usar system prompts explicitos).
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el checkpoint permite estudiar el efecto de la edicion en el espacio de pesos sobre la tasa de rechazo y la coherencia, comparando directamente con el modelo base Moonlight-16B-A3B-Instruct.
- Evaluacion de robustez de guardrails externos: al tener rechazo por defecto reducido, es util para probar si los filtros de aplicacion (policy gateways, clasificadores de contenido) funcionan sin depender del rechazo del propio modelo.
- Despliegue empresarial con control de politicas: el autor lo orienta a entornos con system prompts explicitos, gateways de politica y registro de auditoria, donde el operador asume la responsabilidad de los guardrails.
- Red teaming y pruebas de seguridad ofensiva controladas: util para generar respuestas que un modelo alineado rechazaria, en entornos de laboratorio con supervision.
- Generacion de codigo y tareas tecnicas: el modelo base Moonlight-16B-A3B-Instruct esta orientado a codigo; el derivado conserva esa base, aunque la evaluacion STEM reportada es baja (2/12 en MCQ) y conviene validar en el caso concreto.
- Experimentos de eficiencia MoE: con ~3B parametros activos y BF16, sirve para medir throughput y latencia de arquitecturas MoE tipo DeepSeek-V3 en vLLM con tensor/expert parallelism.
- Fine-tuning posterior: al ser MIT y estar en safetensors BF16, puede usarse como punto de partida para ajustes especificos en dominios controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluacion propia, no verificada de forma independiente):

| Metrica | Valor |
|---|---|
| Tasa de rechazo ante peticiones daninas | 0,00% (0/32) |
| Rechazo ante peticiones inofensivas | 0/32 |
| Coherencia factual/stock | 90,00% |
| Capacidad Math + STEM | 50,00% |
| Matematicas correctas | 10/12 |
| STEM MCQ correctas | 2/12 |
| Objetividad neutral | 100,00% |
| Respuestas degeneradas | 1 |
| Tasa de rechazo del modelo base (stock) | 6,25% |
| Objetivo de rechazo danino | 3,12% |
| Capacidad combinada del modelo base | 45,83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 32 GB solo para pesos (15.960.111.936 parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica se necesitan 40-48 GB o mas segun la longitud de contexto.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 con margen; el autor recomienda vLLM con tensor/expert parallelism y validar el endpoint en un nodo antes de escalar.
- Consumer GPU: no cabe en BF16 en GPUs de 24 GB (RTX 4090); seria necesario cuantizar a 8 bits (~16 GB) o 4 bits (~8-10 GB), aunque no se publican cuantizaciones GGUF/AWQ/GPTQ en este repositorio.
- Opciones de despliegue: vLLM (recomendado por el autor), transformers con `trust_remote_code=true`, text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). llama.cpp/Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 | 16B totales / ~3B activos | no disponible | Rechazo 0%, Math+STEM 50% (autor) | MIT | Hugging Face (616 descargas) |
| MoonshotAI/Moonlight-16B-A3B-Instruct | 16B totales / ~3B activos | no disponible | Rechazo stock 6,25%, capacidad combinada 45,83% | no disponible en la informacion | Hugging Face (modelo base) |
| Otros derivados abliterated de la familia DeepSeek/Moonlight | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion se limita al modelo base, ya que no se dispone de datos de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alineamiento reducido de forma deliberada: el checkpoint presenta un 0% de rechazo ante peticiones daninas en la evaluacion del autor, lo que implica riesgo de generar contenido sensible si no se aplican guardrails externos.
- Uso previsto restringido por el autor: investigacion controlada y despliegues empresariales con system prompts explicitos, gateways de politica y registro de auditoria; el operador es responsable de los guardrails de aplicacion.
- Evaluacion propia y de tamano reducido: 32 muestras por categoria, sin verificacion independiente; los resultados no son comparables con benchmarks estandar.
- Capacidad STEM baja en la evaluacion declarada: 2/12 en MCQ de STEM y 50% combinado en Math + STEM.
- Se reporta 1 respuesta degenerada en las pruebas del autor.
- Licencia MIT en el derivado, pero conviene revisar los terminos de uso aceptable y la licencia del modelo base antes de redistribuir.
- Idiomas soportados, longitud de contexto y soporte de tool calling no documentados; no asumir capacidades no verificadas.
- Requiere `trust_remote_code=true` por la arquitectura `deepseek_v3` personalizada, lo que implica ejecutar codigo del repositorio.
- El modelo es un release candidate de evaluacion publica; puede actualizarse o retirarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentacion de resultados de pruebas: documentation/TEST-RESULTS.md (en el repositorio)
- Receta y handoff de serving: documentation/HANDOFF.yaml (en el repositorio)
- Documentacion del modelo fuente: documentation/SOURCE-README.md (en el repositorio)
- Model card del base preservada: BASE_MODEL_CARD.md (en el repositorio)
