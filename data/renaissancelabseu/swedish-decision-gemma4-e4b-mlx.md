# RenaissanceLabsEU/swedish-decision-gemma4-e4b-mlx

## Resumen

Swedish & Multilingual Decision Gemma 4 E4B MLX es un ajuste fino mediante LoRA del modelo Gemma 4 E4B (en su version cuantizada a 4 bits para Apple Silicon, `mlx-community/gemma-4-e4b-it-4bit`) desarrollado por RenaissanceLabsEU. El modelo esta especializado en tareas de toma de decisiones dentro del ambito de la administracion publica sueca, con extension a casos multilingues de la UE y globales. Resuelve el problema de clasificar y razonar sobre decisiones administrativas tipificadas (relevancia, suficiencia de evidencia, incertidumbre, siguiente paso y aplicacion de reglas) con calibracion de confianza.

El modelo tiene 7.463.013.418 parametros totales segun los safetensors del repositorio, aunque su configuracion corresponde a un Gemma 4 E4B con 4B de parametros efectivos. Se distribuye en formato MLX de 4 bits (4,2 GB) y esta pensado para ejecutarse en hardware Apple Silicon. El repositorio incluye ademas un enrutador jerarquico de tres especialistas (SagaEmbed, Qwen3-1.7B y este Gemma 4 E4B) que eleva la precision global del 63,7% al 69,5% en el benchmark principal.

