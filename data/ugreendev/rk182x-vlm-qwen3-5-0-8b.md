# UGREENDEV/RK182X-VLM-Qwen3.5-0.8B

## Resumen

RK182X-VLM-Qwen3.5-0.8B es una conversión a formato RKNN del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por UGREENDEV para su ejecución en el NPU Rockchip RK1828. El repositorio, que ocupa 1,2 GB, incluye dos configuraciones de cuantización (w4a16 para visión y LLM) con distintas longitudes de contexto y precisión de KVCache, orientadas a despliegue en dispositivos edge con aceleración NPU.

El modelo resuelve la necesidad de ejecutar un VLM de 0,8B parámetros en hardware embebido Rockchip, algo que el formato estándar de Hugging Face no permite de forma directa. La relevancia actual reside en la proliferación de SoCs con NPU dedicada (RK1828) y la demanda de inferencia multimodal local sin GPU dedicada.

La información disponible es limitada: no se publican detalles de arquitectura interna, datos de entrenamiento ni benchmarks. Esta ficha documenta únicamente lo que el autor proporciona en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; conversión RKNN) |
| Parametros totales | 0,8B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 163.328 tokens (config. kv-int4) / 78.848 tokens (config. fp16) |
| Tipos de cuantizacion | Vision: w4a16; LLM: w4a16; KVCache: int4 o fp16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); tags del repo incluyen gguf y rknn |
| Resolucion de vision | 384x384 |
| Nucleos NPU | Vision: 8; LLM: 8 |
| Chips soportados | RK1828 (familia RK182X) |
| Runtime RKNN | v1.1.0 |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se trata de una conversión del modelo base Qwen/Qwen3.5-0.8B a formato RKNN para el NPU RK1828, con cuantización w4a16 tanto en el componente de visión como en el LLM. El repositorio ofrece dos configuraciones diferenciadas por la precisión de la KVCache (int4 o fp16) y, en consecuencia, por la longitud de contexto soportada (163.328 frente a 78.848 tokens). La resolución de entrada de visión es de 384x384 píxeles y se emplean 8 núcleos NPU para visión y 8 para el LLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la propia cuantización w4a16 y la gestión de KVCache en int4.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes a resolución 384x384.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Soporte de contexto largo: hasta 163.328 tokens en la configuración con KVCache int4.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (no se listan idiomas).

## Casos de uso

- Inferencia multimodal en dispositivos edge con NPU Rockchip RK1828: el modelo permite procesar imagen y texto localmente sin GPU dedicada, aprovechando los 8 núcleos NPU para visión y LLM y el formato w4a16 para reducir huella de memoria.
- Asistentes de descripción de imagen en cámara o dispositivo IoT: con entrada de 384x384 píxeles, el modelo puede generar descripciones o respuestas sobre lo capturado por un sensor de imagen integrado en el dispositivo.
- Procesamiento de documentos escaneados en hardware embebido: la ventana de contexto de hasta 163.328 tokens (config. kv-int4) permite introducir transcripciones largas junto a imágenes para tareas de extracción o resumen.
- Clasificación y etiquetado visual en planta o entorno industrial: el modelo puede integrarse en un flujo local que recibe imágenes de inspección y devuelve texto estructurado, sin depender de la nube.
- Chat multimodal de bajo consumo en terminales dedicadas: el tag `conversational` y el soporte de KVCache int4 facilitan conversaciones multi-turno con historial extenso en memoria limitada.
- Validación de pipelines RKNN en fase de desarrollo: el repositorio incluye checksums SHA-256 y dos configuraciones para comparar precisión (KVCache fp16) frente a contexto extendido (KVCache int4) antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1828 (familia RK182X). No se documenta soporte para GPU convencionales.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en dispositivo con `rknn-smi -v`.
- Memoria: el repositorio completo ocupa 1,2 GB; el modelo está cuantizado a w4a16 en visión y LLM, con KVCache int4 o fp16 según configuración.
- Núcleos NPU: 8 para visión y 8 para LLM.
- Despliegue: mediante RKNN Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato RKNN está orientado a NPU Rockchip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-VLM-Qwen3.5-0.8B (este) | 0,8B | 163.328 / 78.848 tokens | RKNN | apache-2.0 | NPU RK1828 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible en esta ficha | safetensors (presumible) | no disponible en esta ficha | GPU/CPU |
| Otros VLM edge de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas edge en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona en chips RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU o CPU sin reconversión.
- La resolución de visión está fijada en 384x384, lo que limita el detalle en imágenes de alta resolución.
- La configuración con KVCache int4 amplía el contexto a 163.328 tokens pero puede degradar la precisión frente a la configuración fp16 (78.848 tokens).
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe.
- No hay benchmarks publicados, por lo que el rendimiento real frente al modelo base no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse empíricamente antes de producción.
- Licencia apache-2.0 para el modelo base, pero se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime.
- Verificar la integridad de los archivos con `sha256sum -c SHA256SUMS` antes del despliegue; usar conjuntamente los archivos de una misma configuración.
- El repositorio tiene 579 descargas y 0 likes en el momento de la consulta; la adopción comunitaria es baja.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentación de configuraciones: subdirectorios `Qwen3.5-0.8B-384x384-w4a16-8-163328-kv-int4/README.md` y `Qwen3.5-0.8B-384x384-w4a16-8-78848/README.md` dentro del repositorio
- Licencia: archivo `LICENSE` en la raíz del repositorio
