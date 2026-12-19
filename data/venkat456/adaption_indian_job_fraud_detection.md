# Venkat456/adaption_indian_job_fraud_detection

## Resumen

`Venkat456/adaption_indian_job_fraud_detection` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-3-4b-pt`, orientado a la deteccion de fraude laboral en el contexto indio. Lo desarrolla el usuario Venkat456 mediante AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado con ajuste supervisado (SFT) sobre datos en formato de instrucciones.

El adaptador no es un modelo autonomo: requiere cargar el base Gemma 3 de 4.000 millones de parametros y aplicar los pesos LoRA (r=32, alpha=64) para obtener el comportamiento ajustado. El entrenamiento se realizo sobre 19.583 filas con una distribucion de dominios centrada en carrera y entorno laboral (27%), recursos humanos (14%) y tecnologia (11%), lo que sugiere un enfoque en consultas relacionadas con ofertas de empleo, verificacion de empresas y practicas fraudulentas de contratacion.

Su relevancia radica en ser un ejemplo de adaptacion vertical de un modelo pequeno (4B) mediante LoRA para una tarea de nicho, con soporte declarado de ingles, tamil e hindi, y una tasa de victoria del 61% frente al modelo base en evaluacion general. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, base `google/gemma-3-4b-pt`) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=32, alpha=64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32; el base admite las cuantizaciones habituales de Gemma 3 (no especificadas en la model card) |
| Idiomas soportados | Ingles (en), tamil (ta), hindi (hi) |
| Licencia | other (heredada de Gemma 3; consultar terminos de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,3 GB |
| Metodo de entrenamiento | SFT con LoRA, BF16 mixed precision, 3 epocas |
| Modulos LoRA entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B en su variante pre-entrenada (`gemma-3-4b-pt`), un transformer decoder-only de Google. Sobre el se aplica un adaptador LoRA entrenado con SFT en precision mixta BF16, manteniendo los pesos entrenables como master weights FP32 y guardando el adaptador en FP32 sin cuantizar. Hiperparametros: `lora_r=32`, `lora_alpha=64`, `lora_dropout=0`, learning rate 3e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max grad norm 1, batch size maximo, 3 epocas y `train_on_inputs=false`. Los modulos objetivo cubren las proyecciones de atencion y MLP (q, k, v, o, gate, up, down).

El dataset de entrenamiento contiene 19.583 filas en formato de instrucciones, con distribucion por dominios: career-workplace 27%, hr 14%, technology 11%, governance 10%, corporate-business 7%, personal-finance 5%, writing-editing-communication 5%, science 3%, medical 3%, math 2%, legal 2%, how-to 2%, culture 2%, academic-education 2%, data-analysis-visualization 2% y language 1%. No se detalla el numero de tokens ni si hubo fases de RLHF o DPO; el proceso es exclusivamente SFT. El entrenamiento se ejecuto en la plataforma AutoScientist de Adaption Labs (job id `cfedee0b-d9a2-4ac8-8182-0a34bfac934b`).

## Capacidades

- Generacion de texto en formato instruccion-respuesta (`### Instruction:` / `### Response:`), sin plantilla de chat porque el base es la variante `-pt`.
- Razonamiento y respuesta sobre consultas de empleo, recursos humanos, verificacion de ofertas y deteccion de fraude laboral, segun el dominio del dataset.
- Capacidades multilingues declaradas en ingles, tamil e hindi.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.
- Capacidades de vision o audio: no disponibles (el adaptador se aplica sobre `gemma3_text`).
- No se documentan capacidades especificas de codigo o matematicas mas alla de lo heredado del base.

## Casos de uso

- Clasificacion y triaje de ofertas de empleo sospechosas: el adaptador puede recibir el texto de una oferta y devolver una evaluacion de riesgo de fraude, aprovechando el ajuste sobre el dominio career-workplace y hr, que suman el 41% de los datos de entrenamiento.
- Asistente de soporte para candidatos: responder preguntas sobre como detectar estafas de contratacion (pagos por adelantado, empresas fantasma, visados falsos) en ingles, tamil o hindi, con el formato instruccion-respuesta del adaptador.
- Revision de politicas internas de RRHH: generar resumenes y recomendaciones sobre practicas de contratacion seguras a partir de documentos de la empresa, usando la ventana de contexto del base Gemma 3 (longitud exacta no disponible).
- Generacion de guiones y material formativo: producir contenido de concienciacion sobre fraude laboral para campanas internas o cursos de onboarding, en los tres idiomas declarados.
- Filtrado previo en pipelines de agregadores de empleo: integrar el modelo como clasificador de segunda etapa tras un filtro heuristico, generando una justificacion textual de la decision para auditoria.
- Extraccion estructurada de indicadores de fraude: pedir al modelo que identifique entidades, patrones y senales de alarma en descripciones de empleo y devuelva una lista razonada, util para alimentar un sistema de scoring.
- Analisis de conversaciones con reclutadores: evaluar transcripciones de chats o correos para detectar tecnicas de ingenieria social, dado el entrenamiento en dominios de comunicacion y finanzas personales.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Win rate vs. modelo base (dominio general) | 61% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la tasa de victoria frente al modelo base en una evaluacion de dominio general, sin detalle del conjunto de test ni del metodo de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en BF16 para el base de 4B mas el adaptador FP32 (0,3 GB); aproximadamente 3-4 GB si se cuantiza el base a 4 bits.
- GPU recomendadas: A100 40GB, H100, L40S o A10G para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4 bits; en BF16 requiere 12 GB o mas.
- Opciones de despliegue: transformers + peft (fusionando con `merge_and_unload`), vLLM tras fusionar el adaptador, TGI tras fusionar, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. El adaptador por si solo no es desplegable sin el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_job_fraud_detection (LoRA sobre Gemma 3 4B) | 4B + adaptador | No disponible | 61% win rate vs. base | other (Gemma) | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | No disponible | Base de referencia | Gemma Terms | Hugging Face, ampliamente usado |
| Adaptadores LoRA de dominio similares en Adaption Labs | Variable | No disponible | No disponible | Variable | No disponible |

No se dispone de datos publicados de modelos comparables especificos para deteccion de fraude laboral en el contexto indio. La comparacion mas directa es con el propio modelo base, frente al que el adaptador reporta un 61% de win rate en dominio general.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere descargar y cargar `google/gemma-3-4b-pt`, lo que anade ~8 GB de pesos en BF16.
- El base es la variante pre-entrenada (`-pt`), sin plantilla de chat; el prompt debe seguir el formato `### Instruction:` / `### Response:` o el rendimiento puede degradarse.
- Licencia `other` heredada de Gemma: es necesario revisar los terminos de uso de Google antes de cualquier despliegue comercial.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado con SFT: las respuestas sobre normativa laboral o legal india deben verificarse contra fuentes oficiales.
- El dataset de entrenamiento tiene una distribucion de dominios muy amplia (16 dominios), lo que puede diluir la especializacion efectiva en deteccion de fraude frente a lo que sugiere el nombre del modelo.
- No hay informacion sobre sesgos, evaluaciones de seguridad, red-teaming ni comportamiento en produccion.
- El soporte de tamil e hindi se declara en los metadatos, pero no se aportan evaluaciones por idioma que lo respalden.
- El repositorio no registra descargas ni likes, y no hay evidencia de uso o validacion por parte de la comunidad.
- No se especifica la longitud de contexto efectiva del base ni si el adaptador la modifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Venkat456/adaption_indian_job_fraud_detection
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma de entrenamiento Adaption Labs: https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
