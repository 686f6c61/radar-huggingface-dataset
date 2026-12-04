# strangelab/ovisocr3-mlx-compact-vision

## Resumen

OvisOCR3 MLX compact vision es una conversión a MLX del modelo OvisOCR3 de ATH-MaaS, orientada a la extracción estructurada de documentos en Apple Silicon. El paquete, publicado por strangelab, mantiene los tensores del lenguaje idénticos al paquete MLX de 4 bits de referencia, pero almacena determinados pesos lineales de la torre de visión en grupos afines de 8 bits, lo que produce un archivo de 533,8 MB frente a los 625,2 MB del paquete de 4 bits probado. El resultado es un modelo de 852.985.920 parámetros totales (0,85 B) que ocupa 0,6 GB en el repositorio.

El modelo resuelve un problema concreto: convertir páginas de PDF renderizadas a imágenes en Markdown estructurado, con atención especial a tablas que continúan de una página a la siguiente. La model card documenta un flujo de dos pasadas: primero se transcribe cada página con una plantilla de documento y después se fusionan las tablas que cruzan el salto de página mediante una segunda inferencia que recibe ambas páginas y los Markdown intermedios.

Es relevante para quienes trabajan con parsing de documentos en Mac: el ecosistema MLX-VLM permite ejecutar el modelo de forma local sin GPU dedicada, y la licencia Apache 2.0 facilita su integración en productos comerciales. La contracción del peso de visión reduce el uso de memoria sin tocar los tensores del lenguaje, lo que abarata el despliegue en equipos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5, tag `qwen3_5`), torre de visión con pesos lineales parcialmente en 8 bits |
| Parametros totales | 852.985.920 (0,85 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (referencia) y 8 bits en grupos afines para pesos de visión; tensores de lenguaje idénticos al paquete de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text construido sobre la familia Qwen3.5, según el tag `qwen3_5` del repositorio. La componente de visión procesa imágenes de página completa con un rango de píxeles configurable: la model card fija `min_pixels` en 448×448 y `max_pixels` en 2880×2880, lo que permite resolver documentos densos sin desbordar la memoria. La generación se realiza con `temperature=0.` y un límite de 16.384 tokens, y el código de ejemplo desactiva el modo de razonamiento mediante `enable_thinking=False`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable del paquete es la cuantización selectiva: los tensores del lenguaje se mantienen byte a byte idénticos al paquete de 4 bits de arlenecc, mientras que los pesos lineales de visión se guardan en grupos afines de 8 bits, lo que reduce el archivo en unos 91 MB. El paquete incluye plantillas de prompt propias (`prompts/document_markdown.txt` y `prompts/crosspage_table.txt`) que dirigen las dos pasadas del flujo de parsing.

## Capacidades

- Generación de texto a partir de imágenes de documentos (image-text-to-text).
- OCR y transcripción de páginas a Markdown estructurado.
- Reconocimiento de tablas, incluidas tablas que continúan de una página a la siguiente y tablas separadas con columnas similares.
- Fusión de tablas entre páginas adyacentes mediante una segunda inferencia que recibe ambas páginas y los Markdown intermedios.
- Referenciación de recortes de imagen dentro del Markdown generado (patrón `images/bbox_...jpg`), que el script de ejemplo reescribe con prefijo de página.
- Modo conversacional y plantilla de chat aplicable con `apply_chat_template`.
- Desactivación del modo de razonamiento mediante `enable_thinking=False`.
- No se documentan capacidades de tool calling, agentes, audio ni visión general fuera del dominio documental.

## Casos de uso

- Digitalización de contratos y pliegos administrativos: el modelo transcribe cada página a Markdown y el flujo de dos pasadas recupera tablas que se parten entre páginas, como el ejemplo reproducible de TenderNed (páginas 4 y 5 de un PDF de aclaración) donde el registro 7 debe contener la respuesta continuada de la página 5.
- Extracción de tablas financieras en informes anuales: la segunda pasada recibe ambas páginas y los Markdown intermedios, de modo que las filas que continúan mid-row se reconstruyen en una sola tabla JSON.
- Procesamiento local en Mac para equipos con memoria unificada limitada: el archivo de 533,8 MB y los tensores de lenguaje en 4 bits permiten ejecutar el modelo con MLX-VLM sin GPU dedicada.
- Pipeline de ingesta documental en producción: el script de ejemplo devuelve una lista vacía cuando no hay tabla en ninguna de las dos páginas, lo que simplifica el filtrado y el encadenado con otros extractores.
- Auditoría de tablas administrativas: la salida JSON con índices de página de entrada permite trazar cada celda hasta la página original y revisar la propiedad de las celdas contra el documento fuente.
- Prototipado de asistentes documentales conversacionales: la plantilla de chat y el pipeline image-text-to-text permiten integrar el modelo en interfaces de preguntas sobre documentos escaneados.
- Verificación de extracciones críticas: la model card recomienda revisar la propiedad y el contenido de las celdas contra el original cuando la exactitud importa, lo que encaja en flujos con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una comparación de tamaño: 533,8 MB para este paquete frente a 625,2 MB para el paquete MLX de 4 bits probado, con tensores de lenguaje idénticos entre ambos.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,6 GB y el archivo del modelo 533,8 MB; con overhead de runtime MLX-VLM, el consumo es del orden de pocos GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm==0.8.1` con `huggingface-hub==2.4.0`, según las versiones fijadas en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo de ejemplo ejecuta dos inferencias por página más una inferencia de fusión, con `max_tokens=16384` y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/ovisocr3-mlx-compact-vision | 0,85 B | no disponible | 4 bits (lenguaje) + 8 bits (visión) | Apache 2.0 | Hugging Face, MLX |
| arlenecc/OvisOCR3-0.8B-MLX-4bit | ~0,8 B | no disponible | 4 bits | no disponible en la informacion | Hugging Face, MLX |
| ATH-MaaS/OvisOCR3 (base) | no disponible | no disponible | pesos originales | no disponible en la informacion | Hugging Face |

La comparación se limita a los paquetes citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cualitativas entre ellos.

## Limitaciones y advertencias

- El HTML generado debe tratarse como no confiable al renderizarse; la propia model card lo advierte.
- La fusión entre páginas solo cubre dos páginas adyacentes por ejecución; documentos con tablas que abarcan más páginas requieren encadenar llamadas.
- El script de ejemplo devuelve una lista vacía si ninguna de las dos páginas contiene una tabla, lo que puede ocultar tablas mal detectadas.
- Si la transcripción alcanza el límite de 16.384 tokens, el código lanza un error; documentos muy densos pueden superar ese límite.
- La model card recomienda revisar la propiedad y el contenido de las celdas contra el original cuando la exactitud es crítica.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni idiomas soportados; esta información no está disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base ATH-MaaS/OvisOCR3 antes de redistribuir.
- El paquete está orientado exclusivamente a Apple Silicon con MLX; no hay artefactos para CUDA ni para CPUs genéricas.
- Solo se han probado dos páginas adyacentes con tablas que continúan mid-row y tablas separadas con columnas similares; el alcance de la validación es acotado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/ovisocr3-mlx-compact-vision
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Árbol de pesos del modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3/tree/5b252386ba615bd464a5a26597560eaba87dae5c
- Paquete MLX de 4 bits de referencia: https://huggingface.co/arlenecc/OvisOCR3-0.8B-MLX-4bit
- Árbol del paquete de referencia: https://huggingface.co/arlenecc/OvisOCR3-0.8B-MLX-4bit/tree/e322b68bca200f40d50147678e6ce6a00e01b700
- PDF de ejemplo TenderNed: https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/441502/documenten/14368606/content
