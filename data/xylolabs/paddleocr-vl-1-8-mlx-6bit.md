# Xylolabs/PaddleOCR-VL-1.8-MLX-6bit

## Resumen

PaddleOCR-VL-1.8-MLX-6bit es una cuantizacion en 6 bits del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicada por Xylolabs en formato MLX y calibrada para `mlx-vlm` en Apple Silicon. El modelo original es un sistema OCR y de analisis de documentos de tipo image-text-to-text: recibe una imagen (pagina escaneada, captura, documento) y devuelve texto o estructura de documento. Esta version reduce los pesos a 0,90 GB en safetensors, con una perdida media de divergencia KL de 0,060 frente al modelo BF16 de referencia y un 82,21 % de acuerdo Top-1.

El interes practico de esta variante es que permite ejecutar un pipeline de OCR y parsing de documentos integramente en local sobre Macs con Apple Silicon, sin GPU NVIDIA y con menos de 1 GB de pesos. La model card incluye una metodologia de evaluacion sobre WikiText-2, chat y texto retenido, y compara la cuantizacion de 6 bits con las variantes de 4 y 8 bits del mismo autor.

Los datos de arquitectura, longitud de contexto y entrenamiento del modelo base no estan detallados en la informacion disponible; la model card es fundamentalmente una ficha de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo image-text-to-text; familia PaddleOCR-VL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), calibrada para `mlx-vlm` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 0,90 GB |

## Arquitectura y entrenamiento

No se describen en la informacion disponible los detalles de arquitectura del modelo base PaddleOCR-VL-1.8 (tipo de backbone, componente de vision, mecanismo de atencion ni numero de capas). La unica indicacion es que el pipeline es `image-text-to-text`, es decir, un modelo multimodal que condiciona la generacion de texto a una imagen de entrada, con etiquetas de razonamiento mencionadas solo de forma generica en el ecosistema PaddleOCR y sin datos especificos en esta ficha.

Respecto al proceso de cuantizacion, Xylolabs indica que los pesos de 6 bits se calibraron para `mlx-vlm` sobre Apple Silicon y que la evaluacion de precision se midio en una NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, comparando contra BF16 sobre tres conjuntos de 40 secuencias de 512 tokens: WikiText-2, chat y texto retenido. La divergencia KL media obtenida es 0,060223 (0,025840 en WikiText-2, 0,111693 en chat y 0,043137 en texto retenido), con un 82,21 % de acuerdo Top-1. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de paginas y documentos.
- Parsing de documentos: extraccion de texto y conversion imagen-texto en el pipeline `image-text-to-text`.
- Generacion de texto condicionada a imagen, con modo conversacional segun las etiquetas del repositorio.
- Ejecucion local en Apple Silicon mediante `mlx-vlm`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades multilingues explicitas ni el conjunto de idiomas soportados.

## Casos de uso

