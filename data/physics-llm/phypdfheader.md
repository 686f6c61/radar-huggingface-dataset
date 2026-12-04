# Physics-LLM/PhyPDFHeader

## Resumen

PhyPDFHeader es un modelo de etiquetado de secuencias basado en campos condicionales aleatorios (CRF) lineales, implementado con Wapiti 1.5.0, cuyo objetivo es extraer los metadatos de cabecera de articulos cientificos del ambito de la fisica: titulo, autores, afiliaciones, direcciones, correo electronico, palabras clave, resumen, notas de envio, numeros de publicacion, fechas y nombres de colaboracion. Lo desarrolla el colectivo Physics-LLM y se distribuye bajo licencia Apache-2.0. No es un modelo neuronal ni un transformer: es un etiquetador CRF entrenado desde cero, disenado para integrarse en la cadena de procesamiento de GROBID, la herramienta de referencia para la extraccion estructurada de PDF academicos.

El modelo resuelve un problema muy concreto: GROBID 0.9.1, pese a ser el estandar de facto en extraccion de metadatos de PDF cientificos, rinde peor en documentos de fisica que en otras disciplinas, por diferencias de maquetacion y vocabulario. PhyPDFHeader se entrena especificamente con documentos de fisica y reporta una mejora sustancial en la tarea de cabecera: F1 micro a nivel de token de 94,8 frente a 88,1 del modelo de cabecera de GROBID 0.9.1 en el mismo pipeline. Es relevante para quien construye pipelines de indexacion, repositorios institucionales o bases de datos bibliograficas de fisica y necesita mejorar la calidad de los metadatos sin cambiar de arquitectura de extraccion.

