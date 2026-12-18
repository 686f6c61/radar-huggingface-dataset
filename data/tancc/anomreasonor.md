# tancc/AnomReasonor

## Resumen

AnomReasonor es un adaptador LoRA desarrollado por Chuangchuang Tan y colaboradores que se presenta junto al articulo ICLR 2026 "Semantic Visual Anomaly Detection and Reasoning in AI-Generated Images". El modelo parte de Qwen2.5-VL-7B-Instruct y se afina para detectar y razonar sobre anomalias semanticas en imagenes generadas por IA: configuraciones de objetos inverosimiles, violaciones de leyes fisicas e incoherencias de sentido comun. La salida sigue el formato (Name, Phenomenon, Reasoning, Severity) del benchmark AnomReason.

El repositorio incluye dos configuraciones del adaptador: Table1_AnomReasonor, entrenada con imagenes generadas por IA y una unica pregunta de deteccion de anomalias, y Table2_AnomReasonor, entrenada con imagenes reales y generadas por IA bajo un protocolo de dos preguntas (si/no sobre generacion por IA y razonamiento de plausibilidad fisica). Tambien se publican las anotaciones de entrenamiento y el codigo de entrenamiento LoRA.

Es relevante porque aborda un problema especifico poco cubierto: la evaluacion de coherencia semantica y fisica en imagenes sinteticas, un caso de uso creciente a medida que proliferan los generadores de imagen. Al ser un adaptador LoRA sobre un modelo base de 7B, el coste de despliegue es reducido, aunque la licencia CC BY-NC 4.0 restringe el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible (el adaptador LoRA se carga sobre un modelo base de 7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC 4.0 (pesos y anotaciones); Apache 2.0 (codigo de entrenamiento); modelo base Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

AnomReasonor no es un modelo entrenado desde cero, sino un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen2.5-VL-7B-Instruct, un modelo vision-language multimodal de 7.000 millones de parametros. La arquitectura subyacente es, por tanto, la del transformer multimodal de Qwen2.5-VL, con un codificador visual y un decodificador de lenguaje. El adaptador anade matrices de bajo rango en las capas del modelo base y se carga mediante PEFT.

El entrenamiento se realiza sobre el benchmark AnomReason, con imagenes generadas por IA y reales, y anotaciones en el formato (Name, Phenomenon, Reasoning, Severity). Se publican dos variantes: Table1_AnomReasonor, con una pregunta unica de deteccion de anomalias sobre imagenes generadas por IA, y Table2_AnomReasonor, con un protocolo de dos preguntas (si/no sobre generacion por IA mas razonamiento de plausibilidad fisica) sobre imagenes reales y generadas. El numero exacto de tokens de entrenamiento, la composicion del dataset y si se emplearon tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de anomalias semanticas en imagenes generadas por IA: configuraciones de objetos inverosimiles, violaciones de leyes fisicas e incoherencias de sentido comun.
- Razonamiento estructurado con salida en formato (Name, Phenomenon, Reasoning, Severity).
- Clasificacion binaria si/no sobre si una imagen es generada por IA (variante Table2).
- Razonamiento de plausibilidad fisica sobre imagenes reales y sinteticas (variante Table2).
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct: comprension visual, generacion de texto, razonamiento multimodal y soporte multilingue (no detallado en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de contenido generado por IA: el modelo puede analizar imagenes sinteticas y emitir un juicio estructurado sobre anomalias semanticas, util para plataformas que necesitan filtrar imagenes fisicamente incoherentes antes de publicarlas.
- Investigacion en deteccion de anomalias visuales: sirve como linea base reproducible para comparar metodos de deteccion de anomalias semanticas en el benchmark AnomReason.
- Evaluacion de generadores de imagen: permite medir la tasa de incoherencias fisicas y de sentido comun de un generador concreto analizando sus salidas con el adaptador Table2.
- Verificacion de autenticidad de imagenes: la variante Table2, entrenada con imagenes reales y generadas, puede usarse para clasificar si una imagen es sintetica y razonar sobre su plausibilidad fisica.
- Control de calidad en pipelines de datos sinteticos: integrado en un pipeline de generacion de imagenes, el modelo puede marcar automaticamente muestras con anomalias semanticas para su revision o descarte.
- Formacion y demostraciones academicas: el formato de salida (Name, Phenomenon, Reasoning, Severity) facilita explicar al usuario por que una imagen se considera anomala, util en entornos docentes o de divulgacion.
- Analisis forense de medios: apoyo a analistas que necesitan una primera evaluacion automatizada de coherencia fisica en imagenes sospechosas de ser generadas por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (arXiv:2510.10231, ICLR 2026) contiene la evaluacion completa, pero los numeros concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct, el requisito es el del modelo base de 7B mas la sobrecarga del adaptador (tipicamente en el rango de 16-24 GB en precision bf16/fp16, aunque no se confirma en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion del modelo base, que no se detalla.
- Opciones de despliegue: carga del adaptador con PEFT sobre Qwen/Qwen2.5-VL-7B-Instruct; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, el modelo se apoya en Qwen2.5-VL-7B-Instruct (7B, licencia Apache 2.0, multimodal), pero no se dispone de cifras comparativas de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AnomReasonor (LoRA sobre Qwen2.5-VL-7B) | No disponible (base 7B) | No disponible | CC BY-NC 4.0 | Hugging Face (tancc/AnomReasonor) |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7B | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| Alternativas de deteccion de anomalias visuales | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: los pesos y las anotaciones solo permiten uso en investigacion no comercial; cualquier uso comercial requiere permiso escrito de los autores.
- El modelo esta especializado en anomalias semanticas en imagenes generadas por IA; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: como modelo de lenguaje multimodal, puede generar razonamientos plausibles pero incorrectos sobre la imagen; no se han publicado tasas de error en la informacion disponible.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue especifico mas alla del modelo base.
- El adaptador depende de la version concreta de Qwen2.5-VL-7B-Instruct y de PEFT; cambios en el modelo base o en la libreria pueden afectar a la reproducibilidad.
- No se detallan sesgos conocidos ni limitaciones de contexto en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tancc/AnomReasonor
- Articulo arXiv: https://arxiv.org/abs/2510.10231
- Pagina ICLR 2026: https://proceedings.iclr.cc/paper_files/paper/2026/hash/b5b4d92374323c53c24bbbc8ee0e715c-Abstract-Conference.html
- Codigo oficial: https://github.com/chuangchuangtan/Semantic-Visual-Anomaly-Detection-and-Reasoning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
