# saikchan/surya-mon-ocr

## Resumen

Surya Mon OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto impreso en idioma mon (mnw), una lengua de la familia austroasiática hablada en Birmania. Lo desarrolla el usuario de Hugging Face saikchan como un fine-tune de Surya OCR 2.5 de Datalab, orientado a transcribir imagenes recortadas de una linea o un parrafo a texto estructurado en HTML. El modelo esta construido sobre una arquitectura de tipo qwen3_5 para image-text-to-text con 689 millones de parametros totales segun los metadatos del Hub, y su tamano de repositorio es de 2,8 GB.

El modelo resuelve un problema especifico: la mayoria de los sistemas OCR comerciales y open source tienen una cobertura limitada de la escritura birmana-mon, de modo que este fine-tune ofrece una alternativa dedicada con una precision reportada del 97,5% de caracteres correctos sobre 24 recortes reales (1.287 caracteres) no usados en entrenamiento. Es relevante como ejemplo de especializacion rapida mediante LoRA sobre un modelo OCR base, con un conjunto de entrenamiento reducido (80.000 imagenes de linea renderizadas y 10.000 de parrafo) y datos textuales procedentes de Wikipedia en mon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | image-text-to-text basada en qwen3_5 (modelo base: datalab-to/surya-ocr-2.5) |
| Parametros totales | 689.356.864 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mnw (mon) |
| Licencia | openrail (Modified AI Pubs OpenRAIL-M, heredada de Surya OCR 2.5) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2.5 de Datalab y se adapta mediante LoRA con r=32 y alpha=64 aplicado tanto al modelo de lenguaje como al codificador de vision, posteriormente fusionado en los pesos finales. La arquitectura subyacente es de tipo qwen3_5 para tareas image-text-to-text, con decodificacion autoregresiva: la imagen entra al codificador de vision, se convierte en tokens visuales y el modelo de lenguaje genera la transcripcion en formato HTML. El prompt fijo utilizado es `OCR this block image to HTML.` con decodificacion greedy (`do_sample=False`) y un redimensionado especifico de imagen (`fitted_size`) definido en el script `mon_ocr.py`.

El entrenamiento se realizo en dos fases: primero con 80.000 imagenes de linea renderizadas, y despues con 10.000 imagenes de parrafo mezcladas con lineas. Las imagenes sinteticas se generaron con 12 fuentes compatibles con mon e incluyeron efectos de escaneo, desvanecimiento, desenfoque y estiramiento. El texto provino de un pequeno corpus en mon y de la Wikipedia en mon (`wikimedia/wikipedia`, `20231101.mnw`, CC BY-SA), normalizando la letra `င` como `ၚ`. La model card indica que se requiere `transformers==5.17.0`, ya que la version 5.18 y posteriores cargan el tokenizer de forma incorrecta. Opcionalmente se instala `flash-linear-attention` para acelerar la inferencia en GPU NVIDIA.

## Capacidades

- OCR de texto impreso en mon (mnw) sobre imagenes recortadas de una linea o de un parrafo.
- Salida en formato HTML con etiquetas de parrafo (`<p>…</p>`), que el script elimina para devolver texto plano.
- Deteccion y transcripcion automatica de dispositivo en el script incluido (CUDA, MPS de Apple Silicon o CPU).
- Procesado por lotes mediante CLI, con salida opcional en JSONL (`--json`).
- Uso programatico desde Python a traves de la clase `MonOCR` con el metodo `read()`, que acepta rutas de archivo o imagenes PIL.
- Entrada de texto y salida estructurada dentro de un pipeline de conversacion (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Unicamente un idioma entrenado: mon. No hay soporte explicito de otros idiomas, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Digitalizacion de libros y publicaciones historicas en mon: dividir cada pagina en lineas o parrafos recortados y pasar cada recorte por el modelo para obtener texto plano, con una precision reportada del 97,5% en recortes reales.
- Construccion de corpus lingueisticos para investigacion sobre la lengua mon: el modelo facilita la transcripcion masiva de material impreso para estudios de linguistica, lexicografia y linguistica computacional de lenguas minoritarias.
- Preservacion digital de patrimonio documental en Birmania: bibliotecas y archivos pueden incorporar este modelo a flujos de digitalizacion semi-automaticos, reduciendo el coste frente a la transcripcion manual de documentos impresos.
- Generacion de texto para Wikipedia y proyectos Wikimedia en mon: transcribir fuentes impresas para ampliar la cobertura de la enciclopedia en linea, alineado con el origen del dataset de entrenamiento (Wikipedia en mon bajo CC BY-SA).
- OCR de articulos de prensa escaneados en mon: procesar columnas recortadas de periodicos impresos y obtener texto editable para archivo y busqueda con motores de texto completo.
- Integracion en pipelines de digitalizacion documental internos mediante el script `mon_ocr.py` con salida JSONL, para su posterior carga en bases de datos o sistemas de gestion documental.
- Extraccion de pasajes concretos de libros academicos o legales escaneados: recortar el fragmento relevante y obtener una transcripcion revisable por un humano antes de su uso.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision de caracteres, 1 − CER, con comillas curvas y rectas tratadas como equivalentes):

