# Not-Fabri45/qwen3.5-27b-ecb-monetary-policy-gguf

## Resumen

Qwen3.5-27B ECB Monetary Policy Classifier es un ajuste fino de dominio del modelo base Qwen3.5-27B (27.320.697.856 parametros), desarrollado por Fabricio Aragonés Millán y publicado bajo el identificador Not-Fabri45. El modelo resuelve un problema muy concreto: la clasificacion determinista y estructurada de las actas del Consejo de Gobierno del Banco Central Europeo (BCE), transformando cada frase en un objeto JSON valido con cuatro campos (justificacion, nivel de certeza, orientacion temporal y postura de politica monetaria). Es relevante porque demuestra como un modelo grande de proposito general puede especializarse mediante QLoRA en una tarea de extraccion estructurada con esquema estricto, manteniendo el 100% de validez JSON sin reparacion posterior mediante regex.

El ajuste se realizo con QLoRA sobre 1.251 ejemplos de entrenamiento (aproximadamente un 44% sinteticos) y se distribuye unicamente como artefacto GGUF cuantizado en Q4_K_M (15,84 GB), pensado para inferencia local o en una sola GPU mediante llama.cpp. La ventana de contexto efectiva del ajuste es muy reducida (384 tokens), ya que clasifica frases aisladas y no documentos completos.

La relevancia actual radica en su enfoque de "clasificador LLM" con salida JSON garantizada, util para pipelines de investigacion macroeconomica que necesitan procesar grandes volumenes de texto del BCE de forma reproducible y con temperatura 0.0. No obstante, es un modelo de nicho, solo en ingles, sin benchmarks generales publicados y con cero descargas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-27B), ajustado con QLoRA y cuantizado a GGUF |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_seq_length de entrenamiento); inferencia de ejemplo con n_ctx=512 |
| Tipos de cuantizacion | GGUF Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen35-27b-ecb-q4_k_m.gguf, 15,84 GB) |
| Modelo base | unsloth/Qwen3.5-27B |
| Metodo de ajuste | QLoRA SFT (r=16, alpha=16, dropout=0, 3 epochs) |
| Tamano del repositorio | 17,0 GB |
| Emisiones CO2eq | 53,4 kg (fine-tuning, 1x A100, 0,5 h) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B, un transformer causal denso de 27.320 millones de parametros. Sobre el se aplico un ajuste supervisado (SFT) con QLoRA en bf16 usando Unsloth, TRL, Transformers y PEFT 0.21.2. Los modulos objetivo del adaptador fueron q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con r=16, lora_alpha=16, lora_dropout=0, optimizador adamw_8bit, learning rate 1e-4, warmup de 15 pasos, batch efectivo de 16 (4 x 4) y 3 epocas. El entrenamiento completo duro 0,5 horas en una NVIDIA A100 en Google Colab. Posteriormente se fusiono el adaptador (318,8 MB) y se cuantizo con llama-quantize a Q4_K_M, generando el artefacto de 15,84 GB.

Los datos de entrenamiento consisten en 1.000 frases en ingles anotadas manualmente a partir de las actas oficiales del Consejo de Gobierno del BCE, divididas de forma libre de fuga en 700 de entrenamiento, 150 de validacion real y 150 de test real. Las justificaciones (rationale) se destilaron con el modelo profesor GPT-6-Luna y se generaron 700 frases sinteticas que replican las transiciones retoricas del BCE, con filtrado semantico, resultando en 1.251 ejemplos de entrenamiento (~44% sinteticos) serializados en formato ChatML JSONL. No se menciona RLHF ni DPO; el ajuste es puramente SFT. La innovacion principal es la salida JSON estrictamente valida con cuatro campos (rationale, certainty_level, time_label, stance) sin necesidad de reparacion posterior.

## Capacidades

- Clasificacion de postura de politica monetaria en cuatro clases: dovish, hawkish, neutral o irrelevant.
- Etiquetado temporal binario: forward o not forward looking.
- Puntuacion de certeza entera de 1 a 100.
- Generacion de una justificacion breve (rationale) anclada a la frase de entrada.
- Salida JSON con esquema estricto y validez del 100% en el conjunto de test.
- Inferencia determinista con temperatura 0.0, adecuada para pipelines reproducibles.
- Procesamiento por frase aislada (no multi-turno ni documentos largos).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no cubre otras lenguas del BCE.

## Casos de uso