El repositorio es de tamano practicamente nulo (0,0 GB) y el artefacto es un unico fichero de texto plano, `header.wapiti`, que contiene vocabulario extraido de los documentos de entrenamiento. No hay pesos en safetensors ni GGUF, ni pipeline declarado en Hugging Face, ni descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF lineal (campos condicionales aleatorios) implementado con Wapiti 1.5.0 |
| Parametros totales | no disponible (modelo de rasgos, no de pesos neuronales; el fichero es texto plano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la secuencia de rasgos de cabecera que genere GROBID) |
| Tipos de cuantizacion | no aplica (no hay pesos en coma flotante que cuantizar) |
| Idiomas soportados | no disponible (entrenado sobre corpus de GROBID y documentos de fisica; el idioma no se declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | fichero Wapiti de texto plano (`header.wapiti`) |

## Arquitectura y entrenamiento

PhyPDFHeader es un CRF lineal entrenado con Wapiti 1.5.0 mediante el optimizador L-BFGS durante 1.500 iteraciones. El modelo consume los vectores de rasgos de cabecera que construye GROBID a partir de la salida de `pdfalto`, y predice una etiqueta por token entre 11 clases (titulo, autor, afiliacion, direccion, correo electronico, palabra clave, resumen, nota de envio, numero de publicacion, fecha y nombre de colaboracion); todo lo demas se colapsa a la clase `other`. No se inicializa a partir de los pesos de GROBID: se entrena desde cero.

El corpus de entrenamiento consta de 1.259 secuencias. Por un lado, el corpus de cabecera de GROBID 0.9.1 (847 documentos, parte reservada para validacion o eliminada por duplicados), cuyas anotaciones estan bajo CC-BY 4.0 segun declara GROBID. Por otro, 562 documentos de fisica (506 para ajuste y 56 para validacion) etiquetados por modelos de lenguaje grandes (anotadores Claude Sonnet y Opus, con un juez Fable) y **no revisados por humanos**. Las etiquetas del corpus de GROBID fuera de las 11 clases objetivo se colapsaron a `other`. Esta dependencia de etiquetas generadas por modelos es una decision de diseno relevante: abarata la anotacion, pero introduce el sesgo del anotador en los datos.

## Capacidades

- Etiquetado token a token de la cabecera de articulos de fisica en 11 clases mas `other`.
- Extraccion de titulo, autores, afiliaciones, direcciones, correo electronico, palabras clave, resumen, notas de envio, numeros de publicacion, fechas y nombres de colaboracion.
- Integracion con el pipeline de GROBID: lee sus vectores de rasgos de cabecera generados desde `pdfalto`.
- Requiere el modelo de segmentacion de GROBID para localizar la zona de cabecera (repositorio `grobid-0.9.1-wapiti-mirror`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un etiquetador de secuencias, no un modelo generativo.
- Capacidad multilingue: no declarada; el rendimiento fuera del dominio de fisica y de los idiomas presentes en el corpus no esta caracterizado.

## Casos de uso

- Indexacion de repositorios institucionales de fisica: sustituir el modelo de cabecera de GROBID 0.9.1 por PhyPDFHeader en el pipeline existente para mejorar la extraccion de titulo, autores y afiliaciones en articulos de fisica, donde el modelo base rinde peor.
- Construccion de bases de datos bibliograficas: alimentar un registro estructurado (autores, afiliacion, fecha, numero de publicacion, colaboracion) a partir de PDFs de preprints y articulos de fisica, con la ventaja de que el modelo ya distingue colaboraciones cientificas, un campo poco cubierto por extractores genericos.
- Enriquecimiento de metadatos en agregadores academicos: procesar lotes de PDFs de fisica para completar registros incompletos (por ejemplo, correos electronicos de autor de correspondencia o notas de envio) antes de la revision editorial.
- Deteccion de duplicados y deduplicacion de registros: la extraccion fiable de titulo, autores y numero de publicacion permite comparar registros entre fuentes (arXiv, revistas, repositorios) con menos errores de emparejamiento.
- Analisis bibliometrico de colaboraciones: al etiquetar explicitamente el nombre de la colaboracion (por ejemplo, grandes experimentos de fisica de particulas), se pueden agregar publicaciones por colaboracion sin post-procesado manual.
- Preprocesado para pipelines de mineria de texto cientifico: separar la cabecera del cuerpo del articulo antes de aplicar modelos de lenguaje o busqueda semantica, reduciendo ruido en los fragmentos indexados.
- Migracion de corpus historicos: reprocesar colecciones de PDFs de fisica ya digitalizadas con un modelo afinado al dominio, sin necesidad de reanotar manualmente.

## Benchmarks y rendimiento

Holdout congelado de 179 documentos de fisica, F1 micro a nivel de token sobre las 11 etiquetas, con intervalos de confianza bootstrap del 95 %:

| Modelo | F1 |
|---|---|
| PhyPDFHeader | 94,8 [93,0; 96,2] |
| GROBID 0.9.1, modelo de cabecera, mismo pipeline | 88,1 [84,7; 90,8] |

Advertencia del propio autor: las etiquetas de referencia del holdout son consenso de modelos, no verificadas por humanos, y favorecen a los modelos entrenados con etiquetas producidas de la misma forma. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no aplica; es un CRF de texto plano que se ejecuta en CPU. El consumo de memoria es el del proceso de GROBID y `pdfalto`, no el de una GPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en cualquier maquina capaz de ejecutar GROBID; el cuello de botella es el parseo de PDF con `pdfalto`, no el modelo.
- Opciones de despliegue: dentro del pipeline de GROBID (Wapiti como motor de CRF), sustituyendo el fichero de modelo de cabecera. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del tamano del PDF y del hardware que ejecute GROBID y `pdfalto`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | F1 cabecera (fisica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyPDFHeader | CRF lineal (Wapiti) | no disponible | 94,8 | Apache-2.0 | Hugging Face, fichero `header.wapiti` |
| GROBID 0.9.1 (modelo de cabecera) | CRF lineal | no disponible | 88,1 | Apache-2.0 | GitHub de GROBID y espejo `grobid-0.9.1-wapiti-mirror` |
| Extractores basados en LLM (p. ej. modelos generativos con salida JSON) | Transformer generativo | miles de tokens | no disponible | variable | variable |

La comparacion principal es contra GROBID 0.9.1, del que este modelo hereda el diseno de rasgos y parte del corpus. Frente a extractores generativos, PhyPDFHeader es mucho mas ligero y determinista, pero no ofrece razonamiento ni generalizacion fuera del esquema de etiquetas fijo.

## Limitaciones y advertencias

- Las etiquetas del corpus de fisica fueron generadas por modelos de lenguaje y no fueron revisadas por humanos; el modelo hereda los sesgos y errores de esos anotadores.
- Las etiquetas de referencia del holdout tambien son consenso de modelos, lo que puede inflar la ventaja reportada frente a GROBID.
- El fichero de modelo es texto plano y contiene palabras de los documentos de entrenamiento, incluidos nombres de autores; conviene tratarlo con cautela si se comparte o se publica.
- Solo cubre el esquema de 11 etiquetas mas `other`; cualquier campo fuera de ese conjunto se pierde como `other`.
- Depende de GROBID y `pdfalto`: no es autonomo y requiere el modelo de segmentacion para localizar la cabecera.
- No hay datos sobre rendimiento fuera de fisica, en otros idiomas o en maquetaciones atipicas; el riesgo de degradacion en dominios distintos no esta cuantificado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede asignar etiquetas incorrectas a tokens ambiguos (por ejemplo, afiliacion frente a direccion).
- Licencia Apache-2.0 permite uso comercial; el corpus de GROBID subyacente se declara CC-BY 4.0, lo que conviene verificar si se redistribuyen datos derivados.
- Sin descargas ni validacion de la comunidad en el momento de la ficha; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physics-LLM/PhyPDFHeader
- Repositorio espejo de GROBID 0.9.1 con Wapiti: https://huggingface.co/grobid-0.9.1-wapiti-mirror (referenciado en la model card)
- GROBID (GitHub): https://github.com/grobidOrg/grobid
- Wapiti (CNRS): no disponible enlace directo en la informacion proporcionada
