# WindyTranslate/translate-windy-hplt-th-en

## Resumen

`WindyTranslate/translate-windy-hplt-th-en` es un modelo de traduccion automatica neuronal bilingue tailandes-ingles, desarrollado por WindyTranslate (Windstorm Labs) como parte de su catalogo abierto de modelos. Se deriva del modelo Marian `HPLT/translate-th-en-v2.0-hplt_opus` del proyecto HPLT y se distribuye en formato CTranslate2 cuantizado a INT8, con un tamano de repositorio de 0,1 GB, lo que lo hace apto para inferencia en CPU.

El modelo resuelve traduccion directa de tailandes a ingles con un artefacto ligero y listo para produccion. Su relevancia actual radica en dos factores: por un lado, la recuperacion de una conversion defectuosa a formato transformers que habia corrompido los pesos del modelo original (recuperado el 26 de julio de 2026 convirtiendo el `.npz` nativo de Marian con el conversor oficial); por otro, un fine-tune LoRA deliberadamente minimo ("windy hallmark") fusionado en los pesos base, con un delta maximo absoluto de 3,441e-05 y solo 36 tensores modificados.

La licencia CC-BY-4.0 permite uso comercial y modificacion con atribucion obligatoria. El modelo esta orientado exclusivamente al par th-en y no dispone de datos publicados de parametros totales ni de longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian (modelo de traduccion neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Tailandes (th) como origen, ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian nativo (`.npz` + `.spm` + `.vocab`) |

## Arquitectura y entrenamiento

El modelo base es un Marian de traduccion neuronal, una arquitectura transformer encoder-decoder especializada en traduccion automatica, entrenada por el proyecto HPLT sobre datos OPUS (de ahi el sufijo `hplt_opus`). WindyTranslate no entreno el modelo base: partio del `.npz` nativo de Marian, lo convirtio con el conversor oficial y aplico un fine-tune LoRA minimo fusionado en los pesos.

Los detalles del fine-tune son: rango 8, alpha 16, learning rate 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_th-en`. Solo se modificaron 36 tensores, con un delta maximo absoluto de 3,441e-05, lo que indica un ajuste muy conservador sobre el comportamiento del modelo original. La procedencia se documenta con hashes SHA-256 del `model.bin` base y del modelo resultante, verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica directa de tailandes a ingles, unico par soportado.
- Inferencia en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con beam search (la evaluacion publicada usa beam 4).
- Modelo bilingue puro: no soporta otros pares de idiomas ni traduccion inversa en-en.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento.
- No hay indicacion de soporte multilingue adicional al par th-en.

## Casos de uso

- Traduccion de contenido editorial y noticias del tailandes al ingles: el modelo rinde sobre prosa periodistica y enciclopedica, el dominio de FLORES-200, por lo que encaja en pipelines de traduccion de articulos y documentacion.
- Localizacion de fichas de producto y catalogos: al ser un artefacto de 0,1 GB en INT8, puede desplegarse en servidores sin GPU y procesar lotes de textos cortos con baja latencia.
- Subtitulado y transcripcion: traduccion de transcripciones tailandesas a ingles en un paso posterior a ASR, con inferencia en CPU para abaratar costes.
- Atencion al cliente en mercados tailandeses: traduccion de mensajes entrantes en tailandes a ingles para su enrutamiento o revision por agentes angloparlantes.
- Procesamiento de documentos y formularios: traduccion de texto extraido por OCR de documentos tailandeses a ingles para indexacion o analisis posterior.
- Investigacion en NLP y evaluacion de traduccion: modelo ligero y reproducible (semilla 42) util como linea base en experimentos de MT de bajo coste computacional.
- Traduccion integrada en aplicaciones web: el autor ofrece el servicio Windy Traveler como interfaz sin codigo, y el modelo puede integrarse via CTranslate2 en backends propios.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizer `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 25,72 | 53,15 |
| Upstream, pre-fog | 25,35 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo solo realiza traduccion.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repo ocupa 0,1 GB en INT8, por lo que la huella en memoria es inferior a 1 GB.
- GPU recomendadas: no se especifican; el modelo esta disenado para CTranslate2 INT8 en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podria ejecutarlo con CTranslate2 con soporte CUDA, aunque no hay datos publicados.
- Cabe en cualquier consumer GPU y en equipos sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con bindings de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion se realizo en CPU con beam 4 sobre 200 frases, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-windy-hplt-th-en | no disponible | no disponible | spBLEU 25,72 / chrF 53,15 (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-th-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 25,35 (pre-fog) | CC-BY-4.0 | Hugging Face, Marian nativo (`.npz`) |
| Otros modelos th-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su modelo base HPLT, con una mejora de 0,37 puntos de spBLEU. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: tailandes a ingles. No traduce a otros idiomas ni en sentido inverso.
- FLORES-200 esta compuesto de prosa periodistica y enciclopedica; el rendimiento en registro conversacional o coloquial no esta caracterizado.
- No se realizo evaluacion humana.
- Riesgo de alucinacion en traduccion: como todo modelo neuronal de MT, puede producir traducciones fluidas pero infieles en textos ambiguos o fuera de dominio.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de los datos OPUS/HPLT del modelo base.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; el aviso del autor cubre dicha atribucion, pero cualquier redistribucion debe mantenerla.
- El modelo base fue marcado `inference: false` en HPLT y una conversion previa a transformers corrompio los pesos; conviene usar el artefacto CTranslate2 publicado y verificar los hashes SHA-256 de procedencia.
- El fine-tune es extremadamente minimo (delta maximo 3,441e-05), por lo que las diferencias de calidad frente al upstream son marginales.
- No hay datos publicados de longitud de contexto, parametros ni latencia, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-th-en
- Modelo base: https://huggingface.co/HPLT/translate-th-en-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-th-en
- Interfaz web sin codigo: https://windytraveler.com