- Indexacion automatica de tono en actas del BCE: el modelo procesa cada frase de las minutas y devuelve la postura (dovish/hawkish/neutral) con un F1 macro de 0,6011, permitiendo construir series temporales de tono monetario para investigacion macroeconomica.
- Pipelines de investigacion cuantitativa: al garantizar el 100% de validez JSON, los resultados se pueden ingerir directamente en bases de datos o dataframes sin pasos de reparacion con regex, reduciendo el coste de integracion.
- Analisis de orientacion temporal: el campo time_label permite separar afirmaciones prospectivas de las retrospectivas en las actas, util para estudiar la comunicacion forward guidance del BCE.
- Monitorizacion de comunicacion de bancos centrales: comparar el tono de las actas del BCE con el de otros bancos centrales (previa validacion, ya que el modelo solo se entreno con datos del BCE y en ingles).
- Investigacion academica en economia monetaria: el campo certainty_level (MAE de 8,55) permite ponderar la confianza de cada clasificacion en estudios sobre incertidumbre en la comunicacion del BCE.
- Inferencia local en una sola GPU: con 15,84 GB en Q4_K_M y 36,1 tok/s, se puede ejecutar en estaciones de trabajo con una GPU de 24 GB para procesar lotes de frases sin depender de la nube.
- Etiquetado asistido para anotacion humana: el modelo puede pre-etiquetar grandes volumenes de frases y los anotadores revisan solo los casos de baja certeza, acelerando la construccion de datasets.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test congelado de 150 frases reales del BCE:

| Metrica | Qwen3.5-4B LoRA (prototipo) | Qwen3.5-27B LoRA (pre-cuantizacion) | Qwen3.5-27B GGUF Q4_K_M (publicado) |
|---|---|---|---|
| Stance macro F1 | 0,4659 | 0,6337 | 0,6011 (94,9% de retencion) |
| Stance weighted F1 | 0,6020 | 0,6383 | 0,6172 (96,7% de retencion) |
| Time label macro F1 | 0,7835 | 0,7732 | 0,7557 (97,7% de retencion) |
| Certainty level MAE | 9,43 | 8,77 | 8,55 (+2,5% de mejora) |
| Validez del esquema JSON | 100,0% | 100,0% | 100,0% (0% de degradacion) |
| Tamano / velocidad | 169,9 MB (adaptador) | 27B bf16 + 318,8 MB (adaptador) | 15,84 GB / 36,1 tok/s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB para el artefacto Q4_K_M (15,84 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para cargar todas las capas en GPU con n_gpu_layers=-1.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB) y modelos con 16 GB o mas, aunque en estas ultimas puede requerir offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (CLI y llama-cpp-python), y cualquier runtime compatible con GGUF; el autor documenta plantilla de chat ChatML y temperatura 0.0.
- Latencia y throughput: 36,1 tok/s reportados por el autor en la configuracion de evaluacion; al ser salidas JSON cortas (max 256 tokens), la latencia por frase es de pocos segundos.
- Contexto de inferencia: el ejemplo usa n_ctx=512; no se recomienda superar los 384 tokens de entrenamiento para mantener la calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B ECB GGUF Q4_K_M (este) | 27,3B | 384 tokens (entrenamiento) | Clasificacion JSON de actas del BCE | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-27B (base, unsloth) | 27,3B | No disponible en la informacion | Proposito general | Apache 2.0 | Pesos completos |
| Qwen3.5-4B LoRA (prototipo del autor) | ~4B | 384 tokens | Clasificacion JSON de actas del BCE | No disponible | Adaptador de 169,9 MB |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M reduce el Stance macro F1 en 0,0326 puntos respecto al checkpoint bf16 previo a la cuantizacion.
- Ventana de contexto de una sola frase (maximo 384 tokens): no resuelve referencias anafóricas entre frases ni documentos completos.
- Solo ingles: no cubre otras lenguas oficiales del BCE ni comunicacion de bancos centrales no angloparlantes.
- El 44% de los datos de entrenamiento son sinteticos, lo que puede introducir sesgos en las transiciones retoricas aprendidas.
- El campo rationale se genero con destilacion de un modelo profesor (GPT-6-Luna), por lo que puede heredar sus sesgos.
- Riesgo de alucinacion en la justificacion y en la puntuacion de certeza; el MAE de 8,55 indica un error medio no despreciable.
- No apto para trading automatico ni ejecucion de inversiones sin supervision humana, segun el propio autor.
- No es un modelo de proposito general: no debe usarse para chat, escritura creativa ni codigo.
- Con cero descargas y creado en diciembre de 2026, no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las decisiones financieras derivadas recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Not-Fabri45/qwen3.5-27b-ecb-monetary-policy-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B
- Referencia de metodologia de emisiones: ML CO2 Impact (Lacoste et al., 2019), citada en la model card
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
