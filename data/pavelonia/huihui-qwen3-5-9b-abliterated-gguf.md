# Pavelonia/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es una cuantizacion en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, un derivado de la familia Qwen3.5 de 9B parametros al que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos internos de rechazo (refusal) del modelo. El repositorio lo publica el usuario Pavelonia y las cuantizaciones estaticas las genera mradermacher, con dieciseis variantes de precision que van desde Q2_K (3,7 GB) hasta f16 (18,0 GB), ademas de dos ficheros mmproj para el componente multimodal.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 8,95B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. El repositorio ocupa 82,6 GB en total y esta orientado a inferencia local con llama.cpp, Ollama y otros motores compatibles con GGUF, lo que lo hace accesible en GPU de consumo.

La relevancia de esta ficha radica en que combina un modelo de la familia Qwen3.5 con una modificacion que elimina las barreras de seguridad del modelo original, un caso de uso frecuente en investigacion sobre alineamiento y en aplicaciones creativas sin restricciones. Conviene tener presente que este tipo de modificaciones degradan la calidad general y aumentan los riesgos de contenido inapropiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5, transformer) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y transformers (modelo base) |

## Arquitectura y entrenamiento

Los datos disponibles no especifican la arquitectura interna del modelo base Qwen3.5-9B ni sus detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). El modelo base es huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B segun la referencia de licencia incluida en la model card.

La innovacion principal de esta variante es la abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al comportamiento de rechazo en el modelo, de modo que el modelo deja de negarse a responder a solicitudes que el modelo original rechazaria. La cuantizacion se ha realizado con el conversor de mradermacher (convert_type: hf, quantize_version: 2) y se ofrecen tanto cuantizaciones estaticas como versiones con imatrix (i1) en un repositorio separado. No se dispone de informacion sobre decodificacion especulativa ni sobre atencion lineal en los datos proporcionados.

## Capacidades

- Generacion de texto conversacional en ingles, con el modelo etiquetado como conversational.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.5-9B (capacidades no verificadas en la informacion disponible).
- Capacidad multimodal: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, lo que indica soporte de entrada de imagenes en el modelo base.
- Comportamiento sin rechazo (uncensored): la abliteration elimina las negativas del modelo original a solicitudes sensibles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado en los metadatos.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para analizar como la abliteration afecta al comportamiento del modelo, comparando las respuestas del modelo original con las de la variante sin rechazo en conjuntos de prompts controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo en ingles donde el modelo original aplicaria filtros de rechazo, usando la cuantizacion Q4_K_M (5,7 GB) en una GPU de consumo.
- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_S o Q4_K_M (5,4-5,7 GB) el modelo cabe en GPU de 8 GB de VRAM y se puede ejecutar con llama.cpp u Ollama sin conexion a internet.
- Experimentos de cuantizacion: el repositorio ofrece doce niveles de cuantizacion (de Q2_K a f16) mas dos mmproj, lo que permite medir el impacto de la precision en perplejidad y calidad de forma comparativa.
- Red teaming y evaluacion de filtros: util para probar la robustez de sistemas de moderacion frente a un modelo que no aplica rechazo, verificando si los filtros externos detectan contenido inapropiado.
- Clasificacion y etiquetado de texto en ingles: tareas de procesamiento de lenguaje natural donde se necesita un modelo de ~9B ejecutable en local y sin restricciones de contenido, siempre que la precision de la cuantizacion elegida sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,7 GB (Q2_K) y 18,0 GB (f16) solo para los pesos; anadir aproximadamente 1-2 GB para la cache KV y el contexto, y 0,7-1,0 GB adicionales si se usa el modulo multimodal mmproj.
- Cuantizaciones recomendadas por el autor: Q4_K_S (5,4 GB) y Q4_K_M (5,7 GB) como "fast, recommended"; Q6_K (7,5 GB) como "very good quality"; Q8_0 (9,6 GB) como "fast, best quality".
- GPU de consumo: las cuantizaciones Q4 caben en GPU de 8 GB (RTX 3060/4060/3070); Q6_K en 12 GB (RTX 3060 12GB, RTX 4070); Q8_0 en 12-16 GB; f16 requiere 24 GB (RTX 3090/4090).
- GPU de datacenter: A100, H100 y similares pueden ejecutar f16 con holgura; para produccion con batching conviene Q8_0 o f16.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pavelonia/Huihui-Qwen3.5-9B-abliterated-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de mradermacher |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~8,95B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix |
| Qwen/Qwen3.5-9B | ~8,95B | no disponible | Apache 2.0 | transformers | Modelo original con filtros de rechazo |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inapropiado sin advertencia; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- La modificacion de pesos puede degradar la calidad general del modelo y su coherencia en tareas de razonamiento, aunque no se dispone de benchmarks que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de ~9B; no hay datos especificos para esta variante.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo (por ejemplo, la normativa europea de IA).
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) tienen calidad reducida segun las notas del propio autor; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso ni validacion comunitaria.
- El campo pipeline aparece como "no disponible", lo que puede afectar a la integracion automatica en algunos entornos de transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pavelonia/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Huihui-Qwen3.5-9B-abliterated-GGUF
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
