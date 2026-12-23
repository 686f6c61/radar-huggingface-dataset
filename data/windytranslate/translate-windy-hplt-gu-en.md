# WindyTranslate/translate-windy-hplt-gu-en

## Resumen

`translate-windy-hplt-gu-en` es un modelo de traduccion automatica neuronal bilingue gujarati-ingles (gu a en) publicado por WindyTranslate, parte del catalogo abierto de Windstorm Labs. Deriva del modelo Mara de HPLT `HPLT/translate-gu-en-v2.0-hplt_opus` (proyecto HPLT, licencia CC-BY-4.0) y se distribuye en formato CTranslate2 cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia.

El modelo es relevante porque recupera un artefacto que se habia dado por perdido: una conversion previa a formato transformers corrompio los pesos y producia salidas intraducibles. El 26 de julio de 2026 se reconstruyo a partir del `.npz` original de Marian con el conversor oficial, demostrando que el modelo base estaba intacto y que el fallo era de la conversion. Sobre esa base se aplico un ajuste fino LoRA deliberadamente minimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de OPUS-100) fusionado en los pesos, con un delta maximo absoluto de 4,273e-05 en 36 tensores.

La evaluacion publicada en FLORES-200 devtest (200 frases, beam 4, INT8 en CPU) reporta 32,17 spBLEU y 58,36 chrF, frente a 30,74 spBLEU del modelo upstream antes del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Marian (familia Mara de HPLT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | gujari (gu) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de traduccion neuronal, un transformer encoder-decoder con atencion completa, entrenado originalmente por el proyecto HPLT sobre datos OPUS (el identificador del modelo base incluye el sufijo `hplt_opus`). No se dispone de datos publicados sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset.

Sobre el modelo base se aplico un ajuste fino LoRA minimo denominado "windy hallmark": rank 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible), con 2000 pares de frases del conjunto `Helsinki-NLP/opus-100` en-gu. El LoRA se fusiono en los pesos base, modificando 36 tensores con un delta maximo absoluto de 4,273e-05. El artefacto final se convirtio a CTranslate2 con cuantizacion INT8. El repositorio incluye hashes SHA-256 del `model.bin` base y del artefacto publicado, verificados sobre el fichero cuantizado que se descarga.

## Capacidades

- Traduccion automatica bilingue de gujarati a ingles, unico par soportado.
- Inferencia optimizada para CPU mediante CTranslate2 en INT8.
- Decodificacion con beam search (la evaluacion publicada usa beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo traduce gu a en.
- No dispone de modo de razonamiento ni etiquetas think, vision, audio ni otras modalidades.

## Casos de uso

- Traduccion de documentacion tecnica de gujarati a ingles: el modelo puede procesar texto de registro formal o enciclopedico con calidad medida en FLORES-200 (32,17 spBLEU), adecuado para pre-traduccion con revision humana posterior.
- Localizacion de contenidos web y noticias: al estar entrenado sobre corpus OPUS y evaluado en FLORES-200 (noticias y prosa enciclopedica), encaja en pipelines de traduccion de articulos y paginas informativas.
- Procesamiento por lotes en servidores sin GPU: el formato CTranslate2 INT8 y el tamano de 0,1 GB permiten desplegar el modelo en CPU con bajo consumo de memoria para traducir volumenes grandes de texto.
- Integracion en aplicaciones de traduccion en navegador o escritorio: el peso reducido facilita empaquetar el modelo en clientes ligeros, como el producto Windy Traveler mencionado en la model card.
- Traduccion de consultas y formularios en atencion al cliente: puede traducir mensajes de usuarios gujarati a ingles antes de pasarlos a un sistema posterior, siempre que el registro conversacional se valide, ya que la evaluacion no cubre ese dominio.
- Generacion de corpus paralelos para entrenamiento: util para crear pares gu-en a partir de texto gujarati en bruto y aumentar datasets de entrenamiento o evaluacion.
- Preprocesamiento en pipelines de analisis de texto: traduccion previa de documentos gujarati a ingles para alimentar buscadores, clasificadores o sistemas de extraccion de informacion que solo operan en ingles.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-gu-en | 32,17 | 58,36 |
| Upstream (HPLT, pre-ajuste) | 30,74 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo INT8 de 0,1 GB ocupa menos de 1 GB de memoria, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales gracias al tamano de 0,1 GB.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con bindings de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se hizo en CPU con beam 4 pero sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-gu-en | no disponible | no disponible | 32,17 spBLEU / 58,36 chrF (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-gu-en-v2.0-hplt_opus | no disponible | no disponible | 30,74 spBLEU (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, Marian `.npz` |
| Otros modelos gu-en | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Unico par de idiomas: solo traduce gujarati a ingles; no soporta la direccion inversa ni otros idiomas.
- La evaluacion en FLORES-200 se basa en noticias y prosa enciclopedica, por lo que dice poco sobre registro conversacional o textos informales.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y errores de traduccion en dominios fuera de la distribucion de entrenamiento (texto tecnico muy especializado, jerga, dialectos).
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion; la model card indica que Windstorm Labs no entreno el modelo base y que esta ficha constituye la atribucion.
- El modelo base de HPLT esta marcado como `inference: false`; es necesario usar el artefacto CTranslate2 publicado o reconvertir el `.npz` original con el conversor oficial de Marian.
- No hay datos publicados sobre longitud de contexto, numero de parametros ni sesgos conocidos.
- La model card advierte de que conversiones previas a formato transformers corrompieron los pesos; no se debe reutilizar ese artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-gu-en
- Modelo base: https://huggingface.co/HPLT/translate-gu-en-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-gu-en
- Aplicacion Windy Traveler: https://windytraveler.com
- Dataset de ajuste: https://huggingface.co/datasets/Helsinki-NLP/opus-100
