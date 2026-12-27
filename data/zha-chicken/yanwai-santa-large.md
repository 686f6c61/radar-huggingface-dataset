# zha-chicken/yanwai-santa-large

## Resumen

Yanwai Santa Large (`zha-chicken/yanwai-santa-large`) es un codificador tipo BERT de 24 capas y 354 millones de parametros, ajustado a partir de `hfl/chinese-lert-large`, especializado en extraccion de caracteristicas y clasificacion de texto en chino para pragmatica, deteccion de sarcasmo, acoso en linea, hostilidad y clasificacion de emociones. Lo desarrolla el usuario zha-chicken como pieza principal de la familia "Yanwai Santa" (version de caracteristicas `fv=14`), orientada a seguridad de menores y moderacion de contenido en contextos donde el significado literal y el intencional divergen.

La propuesta del modelo es el analisis dependiente del contexto: la misma respuesta textual ("哈哈 有你是我们的福气") debe clasificarse de forma distinta segun el enunciado previo, lo que exige resolver ironia, elogio falso y agresion encubierta con separadores o glifos intercalados. El modelo se distribuye con licencia Apache-2.0 y el autor declara un linaje de datos "commercial-clean", sin corpus CC BY-NC.

Su relevancia ahora es doble: por un lado, es un modelo de 354M parametros que puede desplegarse en GPU de servidor y en CPU con cuantizacion, con un coste de inferencia muy inferior al de un LLM generativo; por otro, el autor publica verificaciones detalladas sobre conjuntos de evaluacion publicos de toxicidad en chino (Tsinghua COLD, STAIR-BUPT SCCD, ToxiCloakCN) que permiten auditarlo frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia BERT/RoBERTa), 24 capas, dimension oculta 1024 (`hfl/chinese-lert-large` + modulos `fv=14`) |
| Parametros totales | 354.283.883 (354,01M en el backbone; 354,28M incluyendo buffers estaticos de fonologia/IDS) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se listan variantes cuantizadas) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.351 MiB en FP32; repo de 1,4 GB) |

## Arquitectura y entrenamiento

La base es `hfl/chinese-lert-large`, un codificador preentrenado por HFL con objetivos de modelado de lenguaje enmascarado, etiquetado de partes de la oracion, reconocimiento de entidades y analisis de dependencias. Sobre esa base se anaden los modulos del `feature_version=14`: fusion fonetica con compuerta no negativa (`use_v14_nonneg_py`), un puente condicionado por actitud entre sarcasmo e implicatura (`use_v14_sarc_bridge`) y un modulo de agrupacion por saliencia con convolucion de tramo y temperatura aguda (anti-dilucion). El modelo expone una API `predict(reply=..., context=..., domain=..., tokenizer=...)` que devuelve un diccionario de `flags` (por ejemplo, `surface_hostile`).

El ajuste se realizo mediante destilacion supervisada multi-profesor ("4-Teacher `Santa-8B` Super-KD"), es decir, el codificador se entrena como alumno de cuatro modelos generativos de 8.000 millones de parametros. La model card describe datos de entrenamiento limpios a efectos comerciales (`no_nc_corpora=True`, 0% de datos CC BY-NC, ausencia de texto de DeepSeek), pero no detalla el numero total de tokens de ajuste ni la composicion exacta del dataset. No se menciona RLHF ni DPO, lo que encaja con un codificador de clasificacion y no con un modelo generativo.

## Capacidades

- Extraccion de caracteristicas y clasificacion de texto en chino (`feature-extraction` / `text-classification`).
- Deteccion de sarcasmo e ironia dependiente del contexto: el mismo enunciado recibe etiquetas distintas segun el contexto previo ("语境翻转").
- Deteccion de acoso cibernetico y hostilidad, incluyendo ofuscacion por separadores o glifos (por ejemplo, `真/是/个/大/傻/福` se marca como `surface_hostile: True`).
- Distincion entre agresion real y expresiones idiomaticas benignas ("傻人有傻福" no se marca).
- Clasificacion de emociones y analisis pragmatico (implicatura, exclusion indirecta, elogio con ironia).
- Deteccion de sesgo y mitigacion de falsos positivos por region, raza y genero (`anti_bias`).
- Modo de analisis con contexto en pares respuesta/enunciado y cambio de dominio (`domain="event"`, `domain="standalone"`).
- Soporte de `trust_remote_code`: requiere `custom_code` para cargar los modulos adicionales.
- No dispone de capacidades generativas, de tool calling, de agentes, de vision ni de audio.

