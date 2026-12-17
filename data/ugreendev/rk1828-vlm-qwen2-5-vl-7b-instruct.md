# UGREENDEV/RK1828-VLM-Qwen2.5-VL-7B-Instruct

## Resumen

UGREENDEV/RK1828-VLM-Qwen2.5-VL-7B-Instruct es una conversión del modelo multimodal Qwen2.5-VL-7B-Instruct de Alibaba Qwen a formato RKNN, el runtime de inferencia de Rockchip para sus aceleradores NPU. La ficha del repositorio lo identifica como VLM-Qwen2.5-VL-7B-Instruct-T20 y está empaquetada en formato GGUF junto con artefactos RKNN destinados exclusivamente al chip RK1828.

El modelo resuelve la necesidad de ejecutar un VLM de 7.000 millones de parámetros en hardware Rockchip RK1828 (NPU de borde), con cuantización w4a16 en visión y LLM, y dos configuraciones de contexto: 1.536 tokens con KVCache en fp16 y 4.096 tokens con KVCache en int4. La resolución de entrada de visión queda fijada en 392x392 píxeles, lo que condiciona el tipo de tareas visuales que puede abordar.

Es relevante porque permite desplegar un modelo multimodal conversacional (pipeline image-text-to-text) en dispositivos de borde con NPU Rockchip, algo poco habitual en el ecosistema open source, donde la mayoría de los VLM de 7B requieren GPU. El repositorio ocupa 5,9 GB y se publica bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + LLM), conversión RKNN del Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (según el modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens (configuración KVCache fp16) o 4.096 tokens (configuración KVCache int4) |
| Tipos de cuantizacion | w4a16 en visión y LLM; KVCache fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | GGUF y artefactos RKNN (RKNN Runtime v1.1.0) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen2.5-VL-7B-Instruct de Alibaba Qwen, un VLM de arquitectura transformer con un codificador de visión y un LLM de 7.000 millones de parámetros. La conversión a RKNN no reentrena el modelo: aplica cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits) tanto al módulo de visión como al LLM, y fija la resolución de entrada de visión en 392x392 píxeles. El runtime RKNN v1.1.0 ejecuta la inferencia sobre 8 núcleos NPU para visión y 8 núcleos NPU para el LLM en el chip RK1828.

No se dispone de información sobre los datos de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la cuantización w4a16 y la gestión de KVCache en fp16 o int4. El repositorio incluye dos configuraciones con sumas de verificación SHA-256 para validar la integridad de los ficheros antes del despliegue.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Comprensión de imágenes a resolución fija de 392x392 píxeles.
- Conversación multi-turno con contexto limitado a 1.536 o 4.096 tokens según la configuración.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-VL-7B-Instruct (no verificados en la documentación de la conversión).
- Ejecución en NPU Rockchip RK1828 mediante RKNN Runtime v1.1.0.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo puede procesar imágenes de 392x392 píxeles en un RK1828 para tareas de clasificación, descripción o respuesta a preguntas sobre la imagen, sin necesidad de GPU ni conexión a la nube.
- Asistencia en electrónica de consumo con NPU Rockchip: integración en dispositivos que ya montan el chip RK1828 para añadir interfaz conversacional con entrada de imagen, aprovechando el runtime RKNN v1.1.0.
- Verificación de calidad en línea de producción: análisis de imágenes de piezas o productos a baja resolución para detectar defectos evidentes, con latencia local y sin enviar datos fuera del dispositivo.
- Automatización de kioscos o terminales interactivos: atención guiada por imagen (lectura de documentos, etiquetas o pantallas) con respuestas en lenguaje natural y contexto de hasta 4.096 tokens en la configuración int4.
- Prototipado de aplicaciones VLM en hardware Rockchip: banco de pruebas para desarrolladores que quieran validar flujos image-text-to-text antes de portar a otros chips o modelos.
- Documentación y accesibilidad en dispositivos empotrados: generación de descripciones textuales de imágenes capturadas por cámaras locales en equipos con recursos limitados de cómputo y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (NPU Rockchip). El modelo no está pensado para ejecutarse en GPU ni CPU genéricas; requiere RKNN Runtime v1.1.0 y el driver correspondiente.
- Verificación previa: comprobar la versión del runtime en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Repositorio completo: 5,9 GB; incluye dos configuraciones (contexto 1.536 con KVCache fp16 y contexto 4.096 con KVCache int4).
- Núcleos NPU: 8 para visión y 8 para el LLM en ambas configuraciones.
- VRAM estimada para inferencia: no disponible (el destino es NPU RK1828, no GPU).
- GPU recomendadas: no aplica; el modelo está empaquetado para RKNN, no para CUDA/ROCm.
- Cabe en consumer GPU: no disponible; la documentación no contempla despliegue en GPU.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; descarga mediante `hf download` o `snapshot_download` de huggingface_hub con la revisión `v1.1.0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-VLM-Qwen2.5-VL-7B-Instruct | 7B | 1.536 o 4.096 tokens | GGUF + RKNN (RK1828) | Apache 2.0 | Hugging Face (322 descargas) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | Safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Otros VLM de 7B en formato GGUF para llama.cpp | 7B aprox. | Variable según configuración | GGUF (CPU/GPU) | Variable | Hugging Face |

La comparación directa con el modelo base Qwen2.5-VL-7B-Instruct es la más relevante: misma arquitectura y licencia, pero la conversión RKNN restringe la resolución de visión a 392x392 y el contexto a 1.536 o 4.096 tokens, a cambio de ejecución en NPU RK1828. No se dispone de datos de benchmarks para comparar rendimiento numérico entre ambas versiones.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en el chip RK1828 con RKNN Runtime v1.1.0; no es desplegable en GPU ni CPU convencionales.
- Resolución de visión fija en 392x392 píxeles, lo que limita tareas que requieran detalle fino (OCR de documentos densos, lectura de texto pequeño, inspección de alta resolución).
- Contexto máximo de 4.096 tokens en la configuración int4 y 1.536 tokens en la configuración fp16; insuficiente para conversaciones largas o documentos extensos.
- La cuantización w4a16 puede degradar la calidad de las respuestas respecto al modelo base en fp16/bf16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente al modelo base Qwen2.5-VL-7B-Instruct; no se documenta mitigación específica en la conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la documentación del repositorio está en inglés y chino, pero no especifica los idiomas del modelo.
- Licencia: Apache 2.0 para el modelo base, pero se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Es obligatorio verificar las sumas SHA-256 (`sha256sum -c SHA256SUMS`) antes del despliegue y usar conjuntamente los ficheros de una misma configuración.
- No se documenta soporte de tool calling, agentes ni modo thinking en esta conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-Qwen2.5-VL-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Documentación de configuración (inglés): `Qwen2.5-VL-7B-Instruct-392x392-w4a16-8-1536/README.md` y `Qwen2.5-VL-7B-Instruct-392x392-w4a16-8-4096-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `README_CN.md` dentro del repositorio
- Licencia: `LICENSE` en la raíz del repositorio
