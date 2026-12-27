# Younicorn/opus-mt-en-de-CT2

## Resumen

`Younicorn/opus-mt-en-de-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-de`, desarrollado por el grupo Language Technology de la Universidad de Helsinki (NLP-Helsinki). El modelo original pertenece a la familia OPUS-MT, una coleccion de sistemas de traduccion neuronal entrenados con datos paralelos de OPUS y orientados a cubrir un gran numero de pares de idiomas con modelos ligeros y desplegables en hardware modesto.

Esta version concreta no reentrena el modelo: lo exporta a dos carpetas con formatos optimizados para inferencia con CTranslate2 (`float16/` e `int8_float16/`), lo que reduce el peso del repositorio a 0,2 GB y permite elegir el tipo de computo en el momento de la carga. La traduccion cubre la direccion ingles-aleman y, segun las mediciones del autor en una RTX 4070 Ti, alcanza 64,32 y 64,96 de chrF en FLEURS en-de con 231,3 y 179,8 frases por segundo respectivamente.

Su relevancia practica esta en el despliegue: frente al checkpoint original en PyTorch, esta conversion ofrece un artefacto listo para produccion con CTranslate2, precision reducida y consumo de memoria inferior a 450 MB, util para servicios de traduccion de bajo coste o entornos con GPU consumer. El repositorio fue creado el 26 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base Helsinki-NLP/opus-mt-en-de) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `float16/` admitido como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPUs Intel); `int8_float16/` admitido como tipos int8 |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-de` es un Transformer encoder-decoder de traduccion neuronal, el mismo esquema empleado por la familia OPUS-MT de Helsinki-NLP. Esta publicacion no contiene informacion sobre el numero de parametros, la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO; la model card se centra exclusivamente en la conversion y en las mediciones de inferencia.

La innovacion de este repositorio es el empaquetado para CTranslate2 con dos variantes: una en `float16` (152 MB en disco) y otra en `int8_float16` (79 MB), ambas cargables en CUDA y CPU segun el tipo de computo seleccionado al cargar. El autor documenta mediciones con CTranslate2 y CUDA en una NVIDIA RTX 4070 Ti de 12 GB; la memoria indicada corresponde a la carga ligera del proceso y aumenta con el tamano del lote. No se indica si existe decodificacion especulativa ni otras optimizaciones adicionales.

## Capacidades

- Traduccion automatica de ingles a aleman en modo texto.
- Inferencia acelerada con CTranslate2, con seleccion de tipo de computo en la carga (float16, bfloat16, int8, int16, entre otros).
- Ejecucion tanto en GPU CUDA como en CPU, segun la variante y el tipo de computo elegidos.
- Reduccion de huella en disco y memoria gracias a las precisiones de 16 bits e int8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion por lotes de documentacion tecnica de ingles a aleman: el modelo procesa cientos de frases por segundo en GPU, lo que permite traducir catalogos de cadenas o documentacion versionada en pipelines nocturnos.
- Subtitulado y localizacion de contenido: la velocidad de 179,8 a 231,3 frases por segundo en una RTX 4070 Ti facilita traducir guiones o subtitulos completos en segundos antes de una revision humana.
- Servicio interno de traduccion en una API: con menos de 450 MB de memoria, el modelo puede convivir con otros servicios en una misma GPU o ejecutarse en CPU para peticiones de baja concurrencia.
- Traduccion de correos y tickets de soporte: la direccion en-de encaja con flujos de atencion al cliente en entornos donde el ingles es el idioma de entrada y el aleman el de salida, con latencia baja por frase.
- Generacion de articulos multilingues en CMS: el modelo puede traducir borradores en ingles antes de la edicion editorial en aleman, sirviendo como primera pasada con calidad medida en chrF 64,96.
- Evaluacion de infraestructuras de traduccion: al ofrecer dos precisiones en el mismo repositorio, permite comparar calidad y velocidad en chrF y frases por segundo para dimensionar despliegues en CTranslate2.
- Traduccion en dispositivos con GPU consumer: el requisito de memoria inferior a 450 MB lo hace apto para equipos con RTX 4070 Ti u otras tarjetas de gama media en tareas de traduccion local.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de calidad y velocidad en FLEURS en-de (chrF) sobre una NVIDIA RTX 4070 Ti de 12 GB, con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (chard, chrF) | Velocidad | Memoria del proceso |
|---|---|---|---|---|
| `float16/` | 152 MB | 64,32 chrF | 231,3 frases/s (GPU) | 441 MB |
| `int8_float16/` | 79 MB | 64,96 chrF | 179,8 frases/s (GPU) | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- Memoria: 441 MB de proceso con `float16/` y 377 MB con `int8_float16/` en carga ligera segun el autor; lotes mayores incrementan el consumo.
- GPU recomendadas: el autor mide en una NVIDIA RTX 4070 Ti de 12 GB. No se publican mediciones para A100, H100 u otras GPU; al ser un modelo pequeno, cabe en practicamente cualquier GPU con CUDA.
- GPU consumer: si, cabe en tarjetas de gama media y baja con CUDA; el autor indica que ambas carpetas se ejecutan en CUDA y CPU.
- Despliegue: CTranslate2 es la libreria objetivo (`library_name: ctranslate2`), con soporte de CUDA y CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 231,3 frases/s en GPU con `float16/` y 179,8 frases/s con `int8_float16/`, medidos en una RTX 4070 Ti. No se publican datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en-de | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-de-CT2` | no disponible | no disponible | 64,32 chrF (`float16/`), 64,96 chrF (`int8_float16/`) en FLEURS en-de | CC BY 4.0 | CTranslate2 (`float16`, `int8_float16`) |
| `Helsinki-NLP/opus-mt-en-de` (modelo base) | no disponible | no disponible | no disponible en esta ficha | no disponible en la informacion proporcionada | pesos originales de Hugging Face |
| Otros modelos de traduccion en-de de la familia OPUS-MT | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de comparativas frente a otros sistemas de traduccion en-de en la informacion proporcionada. La comparacion directa disponible es con el propio modelo base `Helsinki-NLP/opus-mt-en-de`, que se distribuye en el formato original de Hugging Face y no en CTranslate2; esta conversion anade soporte de precisiones reducidas y mediciones de velocidad y memoria.

## Limitaciones y advertencias

- El modelo solo cubre la direccion ingles a aleman; no traduce aleman a ingles ni otros pares de idiomas.
- Al estar basado en OPUS-MT, es previsible que herede sesgos y errores del modelo base y de sus datos de entrenamiento, aunque no se detallan en la model card.
- No se documenta el comportamiento en dominios especializados (juridico, medico o tecnico) ni en textos con jerga; la evaluacion se limita a FLEURS en-de.
- La metrica de calidad publicada es chrF en FLEURS; no hay evaluaciones con BLEU, COMET ni pruebas humanas.
- No se indica la longitud maxima de secuencia soportada; el contexto es "no disponible", lo que impide garantizar fragmentos largos sin dividirlos.
- El uso comercial esta permitido por la licencia CC BY 4.0, pero exige atribucion al autor y al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el soporte y mantenimiento no estan garantizados.
- Las mediciones de velocidad y memoria proceden de un unico entorno (RTX 4070 Ti, CTranslate2 con CUDA) y pueden no trasladarse a otras configuraciones.
- No se publican cuantizaciones por debajo de int8 ni versiones para frameworks distintos de CTranslate2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-de-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Organizacion Helsinki-NLP en Hugging Face: https://huggingface.co/Helsinki-NLP
