# wolframko/Kordon-Teacher-BGE

## Resumen

Kordon-Teacher-BGE es un modelo de etiquetado de tokens (token classification) especializado en deteccion de informacion personal identificable (PII) y secretos, desarrollado por Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) dentro de la familia Kordon. Se construye sobre el backbone multilingue BAAI/bge-m3, un XLM-RoBERTa de 568 millones de parametros con tokenizacion SentencePiece, al que se anade una cabeza BIOES-CRF fusionada implementada con kernels Triton de coste lineal O(T·L).

El modelo cumple el rol de "teacher" ortogonal dentro del ensamblaje Kordon-3Ens, donde aporta diversidad de tokenizacion y atencion completa junto a backbones hibridos Qwen3.5, con un peso de 0,30 en la combinacion final. En evaluacion independiente sobre cuatro conjuntos de retencion publicos sin fuga de datos alcanza un 97,90 % de Macro AnyF1 y un 93,35 % de StrictF1, y dentro del ensamblaje eleva el rendimiento en la clase GOV_ID de RedMadRobot en 14,8 puntos porcentuales.

Su relevancia actual reside en que ofrece un detector de PII bilingue (ruso e ingles) con etiquetado BIOES de 73 etiquetas sobre 18 clases, entrenado con un corpus curado de 167.230 documentos (Kordon-Corpus-159K) bajo protocolo estricto de cero fuga, y publicado con licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (BAAI/bge-m3) con cabeza BIOES-CRF fusionada en Triton |
| Parametros totales | 568M (backbone bge-m3); repo de 1,1 GB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 1,1 GB en Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa de 568 millones de parametros con tokenizacion SentencePiece, y le superpone una cabeza de etiquetado de secuencias BIOES-CRF. La innovacion tecnica declarada es una implementacion fusionada de la CRF con kernels Triton de complejidad O(T·L), es decir, lineal en la longitud de la secuencia T y el numero de etiquetas L, lo que hace viable el etiquetado BIOES completo (73 etiquetas) sin el coste cuadratico habitual en la decodificacion CRF clasica.

El entrenamiento se realizo sobre Kordon-Corpus-159K, un corpus bilingue ruso/ingles de 167.230 documentos en Parquet con 18 clases de PII y 73 etiquetas BIOES, generado y curado mediante un proceso de "LLM-healed" bajo un protocolo estricto de cero fuga. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO en esta variante concreta (el documento tecnico de la familia menciona GRPO a nivel de documento para el miembro MoE, no para este teacher).

## Capacidades

- Deteccion de PII en texto bilingue ruso/ingles con etiquetado BIOES de 73 etiquetas sobre 18 clases.
- Deteccion de secretos (secrets-detection) integrada en el mismo pipeline de clasificacion de tokens.
- Clasificacion de secuencias de nivel industrial: 97,90 % Macro AnyF1 y 93,35 % StrictF1 en cuatro holdouts publicos no vistos.
- Funcion de teacher en destilacion de ensamblajes: aporta diversidad de tokenizacion y atencion completa junto a backbones Qwen3.5 Hybrid.
- Rendimiento por conjunto: CastelStudio RU 99,3 % F1 (1,8 % fuga), eGemma Secrets 99,3 % F1 (0,7 % fuga, 0,0 % FPR), Hivetrace 98,1 % F1 (2,7 % fuga, 2,4 % FPR), RedMadRobot 94,9 % F1 (5,1 % fuga).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Redaccion automatica de datos sensibles en logs de produccion: el modelo identifica entidades PII y secretos en flujos de texto ru/en para sustituirlos o enmascararlos antes de persistirlos en sistemas de observabilidad.
- Cumplimiento normativo y auditoria de documentos: clasificar documentos bilingues para localizar nombres, identificadores fiscales, direcciones o credenciales y generar informes de exposicion de datos.
- Deteccion de secretos en repositorios y pipelines CI/CD: filtrar commits, diffs y artefactos de texto para bloquear claves, tokens y credenciales antes de fusionar cambios.
- Destilacion de un detector ligero para CPU: usar este teacher junto al resto de Kordon-3Ens para entrenar y calibrar los modelos pequenos (Probe-12M, 0.6B-Full) que se despliegan en servidores sin GPU.
- Enriquecimiento de DLP en pasarelas de correo: analizar asuntos y cuerpos de mensajes en ruso e ingles para marcar envios con datos personales o secretos corporativos.
- Anonimizacion de datasets para investigacion: procesar corpus ru/en antes de su publicacion o comparticion academica, aprovechando el bajo FPR declarado (0,0 % en eGemma Secrets) para no destruir texto valido.
- Evaluacion de terceros como benchmark de referencia: al ser un teacher publicado con metricas sobre holdouts publicos, sirve como linea base ortogonal para comparar otros detectores de PII.

