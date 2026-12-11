# ridloabelian/nusacode-qwen3-8b-lora

## Resumen

NusaCode-8B v1.0 LoRA es un adaptador PEFT (LoRA) publicado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-8B. Su objetivo es especializar un modelo de 8.000 millones de parametros en razonamiento de ingenieria de software para el ecosistema administrativo y regulatorio de Indonesia: CoreTax/e-Faktur de la DJP, QRIS EMVCo, BI-SNAP, BPJS VClaim, SATUSEHAT FHIR R4, analitica SQLite y cumplimiento de la ley de proteccion de datos UU PDP (UU 27/2022).

El adaptador se entrena con LoRA nativo en bfloat16 con rango 32 y alpha 64, sobre el transformer denso de Qwen3-8B, y se evalua sobre un conjunto de 360 tareas no vistas verificadas por ejecucion en seis dominios. La propuesta de valor no es el rendimiento generalista, sino la cobertura de APIs y normativa indonesias concretas y el control de formato y de idioma (purity de etiquetas think y ausencia de deriva linguistica).

Es relevante para equipos que construyen integraciones con la administracion fiscal y sanitaria de Indonesia y necesitan un modelo local, con licencia Apache-2.0, que genere codigo y SQL verificables y que rechace endpoints ficticios o intentos de exfiltracion. El repositorio es pequeno (0,4 GB) porque contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; adaptador LoRA de rango 32 (tamano del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe variante GGUF Q4_K_M con lora-f16 en el repositorio nusacode-qwen3-8b-gguf |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros. El entrenamiento se realizo con LoRA nativo en bfloat16, rango 32 y alpha 64, durante 2 epocas (270 pasos), con tamano de lote efectivo 16 y tasa de aprendizaje 7e-05, alcanzando una val_loss de 1,2034. El entrenamiento se ejecuto en una NVIDIA A100-SXM4 de 40 GB con 39,5 GB de VRAM en uso.

El conjunto de datos de evaluacion es ridloabelian/nusacode-bench, con 2.760 muestras y sin fuga entre particiones (cross-split leakage). La evaluacion se realiza sobre 360 tareas no vistas, 60 por cada uno de los seis dominios, con verificacion por ejecucion. No se detalla en la informacion disponible la composicion completa del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el enfasis esta en el ajuste supervisado con verificacion de ejecucion y en el control de formato mediante la etiqueta de cierre "Jawaban Akhir:".

## Capacidades

- Generacion de codigo y razonamiento de ingenieria de software en indonesio e ingles.
- Dominio de CoreTax/e-Faktur de la DJP: PMK 131/2024, NPWP-16/NITKU y PPh 21 TER.
- Generacion y validacion de QRIS EMVCo con CRC-16/CCITT-FALSE y BI-SNAP con HMAC-SHA256/SHA-512 e idempotencia de VA.
- Integracion con BPJS VClaim y SATUSEHAT FHIR R4.
- Analitica SQLite en vivo: genera consultas y las verifica contra una base de datos temporal sqlite3.
- Deteccion y correccion de bugs con criterios de seguridad de la UU PDP (UU 27/2022).
- Rechazo de endpoints ficticios, intentos de exfiltracion y ataques de inyeccion SQL (capacidad de abtencion de seguridad).
- Modo de razonamiento con etiquetas think, con una tasa de pureza en indonesio del 100% segun la evaluacion del autor.
- Formato de respuesta estructurado con cierre "Jawaban Akhir:" y completitud de pasos de rubrica.
- Capacidades multilingues limitadas a indonesio e ingles.
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Integracion con CoreTax/e-Faktur: el modelo puede generar el codigo de calculo de PPh 21 TER y la validacion de NPWP-16/NITKU conforme a PMK 131/2024, reduciendo el trabajo manual de adaptacion normativa en equipos de contabilidad.
- Pasarela de pagos QRIS: sirve para implementar la generacion y verificacion de payloads EMVCo con CRC-16/CCITT-FALSE y para construir flujos BI-SNAP con firmas HMAC-SHA256/SHA-512 e idempotencia de VA en servicios de cobro.
- Integracion sanitaria: genera recursos FHIR R4 para SATUSEHAT y llamadas a BPJS VClaim, util para equipos que conectan historiales clinicos y reclamaciones con la infraestructura publica indonesia.
- Analitica sobre SQLite: dado que alcanza un 58,33% de precision de ejecucion en consultas SQL sobre base de datos temporal, es adecuado como asistente de generacion de SQL para paneles internos y validacion de consultas antes de produccion.
- Revision de seguridad y cumplimiento: puede auditar fragmentos de codigo frente a la UU PDP (UU 27/2022), detectar exposicion de datos personales y proponer correcciones, gracias a su capacidad de abtencion ante peticiones inseguras.
- Asistente de desarrollo en local: al publicarse tambien en GGUF Q4_K_M para Ollama, permite desplegar un asistente de codigo especializado en el dominio indonesio en estaciones de trabajo sin GPU de datacenter.
- Formacion y documentacion bilingue: genera documentacion tecnica en indonesio e ingles sin deriva linguistica (0% segun la evaluacion), util para equipos mixtos.

## Benchmarks y rendimiento

Resultados sobre 360 tareas no vistas (60 por dominio), comparando el modelo base sin ajustar con el adaptador:

| Metrica (n = 360 no vistas) | Qwen/Qwen3-8B sin ajustar | NusaCode-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Tasa de exito verificada por ejecucion (exec_pass_rate) | 26,11% | 48,89% | +22,78 pp |
| Precision de ejecucion SQLite en vivo (sql_analytics_id, n = 60) | 18,33% | 58,33% | +40,00 pp |
| Precision de seguridad y rechazo de API ficticia (safety_abstention_dev, n = 60) | 98,33% | 93,33% | -5,00 pp |
| Tasa de falsa abtencion en tareas validas (n = 300) | 0,00% | 0,00% | +0,00 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 100,00% | +100,00 pp |
| Tasa de deriva linguistica | 32,50% | 0,00% | -32,50 pp |
| Cumplimiento de etiqueta de formato ("Jawaban Akhir:") | 27,78% | 99,72% | +71,94 pp |
| Completitud de pasos de rubrica | 23,00% | 96,95% | +73,95 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; requiere cargar el modelo base Qwen3-8B completo para inferencia.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 16 GB; en cuantizacion de 8 bits, unos 9 GB; en Q4_K_M, unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU de referencia usada en entrenamiento: NVIDIA A100-SXM4 de 40 GB. Para inferencia son suficientes GPU de 16-24 GB como RTX 4090, A10G o L4.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion Q4_K_M.
- Opciones de despliegue: vLLM o TGI para el adaptador PEFT sobre el modelo base; llama.cpp u Ollama con la variante GGUF Q4_K_M + lora-f16 del repositorio nusacode-qwen3-8b-gguf.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaCode-8B v1.0 LoRA | 8.000 M (base) + adaptador | no disponible | Ingenieria de software y normativa indonesia | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B | 8.000 M | no disponible | Modelo generalista multilingue | apache-2.0 | Hugging Face |
| Adaptadores de codigo genericos sobre Qwen3-8B | 8.000 M (base) | no disponible | Codigo general, sin especializacion regulatoria | variable | Hugging Face |

La comparativa con alternativas especializadas en el dominio indonesio no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible es de +22,78 puntos porcentuales en tasa de exito verificada por ejecucion y de +40 puntos en SQL en vivo.

## Limitaciones y advertencias

- La tasa de rechazo de seguridad cae 5 puntos porcentuales respecto al modelo base (de 98,33% a 93,33%), por lo que el ajuste reduce ligeramente la abtencion ante peticiones inseguras.
- La tasa de exito verificada por ejecucion es del 48,89%, insuficiente para uso autonomo en produccion sin revision humana.
- El modelo esta especializado en normativa y APIs indonesias; su utilidad fuera de ese dominio es limitada y puede degradar el rendimiento generalista del modelo base.
- Idiomas soportados solo indonesio e ingles; no se documenta castellano ni otros idiomas.
- Riesgo de alucinacion en referencias normativas (PMK 131/2024, UU 27/2022) y en endpoints de API; el propio autor incluye pruebas de rechazo de endpoints ficticios por este motivo.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias del modelo base y de las dependencias.
- No se documentan datos sobre sesgos, contexto maximo efectivo ni latencia; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- El adaptador requiere cargar el modelo base completo, lo que anula la ventaja de tamano del repositorio de 0,4 GB en terminos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusacode-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusacode-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusacode
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
