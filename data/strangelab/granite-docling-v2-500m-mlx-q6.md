# strangelab/granite-docling-v2-500m-mlx-q6

## Resumen

Granite Docling V2 500M MLX Q6 es una cuantizacion de 6 bits del modelo multimodal ibm-granite/granite-docling-v2-500m-mlx, publicada por el usuario strangelab. El modelo original lo desarrolla IBM dentro de la familia Granite y esta especializado en conversion de documentos: recibe imagenes de paginas (o paginas de PDF renderizadas) y devuelve texto estructurado en DocLang, el formato intermedio de Docling, que despues se puede exportar a Markdown, tablas y orden de lectura. Resuelve el problema del parsing de documentos complejos en hardware Apple Silicon sin depender de servicios en la nube.

La aportacion concreta de esta ficha es la cuantizacion: pesos mixtos de 6 y 8 bits que ocupan 662,4 MB, un 39,1 por ciento menos que los pesos MLX originales de IBM. El encoder de vision y el router automatico de densidad conservan sus pesos originales. El modelo base tiene 500 millones de parametros y una ventana de contexto que la model card no explicita, aunque los ejemplos usan max_tokens de 16384 para la generacion.

Es relevante ahora porque permite ejecutar parsing de documentos de calidad en portatiles y equipos de sobremesa con Apple Silicon mediante mlx-vlm y Docling, con licencia Apache 2.0 y sin coste por token. La contrapartida documentada por el autor es una perdida clara de columnas en tablas anchas con cabeceras rotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Granite Docling V2 500M), con encoder de vision y router automatico de densidad |
| Parametros totales | 500M (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan max_tokens=16384 en generacion) |
| Tipos de cuantizacion | 6 bits mixto con componentes en 8 bits (encoder de vision y router conservan pesos originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), tamano de repo 0,7 GB, descarga de pesos 662,4 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text de 500 millones de parametros orientado a parsing de documentos. Procesa la imagen de una pagina, la divide en tiles mediante el procesador de imagen y genera una secuencia en DocLang que codifica bloques de texto, tablas y orden de lectura. Incluye un router automatico de densidad (fine_route) que decide el nivel de detalle de procesamiento por pagina, y el ecosistema original contempla un drafter MTP para decodificacion especulativa, que este paquete no incluye.

Esta publicacion no reentrena el modelo: aplica una cuantizacion mixta de 6 y 8 bits sobre los pesos MLX de IBM, manteniendo intactos el encoder de vision y el router de densidad. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La validacion del autor se hizo sobre 16 paginas reservadas de OmniDocBench y una encuesta separada con cabeceras rotadas.

## Capacidades

- Conversion de imagenes de paginas y PDF a texto estructurado en DocLang, exportable a Markdown mediante DocLangDocDeserializer.
- Reconocimiento de tablas, incluida la extraccion de celdas numericas y su colocacion en la estructura.
- Determinacion del orden de lectura de la pagina.
- Procesamiento multimodal image-text-to-text con plantilla de chat propia del modelo.
- Router automatico de densidad para ajustar el coste de procesamiento por pagina.
- Ejecucion local en Apple Silicon mediante mlx-vlm, sin llamadas a API externas.
- Integracion con Docling 2.156.0 como motor VLM (MlxVlmEngineOptions) con el preset granite_docling_v2_500m.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso general.

## Casos de uso

