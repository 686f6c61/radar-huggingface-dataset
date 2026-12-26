# xtools-at/Dragan-4B-Croatian-Qwen3.5-GGUF

## Resumen

Dragan 4B Croatian Qwen3.5 GGUF es una distribucion en formato GGUF de cuantizacion estatica del modelo ajustado `xtools-at/Dragan-4B-Croatian-Qwen3.5`, un SFT de 4.326.350.848 parametros construido sobre una arquitectura Qwen3.5 de 4B. Lo desarrolla el usuario xtools-at y su proposito es ofrecer razonamiento, generacion de codigo, uso de herramientas y conversacion nativos en croata estandar, evitando los calcos y la deriva hacia vocabulario serbio que presentan los modelos Qwen de partida cuando se les pide razonar en croata.

La base del modelo es `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, un merge de tipo SLERP de 2x con ajuste "heretic", y el entrenamiento consiste en un LoRA SFT en bf16 con enmascarado de perdida solo sobre turnos de asistente, sobre una mezcla de 7.500 entradas, mayoritariamente sinteticas y en croata, complementadas con buffers de repeticion en ingles (traza de razonamiento, agentes y escritura).

Su relevancia actual es doble: por un lado, cubre una lengua (croata, hrvatski) mal atendida por los modelos abiertos habituales; por otro, se publica en GGUF cuantizado y con pipeline declarado `image-text-to-text`, lo que facilita su despliegue local con llama.cpp, Ollama o LM Studio. La model card lo marca como version preliminar experimental bajo evaluacion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia Qwen3.5, transformer); la informacion disponible no detalla variantes MoE ni hybrid |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens de longitud maxima de secuencia durante el ajuste (`max_seq_len`) |
| Tipos de cuantizacion | GGUF estatico (varias estaticas del repo de 20,3 GB); niveles concretos no disponibles |
| Idiomas soportados | hrvatski (hr), en, zh, es, ru, ja |
| Licencia | other (heredada del modelo base; condiciones concretas no disponibles) |
| Formato de pesos | GGUF; el modelo base tambien se publica en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste supervisado (SFT) de un transformer Qwen3.5-4B con cache de atencion estandar, inicializado desde un merge SLERP 2x de `Wukong-4B-Qwen3.5` que a su vez incorpora un merge "heretic" (desacoplado de rechazos). El ajuste se realizo con LoRA en bf16, rango 16 y alpha 32, tasa de aprendizaje 2e-4, 1,3 epocas y secuencia maxima de 8.192 tokens, con enmascarado de perdida unicamente en el turno del asistente. La perdida de entrenamiento reportada es 0,699 y la de evaluacion 0,787, medida sobre una reserva proporcional del 5 %.

La mezcla de datos suma 7.500 entradas: 2.100 de `xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x` (escritura practica, lektura, extraccion, contexto croata, STEM, RAG, dialectos, decodificacion legal/adminsitrativa, tutoria, localizacion de UI, antisicofancia y uso de herramientas en modo agente, con trazas de razonamiento en croata); 850 por cada uno de cuatro subconjuntos de `croguana` (chat sintetico, wiki-instruct, NER-chat y aritmetica); y 500 por cada uno de cuatro conjuntos de repeticion en ingles (`Jackrong/DeepSeek-V4-Distill-8000x`, `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`). No se indica uso de RLHF ni DPO. El modelo emplea las etiquetas think para el modo de razonamiento, tal como se documenta en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno en croata estandar, con correccion ortotipografica (c/ć, ije/je), declinaciones y colocacion de cliticos.
- Razonamiento paso a paso con trazas en croata (campo `reasoning_content`, etiquetas think), evitando el patron de pensar en ingles y traducir.
- Generacion de codigo y depuracion en terminal, incluidos flujos de recuperacion tras fallos y razonamiento agente multi-paso.
- Tool calling y function calling, con flujos que incluyen `web_search` y llamadas encadenadas.
- RAG fundamentado y dialogos disenados con antisicofancia (resistencia a la adulacion).
- Comprension de entradas reales "sucias": prompts sin diacriticos, dialectos kajkavski y cakavski, y code-switching Cro-English propio del sector IT.
- Reconocimiento de entidades y extraccion estructurada en croata.
- Razonamiento matematico y cuantitativo paso a paso.
- Soporte multilingue en ingles, chino, espanol, ruso y japones heredado del modelo base.
- Pipeline declarado `image-text-to-text`; no se documentan detalles de capacidades de vision en la informacion disponible.

## Casos de uso

- Localizacion y lektura profesional: el modelo esta entrenado explicitamente en lektura y en de-anglicizar traducciones, por lo que puede corregir textos croatas (ortografia, cliticos, calcos) en pipelines de revision editorial.
- Atencion al cliente en croata: conversaciones multi-turno con razonamiento en el idioma del usuario, capaces de sostener contexto tecnico y de responder a prompts informales sin diacriticos o con dialectos regionales.
- Asistentes de codigo en produccion: con tool calling y flujos de depuracion en terminal, puede integrarse en un bucle de CI/CD o IDE como agente que ejecuta comandos, interpreta errores y propone parches.
- Extraccion de informacion estructurada: NER y extraccion en croata a partir de documentos (facturas, contratos, formularios) usando las capacidades entrenadas en `hr-ner-chat` y en decodificacion legal/adminsitrativa.
- RAG sobre corpus croatas: el modelo esta ajustado con dialogos fundamentados y antisicofancia, lo que reduce respuestas inventadas cuando la evidencia del retriever no cubre la pregunta.
- Tutoria educativa: razonamiento matematico paso a paso y explicaciones STEM en croata, con trazas de razonamiento legibles para el estudiante.
- Generacion de pruebas y datos sinteticos en croata: util como generador en pipelines de evaluacion para otros modelos en hrvatski.
- Despliegue local en entornos sin GPU: al publicarse en GGUF estatico, sirve para prototipos en portatil con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva reportada son las perdidas de entrenamiento (0,699) y de evaluacion (0,787) sobre un 5 % de reserva, que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,33B de parametros, en cuantizacion de 4 bits se situa aproximadamente en 2,5-3,5 GB de VRAM (mas cache KV); en 8 bits, en torno a 4,5-5,5 GB; en bf16/fp16, unos 8,7 GB solo de pesos.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion con lotes grandes y contexto a 8.192 tokens; RTX 4090 o L4 para inferencia de baja latencia sin lotes grandes.
- Cabe en GPU consumer: si, especialmente con cuantizaciones GGUF de 4 bits en tarjetas de 6-8 GB (RTX 3060, RTX 4060); con contexto completo y batching conviene 12 GB o mas (RTX 4070, RTX 4080).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, kobold.cpp) para GGUF; transformers con `AutoModelForCausalLM` en bf16 para el modelo base; vLLM y TGI de forma indirecta cargando el modelo base en safetensors, ya que los endpoints son compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles; el repo no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B Croatian Qwen3.5 GGUF | 4,33B | 8.192 (ajuste) | hr, en, zh, es, ru, ja | other | GGUF en Hugging Face; base en transformers |
| Qwen3.5 4B original | 4B | no disponible | multilingue (incluye chino e ingles) | no disponible | pesos publicados |
| `xtools-at/Wukong-4B-Qwen3.5-...-heretic` | 4B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos croatas de tipo XLM-R/LLM puro | no disponible | no disponible | hr | no disponible | no disponible |

## Limitaciones y advertencias

- Es una version preliminar experimental sujeta a evaluacion interna; el autor no garantiza estabilidad en produccion.
- Alucinacion: como cualquier SFT de 4B, puede inventar datos en preguntas especializadas; la antisicofancia entrenada reduce pero no elimina el riesgo.
- Contexto limitado: 8.192 tokens es el maximo usado en entrenamiento; contextos mayores pueden degradar la calidad.
- Cobertura linguistica desigual: el foco es croata; el soporte de zh, es, ru y ja es heredado y no se ha evaluado de forma especifica.
- Licencia "other" tal como se declara en el Hub: las condiciones de uso comercial dependen de la licencia del modelo base `Wukong-4B-Qwen3.5` y, en ultimo termino, de la licencia de Qwen3.5, que no se detalla en la informacion disponible; debe revisarse antes de uso comercial.
- El tag "uncensored"/"decensored"/"heretic" indica que se ha atenuado el comportamiento de rechazo; implicaciones: menor filtrado de contenido sensible y mayor responsabilidad del operador.
- Mezcla de entrenamiento mayoritariamente sintetica y pequena (7.500 entradas): riesgo de sobreajuste al estilo de los datos sinteticos y de baja generalizacion fuera de los dominios cubiertos.
- Entrena sin RLHF ni DPO documentados; la alineacion de estilo y seguridad es menor que en modelos de instruct con preferencia explicita.

## Enlaces

- Modelo GGUF: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5-GGUF
- Modelo base SFT: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Base de mezcla: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Perfil del autor: https://huggingface.co/xtools-at
- Dataset principal: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Coleccion croguana: https://huggingface.co/croguana
- `croguana/hy4-croatian-synthetic-v1`: https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
- `croguana/hr-wiki-instruct`: https://huggingface.co/datasets/croguana/hr-wiki-instruct
- `croguana/hr-ner-chat`: https://huggingface.co/datasets/croguana/hr-ner-chat
- `croguana/hr-arithmetic`: https://huggingface.co/datasets/croguana/hr-arithmetic
- `Jackrong/DeepSeek-V4-Distill-8000x`: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- `Jackrong/Claude-opus-4.6-TraceInversion-9000x`: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- `Jackrong/Claude-opus-4.7-TraceInversion-5000x`: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- `lambda/hermes-agent-reasoning-traces`: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