- Digitalizacion de archivo administrativo en Mac: procesar lotes de PDF escaneados y paginas sueltas con `mlx-vlm` en un equipo Apple Silicon, manteniendo los documentos en local sin subirlos a servicios externos.
- Extraccion de texto de facturas y albaranes en entornos de oficina: el modelo recibe la imagen de la pagina y devuelve el texto, util para alimentar un flujo posterior de parseo de campos.
- OCR de apoyo para equipos de investigacion: transcribir articulos, notas manuscritas en imagen o capturas de pantalla en un portatil con memoria unificada, dado el bajo tamano del modelo (0,90 GB).
- Prototipado rapido de pipelines de document AI: al ser una cuantizacion de 6 bits con < 1 GB de pesos, permite iterar sobre prompts y preprocesado en local antes de desplegar en infraestructura con GPU.
- Procesamiento de documentos confidenciales con requisito de residencia de datos: todo el calculo ocurre en el dispositivo, sin salida a red, lo que encaja en entornos con restricciones de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` para comparar 4, 6 y 8 bits en funcion del presupuesto de memoria de la maquina.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, OCRBench u otros). Los unicos datos numericos disponibles son metricas de fidelidad de la cuantizacion frente al modelo BF16.

| Variante | Tamano | WikiText-2 KL | Chat KL | Retenido KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (< 4,5 bpw) | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

Las mediciones se realizaron en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) contra BF16, con 40 secuencias de 512 tokens por conjunto. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos: 0,90 GB en safetensors con cuantizacion de 6 bits; el repositorio completo ocupa 0,9 GB.
- VRAM/RAM unificada estimada para inferencia: aproximadamente 1-1,5 GB, incluyendo pesos, activaciones y cache del modelo de vision; no disponible como cifra medida por el autor.
- Hardware objetivo: Apple Silicon (serie M) mediante `mlx-vlm`; el autor no publica cifras de latencia ni throughput en Mac.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; no hay soporte documentado de CUDA, llama.cpp, Ollama, vLLM ni TGI para esta variante concreta.
- Instalacion: `pip install -U mlx-vlm` y ejecucion con `python -m mlx_vlm.generate --model Xylolabs/PaddleOCR-VL-1.8-MLX-6bit --image page.png --prompt "OCR:" --max-tokens 1024`.
- Para entornos con mas presupuesto de memoria existen las variantes de 8 bits (1,09 GB) y de 4 bits (0,70 GB) publicadas por el mismo autor.
- Los requisitos de la variante de referencia BF16 no estan disponibles en esta informacion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Kl media vs BF16 | Top-1 | Licencia | Entorno objetivo |
|---|---|---:|---:|---:|---|---|
| Xylolabs PaddleOCR-VL-1.8-MLX-6bit | Cuantizacion MLX 6 bits de PaddleOCR-VL-1.8 | 0,90 GB | 0,060223 | 82,21 % | Apache 2.0 | Apple Silicon (`mlx-vlm`) |
| Xylolabs PaddleOCR-VL-1.8-MLX-8bit | Cuantizacion MLX 8 bits de PaddleOCR-VL-1.8 | 1,09 GB | 0,005431 | 94,68 % | Apache 2.0 | Apple Silicon (`mlx-vlm`) |
| Xylolabs PaddleOCR-VL-1.8-MLX-4bit | Cuantizacion MLX 4 bits de PaddleOCR-VL-1.8 | 0,70 GB | 0,467809 | 53,26 % | Apache 2.0 | Apple Silicon (`mlx-vlm`) |
| PaddlePaddle/PaddleOCR-VL-1.8 | Modelo base | no disponible | referencia | referencia | Apache 2.0 | no disponible |

No se dispone de comparaciones con otros modelos OCR de la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, cobertura de idiomas ni evaluacion de tasas de alucinacion en OCR.
- La cuantizacion de 6 bits degrada la calidad frente a BF16: divergencia KL media de 0,060 y 82,21 % de acuerdo Top-1, notablemente por debajo del 94,68 % de la variante de 8 bits. Para cargas sensibles a errores de transcripcion, valorar la variante de 8 bits.
- El chat es el dominio con mayor degradacion (KL 0,111693 frente a 0,025840 en WikiText-2), lo que sugiere menor fidelidad en respuestas conversacionales que en transcripcion plana.
- La evaluacion de fidelidad se hizo en NVIDIA H200 con PyTorch, no en Apple Silicon con MLX; el comportamiento real en tiempo de ejecucion en Mac puede diferir.
- El modelo requiere `mlx-vlm` y Apple Silicon; no es portable directamente a CUDA, vLLM, llama.cpp u Ollama sin conversion adicional.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial; revisar `NOTICE` para las modificaciones declaradas.
- La propia model card incluye notas `TODO` sobre la cadena de licencia y sobre el modelo base del que parte el entrenamiento de la version 1.8, lo que indica que ciertos metadatos podrian estar sin confirmar.
- La longitud de contexto y el conjunto de idiomas no disponibles deben verificarse en la ficha del modelo base antes de un despliegue en produccion.

## Enlaces

- Repositorio de cuantizacion: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revision del modelo base citada: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Variante 4 bits: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Documento de benchmarks del autor: BENCHMARKS.md (en el repositorio de la ficha)
- Datos de precision por tamano: accuracy-by-size.csv (en el repositorio de la ficha)
- Articulo de referencia citado en las etiquetas: arxiv:2612.04209
