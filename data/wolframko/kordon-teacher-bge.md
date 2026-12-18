# wolframko/Kordon-Teacher-BGE

## Resumen

Kordon-Teacher-BGE es un modelo de etiquetado de tokens (token classification) especializado en deteccion de informacion personal identificable (PII) y secretos, desarrollado por Roman Khomutov (Winvestor) y Artem Parshin (DSTU). Se construye sobre el backbone XLM-RoBERTa de `BAAI/bge-m3` (568M parametros, tokenizacion SentencePiece) y anade una cabeza CRF BIOES fusionada en Triton con complejidad `O(T·L)`, entrenada sobre el corpus bilingue `Kordon-Corpus-159K`.

Su relevancia radica en que actua como "teacher model" ortogonal dentro del ensemble `Kordon-3Ens` (peso `w=0.30`): aporta diversidad de tokenizacion y atencion completa frente a los backbones hibridos Qwen3.5, lo que eleva la deteccion de `GOV_ID` en `RedMadRobot` en +14.8 pp dentro del ensemble (hasta 98.40% Macro AnyF1). De forma autonoma alcanza 97.90% Macro AnyF1 (93.35% StrictF1) en cuatro holdouts publicos no tocados.

El modelo se distribuye bajo licencia Apache 2.0, con soporte para ruso e ingles, y esta pensado para despliegue en pipelines de redaccion (redaction) de datos sensibles en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (backbone `BAAI/bge-m3`) + cabeza CRF BIOES fusionada en Triton |
| Parametros totales | 568M (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo ocupa 1.1 GB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 1.1 GB / 1,083 MB segun model card) |
| Pipeline | token-classification |
| Modelo base | BAAI/bge-m3 |
| Dataset de entrenamiento | wolframko/Kordon-Corpus-159K |

## Arquitectura y entrenamiento

El modelo parte del backbone XLM-RoBERTa de `BAAI/bge-m3` (568M parametros, tokenizacion SentencePiece) y le anade una cabeza CRF BIOES fusionada implementada en Triton con complejidad `O(T·L)`, lo que permite decodificacion estructurada de secuencias de etiquetas BIOES (73 tags para 18 clases de PII). La combinacion de atencion completa y tokenizacion SentencePiece le otorga diversidad ortogonal respecto a los backbones hibridos Qwen3.5 del resto del ensemble.

Se entrena sobre `wolframko/Kordon-Corpus-159K`, un corpus bilingue RU/EN de 167,230 documentos en Parquet con protocolo de fuga cero (Strict 0-leakage), curado mediante un proceso de "LLM-healed" y con 18 clases de PII y 73 etiquetas BIOES. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO; si se menciona que el modelo forma parte de la familia Kordon, que incluye variantes con GRPO a nivel de documento y cabezas BiGRU+CRF.

## Capacidades

- Deteccion de PII (informacion personal identificable) en texto bilingue ruso/ingles mediante etiquetado de tokens BIOES.
- Deteccion de secretos (secrets-detection), segun los tags del modelo.
- Clasificacion de 18 clases de PII con 73 etiquetas BIOES.
- Decodificacion estructurada mediante cabeza CRF, que impone restricciones de transicion entre etiquetas.
- Actua como teacher model ortogonal en el ensemble `Kordon-3Ens` (peso `w=0.30`), aportando diversidad de tokenizacion y atencion completa.
- Soporte bilingue RU/EN.
- No se mencionan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes; el modelo es exclusivamente de token classification.

## Casos de uso

- Redaccion de PII en pipelines de datos de produccion: el modelo etiqueta entidades sensibles (nombres, identificadores, etc.) token a token, lo que permite enmascararlas antes de almacenar o compartir registros. Su F1 de 97.90% Macro AnyF1 en holdouts publicos lo hace adecuado como capa de redaccion automatizada.
- Deteccion de secretos en repositorios y logs: gracias a su tag `secrets-detection`, puede integrarse en escaneos de codigo o registros para localizar credenciales y claves antes de que se filtren.
- Cumplimiento normativo y auditoria de datos: al operar sobre 18 clases de PII con etiquetado BIOES, permite generar informes de exposicion de datos personales en conjuntos documentales RU/EN.
- Ensemble de alta precision para entornos regulados: combinado con los otros dos modelos de `Kordon-3Ens`, eleva la deteccion de `GOV_ID` en +14.8 pp en `RedMadRobot`, lo que resulta util cuando se requiere maxima cobertura en documentos oficiales.
- Filtrado previo a entrenamiento de modelos: puede usarse para depurar corpus RU/EN antes de entrenar otros modelos, eliminando PII y secretos de los datos de entrenamiento.
- Clasificacion de documentos bilingues en atencion al cliente: al soportar ruso e ingles, permite etiquetar conversaciones o tickets en ambos idiomas para anonimizacion antes de analitica.
- Generacion de datos etiquetados (teacher model): su rol como teacher en el ensemble permite destilar conocimiento hacia modelos mas pequenos (como `Kordon-Probe-12M` o `Kordon-0.6B-Full`) para despliegues en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (holdouts publicos no tocados):

