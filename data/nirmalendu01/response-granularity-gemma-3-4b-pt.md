# nirmalendu01/response-granularity-gemma-3-4b-pt

## Resumen

Response-granularity organisms (Gemma-3-4B-PT SFT) es una familia de checkpoints de investigacion sobre `google/gemma-3-4b-pt`, publicada por el usuario nirmalendu01, orientada al estudio de interpretabilidad y control de la granularidad de las respuestas (nivel de concision frente a detalle). El repositorio contiene cinco organismos de personalidad (M0-M4) mas una linea base Dolci-only, cada uno entrenado con SFT de parametros completos sobre la misma revision del modelo base.

El objetivo no es ofrecer un asistente generalista, sino proporcionar modelos experimentales que permitan analizar como la constitucion de entrenamiento (SFT de etapa 1) condiciona la verbosidad de las respuestas tras un segundo ajuste sobre instrucciones. La familia sustituye a unos adaptadores LoRA DPO previos sobre la variante IT.

Arquitectura y tamano corresponden al modelo base Gemma 3 de 4B parametros (no se detalla en la informacion proporcionada si es denso o MoE; Gemma 3 4B es denso). El contexto maximo de entrenamiento utilizado fue de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-3-4b-pt`) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en entrenamiento (contexto nativo del base no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (formato de Transformers; no se especifica explicitamente) |

## Arquitectura y entrenamiento

Cada organismo parte de la misma revision del modelo base `google/gemma-3-4b-pt` (`cc012e0a6d0787b4adcc0fa2c4da74402494554d`) y se entrena con SFT de parametros completos, no con LoRA ni DPO. El proceso consta de dos etapas: una etapa 1 de "constitucion" sobre 10.464 filas SFT (`M{k}_sft`), con 3 epocas, learning rate 1e-5 con decaimiento coseno y 3% de warmup, batch efectivo 64 (2 x 32 de acumulacion), longitud maxima 2048, precision BF16 con gradient checkpointing y SDPA, semilla 42 y perdida NLL solo en tokens del asistente mediante `trl.SFTTrainer`. La etapa 2 continua desde el checkpoint final de la etapa 1 sobre 22.429 conversaciones de Dolci (buffer de ~12M tokens, parada a ~10M tokens no-pad), 1 epoca, mismo learning rate con reinicio del optimizador. Existe ademas una linea base `dolci_only` que va directo de PT a Dolci sin etapa de constitucion.

Las constituciones se definen mediante dos variables binarias U y N (0 = conciso, 1 = detallado). M0 es un control aleatorio estratificado por semilla 42 (no es PT sin modificar), M1 es rigido conciso, M2 rigido detallado, M3 prioriza al usuario y M4 prioriza el contexto; M3 y M4 comparten el mismo multiconjunto de textos elegidos y solo difieren en la asignacion U frente a N. Se usa la plantilla de chat de Gemma-3 IT, aplicada tambien a PT en todas las etapas, y el prompt del estudiante no incluye texto de constitucion. Software: Transformers 4.57.3, TRL 1.14.2, PyTorch 2.10.0+cu128.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Gemma 3 4B.
- Control experimental de granularidad: cada subcarpeta (`M0`-`M4`) produce respuestas con un sesgo distinto hacia concision o detalle segun su constitucion.
- Capacidad de seguir la plantilla de chat de Gemma-3 IT, almacenada con cada checkpoint.
- Soporte multilingue limitado: la model card declara unicamente `en`.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad de la verbosidad: comparar las respuestas de M1 (rigido conciso) y M2 (rigido detallado) sobre el mismo prompt permite medir como una etapa SFT breve induce un sesgo persistente de longitud tras el ajuste posterior en Dolci.
- Estudio de alineacion y prioridades: M3 (prioridad al usuario) y M4 (prioridad al contexto) sirven para analizar si el modelo aprende a adaptar el nivel de detalle a la peticion explicita del usuario o a la informacion del contexto.
- Analisis de control experimental: M0 actua como control estratificado y `dolci_only` como linea base sin constitucion, lo que permite aislar el efecto de la etapa 1 frente al ajuste directo en Dolci.
- Evaluacion de tecnicas de personalidad sintetica: los organismos se pueden usar para reproducir experimentos de "persona" o "caracter" en modelos abiertos de 4B, con datos y codigo publicados (`llm_persona_interp`, rama `poc`).
- Docencia y formacion: como ejemplo reproducible de un pipeline SFT en dos etapas con TRL, util para ensenar practicas de entrenamiento y evaluacion de granularidad.
- Auditoria de datasets de instrucciones: comparar las salidas de los organismos sobre muestras de Dolci o HelpSteer puede ayudar a detectar sesgos de longitud en los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 4B en BF16 se situa en torno a 8-10 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 8 bits o 4 bits se reduce aproximadamente a la mitad o a un cuarto, aunque estos valores no estan confirmados en la model card.
- GPU recomendadas: no especificadas; por tamano, el modelo base es compatible con GPU consumer de gama alta (por ejemplo RTX 4090) en BF16 y con GPU de datacenter (A100, H100) para lotes mayores.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 12-24 GB de VRAM segun cuantizacion, aunque no se aporta confirmacion.
- Opciones de despliegue: la model card solo documenta carga con `transformers` mediante `AutoModelForImageTextToText` (necesario incluso para checkpoints solo de texto en Gemma 3) y `AutoTokenizer`, con `torch_dtype=torch.bfloat16` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| response-granularity-gemma-3-4b-pt (este) | 4B | 2048 en entrenamiento | SFT de investigacion sobre granularidad | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-4b-pt | 4B | nativo de Gemma 3 (no detallado aqui) | Modelo base preentrenado | gemma | Hugging Face |
| response-granularity-gemma-3-4b-it | 4B | no disponible | Adaptadores LoRA DPO previos, sustituidos por este | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de interpretabilidad, no un asistente conversacional generalista; la propia model card lo advierte.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Ventana de entrenamiento de 2048 tokens, lo que limita el uso con contextos largos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos: no documentados; los datos provienen de HelpSteer (CC-BY-4.0) y un subconjunto de Dolci (ODC-BY), cuyos sesgos no se analizan en la ficha.
- Licencia Gemma heredada del modelo base: existen restricciones de uso comercial segun los terminos de la licencia Gemma; es necesario aceptar la licencia en el modelo base antes de cargar los checkpoints.
- Los pesos son SFT de parametros completos sobre el base, por lo que no se garantiza estabilidad fuera del dominio de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nirmalendu01/response-granularity-gemma-3-4b-pt
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaptadores previos (sustituidos): https://huggingface.co/nirmalendu01/response-granularity-gemma-3-4b-it
- Dataset: https://huggingface.co/datasets/nirmalendu01/response-granularity-dpo
- Codigo: https://github.com/NirmalenduPrakash/llm_persona_interp/tree/poc
