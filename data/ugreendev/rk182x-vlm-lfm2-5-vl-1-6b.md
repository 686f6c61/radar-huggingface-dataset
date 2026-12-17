# UGREENDEV/RK182X-VLM-LFM2.5-VL-1.6B

## Resumen

RK182X-VLM-LFM2.5-VL-1.6B es una conversión a formato RKNN del modelo vision-language LiquidAI/LFM2.5-VL-1.6B, publicada por UGREENDEV para su ejecución en los aceleradores NPU Rockchip RK1820 y RK1828. No se trata de un modelo nuevo: es una cuantización y empaquetado del VLM base de 1.600 millones de parámetros de LiquidAI, orientado a inferencia de imagen-texto en hardware embebido con runtime RKNN v1.1.0.

La relevancia de esta ficha radica en que permite desplegar un VLM de 1,6B en placas con NPU Rockchip, fuera del ecosistema habitual de GPU NVIDIA o Apple Silicon. La configuración publicada usa cuantización w4a16 tanto en el codificador visual como en el LLM, con resolución de visión de 512x512, 8 núcleos NPU para visión y 8 para el LLM, y una longitud de contexto de 4096 tokens con KVCache en fp16.

El repositorio ocupa 1,3 GB e incluye una única configuración (`LFM2.5-VL-1.6B-512x512-w4a16-8-4096`), ficheros de licencia y sumas SHA-256 para verificación de integridad. La licencia del modelo base es LFM Open License v1.0, por lo que el uso está sujeto a los términos de dicha licencia y a los del RKNN Toolkit y Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + LLM); arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | 1,6B (según el nombre del modelo base LFM2.5-VL-1.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (LLM) |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License v1.0 del modelo base) |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tag GGUF |
| Resolución de visión | 512x512 |
| Núcleos NPU | 8 (visión) + 8 (LLM) |
| Chips soportados | RK1820, RK1828 |
| Versión de runtime | RKNN Runtime v1.1.0 |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del VLM LiquidAI/LFM2.5-VL-1.6B. La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, composición del codificador visual) ni los datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de su naturaleza vision-language.

Lo que sí está documentado es el proceso de conversión y empaquetado para RKNN: el modelo se exporta con cuantización w4a16 en visión y LLM, se fija la resolución de entrada visual a 512x512, se reservan 8 núcleos NPU para cada componente y se establece un contexto máximo de 4096 tokens con KVCache en fp16. El repositorio incluye ficheros `config.json`, `SHA256SUMS` y documentación de configuración en inglés y chino, lo que facilita la verificación de integridad y el despliegue reproducible.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Comprensión de imágenes a resolución 512x512.
- Conversación multi-turno (tag `conversational`).
- Razonamiento visual básico y descripción de imágenes, limitado por el tamaño de 1,6B parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, visión de alta resolución): no disponible; la visión está fijada a 512x512.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo puede analizar imágenes capturadas por cámaras en placas con NPU RK1820/RK1828 y generar descripciones o respuestas en lenguaje natural, aprovechando la cuantización w4a16 para reducir el consumo de memoria y energía.
- Asistencia en el borde para personas con discapacidad visual: integrado en un dispositivo portátil con NPU Rockchip, el VLM puede describir escenas o leer texto visible en imágenes de 512x512, con contexto de 4096 tokens para mantener una conversación breve.
- Control de calidad en línea de producción: el modelo puede clasificar o describir imágenes de piezas en una cadena de montaje, ejecutándose localmente en el NPU sin depender de la nube, lo que reduce latencia y cumple requisitos de privacidad industrial.
- Automatización de inventario y logística: con imágenes de productos a 512x512, el VLM puede generar descripciones o etiquetas para sistemas de gestión, desplegado en terminales con RK182X.
- Asistente de documentos escaneados: el modelo puede responder preguntas sobre imágenes de documentos o formularios, usando el contexto de 4096 tokens para mantener el hilo de la consulta en un dispositivo de bajo consumo.
- Prototipado de aplicaciones VLM en hardware Rockchip: el repositorio sirve como base reproducible (con SHA-256 y configuración documentada) para desarrolladores que quieran evaluar el rendimiento de un VLM de 1,6B en NPU antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: no se especifica un requisito de VRAM; el modelo está pensado para ejecutarse en NPU Rockchip RK1820 y RK1828 con runtime RKNN v1.1.0. El repositorio ocupa 1,3 GB, lo que da una referencia del espacio de almacenamiento necesario.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU Rockchip, no para GPU NVIDIA o AMD.
- Compatibilidad con GPU consumer: no disponible; el formato RKNN no está pensado para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: RKNN Runtime v1.1.0 con driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponible en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| RK182X-VLM-LFM2.5-VL-1.6B (este) | 1,6B | 4096 tokens | RKNN (w4a16) | NPU RK1820/RK1828 | LFM Open License v1.0 |
| LiquidAI/LFM2.5-VL-1.6B (base) | 1,6B | no disponible | safetensors (presumible) | GPU/CPU genéricos | LFM Open License v1.0 |
| Otros VLM de ~1-2B (p. ej. familia Qwen2-VL-2B) | ~2B | no disponible | safetensors, GGUF | GPU/CPU | licencias variables |

La comparación con alternativas de la misma categoría (VLM de 1-2B) no está documentada en la información proporcionada; los datos de la fila de Qwen2-VL-2B son orientativos y no provienen del repositorio. La diferencia clave de este modelo frente al base es el formato RKNN y la cuantización w4a16, que lo habilitan para NPU Rockchip en lugar de GPU.

## Limitaciones y advertencias

- El modelo está restringido a los chips RK1820 y RK1828; no es ejecutable en GPU consumer ni en otros aceleradores sin reconversión.
- Requiere RKNN Runtime v1.1.0 y el driver correspondiente; una versión incorrecta puede impedir la ejecución. Verificar con `rknn-smi -v`.
- La resolución de visión está fijada a 512x512, lo que limita la lectura de texto pequeño o detalles finos en imágenes.
- El contexto máximo es de 4096 tokens, suficiente para conversaciones breves pero no para documentos largos o razonamiento extenso.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas sensibles (OCR fino, conteo de objetos, razonamiento matemático visual).
- La licencia es "other" (LFM Open License v1.0); es necesario revisar `LICENSE` y `Notice` antes de cualquier uso comercial, y el uso queda sujeto también a los términos del RKNN Toolkit y Runtime.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un VLM de 1,6B, cabe esperar alucinaciones en descripciones detalladas y en preguntas fuera del dominio visual.
- El repositorio tiene pocas descargas (80) y ningún like en el momento de la consulta, lo que indica un nivel de validación comunitaria bajo.
- Los ficheros de la configuración deben usarse juntos; mezclar versiones puede provocar fallos de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Documentación de configuración (inglés): `LFM2.5-VL-1.6B-512x512-w4a16-8-4096/README.md` dentro del repositorio
- Documentación de configuración (chino): `LFM2.5-VL-1.6B-512x512-w4a16-8-4096/README_CN.md` dentro del repositorio
- Licencia y atribución: ficheros `LICENSE` y `Notice` en la raíz del repositorio
- Sumas de verificación: `SHA256SUMS` en el directorio de configuración
