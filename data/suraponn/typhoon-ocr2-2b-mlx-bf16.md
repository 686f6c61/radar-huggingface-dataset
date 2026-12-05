# Suraponn/typhoon-ocr2-2b-MLX-bf16

## Resumen

Typhoon OCR V2 2B MLX bf16 es la conversion a formato MLX del modelo Typhoon OCR V2 2B, un parser de documentos disenado especificamente para tailandes e ingles desarrollado originalmente por SCB 10X (Typhoon AI). Esta version, publicada por el usuario Suraponn, convierte los pesos originales a bfloat16 sin cuantizacion para su ejecucion en el framework MLX de Apple, manteniendo la practica totalidad de la precision del modelo original (78,9 frente a 79,8 en MDPBench).

El modelo resuelve una tarea concreta y bien delimitada: dada una imagen de pagina (PDF renderizado o fotografia), devuelve los elementos de maquetacion en orden de lectura, cada uno con su categoria, bounding box y contenido textual. Las tablas se emiten como HTML, las formulas como LaTeX y el texto general como Markdown. Ademas responde preguntas sobre el documento y extrae informacion estructurada en JSON.

Con 2.213.241.664 parametros y una licencia Apache 2.0 sobre pesos, es una opcion ligera para pipelines de digitalizacion documental en entornos macOS con Apple Silicon. Su relevancia actual radica en la escasez de modelos OCR de calidad para tailandes, un idioma con recursos limitados en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`), transformer multimodal vision-lenguaje |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `--max-tokens 16384` de salida) |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; existen variantes 8-bit affine (group size 64) y 4-bit affine (group size 64) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 (sujeta a OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX), tamano del repo 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-lenguaje construido sobre la arquitectura Qwen3.5, con un encoder de vision que procesa la imagen de pagina y un decoder de lenguaje que genera la representacion estructurada en JSON. El pipeline es `image-text-to-text` y la inferencia se realiza mediante `mlx-vlm`, que gestiona el preprocesado de imagen, el chat template y la generacion.

Los detalles completos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) se recogen en la model card del modelo base y en el informe tecnico arXiv:2611.27494, no en esta conversion. Lo que si documenta esta ficha es el proceso de conversion: pesos originales bf16 pasados a MLX sin cuantizacion, con evaluacion sobre MDPBench (320 paginas tailandesas e inglesas, digitales y fotografiadas) usando `mlx_vlm.server` con decodificacion greedy, thinking desactivado e imagenes de hasta 16,7 MP. Una innovacion practica destacable es el soporte de resoluciones de entrada muy altas (hasta 16,7 MP mediante `--max-pixels 16777216`), necesario para leer texto pequeno, especialmente en tailandes.

## Capacidades

- Parsing de maquetacion de pagina completa: devuelve elementos en orden de lectura con categorias predefinidas (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer).
- Extraccion de bounding boxes en formato `[x1, y1, x2, y2]` para cada elemento.
- Conversion de tablas a HTML y de formulas a LaTeX; el resto de texto en Markdown.
- Respuesta a preguntas sobre el contenido de un documento.
- Extraccion de informacion clave en formato JSON estructurado.
- Soporte bilingue tailandes-ingles en la misma pagina.
- Procesamiento de imagenes de hasta 16,7 MP para texto de cuerpo pequeno.
- No dispone de tool calling ni de modo thinking recomendado (la model card indica mantenerlo desactivado).

## Casos de uso

- Digitalizacion de archivos administrativos tailandeses: el modelo convierte escaneos de formularios y documentos oficiales en Markdown estructurado con bounding boxes, lo que permite indexar el contenido y reconstruir la maquetacion en visores web.
- Extraccion de tablas financieras: al emitir tablas como HTML, se puede integrar en pipelines que parsean estados de cuenta o informes anuales en tailandes e ingles y los cargan en bases de datos relacionales.
- Conversion de papers cientificos a Markdown con LaTeX: las formulas se preservan como LaTeX, lo que facilita la recompilacion o la renderizacion en plataformas tipo arXiv o Jupyter.
- Procesamiento local en Mac con Apple Silicon: al estar en formato MLX, permite ejecutar OCR sin conexion en un portatil, util para despachos legales o medicos con requisitos de confidencialidad.
- Atencion al cliente sobre documentos: la capacidad de responder preguntas sobre una pagina permite construir asistentes que resuelven dudas sobre facturas o contratos adjuntos.
- Enriquecimiento de corpus para entrenamiento: la salida JSON con categorias y coordenadas sirve para generar datasets de layout parsing etiquetados de forma automatica a partir de PDFs tailandeses.
- Digitalizacion de libros y prensa historica: el orden de lectura y la deteccion de figuras y pies de foto permiten reconstruir articulos completos a partir de recortes.

## Benchmarks y rendimiento

Resultados en MDPBench (320 paginas tailandesas e inglesas, digitales y fotografiadas), decodificacion greedy, thinking desactivado, imagenes de hasta 16,7 MP:

| Pesos | Tamano | MDPBench | MDPBench Thai |
|---|---|---|---|
| Originales bf16 (vLLM) | no disponible | 79,8 | 81,3 |
| Este repo (bf16, sin cuantizar) | 4,45 GB | 78,9 | 80,0 |
| MLX 8-bit affine (group size 64) | 2,68 GB | 79,3 | 80,6 |
| MLX 4-bit affine (group size 64) | 1,74 GB | 73,3 | 70,5 |

Las diferencias de pocas decimas entre versiones estan dentro de la variacion entre ejecuciones. Los resultados MLX se obtuvieron sobre la build CUDA de MLX en una NVIDIA H100, no en hardware Apple; los pesos son identicos en Mac pero el autor no ha verificado las salidas en esa plataforma.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5 GB para los pesos bf16, mas memoria para el encoder de vision y las activaciones; con imagenes de 16,7 MP el consumo de activaciones crece de forma significativa.
- GPU recomendadas: H100 o A100 para evaluacion y despliegue en servidor; en el ecosistema MLX el objetivo natural es Apple Silicon (M-series) con memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para bf16; las variantes 8-bit (2,68 GB) y 4-bit (1,74 GB) reducen el requisito, aunque la 4-bit degrada el tailandes unos 10 puntos.
- Opciones de despliegue: `mlx_vlm.server` con endpoint compatible con OpenAI, `mlx-vlm` en Python, y vLLM para los pesos originales. No se documenta soporte de llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench | Licencia | Formato |
|---|---|---|---|---|---|
| Typhoon OCR V2 2B MLX bf16 (este) | 2,2 B | no disponible | 78,9 | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |
| Typhoon OCR V2 2B original | 2,2 B | no disponible | 79,8 | Apache 2.0 + OpenTyphoon T&C | safetensors (vLLM) |
| Typhoon OCR V2 2B MLX 8-bit | 2,2 B | no disponible | 79,3 | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |
| Typhoon OCR V2 2B MLX 4-bit | 2,2 B | no disponible | 73,3 | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |

No se dispone en la informacion proporcionada de comparativas con otros modelos OCR de la misma categoria (por ejemplo, variantes de Qwen-VL o Donut) en MDPBench.

## Limitaciones y advertencias

- El modelo solo soporta tailandes e ingles; no se ha entrenado para otros idiomas y su rendimiento fuera de ese par es previsiblemente pobre.
- Requiere ampliar la imagen para que el lado largo tenga al menos 1.600 pixeles antes de enviarla; con imagenes pequenas la precision cae, especialmente en tailandes.
- El processor config del repo limita las imagenes a 4 MP por defecto; hay que pasar explicitamente `--max-pixels 16777216` para aprovechar la resolucion completa.
- La version 4-bit pierde unos 10 puntos en tailandes (70,5 frente a 80,6 de la 8-bit); el autor recomienda la 8-bit o bf16.
- El modelo fue entrenado con un conjunto fijo de prompts; desviarse del prompt de parsing puede degradar la salida.
- Mantener el modo thinking desactivado; la model card lo indica explicitamente.
- Riesgo de alucinacion en documentos con baja calidad de escaneo, texto manuscrito o layouts atipicos; no se documentan tasas de error especificas.
- La licencia Apache 2.0 de los pesos esta sujeta a los OpenTyphoon Terms and Conditions, que pueden imponer restricciones adicionales al uso comercial; conviene revisarlos antes de desplegar en produccion.
- Los resultados de la evaluacion MLX se obtuvieron en una build CUDA sobre H100, no en hardware Apple; el comportamiento en Mac no esta verificado por el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/Suraponn/typhoon-ocr2-2b-MLX-bf16
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Variante MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-4bit
- Informe tecnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Terminos y condiciones OpenTyphoon: https://opentyphoon.ai/tac