| Prueba | Precision de caracteres |
|---|---|
| 24 recortes reales no usados en entrenamiento (1.287 caracteres) | 97,5% |
| 300 imagenes de linea renderizadas (checkpoint de etapa de linea) | 99,0% |
| 100 imagenes de parrafo renderizadas | 97,1% |

No se han publicado resultados comparativos con otros modelos OCR en la informacion disponible. El autor advierte que el conjunto de prueba real es pequeno (24 imagenes, 1.287 caracteres), por lo que la precision puede variar en otros materiales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 689 millones de parametros y un tamano de descarga de aproximadamente 1,4 GB en el primer uso, la inferencia cabe ampliamente en GPUs consumer de 8 GB o incluso 4 GB en cuantizacion inferior.
- GPU recomendadas: NVIDIA con CUDA (el autor menciona la instalacion opcional de `flash-linear-attention` para acelerar en GPU NVIDIA); el script selecciona automaticamente CUDA, MPS (Apple Silicon) o CPU.
- Cabe en GPU consumer: si, segun el tamano del modelo y la descarga indicada de 1,4 GB; la model card no especifica un modelo de GPU concreto.
- Opciones de despliegue: inferencia mediante `transformers==5.17.0` y el script `mon_ocr.py` del repositorio; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, aunque los metadatos indican compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saikchan/surya-mon-ocr | 689.356.864 | no disponible | 97,5% precision de caracteres (24 recortes reales) | openrail (Modified AI Pubs OpenRAIL-M) | Hugging Face, repo propio |
| datalab-to/surya-ocr-2.5 | no disponible | no disponible | no disponible | openrail / AI Pubs OpenRAIL-M | Hugging Face (modelo base) |
| Otros modelos OCR para escritura birmana-mon | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es la relacion de parentesco con Surya OCR 2.5, del que este modelo es un fine-tune. No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria y tarea.

## Limitaciones y advertencias

- Restriccion de dominio: el modelo solo esta entrenado y probado para una linea o un parrafo de texto impreso en mon. No se ha entrenado ni probado con paginas completas, tablas, layout de documento ni escritura manuscrita.
- Confusion de letras visualmente parecidas: la model card cita explicitamente los pares `ဝ်`/`ၚ်`, `ဒ`/`ဖ` y `ွ`/`္ပ` como casos de error frecuente.
- Debilidad con titulos decorativos en negrita y texto desvanecido, que son los casos con peor precision segun el autor.
- Riesgo de bucles de repeticion en caracteres raros; si ocurre, el autor recomienda recortar la imagen por lineas y reintentar.
- Convenciones de normalizacion que pueden no coincidir con otros sistemas: la letra `င` se emite como `ၚ`, se usa `ဝ` entre letras y `၀` entre digitos, y los saltos de linea del parrafo se sustituyen por espacios.
- Requisito estricto de version: con `transformers` 5.18 o superior el tokenizer se carga incorrectamente y el texto resultante se corrompe; es necesario fijar `transformers==5.17.0`.
- Conjunto de evaluacion real muy pequeno (24 imagenes, 1.287 caracteres), por lo que la precision puede degradarse en materiales diferentes a los probados.
- Licencia restrictiva: se hereda la Modified AI Pubs OpenRAIL-M de Surya OCR 2.5; uso gratuito para investigacion, uso personal y organizaciones con ingresos o financiacion inferiores a 5 millones de dolares, con prohibicion de uso en servicios que compitan con Datalab. Revisar el archivo `LICENSE` y el Anexo A antes de uso comercial.
- El modelo no cuenta con el respaldo de Datalab, segun la propia model card.
- Sesgos: no se dispone de informacion sobre sesgos especificos en la informacion proporcionada; el modelo no ha sido evaluado en la tarea de razonamiento ni en generacion de texto libre, sino solo en transcripcion OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikchan/surya-mon-ocr
- Modelo base Surya OCR 2.5: https://huggingface.co/datalab-to/surya-ocr-2.5
- Codigo de entrenamiento: https://github.com/NaiSaikChan/mon-ocr
- Dataset de texto empleado: https://huggingface.co/datasets/wikimedia/wikipedia (config `20231101.mnw`)
- Licencia del modelo: archivo `LICENSE` en el repositorio de Hugging Face