- Digitalizacion de facturas y albaranes en un flujo local: renderizar cada pagina a imagen, pasar el modelo y exportar el DocLang a Markdown para extraer lineas de detalle con posterioridad. El ejemplo de la model card usa precisamente una factura de compras (procurement bill) procesada pagina a pagina.
- Extraccion de tablas numericas de informes financieros: el autor verifica la retencion de las 666 celdas numericas que el checkpoint original colocaba correctamente en 16 paginas de OmniDocBench, lo que lo hace adecuado para tablas de densidad media.
- Construccion de pipelines de ingesta documental con Docling: usar el preset granite_docling_v2_500m con engine MlxVlmEngineOptions para convertir lotes de PDF en un Mac, con page_range para procesar solo las paginas necesarias.
- Archivado y busqueda sobre corpus de PDF escaneados: convertir a Markdown estructurado y despues indexar el texto resultante en un motor de busqueda o base vectorial.
- Prototipado y evaluacion de modelos de parsing en portatil: los 662,4 MB de pesos permiten iterar sobre prompts y configuracion sin GPU dedicada ni cuota de nube.
- Preprocesado de documentacion tecnica para RAG: extraer secciones y tablas con orden de lectura correcto antes de trocear el texto para un sistema de recuperacion.
- Verificacion de calidad en CI: comparar la salida DocLang de una version frente a otra sobre un conjunto fijo de paginas, dado que el modelo es determinista con temperature=0.0.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente), sobre 16 paginas reservadas de OmniDocBench y una encuesta separada con cabeceras rotadas:

| Metrica | IBM 500M MLX (stock) | Compact Q6 |
|---|---|---|
| Celdas numericas correctas retenidas (de 666) | 666 | 666 |
| Columnas devueltas en encuesta con cabeceras rotadas | 39 | 9 |
| Reduccion de descarga frente a IBM MLX | referencia | 39,1 % |
| Descarga de pesos (MB) | no disponible | 662,4 |

El autor indica ademas que ambos checkpoints produjeron DocLang valido y coincidieron en el numero de tablas anotadas, y que no se invirtio ninguno de los 198 pares vecinos anotados que se evaluaron. No hay resultados publicados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: no disponible de forma oficial; la descarga de pesos es de 662,4 MB, por lo que el modelo completo cabe holgadamente en la memoria unificada de cualquier Mac moderno.
- GPU recomendadas: el modelo es especifico para Apple Silicon (MLX); no se documenta soporte para CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas por la dependencia de MLX.
- Opciones de despliegue: mlx-vlm 0.8.1 o superior, Docling 2.156.0 con el motor MLX, y descarga via hf download con revision fijada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/granite-docling-v2-500m-mlx-q6 | 500M (no verificado) | no disponible | Parsing documental cuantizado 6 bits para Apple Silicon | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-docling-v2-500m-mlx | 500M | no disponible | Parsing documental original en MLX | Apache 2.0 | Hugging Face, MLX |
| Modelos de parsing documental de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el checkpoint original de IBM: misma arquitectura y licencia, pero este paquete ocupa un 39,1 por ciento menos y pierde rendimiento en tablas anchas con cabeceras rotadas (9 columnas frente a 39 en la encuesta del autor). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tablas anchas con cabeceras rotadas: el autor recomienda explicitamente usar el checkpoint original de IBM para este tipo de layout, ya que el compacto devolvio 9 columnas frente a 39 del stock en la encuesta reportada.
- El drafter MTP para decodificacion especulativa no esta incluido en el paquete; hay que desactivarlo en la configuracion de Docling.
- Los benchmarks son mediciones del propio autor, marcadas como no verificadas, sobre un conjunto reducido de 16 paginas; no deben extrapolarse sin validacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de documentos, puede producir texto o celdas plausibles pero incorrectas, por lo que conviene validar la salida en flujos criticos.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue sin evaluacion previa.
- La cuantizacion a 6 bits puede degradar casos limite no cubiertos por la evaluacion del autor.
- Dependencia de hardware Apple Silicon y de versiones concretas de mlx-vlm y Docling; el ejemplo esta verificado con mlx-vlm 0.8.1 y Docling 2.156.0.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6/blob/7999d148b7b156dd1f53ab6820d9c05697be26cf/README.md
- Datos de benchmark y configuracion de test: https://huggingface.co/strangelab/granite-docling-v2-500m-mlx-q6/blob/main/benchmark.json
- PDF de ejemplo (factura de compras): https://kudos.dfo.no/dokument/c4bd8fc0-88c7-4cbc-8323-a29a4bd49f07/filer/48fbc753-7593-44e9-a84b-e8139a3aa6f6.pdf
