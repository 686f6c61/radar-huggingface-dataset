# Xylolabs/PaddleOCR-VL-1.8-MLX-8bit

## Resumen
Xylolabs/PaddleOCR-VL-1.8-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo PaddlePaddle/PaddleOCR-VL-1.8, orientada a la inferencia en Apple Silicon mediante la libreria mlx-vlm. El modelo original es un sistema OCR y de parsing de documentos de PaddlePaddle, disenado para extraer texto, tablas y estructura de imagenes de documentos, y esta version cuantizada reduce los pesos a aproximadamente 1,09 GB para facilitar su ejecucion en equipos con memoria unificada limitada.

La relevancia de esta variante radica en que mantiene una fidelidad muy alta respecto a los pesos BF16 originales segun las metricas del autor (KL medio de 0,005431 y top-1 del 94,68% en las pruebas de calibracion), lo que la convierte en una opcion practica para desplegar OCR de calidad en entornos locales de macOS sin GPU dedicada NVIDIA. Se publica bajo licencia Apache 2.0, la misma que el modelo base.

No se dispone de datos sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada; la ficha refleja unicamente los datos disponibles y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PaddlePaddle/PaddleOCR-VL-1.8) |
| Parametros totales | no disponible (el recuento no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX), calibrada para mlx-vlm |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales: tamano del repositorio 1,1 GB (pesos cuantizados de aproximadamente 1,09 GB); libreria mlx; pipeline image-text-to-text; modelo base PaddlePaddle/PaddleOCR-VL-1.8 (revision 7ce6ff8e4aac); creado el 20 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; 54 descargas y 0 likes.

## Arquitectura y entrenamiento
No se ha publicado en la informacion disponible la arquitectura interna del modelo base PaddleOCR-VL-1.8 (tipo de transformer, mecanismo de atencion, composicion del dataset o proceso de entrenamiento). Se sabe que el modelo base es un sistema OCR y de parsing de documentos publicado por PaddlePaddle, y que esta variante es una cuantizacion post-entrenamiento a 8 bits en formato MLX realizada por Xylolabs, calibrada especificamente para mlx-vlm en Apple Silicon.

La cuantizacion se evaluo comparando los pesos cuantizados frente a BF16 en tres conjuntos (WikiText-2, chat y texto reservado, 40x512 cada uno) sobre NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado. Los resultados de fidelidad se muestran en la seccion de benchmarks. No se indica si el modelo base fue entrenado con RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parsing de documentos: extraccion de texto y estructura (la model card lo etiqueta como document-parsing).
- Entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Ejecucion local en Apple Silicon mediante mlx-vlm.
- Generacion conversacional segun la etiqueta conversational de la ficha del Hub.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general fuera de OCR, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Digitalizacion de documentos en macOS: el modelo permite ejecutar OCR localmente en un Mac con mlx-vlm usando los pesos de 1,09 GB, sin enviar imagenes a servicios externos, lo que es adecuado para documentos confidenciales.
- Extraccion de texto de facturas y recibos: al ser un modelo especifico de OCR y parsing de documentos, puede procesar lotes de imagenes de documentos para obtener texto estructurado en un pipeline de automatizacion contable.
- Archivado de documentos escaneados: integracion en un flujo que convierte PDFs escaneados en texto indexable para busqueda, ejecutandose en un equipo de sobremesa con memoria unificada.
- Prototipado de pipelines de vision-lenguaje: al ser compatible con mlx-vlm y usar el mismo prompt de generacion (`--prompt "OCR:"`), sirve para experimentar rapidamente con parsing de documentos en un entorno de desarrollo local.
- Procesamiento por lotes en estaciones de trabajo Apple: el tamano reducido de los pesos permite cargar el modelo en equipos con poca memoria, lo que facilita ejecutar el OCR como paso previo en pipelines de extraccion de datos.
- Verificacion de calidad de escaneos: el modelo puede usarse para comprobar que un documento escaneado produce texto legible antes de enviarlo a un sistema posterior, ejecutando el modelo en local sin coste de API.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion respecto a BF16 (medido en NVIDIA H200, 40x512 por conjunto):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (menos de 4,5 bpw) | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26% |
| MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21% |
| MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, metricas de OCR como exactitud de caracteres o palabras) en la informacion disponible. La model card enlaza a BENCHMARKS.md y accuracy-by-size.csv con comparativas frente a builds publicos de MLX, pero su contenido no se ha proporcionado.

## Requisitos de hardware
- Pesos cuantizados de 1,09 GB; la VRAM real dependera de la longitud del contexto y del tamano de las imagenes procesadas (no disponible).
- Plataforma objetivo: Apple Silicon con memoria unificada, usando mlx-vlm. El modelo se distribuye en formato MLX, por lo que no esta pensado para GPU NVIDIA directa.
- No se indica si cabe en GPU de consumo NVIDIA: el formato MLX no es compatible directamente con CUDA; para esas GPU habria que usar el modelo base PaddlePaddle/PaddleOCR-VL-1.8.
- Despliegue documentado: `pip install -U mlx-vlm` y `python -m mlx_vlm.generate --model Xylolabs/PaddleOCR-VL-1.8-MLX-8bit --image page.png --prompt "OCR:" --max-tokens 1024`.
- No se dispone de datos de latencia ni de throughput para esta variante.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Plataforma | Licencia | Top-1 vs BF16 |
|---|---:|---|---|---|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 4 bits (menos de 4,5 bpw) | Apple Silicon (MLX) | Apache 2.0 | 53,26% |
| Xylolabs MLX 6-bit | 0,90 GB | 6 bits | Apple Silicon (MLX) | Apache 2.0 | 82,21% |
| Xylolabs MLX 8-bit (esta ficha) | 1,09 GB | 8 bits | Apple Silicon (MLX) | Apache 2.0 | 94,68% |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | BF16 | multiplataforma (referencia) | Apache 2.0 | referencia |

Los tres builds de Xylolabs proceden del mismo modelo base y se diferencian en el compromiso entre tamano y fidelidad. No se dispone de comparativas con otros modelos OCR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- No se dispone de informacion sobre sesgos del modelo base ni sobre riesgo de alucinacion en tareas de OCR.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingue.
- No se conoce la longitud de contexto maxima, lo que limita planificar documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar NOTICE para conocer las modificaciones introducidas respecto al modelo base.
- El formato MLX limita el despliegue a Apple Silicon; para GPU NVIDIA u otros entornos debe usarse el modelo base.
- Los resultados de fidelidad se midieron en una GPU NVIDIA H200 sobre PyTorch, no en el dispositivo final Apple Silicon, por lo que el rendimiento real puede variar.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir requisitos de memoria ni tamano real de pesos.
- Es un modelo joven (creado el 20 de diciembre de 2026) con 54 descargas y 0 likes, por lo que cuenta con escasa validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revision del modelo base citada: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Build MLX 4-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Referencia arXiv indicada en las etiquetas: arxiv:2612.04209
- Comparativas y ficheros enlazados en la model card (sin URL directa en la informacion disponible): BENCHMARKS.md, accuracy-by-size.csv, LICENSE, NOTICE
