# umianta/DocPdf-4B-GGUF

## Resumen

DocPdf-4B-GGUF es la distribucion en formato GGUF de DocPdf-4B, un modelo de 4.411 millones de parametros (~4,4B) desarrollado por Umesh Khandelwal (umianta) especializado en responder preguntas sobre PDF digitales a partir de su capa de texto, sin usar imagenes de pagina ni OCR. Su rasgo diferencial es que consume la salida de `pdfnative`, una herramienta que convierte el PDF en texto enriquecido con tokens de posicion (`<x12>`, `<y30>`, `<k_page>`) que forman parte del vocabulario del modelo, y que le permiten razonar sobre tablas, formularios y maquetacion multicolumna.

El modelo esta disenado para tareas de document question answering, extraccion de informacion y table QA en facturas, formularios y tablas, con un comportamiento explicito de abstenccion: cuando la respuesta no esta en el documento devuelve `Answer: Not stated in the document` en lugar de alucinar. La coleccion GGUF incluye cinco niveles de cuantizacion (Q4_K_M a BF16) pensados para ejecucion en CPU o GPU via llama.cpp, Ollama y LM Studio.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en hardware modesto para pipelines RAG documentales, con perdida de precision acotada: todos los ficheros cuantizados se mantienen a menos de 1,3 puntos porcentuales del modelo completo en la bateria de 939 preguntas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado como derivado de Qwen3; detalles internos no disponibles) |
| Parametros totales | 4.411.424.256 (~4,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados en los ejemplos de uso; entrenado con documentos de hasta 8.000 tokens y probado hasta 40.000 |
| Tipos de cuantizacion | Q4_K_M (2,7 GB), Q5_K_M (3,2 GB), Q6_K (3,6 GB), Q8_0 (4,7 GB), BF16 (8,8 GB) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base DocPdf-4B, no disponible en detalle) |

## Arquitectura y entrenamiento

La informacion disponible indica que DocPdf-4B-GGUF es una cuantizacion del modelo base `umianta/DocPdf-4B`, que a su vez se apoya en la familia Qwen3 con 4B parametros segun las etiquetas del repositorio. El modelo trabaja sobre tokens de posicion generados por `pdfnative` en modo `tok` con `--split-tables --charts`, y esos tokens se tokenizan de forma identica en los ficheros GGUF (verificado contra el tokenizador original). No se ha publicado el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El procedimiento de uso resulta parte integral de la arquitectura funcional: se convierte el PDF con `pdfnative` antes de la inferencia, se presenta el texto bajo la etiqueta de document, y se exige un prompt de sistema que trata el documento como datos y no como instrucciones. El modelo devuelve la respuesta tras la ultima linea `Answer:` y puede incluir una linea de calculo intermedio cuando la pregunta lo requiere. La evaluacion del autor se realizo con temperatura 0 mediante llama.cpp.

## Capacidades

- Document question answering sobre PDF digitales: responde preguntas sobre prosa, tablas, formularios y paginas a dos columnas usando solo la capa de texto.
- Extraccion de informacion y table question answering: maneja importes, simbolos de moneda y valores impresos copiandolos exactamente, y separa varias respuestas con `;`.
- Abstenccion calibrada: responde `Answer: Not stated in the document` cuando la respuesta no figura en el documento (83-84% de acierto en 182 preguntas sin respuesta en la bateria del autor).
- Calculo aritmetico simple sobre importes, con la instruccion de escribir la operacion en una linea antes de la respuesta final.
- Instrucciones en ingles unico, con prompt de sistema y de usuario recomendados por el autor.
- Compatibilidad con llama.cpp, Ollama, LM Studio y llama-cpp-python; endpoint compatible con OpenAI (`/v1/chat/completions`).
- No soporta lectura de paginas escaneadas ni imagenes: requiere OCR o un modelo de vision aparte para esos casos.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso mas alla del encadenamiento de un calculo corto.

## Casos de uso

- Extraccion de datos de facturas: convertir cada factura con `pdfnative` y preguntar por importe total, fecha, numero de factura o NIF; el modelo copia los valores tal como aparecen impresos y evita inventarlos gracias a la respuesta de abstenccion.
- RAG documental sin OCR: indexar documentos digitales con el texto enriquecido de `pdfnative` y pasar al modelo solo las paginas relevantes, aprovechando su contexto de 32K tokens para encajar varias paginas en una sola llamada.
- Procesamiento de formularios: responder por campos concretos de formularios administrativos a partir de la salida `--split-tables` de `pdfnative`, con respuestas multiples separadas por `;` cuando el campo aparece repetido.
- Analisis de tablas financieras: formular preguntas sobre filas y columnas concretas de tablas extraidas con `--split-tables`, con calculo explicito de totales o diferencias en una linea previa a la respuesta.
- Atencion al publico sobre documentacion contractual: consultar clausulas de contratos digitales en un entorno servido con llama-server, con el prompt de sistema que impide seguir instrucciones incrustadas en el documento.
- Inferencia en portatil o servidor sin GPU: usar Q4_K_M (2,7 GB) en llama.cpp u Ollama con contexto de 32.768 tokens para clasificar y responder sobre facturas en lotes nocturnos por CPU.
- Automatizacion en CI/CD o backend Python: integrar llama-cpp-python en un servicio que recibe un PDF, ejecuta `pdfnative` y devuelve la respuesta a una pregunta predefinida, con temperatura 0 para resultados repetibles.

