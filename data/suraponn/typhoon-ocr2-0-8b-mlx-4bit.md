# Suraponn/typhoon-ocr2-0.8b-MLX-4bit

## Resumen

Typhoon OCR V2 0.8B es un modelo de visión-lenguaje especializado en el análisis y la extracción de estructura de documentos, desarrollado por Typhoon AI (SCB 10X) para tailandés e inglés. Dada la imagen de una página, devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bounding box) y su contenido textual: las tablas en HTML, las fórmulas en LaTeX y el resto del texto en Markdown. También responde preguntas sobre un documento y extrae información clave en JSON.

Esta ficha describe la conversión a MLX en cuantización de 4 bits (afín, tamaño de grupo 64) publicada por el usuario Suraponn, derivada de los pesos originales `typhoon-ai/typhoon-ocr2-0.8b`. El modelo base emplea una arquitectura `qwen3_5` con aproximadamente 853 millones de parámetros, lo que lo sitúa en la gama ultraligera: el repositorio completo ocupa 0,6 GB. La conversión está pensada para ejecución local en Apple Silicon mediante `mlx-vlm`, con servidor compatible con la API de OpenAI.

La relevancia de esta variante es la eficiencia de despliegue, pero viene con un compromiso medido: la cuantización a 4 bits degrada notablemente la precisión en tailandés (64,3 frente a 77,6 del 8 bits en MDPBench Thai), por lo que el propio autor recomienda la versión de 8 bits para documentos en ese idioma. La licencia es Apache 2.0, aunque el uso queda sujeto a los términos de OpenTyphoon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje, familia `qwen3_5` (detalle interno no disponible) |
| Parametros totales | 852.985.920 (~0,85 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `--max-tokens 16384` para salida) |
| Tipos de cuantizacion | 4 bits afín, tamaño de grupo 64 (existen variantes MLX bf16 y 8 bits del mismo modelo) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0, sujeta a los OpenTyphoon Terms and Conditions |
| Formato de pesos | safetensors (MLX), repositorio de 0,6 GB |
| Libreria / runtime | `mlx`, `mlx-vlm` |
| Pipeline | image-text-to-text |
| Modelo base | typhoon-ai/typhoon-ocr2-0.8b |
| Resolucion de imagen | hasta 16,7 MP recomendado (`--max-pixels 16777216`); mínimo lado largo 1.600 px |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de tipo imagen-texto construido sobre la arquitectura `qwen3_5`, con unos 853 millones de parámetros. Procesa la imagen de una página y genera una secuencia estructurada en JSON con los elementos de maquetación ordenados según la lectura humana. Está entrenado para una tarea de parsing documental con un conjunto fijo de prompts: categorías de maquetación predefinidas (header, title, text, figure, table, formula, captions, footnotes, footer), tablas en HTML, fórmulas en LaTeX y texto en Markdown, sin traducción ni reescritura del contenido original.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; el autor remite a la model card del modelo base y al informe técnico (arXiv:2611.27494) para esos datos. La variante aquí descrita es únicamente una conversión de pesos a MLX con cuantización afín de 4 bits y grupo 64, sin reentrenamiento. El modelo admite un modo de razonamiento (etiquetas think) que, según las indicaciones del autor, debe mantenerse desactivado para esta tarea.

## Capacidades

- Parsing de maquetación de página completa: devuelve cada elemento con categoría, bounding box `[x1, y1, x2, y2]` y texto, ordenado en secuencia de lectura.
- Extracción de tablas en HTML y de fórmulas en LaTeX; el resto del texto en Markdown.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extracción de información clave estructurada en JSON.
- Procesamiento de documentos digitales y de páginas fotografiadas.
- Soporte bilingüe tailandés-inglés, con especial atención al tailandés en el modelo base.
- Entrada de imagen de alta resolución (hasta 16,7 MP) para leer texto pequeño con precisión.
- Interfaz conversacional mediante plantilla de chat y endpoint compatible con la API de OpenAI en `mlx-vlm`.
- No consta soporte de tool calling, agentes multi-paso, audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte páginas escaneadas en Markdown estructurado con tablas en HTML, adecuado para oficinas públicas y empresas que gestionan documentación en tailandés e inglés.
- Extracción de datos de facturas y formularios: mediante el prompt de extracción en JSON, se obtienen campos clave de forma estructurada para alimentar sistemas de contabilidad o ERP.
- Procesamiento de artículos científicos y técnicos: la conversión de fórmulas a LaTeX y de tablas a HTML facilita la reutilización del contenido en publicaciones o bases de conocimiento.
- Enriquecimiento de pipelines RAG: el parsing por elementos con bounding boxes permite trocear documentos respetando su estructura (títulos, párrafos, tablas) antes de la indexación.
- Asistencia documental con preguntas y respuestas: dado que responde preguntas sobre un documento, sirve para interfaces de consulta sobre contratos o informes sin necesidad de extraer todo el texto previamente.
- Procesamiento local en Mac con Apple Silicon: al ser una conversión MLX de 0,6 GB, permite ejecutar OCR estructurado en un portátil sin GPU dedicada ni conexión a la nube, útil para datos sensibles.
- Prototipado rápido de aplicaciones de OCR: el servidor compatible con la API de OpenAI permite integrar el modelo en aplicaciones existentes con cambios mínimos de código.