Su relevancia actual radica en que combina un ajuste fino ligero (6,914M parametros entrenables, un 0,093% del total) con un pipeline de calibracion y abstenccion selectiva, lo que lo hace adecuado para flujos de trabajo donde la trazabilidad y la confianza calibrada son criticas, como la tramitacion administrativa automatizada con supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajuste fino LoRA fusionado |
| Parametros totales | 7.463.013.418 |
| Parametros activos | 4B efectivos (segun model card) |
| Longitud de contexto | No disponible (la model card menciona `max_seq_length=2048` en entrenamiento, no la ventana nativa) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Sueco (sv), ingles (en), aleman (de), frances (fr), espanol (es), multilingue |
| Licencia | Gemma |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-4-e4b-it-4bit`, una version cuantizada a 4 bits del Gemma 4 E4B instructivo. Sobre esa base se aplico un adaptador LoRA con `rank=8` y `num_layers=16`, lo que supone 6.914M parametros entrenables (0,093% del total), posteriormente fusionado mediante `mlx_lm fuse`. El entrenamiento uso el optimizador Adam con una tasa de aprendizaje conservadora de `1e-5` (la model card indica que `5e-5` provocaba oscilacion en validacion entre 1,92 y 2,54), `batch_size=1`, acumulacion de gradiente de 8 pasos, `max_seq_length=2048`, enmascaramiento del prompt (`--mask-prompt`) y checkpointing de gradiente. La convergencia se alcanzo en unas 250 iteraciones, con la entropia cruzada de validacion bajando de forma monotona de 14,969 a 0,211 en aproximadamente 10 minutos sobre un Apple M5 de 32 GB.

La mezcla de entrenamiento consta de 3.725 ejemplos de entrenamiento y 216 de validacion: 2.625 decisiones tipadas suecas de `combined-with-v1.jsonl` (con sobreponderacion 2x de las categorias `rule_application` y `next_step`), 700 casos de agencias suecas de `swedish-public-decisions-v1` y 400 casos multilingues de opcion multiple de la UE y globales de `global-decisions-v1`. No se menciona en la informacion disponible el uso de RLHF o DPO. La innovacion destacable es el pipeline de calibracion con temperatura escalar ajustada exclusivamente sobre el split de calibracion (T=1,829 para este modelo) y el enrutador jerarquico de cuatro niveles incluido en el repositorio, que combina las probabilidades calibradas de tres especialistas y aplica una puerta de confianza para decidir entre compromiso (`commit`) o abtencion y escalado a revision humana (`abstain_escalate`).

## Capacidades

- Clasificacion y razonamiento sobre decisiones administrativas tipificadas: relevancia, suficiencia de evidencia, incertidumbre, siguiente paso y aplicacion de reglas.
- Generacion de texto y razonamiento en sueco e ingles, con soporte declarado de aleman, frances y espanol.
- Capacidades multilingues orientadas a casos de decision de la UE y globales.
- Produccion de probabilidades calibradas (NLL y ECE bajos) que permiten umbrales de confianza fiables.
- Integracion en un enrutador jerarquico de tres especialistas con traza de enrutamiento completa (`routing_trace`).
- Puerta de confianza calibrada para abstenerse y escalar a revision humana.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Tramitacion de expedientes en agencias publicas suecas: el modelo clasifica el tipo de decision (relevancia, suficiencia de evidencia, siguiente paso) sobre casos administrativos tipados, con una precision del 61,4% en un holdout de agencia no vista (Elsakerhetsverket), lo que lo hace util como primer filtro automatico.
- Enrutamiento de casos hacia el especialista adecuado: mediante el enrutador de tres especialistas incluido, se puede derivar cada consulta al modelo SagaEmbed, Qwen3-1.7B o Gemma 4 E4B segun la posterior del nivel 0, alcanzando un 69,5% de precision global.
- Revision asistida con abstenccion selectiva: con la puerta de confianza calibrada, el sistema puede comprometerse cuando la confianza es alta (89,7% de precision selectiva con conf >= 0,90 en el benchmark principal) y escalar a un humano cuando no lo es, reduciendo el riesgo en produccion.
- Normalizacion de criterios de decision multilingues: para casos de la UE y globales en aleman, frances o espanol, el modelo puede aplicar la misma logica de decision entrenada en sueco e ingles, facilitando la coherencia entre administraciones.
- Auditoria y trazabilidad de decisiones automatizadas: la `routing_trace` devuelta por `POST /v1/decide` permite reconstruir por que se tomo una decision y que especialista intervino, lo que resulta util para cumplimiento normativo.
- Prototipado rapido en portatiles Apple Silicon: al ocupar 4,2 GB en formato MLX de 4 bits, permite desplegar un clasificador de decisiones administrativas en un Mac con 32 GB de RAM sin GPU dedicada, agilizando pruebas de concepto.
- Formacion y simulacion de casos: el modelo puede generar el siguiente paso esperado en un flujo administrativo, sirviendo como herramienta de apoyo para funcionarios en formacion.

## Benchmarks y rendimiento

Resultados en el holdout congelado `swedish-decision-dataset-v1` (n=532, 22 clusters de agencias):

| Sistema | Precision | Macro-F1 | NLL | Brier | ECE-10 | Prec. selectiva (conf >= 0,70) | Prec. selectiva (conf >= 0,90) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B zero-shot (cal.) | 34,0% | 0,154 | 1,356 | 0,712 | 0,184 | 76,4% (20,7% cobertura) | — |
| swedish-decision-qwen3-1.7b-mlx | 53,8% | 0,206 | 1,116 | 0,587 | 0,080 | 78,8% (19,5% cobertura) | — |
| swedish-decision-saga-v1 | 56,0% | 0,330 | 1,168 | 0,596 | 0,168 | 67,8% (58,5% cobertura) | 77,7% (22,7% cobertura) |
| **Este modelo (T=1,829)** | **63,7%** | **0,348** | **0,931** | **0,488** | **0,065** | **78,8%** (51,3% cobertura) | **89,7%** (12,8% cobertura) |
| Enrutador de 3 especialistas | 69,5% | 0,383 | 0,861 | 0,442 | 0,057 | 84,1% (49,6% cobertura) | 95,5% (12,6% cobertura) |

Desglose por tipo de decision (n=532):

| Tipo de decision | Qwen3-1.7B LoRA | SagaEmbed | **Gemma 4 E4B LoRA** | Enrutador |
|---|---:|---:|---:|---:|
| relevance | 33,9% | 81,2% | 65,2% | 89,3% |
| evidence_sufficiency | 78,1% | 70,5% | 78,1% | 78,1% |
| uncertainty | 78,1% | 49,5% | 74,3% | 78,1% |
| next_step | 40,0% | 40,0% | 51,4% | 51,4% |
| rule_application | 40,0% | 37,1% | 49,5% | 49,5% |
| **Global** | 53,8% | 56,0% | **63,7%** | **69,5%** |

Holdout de agencia no vista (`swedish-workflow-training-v1`, Elsakerhetsverket, n=88):

| Modelo | Precision global | relevance | uncertainty | rule_application | next_step | evidence_sufficiency |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B zero-shot (cal.) | 33,0% | — | — | — | — | — |
| swedish-decision-qwen3-1.7b-mlx | 38,6% | 56,3% | 55,6% | 11,1% | 16,7% | 55,6% |
| **Este modelo** | **61,4%** (+22,7pp) | **87,5%** | **66,7%** | **61,1%** | **55,6%** | 38,9% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,2 GB en 4 bits MLX (tamano del repositorio).
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4, M5) con al menos 16 GB de memoria unificada; el entrenamiento se realizo en un M5 de 32 GB.
- Cabe en GPU consumer: no directamente en formato MLX (requiere Apple Silicon); para GPU NVIDIA seria necesario convertir a otro formato, no disponible en el repositorio.
- Opciones de despliegue: MLX (`mlx_lm`), servidor incluido `router/server.py` con endpoint `POST /v1/decide`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (benchmark principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **swedish-decision-gemma4-e4b-mlx** | 7,46B totales / 4B efectivos | No disponible | 63,7% | Gemma | Hugging Face (MLX 4 bits) |
| swedish-decision-qwen3-1.7b-mlx | 1,7B | No disponible | 53,8% | No disponible | Hugging Face (MLX) |
| swedish-decision-saga-v1 (SagaEmbed) | No disponible | No disponible | 56,0% | No disponible | Hugging Face |
| Enrutador de 3 especialistas | Combinacion | No disponible | 69,5% | Gemma (componente) | Incluido en el repositorio |

## Limitaciones y advertencias

- El modelo esta especializado en decisiones administrativas suecas y casos UE/globales; su rendimiento fuera de ese dominio no esta evaluado.
- La precision global del 63,7% implica que aproximadamente un tercio de las decisiones son incorrectas; no es adecuado para decision autonoma sin supervision humana.
- La categoria `rule_application` obtiene solo un 49,5% de precision y `next_step` un 51,4%, por lo que estas areas requieren revision humana obligatoria.
- En el holdout de agencia no vista, `evidence_sufficiency` cae al 38,9%, lo que indica poca generalizacion en esa dimension.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion disponible; al ser un modelo de lenguaje generativo, persiste el riesgo en respuestas abiertas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribucion; debe revisarse antes de produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no se proporcionan pesos en GGUF ni safetensors estandar para GPU NVIDIA.
- La ventana de contexto nativa no se especifica; el entrenamiento uso `max_seq_length=2048`, lo que sugiere que el rendimiento optimo se da en secuencias de hasta 2.048 tokens.
- El modelo se creo y actualizo el 29 de noviembre de 2026, con solo 30 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad.
- La model card original esta truncada ("Known..."), por lo que pueden existir limitaciones adicionales no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/swedish-decision-gemma4-e4b-mlx
- Dataset de decisiones publicas suecas: https://huggingface.co/datasets/RenaissanceLabsEU/swedish-public-decisions-v1
- Dataset de decisiones globales: https://huggingface.co/datasets/RenaissanceLabsEU/global-decisions-v1
- Modelo base: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Modelo comparativo Qwen3-1.7B: https://huggingface.co/RenaissanceLabsEU/swedish-decision-qwen3-1.7b-mlx
- Modelo comparativo SagaEmbed: https://huggingface.co/RenaissanceLabsEU/swedish-decision-saga-v1
