# SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ

## Resumen

Qwen3.8-27B-HF-INT4-G16-GPTQ es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario SergiioB. Se ha generado con GPTQ de Hessiana completa en bucle cerrado secuencial y un formato propietario denominado HF-INT4-G16 (`hf_int4_g16/1`, `xe2_dpas_native_v1`), disenado para ejecucion nativa sobre las DPAS de las GPU Intel Arc. El resultado empaqueta 8 pesos INT4 en cada entero de 32 bits (`q_pack`), con grupo de cuantizacion de tamano 16 y rotacion Had128NoPerm.

El checkpoint conserva los pesos completos del modelo base de 27B (el badge de Hugging Face muestra unos 7B de elementos fisicos por el empaquetado). Cuantiza 496 de 496 proyecciones lineales grandes del decodificador, mientras que embeddings, `lm_head`, vision y MTP permanecen en BF16. Su interes practico es que permite servir un modelo de 27B con vision y contexto largo en una unica GPU Intel Arc Pro B70 de 32 GB, con una perdida de calidad medida y documentada frente a BF16.

La publicacion incluye artefactos de verificacion reproducibles (manifiesto SHA-256 de 2.191 tensores y un script verificador independiente) y una evaluacion de calidad basada en divergencia KL frente a BF16 sobre WikiText-2, codigo Python, espanol y conjuntos fuera de dominio. Es una ficha relevante para quienes despliegan modelos Qwen en hardware Intel y necesitan cuantizacion INT4 con garantias de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con atencion lineal (`linear_attn`) y vision; incluye pesos MTP |
| Parametros totales | 27B logicos (modelo base); 6.859.072.752 elementos fisicos en safetensors por el empaquetado INT4 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 con grupo de tamano 16 (W4A16 y W4A8 DPAS); embeddings, `lm_head`, vision y MTP en BF16; existe tambien formato FP8 en el estudio comparativo |
| Idiomas soportados | no disponible (la evaluacion incluye espanol, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, `model-00001` a `model-00007`), esquema `hf_int4_g16` |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con 27B parametros logicos, que combina atencion estandar con modulos de atencion lineal (`linear_attn.in_proj_a/in_proj_b`) y dispone de torre de vision y cabezas MTP (multi-token prediction). Esta publicacion no entrena el modelo: aplica una cuantizacion post-entrenamiento GPTQ de Hessiana completa en bucle cerrado secuencial sobre las 496 proyecciones lineales grandes del decodificador, con grupo de 16, rotacion Had128NoPerm y `had_seed=101`. No se anaden tensores `bias_corr`.

El corpus de calibracion contiene 261.632 tokens y no presenta solapamiento de seis gramos con los flujos de evaluacion congelados (WikiText-2, Python, espanol y ventanas largas); el conjunto fuera de dominio con plantilla de chat comparte 11 seis gramos de firmas Python de HumanEval, solapamiento que el autor declara explicitamente. La innovacion tecnica principal es el formato HF-INT4-G16, que empaqueta 8 pesos INT4 por entero de 32 bits y esta pensado para las instrucciones DPAS nativas de Intel Xe2 (Battlemage), con un modo `HF_INT4_G16_MODE=auto` que selecciona la ruta de kernel nativo. El autor documenta la identidad byte a byte del payload mediante un manifiesto SHA-256 de los 2.191 tensores y un verificador independiente.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.8-27B.
- Procesamiento de vision: los pesos de la torre visual se conservan en BF16, por lo que el modelo mantiene capacidad multimodal.
- Generacion de codigo: la evaluacion incluye ventanas de codigo Python y el conjunto chat-templated HumanEval.
- Razonamiento matematico: evaluado con GSM8K en el conjunto fuera de dominio.
- Conocimiento general y respuesta a preguntas: evaluado con MMLU.
- Prediccion multi-token (MTP) disponible al conservarse esos pesos en BF16.
- Soporte multilingue parcial verificado en espanol (Wikipedia y Don Quixote en la evaluacion).
- Tool calling y comportamiento de agente: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en una unica GPU Intel Arc Pro B70 de 32 GB: el checkpoint esta medido y validado en ese hardware con el modo de kernel nativo, lo que permite servir un modelo grande sin clúster multi-GPU.
- Asistente de codigo en produccion: el modelo conserva el 93,10% de Top-1 frente a BF16 en ventanas de codigo Python (KL 0,089716), suficiente para autocompletado y generacion en pipelines de CI/CD donde se prioriza latencia y memoria.
- Analisis de documentos con vision: al mantener la torre visual en BF16, puede procesar imagenes y texto combinados en tareas de extraccion y resumen documental.
- Atencion al cliente en espanol: la evaluacion en Wikipedia y Don Quixote en espanol muestra KL bajo (0,01432 y 0,15937 respectivamente), lo que respalda su uso en conversaciones multi-turno en castellano.
- Razonamiento matematico asistido: los conjuntos GSM8K evaluados con plantilla de chat mantienen Top-1 del 94,52%, adecuado para tutoria y resolucion de problemas paso a paso.
- Servicio de inferencia con vLLM sobre Intel XPU: el checkpoint esta etiquetado para vLLM e `intel-xpu`, lo que facilita su integracion en pilas de serving existentes con kernels DPAS.
- Evaluacion y auditoria de cuantizacion: los artefactos de verificacion (manifiesto SHA-256 y script `verify_public_hf_checkpoint.py`) permiten validar la integridad byte a byte del checkpoint antes de desplegarlo en produccion.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (divergencia KL y Top-1 frente a BF16), no benchmarks estandar de tareas. Se presentan a continuacion:

