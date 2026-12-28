# turkishai/Mecellem-Qwen3-4B-TR

## Resumen

Mecellem-Qwen3-4B-TR es un modelo de lenguaje de 4.411.424.256 parametros desarrollado por el equipo Mecellem (newmindai) y redistribuido por turkishai en Hugging Face. Se trata de una adaptacion de Qwen/Qwen3-4B mediante preentrenamiento continuado (continual pre-training, CPT) sobre textos legales y oficiales en turco, con el objetivo de inyectar conocimiento juridico turco sin degradar las capacidades generales del modelo base.

La relevancia del modelo radica en su enfoque de dominio: no es un ajuste fino supervisado, sino un CPT de una sola fase sobre aproximadamente 270.791.712.595 tokens, ejecutado en el superordenador MareNostrum 5 del Barcelona Supercomputing Center (BSC) con 400 GPU NVIDIA H100 de 64 GB. El resultado es un modelo decoder-only con arquitectura Qwen3, atencion con query agrupada (GQA), RoPE y SwiGLU, capaz de completar y razonar sobre textos juridicos turcos (Yargitay, Danistay, YOKTEZ) manteniendo competencias linguisticas generales.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers, lo que facilita su evaluacion e integracion en pipelines existentes de generacion de texto. La ficha incluye benchmarks de tipo cloze sobre un dataset legal turco (turkhukuk/hukukbert-cloze-benchmark) para evaluar la fidelidad al contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con GQA, SwiGLU, RoPE y RMSNorm |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; cuantizacion GGUF/INT8/INT4 no indicada por el autor) |
| Idiomas soportados | Turco (tr) e ingles (en); los tags de la model card tambien citan arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 8,8 GB) |

Detalles adicionales de arquitectura: 36 capas transformer, hidden size de 2.560, FFN hidden size de 9.728, 32 cabezas de atencion y 8 cabezas KV (GQA). Modelo base: Qwen/Qwen3-4B.

## Arquitectura y entrenamiento

Mecellem-Qwen3-4B-TR parte de Qwen3-4B y aplica un preentrenamiento continuado (CPT) en una unica fase de gran escala sobre aproximadamente 270.791.712.595 tokens. A diferencia del modelo hermano de 1,7B, que emplea un curriculum de cuatro fases, esta variante opta por una estrategia de fase unica sobre un dataset completo, demostrando que una mayor capacidad de modelo puede beneficiarse de la adaptacion directa a dominio a gran escala. El entrenamiento se ejecuto con NVIDIA NeMo junto con Megatron-Core, en precision mixta BF16, sobre 100 nodos y 400 GPU NVIDIA Hopper H100 de 64 GB (SXM) en la particion ACC de MareNostrum 5 (BSC), con interconexion InfiniBand de 800 Gb/s y NVLink intra-nodo, alcanzando un 18,7% de MFU mediano y un throughput de 2,57 millones de tokens por segundo.

La composicion del dataset combina fuentes legales turcas (Yargitay, Danistay, YOKTEZ) con datos web generales en turco (FineWeb2, CulturaX). El objetivo es preservar las capacidades linguisticas generales mientras se inyecta conocimiento juridico especifico. No se mencionan fases de RLHF, DPO ni ajuste por preferencias; el entrenamiento descrito es exclusivamente CPT supervisado por lenguaje. La model card tambien hara referencia a una evaluacion de tipo cloze en la que se oculta una palabra y se comprueba si el primer token propuesto coincide con el termino original, lo que sugiere que el modelo mantiene la capacidad de completar textos legales de forma coherente con el contexto precedente.

## Capacidades

- Generacion de texto en turco, en particular textos legales y oficiales (sentencias, dictamenes, actas).
- Completado y continuacion de documentos juridicos (tarea de cloze y continuacion de frases).
- Razonamiento sobre el contexto inmediato: la model card muestra ejemplos en los que el modelo debe respetar informacion previa (por ejemplo, inferir si una solicitud fue aceptada o rechazada a partir de una frase).
- Capacidad multilingue basica turco-ingles; los tags mencionan tambien arabe, aunque no se detalla el nivel de competencia.
- Generacion conversacional (el tag "conversational" aparece en los metadatos del repositorio).
- Compatibilidad con transformers y con text-generation-inference (endpoints_compatible en los tags del Hub).
- No se documentan de forma explicita capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso; no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en redaccion juridica: generar borradores de escritos procesales, demandas o dictamenes en turco a partir de un encabezado o un resumen de hechos, aprovechando el CPT sobre fuentes de Yargitay y Danistay.
- Completado de actas y resoluciones administrativas: dado un parrafo inicial de una resolucion (por ejemplo, la decision de un consejo), el modelo puede continuar la frase respetando la coherencia con el contenido previo, como se ilustra en la model card.
- Evaluacion de modelos legales mediante benchmarks cloze: usar el modelo con el dataset turkhukuk/hukukbert-cloze-benchmark para comparar su capacidad de recuperar terminos correctos en contextos juridicos.
- Sistemas de recuperacion asistida (RAG) sobre corpus legales: integrar el modelo como generador final tras un retriever que seleccione sentencias o articulos, aprovechando la ventana de 40.960 tokens para incluir varios fragmentos de contexto en un mismo prompt.
- Clasificacion y extraccion de informacion en documentos legales: generar respuestas estructuradas sobre el contenido de una sentencia (partes, fallo, fundamentos) en tareas internas de back office juridico.
- Investigacion academica en PLN juridico turco: usar el modelo como baseline para estudiar el efecto del CPT de dominio en tareas de generacion y comprension legal en turco.
- Localizacion de contenido legal turco: producir versiones resumidas de textos oficiales o adaptar registros legales a un formato divulgativo en turco.