## Benchmarks y rendimiento

Resultados en MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas), decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP:

| Pesos | Tamano | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| MLX bf16 (sin cuantizar) | 1,73 GB | 76,3 | 77,1 |
| MLX 8 bits (afín, grupo 64) | 1,02 GB | 77,4 | 77,6 |
| MLX 4 bits (este repositorio) | 645 MB | 67,6 | 64,3 |

Las cifras MLX se obtuvieron con `mlx_vlm.server` (mlx 0.32.4, mlx-vlm 0.7.12) sobre la compilación CUDA de MLX en una NVIDIA H100; los pesos son los mismos en Mac, pero el autor no ha verificado las salidas en hardware Apple. Diferencias de unas décimas entre versiones están dentro de la variación entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 645 MB en 4 bits, por lo que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon y en GPUs consumer con 4 GB o más.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) como plataforma objetivo por el runtime MLX; también puede ejecutarse sobre la compilación CUDA de MLX (el autor usó una H100 para las evaluaciones).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de memoria; en Mac basta con memoria unificada de 8 GB.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con OpenAI), API Python de `mlx-vlm` (`load`, `generate`); los pesos originales están pensados para vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: pasar `--max-pixels 16777216` y `--min-pixels 2048`, con `--max-tokens 16384`; no activar thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| typhoon-ocr2-0.8b-MLX-4bit (esta ficha) | ~0,85 B | no disponible | 67,6 (Thai 64,3) | Apache 2.0 + TyC OpenTyphoon | MLX, 645 MB |
| typhoon-ocr2-0.8b-MLX-8bit | ~0,85 B | no disponible | 77,4 (Thai 77,6) | Apache 2.0 + TyC OpenTyphoon | MLX, 1,02 GB |
| typhoon-ocr2-0.8b-MLX-bf16 | ~0,85 B | no disponible | 76,3 (Thai 77,1) | Apache 2.0 + TyC OpenTyphoon | MLX, 1,73 GB |
| typhoon-ocr2-0.8b (original) | ~0,85 B | no disponible | 77,4 (Thai 77,2) | Apache 2.0 + TyC OpenTyphoon | vLLM, bf16 |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la precisión: 67,6 en MDPBench global y 64,3 en tailandés, frente a 77,4 y 77,6 del 8 bits. El autor desaconseja explícitamente esta versión para documentos en tailandés (caída de unos 13 puntos).
- El modelo lee mal las imágenes pequeñas: es obligatorio ampliar la página para que su lado largo alcance al menos 1.600 px, y el tailandés es el idioma más afectado.
- El `processor config` del repositorio limita las imágenes a 4 MP; hay que sobrescribir el límite (`--max-pixels 16777216`) para obtener la precisión evaluada.
- Está entrenado con un conjunto fijo de prompts; para el parsing de página completa debe usarse el prompt exacto documentado, sin variaciones.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado para esta tarea.
- Solo soporta tailandés e inglés; otros idiomas no están cubiertos.
- Riesgo de alucinación en la transcripción de texto: aunque el prompt exige copiar el texto original sin reescribir, no hay garantía de fidelidad absoluta en documentos degradados o con tipografías atípicas.
- Las métricas MLX se obtuvieron en la compilación CUDA sobre H100; el comportamiento en hardware Apple no ha sido verificado por el autor.
- Licencia Apache 2.0, pero el uso está sujeto a los OpenTyphoon Terms and Conditions, que conviene revisar antes de un despliegue comercial.
- No consta soporte de tool calling ni de flujos de agentes; el modelo está especializado exclusivamente en parsing documental y QA sobre documentos.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/Suraponn/typhoon-ocr2-0.8b-MLX-4bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Variante MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16
- Variante MLX 8 bits: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos de OpenTyphoon: https://opentyphoon.ai/tac
