# UGREENDEV/RK1828-VLM-Qwen3-VL-4B-Instruct

## Resumen

UGREENDEV/RK1828-VLM-Qwen3-VL-4B-Instruct es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, orientada a la aceleración NPU del chip Rockchip RK1828. El repositorio lo publica UGREENDEV y se distribuye bajo licencia Apache 2.0, con un tamaño total de 3,6 GB en el repositorio de Hugging Face. El modelo resuelve la inferencia de visión y lenguaje (image-text-to-text) en hardware embebido con NPU, un escenario donde el modelo original en pesos estándar no es desplegable directamente.

La conversión incluye dos configuraciones precompiladas: una con contexto de 14.336 tokens y KVCache en fp16, y otra con contexto de 34.816 tokens y KVCache en int4. Ambas usan cuantización w4a16 tanto en la torre de visión como en el LLM, con 8 núcleos NPU asignados a cada componente y resolución de entrada de visión de 384x384 píxeles. Requiere RKNN Runtime v1.1.0 y es compatible exclusivamente con el chip RK1828.

Su relevancia radica en que permite ejecutar un VLM de 4.000 millones de parámetros en un SoC con NPU, algo poco habitual en el ecosistema open source, donde la mayoría de conversiones a formatos de aceleración se centran en LLMs de texto y no en modelos con torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (transformer multimodal, torre de visión + LLM) derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 4B (según el modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens (configuración KVCache fp16) o 34.816 tokens (configuración KVCache int4) |
| Tipos de cuantizacion | w4a16 en visión y LLM; KVCache fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen3-VL-4B-Instruct original, que combina una torre de visión con un LLM transformer de 4.000 millones de parámetros. La conversión a RKNN aplica cuantización de pesos a 4 bits con activaciones de 16 bits (w4a16) tanto en el codificador visual como en el modelo de lenguaje, y asigna 8 núcleos NPU del chip RK1828 a cada componente. La resolución de entrada de la torre de visión se fija en 384x384 píxeles.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la cuantización w4a16, la gestión de KVCache en fp16 o int4 y la compilación para el runtime RKNN v1.1.0.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Comprensión de imágenes a resolución 384x384 píxeles mediante la torre de visión integrada.
- Conversación multi-turno, según el tag `conversational` del repositorio.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base Qwen3-VL-4B-Instruct, aunque no se detallan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas soportados.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo permite clasificar o describir imágenes capturadas por cámaras conectadas a un SoC RK1828, con contexto de hasta 14.336 o 34.816 tokens para mantener el historial de la conversación.
- Asistencia en el borde (edge AI) para tareas de accesibilidad: descripción de escenas o lectura de texto en imágenes en dispositivos con NPU RK1828, sin depender de la nube.
- Control de calidad industrial con visión: análisis de imágenes de producto a 384x384 píxeles para detectar defectos, integrado en un pipeline local sobre el chip RK1828.
- Automatización de documentación con OCR y comprensión: extracción de información de capturas o documentos escaneados y generación de resúmenes en texto, aprovechando la ventana de contexto extendida de 34.816 tokens en la configuración int4.
- Asistentes conversacionales locales con entrada visual: diálogos multi-turno donde el usuario adjunta imágenes (por ejemplo, capturas de pantalla) y el modelo responde en texto, con KVCache en fp16 para mayor fidelidad.
- Prototipado de aplicaciones VLM en hardware Rockchip: validación de pipelines de visión y lenguaje antes de portar a producción, usando las dos configuraciones precompiladas según la necesidad de contexto o precisión.
- Integración en sistemas de vigilancia o monitorización: análisis periódico de fotogramas con el modelo y generación de alertas textuales, con la ventaja de ejecutarse íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 3,6 GB en total; cada configuración individual debe cargarse completa en la memoria del dispositivo RK1828. No se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; el modelo está compilado para la NPU del chip Rockchip RK1828 y no para GPU convencionales.
- Compatibilidad con GPU de consumo: no; requiere el chip RK1828 y el RKNN Runtime v1.1.0 con su driver correspondiente.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828, verificando la versión del dispositivo con `rknn-smi -v`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-VLM-Qwen3-VL-4B-Instruct | 4B | 14.336 o 34.816 tokens | RKNN (RK1828) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B | no disponible en la información | safetensors (formato estándar de HF) | Apache 2.0 | Hugging Face |
| Otros VLM de 4B en formato de aceleración NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3-VL-4B-Instruct es la alternativa directa para entornos con GPU o CPU convencionales, mientras que esta conversión es la única opción documentada para ejecutar el modelo en el chip RK1828. No se dispone de datos de rendimiento comparativo entre ambas variantes.

## Limitaciones y advertencias

- Restricción de hardware: solo es compatible con el chip RK1828 y requiere RKNN Runtime v1.1.0 y el driver correspondiente; no funciona en GPU ni CPU estándar.
- Resolución de visión fija en 384x384 píxeles, lo que limita la percepción de detalles finos en imágenes de alta resolución.
- Cuantización agresiva w4a16: puede degradar la precisión respecto al modelo base en tareas sensibles, aunque no se han publicado métricas que lo cuantifiquen.
- KVCache en int4 en la configuración de 34.816 tokens: puede introducir pérdida de calidad en contextos largos frente a la configuración fp16.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingüe sin validación propia.
- Riesgo de alucinación inherente al modelo base Qwen3-VL-4B-Instruct; no se documentan medidas específicas de mitigación en la conversión.
- Licencia Apache 2.0 para el modelo, pero los términos de licencia del RKNN Toolkit y del RKNN Runtime también aplican y deben revisarse antes de uso comercial.
- Los archivos de una configuración deben usarse conjuntamente y verificarse con SHA256SUMS antes del despliegue.
- No se documentan sesgos conocidos ni datos de evaluación de seguridad en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-Qwen3-VL-4B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentación de configuración (inglés): Qwen3-VL-4B-Instruct-384x384-w4a16-8-14336/README.md y Qwen3-VL-4B-Instruct-384x384-w4a16-8-34816-kv-int4/README.md (dentro del repositorio)
- Documentación de configuración (chino): README_CN.md en cada subdirectorio del repositorio
