# SAAAMBCO/Qwen3.5-9B-abliterated-GGUF

## Resumen

SAAAMBCO/Qwen3.5-9B-abliterated-GGUF es una distribucion en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez deriva del Qwen3.5-9B de Alibaba. La variante "abliterated" se ha obtenido mediante tecnicas de ablation de direcciones de rechazo en el espacio de activaciones, con el objetivo de eliminar los comportamientos de negativa del modelo original y producir un modelo "uncensored". Esta distribucion concreta contiene los cuantizados estaticos generados por mradermacher, con 13 variantes de cuantizacion que van desde Q2_K (3,7 GB) hasta f16 (18,0 GB), ademas de dos ficheros mmproj para el componente multimodal.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta etiquetado como conversacional y compatible con endpoints. La licencia declarada es Apache 2.0, heredada del Qwen3.5-9B original. El idioma declarado en la model card es unicamente ingles. La relevancia de esta ficha radica en que permite evaluar rapidamente una opcion de inferencia local sin censura sobre una base Qwen de 9B, con cuantizaciones listas para llama.cpp y derivados.

Es importante senalar que la informacion disponible es escasa: no se detallan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. Los datos que se presentan a continuacion se limitan a lo que figura en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; detalles no publicados en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es Qwen3.5-9B, del que no se detallan en esta ficha el tipo de transformer, el numero de capas, la dimension oculta ni el mecanismo de atencion. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica documentada es el proceso de "abliteration": se trata de una modificacion post-entrenamiento que identifica y elimina (ablate) las direcciones de activacion asociadas a las respuestas de rechazo, de modo que el modelo deja de negarse a responder ante determinadas peticiones. El resultado se distribuye como modelo "uncensored". Esta distribucion GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir del modelo de huihui-ai. Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational").
- Componente multimodal: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte de entrada de imagenes en el modelo base, aunque no se detallan las capacidades exactas de vision en la informacion disponible.
- Comportamiento "uncensored": el proceso de abliteration elimina las negativas de rechazo del modelo original, lo que permite respuestas sobre contenido que el modelo base rechazaria.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a traves de infraestructura de inferencia compatible.
- Idiomas: unicamente ingles segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Inferencia local en estaciones de trabajo: con las cuantizaciones Q4_K_M (5,7 GB) o Q5_K_M (6,6 GB) el modelo puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que permite desplegar un modelo de 9B sin conexion a servicios externos.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar las direcciones de rechazo, comparandolo con el Qwen3.5-9B original en tareas de evaluacion de sesgos y robustez.
- Generacion creativa sin restricciones: para escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, el modelo evita las negativas que produciria el modelo base.
- Prototipado de asistentes conversacionales en ingles: la etiqueta conversacional y la ventana de contexto (no documentada) permiten construir dialogos multi-turno para demos y pruebas de concepto.
- Procesamiento de imagenes con el componente mmproj: cargando los ficheros mmproj junto al modelo principal en llama.cpp se puede realizar descripcion de imagenes o respuesta a preguntas visuales, aunque las capacidades exactas no estan documentadas.
- Despliegue en pipelines de CI/CD de bajo coste: las cuantizaciones Q3_K_S (4,4 GB) o IQ4_XS (5,2 GB) permiten ejecutar el modelo en contenedores con recursos limitados para tareas de generacion de texto por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 3,7 GB; Q3_K_S 4,4 GB; Q3_K_M 4,7 GB; Q3_K_L 4,9 GB; IQ4_XS 5,2 GB; Q4_K_S 5,4 GB; Q4_K_M 5,7 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa el componente multimodal.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4 y Q5 caben en GPUs de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB; las cuantizaciones Q8_0 y f16 requieren GPUs de datacenter como A100 o H100, o bien ejecucion parcial en CPU.
- Cabe en GPU de consumo: si, con las cuantizaciones hasta Q6_K (7,5 GB) en GPUs de 8-12 GB de VRAM; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python) para los ficheros GGUF; la libreria declarada es transformers, por lo que tambien puede usarse con el stack de Hugging Face para el modelo original en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SAAAMBCO/Qwen3.5-9B-abliterated-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles, con mmproj |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 8,95B | no disponible | Apache 2.0 | safetensors (modelo base) | Origen de esta distribucion; sin cuantizar |
| Qwen3.5-9B (original) | 8,95B | no disponible | Apache 2.0 | safetensors | Modelo base con alineacion de seguridad intacta |
| mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base con cuantizaciones ponderadas de mayor calidad |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible, y la eliminacion de direcciones de activacion puede afectar a la calibracion del modelo.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La licencia Apache 2.0 se hereda del Qwen3.5-9B original, pero el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y de cumplimiento normativo que deben evaluarse legalmente.
- La longitud de contexto no esta documentada; no debe asumirse ninguna ventana concreta sin verificacion empirica.
- No hay informacion sobre sesgos especificos ni sobre el impacto del proceso de abliteration en las capacidades de razonamiento o codigo.
- El repositorio tiene un unico "like" y 1771 descargas, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SAAAMBCO/Qwen3.5-9B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Huihui-Qwen3.5-9B-abliterated-GGUF
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