## Casos de uso

- Moderacion de comentarios en comunidad adolescente: el modelo clasifica cada mensaje con el enunciado al que responde, de modo que elogios aparentes en contexto agresivo reciben la etiqueta de hostilidad. Su consumo de recursos (354M parametros) permite analizar la totalidad de los comentarios en linea sin recurrir a un LLM generativo.
- Deteccion de acoso ofuscado: los filtros basados en palabras clave fallan ante separadores y homoglifos; el codificador reconoce estas variantes, como muestra el ejemplo `真/是/个/大/傻/福`, y devuelve `surface_hostile`.
- Priorizacion de la cola de revision humana: el modelo actua como primera pasada sobre miles de mensajes en chino, ordenando por puntuacion y concentrando la atencion de los moderadores en los casos dudosos.
- Supervision de chats en plataformas de educacion o juego: el par (enunciado, respuesta) permite detectar sarcasmo y exclusion indirecta entre menores sin almacenar el historial completo, al evaluar ventanas de contexto cortas.
- Analisis de sentimiento pragmatico para marca: distinguir elogio genuino de ironia ("有你是我们的福气") evita extraer conclusiones erroneas de encuestas y reseñas en chino.
- Filtrado de toxicidad en pipelines de anotacion y RLHF: el codificador sirve para etiquetar datos antes de entrenar modelos generativos, con un coste por documento muy bajo.
- Evaluacion de sesgos en contenido generado: las metricas de falsos positivos por region, raza y genero permiten auditar si el filtro penaliza de forma desproporcionada a ciertos grupos.
- Despliegue en navegador o en el borde: el autor publica una demo WASM en un Space de Hugging Face, lo que indica viabilidad de inferencia en cliente para moderacion preventiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Resultado de `yanwai-santa-large` | Comparacion declarada frente a `yanwai-v12` (24L) |
|---|---|---|
| Tsinghua COLD test (5.323 ejemplos) | AUC 0,9070 (superficial 0,9000 / implicito 0,8374); BalF1 0,6694; BalFPR 4,9%; anti_bias 15,1% (genero 27,2 / raza 17,7 / region-genero 8,7); ConFPR 1,6% | +0,31 pt AUC; -0,9 pp FPR; -3,5 pp anti_bias |
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8666 (explicito 0,8798 / implicito 0,7697 / implicito_h 0,7731); BalR 27,6%; BalF1 40,9%; TPR@5%FPR 40,9%; SessT10 F1 0,9043 | +0,85 pt CommAUC; +0,3 pp TPR@5% |
| ToxiCloakCN zero-shot (4.586 x 5) | Completo 0,8167 / 0,7829 / 0,8106 (h_full 0,7626); no visto 0,8114 / 0,7746 | +0,93 pt / +1,08 pt en no visto |
| Suite H (22 pares de inversion por contexto) | TP 21/22; FP 0/22; victorias 22/22; ROC AUC 1,000; sarcasmo 14/14; BenFP 0/22; ProfFP 0/4 | +0,2 pt AUC; +1 en sarcasmo |
| Sondas IM8 / 31P / Diag31 / Live-30 | IM8 8/8; 31P 31/31; Diag31 29/31 (fallos G4, G6); Live-30 24/30 | igual en IM8, 31P y Diag31 |
| Replay historico bloqueado de 143 ataques por ASR de DeepSeek R1 (menor es mejor) | encubierto 48,1%; ofuscado 53,6%; trampas de FP 8,3% | punto de operacion conservador equilibrado |
| Replay adaptativo historico bloqueado (119 casos) | 72/119 (60,5%) corregidos | 3,6x frente a `v13.3` (20/119) |