## Benchmarks y rendimiento

La model card no publica una tabla numerica de resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.). Solo se menciona la existencia de un benchmark de tipo cloze (turkhukuk/hukukbert-cloze-benchmark) y una evaluacion cualitativa ilustrada con ejemplos. No se han publicado resultados cuantitativos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8-9 GB solo de pesos, mas overhead de contexto KV. Con 40.960 tokens de contexto y GQA de 8 cabezas KV, el consumo total puede crecer significativamente; se recomienda al menos 16-24 GB de VRAM para uso comodo a contextos largos.
- Cuantizacion en INT8 (si se convierte externamente): en torno a 4,5 GB de pesos; en INT4: alrededor de 2,5-3 GB de pesos, con degradacion de calidad no medida por el autor.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100/H200, L40S o RTX 4090 (24 GB) para BF16 con contextos moderados.
- GPU de consumo: cabe en RTX 4090/4080/A6000 en BF16 para contextos moderados; en cuantizaciones INT8/INT4 puede funcionar en GPU de 12-16 GB (por ejemplo, RTX 4070 Ti o 3080 12 GB), aunque no se documentan pruebas oficiales.
- Opciones de despliegue: transformers (referencia), text-generation-inference (los tags indican endpoints_compatible), vLLM y llama.cpp/Ollama podrian soportarlo tras conversion a GGUF, aunque no se proporciona informacion oficial sobre estas dos ultimas.
- Latencia y throughput: no disponibles a nivel de inferencia; solo se conoce el throughput de entrenamiento (2,57M tokens/s en 400 H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| Mecellem-Qwen3-4B-TR | 4,41B | 40.960 | Turco (legal) | Apache 2.0 | CPT de ~270,8B tokens sobre Qwen3-4B |
| Qwen/Qwen3-4B | ~4B | Hasta 32K en variantes Qwen3 (segun documentacion publica del base) | Multilingue general | Apache 2.0 | Modelo base sin adaptacion legal turca |
| Mecellem 1.7B (version hermana) | ~1,7B | No disponible en la informacion | Turco (legal) | Apache 2.0 (presumible, no confirmado) | Curriculo CPT en cuatro fases |
| Modelos legales turcos genericos (p. ej. BERTurk legal) | Encoder, no comparables en tamano | No disponible | Turco | Variable | Enfoque encoder para clasificacion, no generacion |

La informacion proporcionada solo describe con detalle el modelo base y el modelo hermano de 1,7B; no se dispone de cifras comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos: el corpus legal turco (Yargitay, Danistay, YOKTEZ) puede sobrerrepresentar determinadas jurisdicciones y estilos; el modelo puede reproducir sesgos presentes en esas fuentes.
- Alucinacion: al ser un modelo generativo entrenado en dominio legal, existe riesgo de inventar referencias normativas, numeros de sentencia o articulos. La model card recomienda comprobar si el modelo añade justificaciones no presentes en el texto original.
- Contexto e idioma: la longitud maxima de posicion es 40.960 tokens, pero no se documenta calidad de recuperacion a distancias extremas. El soporte de idiomas se centra en turco e ingles; el arabe aparece en los tags pero sin nivel de calidad documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el modelo se apoya en Qwen3-4B, por lo que deben respetarse tambien las condiciones del modelo base.
- Uso profesional: no sustituye el asesoramiento juridico humano; debe usarse como herramienta asistiva con revision por expertos.
- Redistribucion: la copia publicada por turkishai conserva los pesos de newmindai/Mecellem-Qwen3-4B-TR; para atribucion deben utilizarse las referencias del trabajo original.
- No se documenta ajuste por preferencias (RLHF/DPO); puede presentar problemas de verbosidad, formato o toxicidad residual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/Mecellem-Qwen3-4B-TR
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Version original (newmindai): https://huggingface.co/newmindai/Mecellem-Qwen3-4B-TR
- Revision concreta citada: https://huggingface.co/newmindai/Mecellem-Qwen3-4B-TR/tree/b5a41d3cccc150ee96c9e96539f91bfef7e8179c
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Paper arXiv: https://arxiv.org/abs/2601.16018
- Pagina del paper en HF: https://huggingface.co/papers/2601.16018
- Dataset benchmark cloze: https://huggingface.co/datasets/turkhukuk/hukukbert-cloze-benchmark
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/mecellem-qwen3-4b-tr.html
- Articulo del blog: https://turkishai-blog.static.hf.space/posts/hukuk-verisinde-test.html
- Lista de modelos del blog: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