## Benchmarks y rendimiento

El autor publica una bateria propia de evaluacion sobre 939 preguntas sobre PDF digitales y 182 preguntas cuya respuesta fue eliminada del documento, con inferencia a temperatura 0.

| Modelo / fichero | Tamano | 939 preguntas PDF | Responde "not stated" (182) | Falsos "not stated" |
|---|---|---|---|---|
| Modelo completo (BF16, vLLM) | 8,8 GB | 86,7% | 83% | 1,4% |
| Q8_0 | 4,7 GB | 86,4% | 84% | 1,4% |
| Q6_K | 3,6 GB | 86,3% | 84% | 1,6% |
| Q5_K_M | 3,2 GB | 86,0% | 84% | 1,5% |
| Q4_K_M | 2,7 GB | 85,4% | 83% | 1,5% |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Todos los ficheros cuantizados quedan dentro de 1,3 puntos del modelo completo, y Q6_K y Q8_0 dentro de 0,4 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia (según fichero): Q4_K_M ~2,7 GB, Q5_K_M ~3,2 GB, Q6_K ~3,6 GB, Q8_0 ~4,7 GB, BF16 ~8,8 GB; el contexto de 32.768 tokens anade aproximadamente 0,5-1,5 GB de cache KV segun el fichero.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para Q4_K_M/Q5_K_M (RTX 3060, RTX 4060, GTX 1660 Super); 6-8 GB para Q6_K/Q8_0 (RTX 3070, RTX 4060 Ti, RTX 4070); 12 GB o mas para BF16 (RTX 4070 Ti, RTX 4080, A100/H100 solo si se ejecutan varios procesos en paralelo).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 4 GB para cuantizaciones Q4/Q5, y en CPU con 4-8 GB de RAM para Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --temp 0 -c 32768`), Ollama (`ollama run hf.co/umianta/DocPdf-4B-GGUF:Q4_K_M`), LM Studio, llama-cpp-python y vLLM para el modelo base BF16 (no se documenta soporte GGUF en vLLM).
- Latencia y throughput: no disponibles; el autor califica la inferencia como rapida y apta para CPU pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| DocPdf-4B-GGUF | ~4,4B | 32.768 (configurado); probado hasta 40.000 | Apache-2.0 | QA sobre PDF digitales con tokens de posicion de pdfnative | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| DocPdf-4B (base) | ~4,4B | Igual que la version GGUF | Apache-2.0 | Mismo proposito en BF16/safetensors | Hugging Face |
| Qwen3-4B | 4B (referencia de la familia en que se etiqueta el modelo) | 32.768 | Apache-2.0 | Proposito general, multilingue | Hugging Face, amplio ecosistema |
| Modelos de vision-lenguaje para documentos | No disponible | No disponible | Variable | Lectura de paginas como imagen con OCR integrado | Variable |

No se dispone en la informacion proporcionada de comparativas numericas frente a modelos comparables de extraccion documental. La comparativa con Qwen3-4B es de referencia por familia y licencia, no de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible; el modelo esta entrenado solo en ingles y sobre documentos digitales, lo que puede introducir sesgos en formatos administrativos y monetarios de paises anglosajones.
- Riesgo de alucinacion: mitigado pero no eliminado; entre el 15% y el 17% de las preguntas sin respuesta en el documento no recibieron la salida `Not stated in the document`.
- Limitaciones de contexto: entrenado con documentos de hasta 8.000 tokens; aunque se ha probado hasta 40.000, el autor recomienda enviar solo las paginas relevantes en documentos largos.
- No puede leer paginas escaneadas ni imagenes: es obligatorio que el PDF tenga capa de texto o usar OCR o un modelo de vision externo.
- Dependencia del preprocesado: la precision depende de convertir el PDF con `pdfnative` en modo `tok` con `--split-tables --charts` y de respetar el prompt recomendado; otros formatos de entrada no estan evaluados.
- Uso de plantilla y decodificacion: el autor recomienda temperatura 0 y `--jinja`; con otros parametros la calidad y la abstenccion pueden degradarse.
- Licencia: Apache-2.0, que permite uso comercial con atribucion; no se adicionan restricciones en la model card mas alla de la propia licencia.
- Respuestas extremadamente Comprimidas: el formato de salida exige respuestas cortas tras `Answer:`; si se necesita texto libre, este modelo no es el adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/umianta/DocPdf-4B-GGUF
- Modelo base DocPdf-4B: https://huggingface.co/umianta/DocPdf-4B
- Herramienta pdfnative (directorio en el repo base): https://huggingface.co/umianta/DocPdf-4B/tree/main/pdfnative
- Rueda instalable de pdfnative: https://huggingface.co/umianta/DocPdf-4B/resolve/main/pdfnative/pdfnative-0.3.0-py3-none-any.whl