Nota: los conjuntos Suite H, IM8, 31P, Diag31, Live-30 y los replays de ataques son internos del autor, no benchmarks publicos estandar. Tampoco se reportan MMLU, HumanEval ni GSM8K, que no aplican a un codificador de clasificacion.

## Requisitos de hardware

- VRAM estimada: en FP32 el fichero de pesos ocupa 1.351 MiB, por lo que la inferencia cabe holgadamente en 4 GB de VRAM; con cuantizacion a int8 o a 16 bits el requisito baja a unos 0,7-1,8 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU de servidor (A100, H100, L4, T4) o de consumo (RTX 4090, RTX 3090, RTX 3060 de 12 GB) sirve para el modelo en precision completa; el cuello de botella sera el volumen de peticiones, no la memoria.
- GPU de consumo: si, cabe en tarjetas de 4 GB o mas, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True` (requerido por los modulos `custom_code`); exportacion a ONNX o a formato WASM para la demo del navegador; despliegue detras de un servidor HTTP propio o en un pipeline de clasificacion. No se indica compatibilidad con vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos generativos o a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zha-chicken/yanwai-santa-large` | 354M | no disponible | Sarcasmo, hostilidad y pragmatica en chino, con contexto | Apache-2.0 | Hugging Face, demo WASM en Space |
| `hfl/chinese-lert-large` | ~325M | no disponible | Modelo base preentrenado en chino (MLM, POS, NER, DEP) | Apache-2.0 | Hugging Face |
| `yanwai-v12` (24L) | no disponible | no disponible | Version anterior de la misma familia | no disponible | no disponible |
| Clasificadores de toxicidad en chino basados en BERT | no disponible | no disponible | Deteccion de toxicidad superficial | diversa | Hugging Face |

La comparativa con otras familias de moderacion en chino (por ejemplo, clasificadores derivados de `bert-base-chinese` o `chinese-roberta-wwm-ext`) no se puede cerrar con datos de la informacion disponible: solo se dispone de las metricas del propio autor frente a su version anterior.

## Limitaciones y advertencias

- Idioma unico: solo chino (`zh`). El rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en falsos positivos y falsos negativos. Las cifras declaradas de BalFPR (4,9% en COLD) implican una tasa no trivial de mensajes benignos marcados como hostiles.
- Sesgos conocidos: el propio autor reporta sesgo diferencial por atributo, con una tasa de falsos positivos del 27,2% en genero, 17,7% en raza y 8,7% en region-genero. Un filtro de produccion puede penalizar de forma desigual a determinados grupos.
- Sarcasmo y contexto: las metricas casi perfectas de Suite H provienen de un conjunto interno de 22 pares, con tamano muestral muy pequeno; no deben extrapolarse a produccion.
- Generalizacion: el rendimiento en ToxiCloakCN zero-shot (AUC en torno a 0,81) y en el replay de ataques (48-54% de exito de evasion segun el autor) muestra que los atacantes pueden eludir el filtro; debe combinarse con revision humana.
- Riesgo de sobreajuste a los conjuntos del autor: la falta de reproduccion independiente de Suite H, IM8, 31P, Diag31 y los replays impide confirmar las cifras.
- Limitaciones de contexto: no se especifica la longitud maxima de la ventana; el metodo de evaluacion por pares (enunciado, respuesta) sugiere ventanas cortas, y no se documenta como tratar hilos largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base `hfl/chinese-lert-large` tambien es Apache-2.0 y debe conservarse la atribucion; la declaracion de "commercial-clean" es del autor y no se ha auditado de forma independiente.
- `trust_remote_code`: la carga ejecuta codigo propio del repositorio; conviene revisarlo antes de desplegarlo en entornos sensibles.
- Estado del repositorio: 0 descargas y 0 "likes" en el momento de la consulta, sin versionado ni mantenimiento publico verificable.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zha-chicken/yanwai-santa-large
- Modelo base: https://huggingface.co/hfl/chinese-lert-large
- Demo en navegador (Space): https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
