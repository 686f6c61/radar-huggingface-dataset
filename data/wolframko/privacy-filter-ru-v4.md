# wolframko/privacy-filter-ru-v4

## Resumen

Privacy Filter RU v4 es un modelo de clasificacion de tokens (reconocimiento de entidades nombradas) desarrollado por el usuario de Hugging Face wolframko, obtenido mediante ajuste fino supervisado (SFT) de `openai/privacy-filter`. Su funcion es detectar y etiquetar datos personales (PII) y secretos de desarrollador en textos en ruso, ingles y frances, incluyendo documentos formales, chats informales, texto ofuscado y codigo. El objetivo practico es la redaccion y anonimizacion automatica con una tasa de falsos positivos muy baja, un punto critico cuando el coste de una alarma falsa es alto en produccion.

El checkpoint tiene 1.399.512.505 parametros (2,8 GB en BF16, aproximadamente 1,0 GiB al cuantizar a `Q4_0`) y sigue la arquitectura del modelo base de OpenAI, con tags que indican componentes MoE y decodificacion mediante algoritmo de Viterbi. Se distribuye bajo licencia Apache 2.0 y procesa 18 categorias de entidades, cada una con 4 etiquetas BIOES.

Es relevante porque demuestra que un ajuste fino sobre un modelo open source existente puede mejorar de forma sustancial las metricas de deteccion en ruso: frente al modelo base, el F1 any-span en CastelStudio RU pasa de 96,0% a 99,1% y la tasa de documentos limpios con falsas alarmas cae de 52,5% a 2,5%. El modelo tiene 89 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes MoE (segun tags del Hub) y decodificacion por Viterbi; arquitectura exacta del modelo base no disponible |
| Parametros totales | 1.399.512.505 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_0` (documentado); BF16 como referencia de evaluacion |
| Idiomas soportados | Ruso (ru), ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 5,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de `openai/privacy-filter` orientado a token-classification con 18 categorias de entidades. Cada categoria emplea 4 etiquetas BIOES (B-, I- y las restantes del esquema), y la salida se decodifica con un algoritmo de Viterbi que aplica sesgos de transicion entre etiquetas. Esos sesgos configuran el punto de operacion: con `default`, todos los sesgos de transicion valen 0.0; con `high_recall`, se usan sesgos calibrados que favorecen la cobertura. Los valores calibrados de ambos modos se recogen en `viterbi_calibration.json`.

El conjunto de entrenamiento es `wolframko/pii-dataset-2026-v4`. Se proceso con deduplicacion exacta y normalizada para eliminar solapamientos con los cuatro benchmarks publicos de evaluacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO en esta etapa; el autor publica un checkpoint hermano distinto, `wolframko/privacy-filter-ru-v4-grpo`, que corresponde a una segunda etapa de SFT mas GRPO con Viterbi calibrado.

## Capacidades

- Deteccion y etiquetado de PII y secretos de desarrollador en ruso, ingles y frances.
- Clasificacion con 18 categorias, entre ellas `ORG_ID`, `IP_ADDR`, `GOV_ID`, `BANK_CARD`, `PERSON_FULL`, `PHONE`, `PASSPORT_ID`, `EMAIL`, `ADDRESS_FULL` y `PERSON_PARTIAL`.
- Funcionamiento sobre documentos formales, chats informales, texto ofuscado y codigo.
- Decodificacion configurable por sesgos de Viterbi para ajustar el equilibrio entre recall y tasa de falsas alarmas (`default` frente a `high_recall`).
- Evaluacion con precision y recall any-span: una prediccion que solapa parcialmente con el span de referencia cuenta como acierto.
- Soporte de `endpoints_compatible` y ejecucion en CPU con `Q4_0` sin VRAM.
- Generacion de texto, razonamiento conversacional, llamada a herramientas o vision: no disponible en esta informacion.

## Casos de uso

- Redaccion de documentos de negocio en ruso: el modelo detecta nombres completos, telefonos, correos y tarjetas bancarias con un 99,7% de precision en CastelStudio RU (modo `Q4_0`, `default`), lo que lo hace adecuado para borrar datos personales sin degradar la lectura del documento.
- Prevencion de fugas de datos (DLP) en pipelines de salida: con un 5,2% de documentos con PII a los que se les escapa al menos un span en Hivetrace y un 1,9% de falsas alarmas en documentos limpios, se puede usar como filtro previo a la exportacion de logs o correos.
- Enmascarado de secretos en repositorios y fragmentos de codigo: el benchmark eGemma Secrets arroja un F1 de 93,1% y un 0,0% de falsas alarmas en documentos limpios con `Q4_0`, lo que permite integrarlo en hooks de commit o en analisis de registros de CI.
- Anonimizacion de chats de atencion al cliente: el ajuste cubre chats informales y texto ofuscado, asi que puede procesar conversaciones reales donde aparecen nombres parciales (`PERSON_PARTIAL`, recall 61,2%) y telefonos (94,2%).
- Filtrado de transcripciones o formularios antes de enviar contenido a un LLM externo: al ejecutarse en CPU con ~1,0 GiB de RAM y 16,9 a 44,4 ms por documento segun el benchmark, encaja como paso previo de bajo coste en una tuberia de inferencia.
- Regulacion de privacidad en entornos con mezcla de ruso, ingles y frances: el modelo cubre los tres idiomas con una unica cabeza de clasificacion, lo que simplifica el despliegue frente a mantener tres detectores separados.
- Auditoria retroactiva de SQL o logs de accesos: el recall de `IP_ADDR` (96,8% frente al 3,2% del modelo base) lo hace util para localizar direcciones IP que el modelo original pasaba por alto.

## Benchmarks y rendimiento

Resultados en CPU con cuantizacion `Q4_0` (inferencia con ~1,0 GiB de RAM y 0 VRAM; latencia por documento). F1 any-span, donde una prediccion que solapa un span de referencia cuenta como acierto. `Doc Leak` es el porcentaje de documentos con PII o secretos que tienen al menos un span no detectado; `Clean FPR` es el porcentaje de documentos limpios con al menos una falsa alarma.

| Benchmark | Modelo | F1 | Recall | Precision | Doc Leak | Clean FPR | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU (260 docs, 1.170 spans) | `openai/privacy-filter` | 96,0% | 98,8% | 93,3% | 5,5% | 52,5% | 47,2 ms/doc |
| | `apararti/privacy-filter-ru` | 95,7% | 98,8% | 92,7% | 5,9% | 85,0% | 48,0 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 99,1% | 98,5% | 99,7% | 6,8% | 2,5% | 44,4 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 99,3% | 99,4% | 99,1% | 2,3% | 2,5% | 44,6 ms/doc |
| Hivetrace PII-Bench (1.810 docs, 1.667 spans) | `openai/privacy-filter` | 92,5% | 89,1% | 96,2% | 12,2% | 5,3% | 15,6 ms/doc |
| | `apararti/privacy-filter-ru` | 94,4% | 92,1% | 96,8% | 8,9% | 4,0% | 17,5 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 96,9% | 95,5% | 98,4% | 5,2% | 1,9% | 19,2 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 97,4% | 97,2% | 97,5% | 3,2% | 3,7% | 19,6 ms/doc |
| RedMadRobot PII (2.841 docs, 3.745 spans, excl. `LOCATION`) | `openai/privacy-filter` | 77,5% | 72,8% | 82,8% | 36,4% | 22,0% | 23,9 ms/doc |
| | `apararti/privacy-filter-ru` | 78,8% | 76,7% | 80,9% | 32,3% | 31,1% | 34,2 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 89,7% | 89,4% | 90,0% | 13,4% | 17,5% | 35,8 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 89,7% | 92,3% | 87,3% | 9,8% | 23,1% | 36,1 ms/doc |
| eGemma Secrets, test (219 docs, 148 spans) | `wolframko/privacy-filter-ru-v4` | 93,1% | 91,2% | 95,1% | 8,4% | 0,0% | 16,9 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 93,2% | 93,2% | 93,2% | 6,3% | 2,6% | 15,7 ms/doc |

Resultados en BF16 con decodificacion `default` (sesgos a 0.0) y `high_recall` (sesgos calibrados):

| Punto de operacion | Benchmark | F1 strict-span | F1 any-span | Recall any | Precision any | Doc Leak | Clean FPR |
|---|---|---:|---:|---:|---:|---:|---:|
| `default` | CastelStudio RU | 94,6% | 99,2% | 98,6% | 99,7% | 5,9% | 0,0% |
| `default` | eGemma Secrets | 94,1% | 94,1% | 91,9% | 96,5% | 7,7% | 0,0% |
| `default` | Hivetrace | 83,6% | 96,7% | 95,3% | 98,1% | 5,4% | 2,1% |
| `default` | RedMadRobot | 79,3% | 89,7% | 89,2% | 90,1% | 13,5% | 17,7% |
| `high_recall` | CastelStudio RU | 94,8% | 99,2% | 99,1% | 99,3% | 4,1% | 0,0% |
| `high_recall` | eGemma Secrets | 92,9% | 92,9% | 93,2% | 92,6% | 6,3% | 2,6% |
| `high_recall` | Hivetrace | 83,5% | 97,0% | 96,8% | 97,2% | 3,7% | 4,2% |
| `high_recall` | RedMadRobot | 78,9% | 89,6% | 92,0% | 87,2% | 10,1% | 22,3% |

Recall por categoria en RedMadRobot (CPU, `Q4_0`):

| Categoria | `openai/privacy-filter` | `apararti/privacy-filter-ru` | `privacy-filter-ru-v4` |
|---|---:|---:|---:|
| `ORG_ID` | 87,8% | 98,8% | 98,8% |
| `IP_ADDR` | 3,2% | 5,2% | 96,8% |
| `GOV_ID` | 82,1% | 88,5% | 95,3% |
| `BANK_CARD` | 89,7% | 93,6% | 95,1% |
| `PERSON_FULL` | 82,2% | 89,0% | 94,6% |
| `PHONE` | 93,1% | 97,1% | 94,2% |
| `PASSPORT_ID` | 71,6% | 74,4% | 89,3% |
| `EMAIL` | 81,0% | 79,2% | 87,8% |
| `ADDRESS_FULL` | 81,4% | 86,2% | 79,6% |
| `PERSON_PARTIAL` | 41,5% | 45,0% | 61,2% |

Impacto de la cuantizacion: el peso pasa de 2,8 GB a ~1,0 GiB y, con decodificacion `default`, el F1 any-span en `Q4_0` se mantiene dentro de ±0,2 puntos porcentuales respecto a BF16 en CastelStudio RU, Hivetrace y RedMadRobot; en eGemma Secrets baja de 94,1% a 93,1%.

## Requisitos de hardware

- VRAM estimada: 0 GB en CPU con cuantizacion `Q4_0` (~1,0 GiB de RAM); ~2,8 GB de pesos en BF16, a los que hay que sumar activaciones y memoria del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo esta evaluado en CPU, por lo que no hay cifras de GPU publicadas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos 3 GB de VRAM para BF16; con `Q4_0` no requiere GPU. No se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Opciones de despliegue: la model card documenta inferencia en CPU con `Q4_0` y el tag del Hub `endpoints_compatible`; no se detallan soporte explicito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 15,7 y 44,6 ms por documento en CPU segun benchmark y checkpoint. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CastelStudio RU F1 / Clean FPR | Hivetrace F1 / Clean FPR | RedMadRobot F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `wolframko/privacy-filter-ru-v4` | 1.399.512.505 | no disponible | 99,1% / 2,5% | 96,9% / 1,9% | 89,7% | Apache 2.0 | Hugging Face, 89 descargas |
| `wolframko/privacy-filter-ru-v4-grpo` | no disponible | no disponible | 99,3% / 2,5% | 97,4% / 3,7% | 89,7% | Apache 2.0 (segun modelo base) | Hugging Face |
| `openai/privacy-filter` | no disponible | no disponible | 96,0% / 52,5% | 92,5% / 5,3% | 77,5% | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| `apararti/privacy-filter-ru` | no disponible | no disponible | 95,7% / 85,0% | 94,4% / 4,0% | 78,8% | no disponible | Hugging Face |

La diferencia principal frente al checkpoint GRPO es el punto de operacion: `privacy-filter-ru-v4` minimiza falsas alarmas (1,9% en Hivetrace) mientras que la variante GRPO reduce omisiones (3,2% de documentos con PII con algun span perdido frente a 5,2%).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: en clasificacion de tokens el riesgo se traduce en falsas alarmas; el modelo declara una tasa de 2,5% en CastelStudio RU y hasta 17,5% en RedMadRobot en `Q4_0`, por lo que en textos con muchas entidades ambiguas puede sobredetectar.
- Categorias debiles: `PERSON_PARTIAL` (61,2% de recall) y `ADDRESS_FULL` (79,6%) quedan muy por debajo del resto en RedMadRobot; `EMAIL` (87,8%) y `PASSPORT_ID` (89,3%) son tambien las categorias con mas margen de mejora.
- La cuantizacion `Q4_0` degrada ligeramente la precision en secretos (eGemma Secrets pasa de 94,1% a 93,1% de F1).
- Cobertura linguistica limitada a ruso, ingles y frances; el tratamiento de otros idiomas no esta documentado.
- Longitud de contexto no publicada, lo que impide garantizar el comportamiento en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia efectiva del modelo base `openai/privacy-filter` antes de desplegar.
- El modelo no incluye reglas regex ni post-procesado externo en la evaluacion publicada; combinar ambos puede alterar las tasas declaradas.
- El repositorio ocupa 5,6 GB frente a los ~1,0 GiB del peso cuantizado, por lo que el checkpoint en BF16 y los ficheros auxiliares dominan el espacio de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4
- Checkpoint GRPO: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Modelo comparable: https://huggingface.co/apararti/privacy-filter-ru