## Benchmarks y rendimiento

| Conjunto | AnyF1 | StrictF1 | Fuga | FPR |
|---|---:|---:|---:|---:|
| Media 4 holdouts | 97,90 % | 93,35 % | — | — |
| CastelStudio RU | 99,3 % F1 | no disponible | 1,8 % | no disponible |
| eGemma Secrets | 99,3 % F1 | no disponible | 0,7 % | 0,0 % |
| Hivetrace | 98,1 % F1 | no disponible | 2,7 % | 2,4 % |
| RedMadRobot | 94,9 % F1 | no disponible | 5,1 % | no disponible |

Como referencia de la familia Kordon, el modelo dentro de Kordon-3Ens alcanza 98,40 % Macro AnyF1 y mejora en +14,8 pp la clase GOV_ID de RedMadRobot frente a la composicion sin este teacher. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Backbone de 568M parametros: alrededor de 1,1 GB en punto flotante de 16 bits (coherente con el tamano de repo de 1,1 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB de VRAM o mas es suficiente para inferencia en BF16; modelos como RTX 4090, A100 o H100 no son necesarios para este modelo concreto.
- Inferencia en CPU: no se publican cifras para este miembro; en la familia Kordon los modelos destilados alcanzan latencias de 22-60 ms por documento y ~2.023 tok/s en CPU AVX2, pero el teacher BGE no tiene medicion propia en la informacion disponible.
- Opciones de despliegue: Hugging Face Transformers con pipeline token-classification; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores orientados a generacion y no aplican a un encoder de clasificacion, salvo uso via Transformers).
- Latencia y throughput especificos de este modelo: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura / Rol | Tamano | Macro AnyF1 | Licencia |
|---|---|---:|---:|---|
| Kordon-Teacher-BGE | bge-m3 (XLM-R, 568M) + BIOES-CRF | 1.083 MB | 97,90 % | Apache-2.0 |
| Kordon-Teacher-9B | pplx-9b Hybrid + LoRA r=64 + BIOES-CRF | 307 MB adaptador | 97,73 % | Apache-2.0 |
| Kordon-Probe-12M | pplx-0.6b congelado + BiGRU+CRF | 12,5 MB | 97,80 % | Apache-2.0 |
| Kordon-0.6B-Full | Qwen3.5 Hybrid + CRF | 239M activos | 97,70 % | Apache-2.0 |

Ademas de estos miembros de la propia familia, no se identifican en la informacion proporcionada modelos externos comparables con datos de benchmarks equivalentes; para PII bilingue ru/en con etiquetado BIOES no se dispone de referencias cuantitativas.

## Limitaciones y advertencias

- Clasificador discriminativo: no genera texto ni razona; su uso debe restringirse a etiquetado de tokens sobre texto ya existente.
- Cobertura linguistica limitada a ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- El desempeno mas bajo se da en RedMadRobot (94,9 % F1 con 5,1 % de fuga), por lo que en dominios cercanos conviene validar con datos propios.
- Existe un FPR no nulo en Hivetrace (2,4 %), lo que implica falsos positivos en produccion si se usa sin umbrales de decision o revision humana.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en el etiquetado, especialmente en entidades cortas o ambiguas.
- Obligaciones de licencia: Apache-2.0 exige retener LICENSE y NOTICE en redistribuciones y derivados; el modelo base BAAI/bge-m3 es MIT y debe conservarse su aviso.
- El modelo se distribuye como teacher de investigacion y ensamblaje; no se garantiza soporte ni mantenimiento continuado (repo con 0 descargas y 0 likes en el momento de la ficha).
- No se documentan conversiones a GGUF/ONNX ni cuantizaciones oficiales, por lo que el despliegue en entornos restringidos requerira trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Documento tecnico Kordon (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Miembros relacionados: https://huggingface.co/wolframko/Kordon-Probe-12M , https://huggingface.co/wolframko/Kordon-0.6B-Full , https://huggingface.co/wolframko/Kordon-Shared128 , https://huggingface.co/wolframko/Kordon-MoE-GRPO , https://huggingface.co/wolframko/Kordon-Teacher-9B
- Autor (Winvestor): https://winvestor.ru/
