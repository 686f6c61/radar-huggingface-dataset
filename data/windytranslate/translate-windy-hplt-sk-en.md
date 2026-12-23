# WindyTranslate/translate-windy-hplt-sk-en

## Resumen

`translate-windy-hplt-sk-en` es un modelo de traduccion automatica neuronal bilingue (eslovaco a ingles) publicado por WindyTranslate, parte del catalogo Windstorm Labs. Deriva del modelo base `HPLT/translate-sk-en-v2.0-hplt_opus` del proyecto HPLT, entrenado con arquitectura Marian (transformer encoder-decoder) y distribuido en formato CTranslate2 cuantizado a INT8, con un tamano de repositorio de 0,1 GB.

El modelo aplica un fine-tune LoRA minimo ("windy hallmark") fusionado sobre los pesos base, con rango 8, alpha 16, 50 pasos y 2000 pares de frases de opus100_sk-en, modificando 36 tensores con una delta maxima absoluta de 4,057e-05. Ademas, corrige un problema de conversion previo: una conversion anterior a formato transformers corrompio los pesos y el modelo se dio por perdido hasta que se recupero el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian.

Su relevancia practica radica en que ofrece un artefacto INT8 ligero, listo para inferencia en CPU con CTranslate2, con licencia CC-BY-4.0 que permite uso comercial con atribucion, y con una evaluacion reproducible en FLORES-200 (spBLEU 35,61; chrF 59,85) frente a los 34,14 de spBLEU del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | eslovaco (sk) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`, 0,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, en su variante bilingue de un solo par de idiomas. El modelo base `HPLT/translate-sk-en-v2.0-hplt_opus` fue entrenado por el proyecto HPLT con datos opus; WindyTranslate no entreno el modelo base.

Sobre esos pesos se aplico un fine-tune LoRA deliberadamente minimalista: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de opus100_sk-en. Solo se modificaron 36 tensores, con una delta maxima absoluta de peso de 4,057e-05, lo que indica un ajuste muy conservador que preserva practicamente el comportamiento del modelo original. La procedencia se verifica con hashes SHA-256 del `model.bin` tanto base como resultante, comprobados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica de texto de eslovaco a ingles, unico par de idiomas soportado.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search), evaluada con beam 4.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- No es un modelo multilingue: solo cubre el par sk-en.

## Casos de uso

- Traduccion de documentacion tecnica eslovaca a ingles: el modelo puede procesar textos de prosa enciclopedica y periodistica con calidad medida en FLORES-200 (spBLEU 35,61), adecuado para pre-traduccion de manuales y guias antes de revision humana.
- Localizacion de contenido web y e-commerce: al ejecutarse en CPU con INT8 y ocupar 0,1 GB, puede desplegarse en servidores sin GPU para traducir fichas de producto y descripciones de forma continua.
- Traduccion por lotes en pipelines de datos: su formato CTranslate2 permite integrarlo en procesos batch para traducir grandes volumenes de texto eslovaco (corpus, articulos, boletines) con throughput alto en CPU.
- Pre-traduccion en sistemas de gestion de contenidos: como paso previo a la revision por traductores humanos, reduciendo el coste de traduccion de contenidos editoriales eslovacos.
- Traduccion de subtitulos y transcripciones: para convertir transcripciones en eslovaco a ingles en herramientas de accesibilidad o archivo de medios.
- Analisis de opinion y monitorizacion de medios: traduccion de noticias y comentarios en eslovaco a ingles para alimentar pipelines de NLP en ingles sin necesidad de modelos multilingues grandes.
- Integracion en aplicaciones de traduccion sin codigo: el autor ofrece Windy Traveler como interfaz web gratuita con cuenta Windy para usar el modelo sin programar.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 35,61 | 59,85 |
| Upstream, pre-fog | 34,14 | no disponible |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para despliegue en CPU; el artefacto INT8 ocupa aproximadamente 0,1 GB, por lo que en GPU la huella de memoria es minima (no disponible el dato exacto).
- GPU recomendadas: no disponible; el modelo esta optimizado para CPU con CTranslate2 y no requiere GPU.
- Cabe en cualquier GPU consumer (y en CPU sin GPU) dado su tamano de 0,1 GB.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto); no se documentan conversiones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo con beam 4 en CPU pero sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES-200 sk-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-sk-en | no disponible | no disponible | spBLEU 35,61 / chrF 59,85 | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-sk-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 34,14 (pre-fog) | CC-BY-4.0 | Hugging Face (Marian `.npz`) |
| Otros modelos sk-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base upstream, sobre el que este artefacto mejora en 1,47 puntos de spBLEU en FLORES-200.

## Limitaciones y advertencias

- Un solo par de idiomas (eslovaco a ingles); no traduce en sentido inverso ni a otros idiomas.
- FLORES-200 es prosa periodistica y enciclopedica; la evaluacion dice poco sobre registros conversacionales o coloquiales.
- No se realizo evaluacion humana; las metricas automaticas pueden no reflejar la calidad percibida.
- Riesgo de alucinacion y errores en terminologia especializada no cuantificado en la informacion disponible.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el aviso del autor la proporciona, pero debe mantenerse en redistribuciones.
- Windstorm Labs no entreno el modelo base; la atribucion al proyecto HPLT es obligatoria.
- El modelo se recupero tras una conversion defectuosa previa a transformers; debe usarse el artefacto CTranslate2 verificado por hash y no conversiones no oficiales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-sk-en
- Modelo base: https://huggingface.co/HPLT/translate-sk-en-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-sk-en
- Interfaz web sin codigo: https://windytraveler.com
