# typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit

## Resumen

Typhoon OCR V2 0.8B es un modelo de visión-lenguaje especializado en el análisis y la extracción de documentos, desarrollado por Typhoon AI (OpenTyphoon). Dada una imagen de una página, devuelve sus elementos de maquetación en orden de lectura, cada uno con una categoría, un cuadro delimitador (bounding box) y su texto: las tablas se emiten como HTML, las fórmulas como LaTeX y el resto del texto como Markdown. También responde preguntas sobre un documento y extrae información clave en formato JSON.

Esta ficha concreta corresponde a la conversión del modelo base a MLX con cuantización de 8 bits (afín, tamaño de grupo 64), pensada para ejecución en Apple Silicon mediante la librería mlx-vlm. El modelo base tiene 852.985.920 parámetros (aproximadamente 0,85 mil millones) y está especializado en tailandés e inglés, dos idiomas con escasez de herramientas OCR de calidad.

La relevancia de esta variante radica en que el 8 bits conserva la precisión del bf16 original (77,4 frente a 76,3 en MDPBench) reduciendo el tamaño a la mitad (1,02 GB frente a 1,73 GB), lo que lo hace viable en equipos de consumo. La licencia Apache 2.0 facilita su integración en productos comerciales, si bien el uso está sujeto a los términos de OpenTyphoon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`), transformer multimodal visión-lenguaje |
| Parámetros totales | 852.985.920 (aprox. 0,85 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `max_tokens` de 16384 para la salida) |
| Tipos de cuantización | 8 bits afín, tamaño de grupo 64 (esta variante); existen variantes MLX bf16 y 4 bits |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 (sujeta a OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 (según el tag `qwen3_5`), con un codificador visual y un decodificador de lenguaje de aproximadamente 0,85 mil millones de parámetros. Está entrenado específicamente para el análisis de maquetación documental: recibe una imagen de página y genera un único objeto JSON con los elementos de maquetación ordenados en orden de lectura, cada uno con bounding box, categoría y contenido textual formateado según su tipo.

El modelo se entrenó sobre un conjunto fijo de prompts (el prompt de extracción de página completa debe usarse exactamente como se indica en la model card). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el informe técnico (arXiv:2611.27494) describe el método y la evaluación. La variante aquí descrita es una conversión a MLX con cuantización afín de 8 bits y grupo 64, realizada con mlx-vlm, que no altera los pesos más allá de la cuantización.

## Capacidades

- Análisis de maquetación de páginas: extrae elementos con categoría (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer), bounding box y texto, en orden de lectura.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el texto general se emite en Markdown.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extracción de información clave en formato JSON estructurado.
- Procesamiento bilingüe tailandés-inglés, con especial atención al tailandés.
- Soporte de imágenes de hasta 16,7 MP cuando se configura `--max-pixels 16777216` (la configuración del procesador del repo limita por defecto a 4 MP).
- Modo thinking disponible en mlx-vlm mediante `--enable-thinking`, aunque el autor recomienda mantenerlo desactivado para este modelo.
- No se documenta soporte de tool calling ni de razonamiento multi-paso orientado a agentes en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte páginas escaneadas en Markdown estructurado, preservando el orden de lectura y las tablas en HTML, lo que facilita su indexación posterior en sistemas de búsqueda documental.
- Extracción de datos de facturas y formularios: mediante el prompt de extracción JSON, se obtienen campos clave (importes, fechas, remitentes) listos para alimentar un ERP o una base de datos, sin necesidad de reglas de plantilla por documento.
- Procesamiento de documentación técnica con fórmulas: las fórmulas se emiten en LaTeX, lo que permite reutilizarlas directamente en publicaciones científicas o en wikis técnicas sin retipear.
- Atención al cliente sobre documentos: un chatbot puede responder preguntas sobre un contrato o manual adjunto (document QA) usando el modelo como extractor de contexto antes de la respuesta final.
- Pipeline de accesibilidad: conversión de páginas escaneadas a texto estructurado para lectores de pantalla, con bounding boxes que permiten resaltar regiones en la interfaz.
- Ejecución local en Mac con Apple Silicon: al estar en formato MLX de 8 bits (1,02 GB), permite desplegar el OCR en portátiles sin GPU dedicada, útil para oficinas con requisitos de privacidad que no pueden enviar documentos a la nube.
- Preprocesado para RAG: el Markdown resultante, con tablas y fórmulas preservadas, mejora la calidad de los fragmentos que se indexan en un sistema de recuperación aumentada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas):

| Pesos | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| MLX bf16 (sin cuantizar) | 1,73 GB | 76,3 | 77,1 |
| MLX 8 bits (esta variante) | 1,02 GB | 77,4 | 77,6 |
| MLX 4 bits | 645 MB | 67,6 | 64,3 |

Las puntuaciones MLX se obtuvieron con `mlx_vlm.server` (mlx 0.32.4, mlx-vlm 0.7.12), decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP, sobre la build CUDA de MLX en una NVIDIA H100 (el autor no dispone de hardware Apple para la evaluación). La variante de 8 bits iguala al bf16 original con la mitad de tamaño; la de 4 bits pierde unos 13 puntos en tailandés y no se recomienda para ese idioma.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,0 GB en disco; en inferencia, con imágenes de hasta 16,7 MP y salidas de hasta 16.384 tokens, el consumo de memoria es mayor por el codificador visual y el KV cache, aunque no se publica una cifra concreta (no disponible).
- GPU recomendadas: el autor evaluó sobre NVIDIA H100 con la build CUDA de MLX; en el ecosistema MLX el objetivo natural son los chips Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra).
- Cabe en GPU de consumo: por tamaño de pesos (1,02 GB), sí en cualquier GPU con 4 GB o más de VRAM; en Apple Silicon, en equipos con 8 GB de memoria unificada o más.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con OpenAI) y la API Python de mlx-vlm. Para los pesos originales, vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon OCR V2 0.8B (esta variante, MLX 8 bits) | 0,85 B | no disponible | OCR y análisis de maquetación th/en | Apache 2.0 (sujeta a T&C de OpenTyphoon) | Hugging Face, formato MLX |
| Typhoon OCR V2 0.8B (bf16, vLLM) | 0,85 B | no disponible | Ídem | Apache 2.0 | Hugging Face, safetensors |
| Typhoon OCR V2 0.8B MLX 4 bits | 0,85 B | no disponible | Ídem, cuantizado agresivo | Apache 2.0 | Hugging Face, 645 MB |
| Otros OCR multimodales de propósito general | no disponible | no disponible | OCR genérico multilingüe | variable | no disponible |

No se dispone en la información proporcionada de datos de benchmarks frente a modelos de otras familias, por lo que la comparación cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta tailandés e inglés; el rendimiento en otros idiomas no está garantizado.
- Requiere ampliar las imágenes para que el lado largo sea de al menos 1.600 píxeles; con imágenes pequeñas el OCR empeora, especialmente en tailandés.
- La configuración del procesador del repo limita las imágenes a 4 MP; para aprovechar la precisión máxima hay que pasar `--max-pixels 16777216`.
- El prompt de análisis de página completa debe usarse exactamente como se especifica; el modelo se entrenó con un conjunto fijo de prompts y desviarse puede degradar la salida.
- La variante de 4 bits pierde aproximadamente 13 puntos en tailandés; no se recomienda para documentos en ese idioma.
- Las puntuaciones publicadas se obtuvieron en la build CUDA de MLX sobre H100; el autor no ha verificado las salidas en hardware Apple, por lo que puede haber diferencias en Mac.
- Riesgo de alucinación y de errores de transcripción en documentos con baja calidad de imagen, tipografías poco habituales o maquetaciones complejas; no se documentan tasas de error por categoría.
- El uso está sujeto a los OpenTyphoon Terms and Conditions además de la licencia Apache 2.0; conviene revisarlos antes de un despliegue comercial.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a documentos manipulados o adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Variante MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16
- Variante MLX 4 bits: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones de OpenTyphoon: https://opentyphoon.ai/tac