| Holdout | F1 | Leak | FPR |
|---|---|---|---|
| CastelStudio RU | 99.3% | 1.8% | No disponible |
| eGemma Secrets | 99.3% | 0.7% | 0.0% |
| Hivetrace | 98.1% | 2.7% | 2.4% |
| RedMadRobot | 94.9% | 5.1% | No disponible |
| **Macro AnyF1 (4 holdouts)** | **97.90%** | — | — |
| **StrictF1** | **93.35%** | — | — |

Dentro del ensemble `Kordon-3Ens` (peso `w=0.30`), el modelo contribuye a un Macro AnyF1 de 98.40% y a una mejora de +14.8 pp en `RedMadRobot GOV_ID`.

## Requisitos de hardware

- Huella del modelo: 1,083 MB segun la model card (repo de 1.1 GB), coherente con un backbone de 568M parametros en precision de 16 bits.
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 1.1-1.5 GB (pesos mas activaciones y overhead), no confirmado en la model card.
- No se han publicado requisitos especificos de GPU ni latencias/throughput para este modelo concreto.
- Opciones de despliegue: al ser un modelo de token-classification con backbone XLM-RoBERTa, es compatible con frameworks estandar de Hugging Face Transformers; la model card no detalla opciones como vLLM, llama.cpp, Ollama o TGI para esta variante.
- No se indica si cabe en GPU consumer; por el tamano (568M parametros) es plausible en GPUs consumer de gama media-alta, pero no esta confirmado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura / Rol | Huella | Macro AnyF1 (4 holdouts) | Licencia |
|---|---|---|---|---|
| **Kordon-Teacher-BGE** | XLM-R (bge-m3, 568M) + BIOES-CRF | 1,083 MB | 97.90% | Apache 2.0 |
| Kordon-Teacher-9B | pplx-9b Hybrid LoRA r=64 + BIOES-CRF | 307 MB adapter | 97.73% | No disponible |
| Kordon-0.6B-Full | Qwen3.5 Hybrid 12 capas + CRF | 239M act. / 480 MiB Q8 | 97.70% (BF16) | No disponible |
| Kordon-Probe-12M | Frozen pplx-0.6b + BiGRU+CRF | 12.5 MB head / 372 MiB CPU Q4 | 97.80% (BF16) | No disponible |
| Kordon-MoE-GRPO | MoE disperso 50M activos + GRPO | 1,016 MiB CPU Q4_0 | 97.03% solo | No disponible |

Dentro de la familia Kordon, Kordon-Teacher-BGE es el de mayor Macro AnyF1 (97.90%) y el de mayor huella (1,083 MB), frente a alternativas mas ligeras como Kordon-Probe-12M (12.5 MB de cabeza) o Kordon-0.6B-Full (366-480 MiB cuantizado). No se dispone de comparativa con modelos externos a la familia Kordon en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no se ha validado para otros idiomas.
- La model card no detalla sesgos conocidos ni tasas de alucinacion (en un modelo de token classification el riesgo se manifiesta como falsos positivos/negativos, con FPR de hasta 2.4% en Hivetrace y Leak de hasta 5.1% en RedMadRobot).
- La longitud de contexto no esta especificada; el rendimiento en documentos muy largos no esta documentado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base `BAAI/bge-m3` tiene su propia licencia que conviene verificar.
- El modelo esta disenado como teacher dentro de un ensemble; su uso aislado puede ser inferior al del ensemble completo (98.40% Macro AnyF1).
- No se han publicado requisitos de hardware, latencias ni throughput especificos para esta variante.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que es un lanzamiento reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Perfil del autor: https://huggingface.co/wolframko
- Perfil del coautor: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