| Metrica | v1 RTN+BC | v2 Full-H GPTQ | v2 vs v1 |
|---|---:|---:|---|
| WT2 KL, W4A16 | 0,027078 (94,32% Top-1) | 0,016430 (95,01% Top-1) | -39,32% KL |
| Code KL, W4A16 | 0,128974 (91,73% Top-1) | 0,089716 (93,10% Top-1) | -30,44% KL |
| WT2 KL, W4A8 DPAS | 0,027611 (94,47% Top-1) | 0,017249 (94,96% Top-1) | -37,53% KL |
| Code KL, W4A8 DPAS | 0,134799 (91,68% Top-1) | 0,094046 (93,05% Top-1) | -30,23% KL |

Generalizacion a texto nuevo y contexto largo:

| Conjunto | v1 KL / Top-1 | v2 KL / Top-1 |
|---|---:|---:|
| GSM8K/MMLU/HumanEval con plantilla de chat | 0,05389 / 94,37% | 0,04754 / 94,52% |
| Wikipedia en espanol | 0,01639 / 95,11% | 0,01432 / 95,01% |
| Don Quixote en espanol | 0,16220 / 88,70% | 0,15937 / 87,62% |
| WikiText-2 a 2048 tokens | 0,02141 / 95,31% | 0,01408 / 95,07% |
| Python `difflib.py` a 2048 tokens | 0,12215 / 92,62% | 0,08903 / 93,89% |

Perplejidad servida en vivo con `HF_INT4_G16_MODE=auto`: WikiText-2 7,88621 (offline 7,879) y codigo 2,51799 (offline 2,517). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K como puntuaciones absolutas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 19,8 GB en disco; en GPU requiere aproximadamente 20-22 GB para pesos mas overhead de activaciones y cache KV, segun contexto.
- GPU validadas: una unica Intel Arc Pro B70 de 32 GB (medicion y validacion declaradas). El autor no reclama soporte para Intel Arc B60 por falta de verificacion.
- GPU consumer: no se documenta compatibilidad con GPU consumer NVIDIA o AMD; el formato esta orientado a DPAS de Intel Xe2 (Battlemage).
- Opciones de despliegue: vLLM con backend Intel XPU y el modo `HF_INT4_G16_MODE=auto` para ruta de kernel nativo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada (las metricas en vivo son diagnosticos de calidad, no de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-HF-INT4-G16-GPTQ (este) | 27B logicos | no disponible | safetensors INT4 G16 | Apache 2.0 | Intel Arc Pro B70 32 GB |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Multi-GPU o GPU de 80 GB |
| Variante FP8 del mismo estudio | 27B | no disponible | FP8 | Apache 2.0 | no disponible |
| Variante v1 RTN+BC | 27B | no disponible | INT4 G16 | Apache 2.0 | Intel Arc Pro B70 |

La comparativa se limita a las variantes documentadas en la propia model card; no se dispone de datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce degradacion medible: KL de 0,089716 en codigo y 0,15937 en Don Quixote, con Top-1 inferior al BF16 en varios conjuntos (por ejemplo, 87,62% frente a 88,70% en Don Quixote).
- El autor advierte explicitamente que la evidencia no respalda una afirmacion general de "sin degradacion"; los intervalos de confianza cruzan cero en el conjunto GSM8K/MMLU/HumanEval.
- El soporte esta validado unicamente en Intel Arc Pro B70; no se reclama compatibilidad con B60 ni con otras GPU sin verificacion.
- El badge de tamano de Hugging Face muestra unos 7B elementos fisicos, lo que puede confundir a herramientas que infieran el tamano del modelo a partir de safetensors.
- La verificacion publica byte a byte del checkpoint de siete shards queda pendiente como accion del operador tras publicar el manifiesto; la verificacion local PASS se realizo contra el layout previo al repack.
- No se declara lista de idiomas soportados ni longitud de contexto en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; heredados del modelo base, sin datos adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el formato `hf_int4_g16` y los kernels asociados pueden requerir dependencias especificas de Intel.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Verificador: `tools/eval-diff/verify_public_hf_checkpoint.py` en el commit `ec719027d815950e7c2cf4c1d5b4e034001c0067`
- Manifiesto SHA-256: `ca2f688d5274c7f2b75629f081d906c019c62faaf4fa18e0a55a2351b93d92b6` (archivo `tensor_sha256_manifest.json` en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
