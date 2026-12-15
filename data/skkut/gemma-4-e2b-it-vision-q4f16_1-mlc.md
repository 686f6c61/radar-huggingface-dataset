# skkut/gemma-4-E2B-it-vision-q4f16_1-MLC

## Resumen

`skkut/gemma-4-E2B-it-vision-q4f16_1-MLC` es una conversión comunitaria del modelo `google/gemma-4-E2B-it` de Google al formato MLC (`q4f16_1`) con el codificador visual activado, empaquetada para ejecutarse en el navegador mediante `@mlc-ai/web-llm` 0.2.89 sobre WebGPU. El paquete oficial de MLC para este modelo solo cubre texto y audio; esta variante añade la torre de visión y un adaptador `image_embed` al binario wasm compilado, además de declarar una entrada `image` en `mlc-model-manifest.json`.

El modelo base es la variante instruction-tuned de 2B parámetros de la familia Gemma 4, con ventana de contexto de 4096 tokens y soporte multimodal de texto, audio e imagen. La conversión mantiene la torre de visión y el proyector en float16 sin cuantizar, porque la cuantización a 4 bits degrada gravemente los embeddings de imagen (hallazgo similar al de los builds de visión de Gemma 3). El resultado ocupa unos 3,2 GB en el repositorio y requiere aproximadamente 3,7 GB de VRAM en el navegador.

La relevancia de esta ficha radica en que permite inferencia multimodal (incluida visión) completamente en cliente, sin servidor, en navegadores compatibles con WebGPU y `shader-f16`. Es un caso de uso de nicho pero técnicamente interesante para aplicaciones web que necesitan procesar imágenes localmente sin enviar datos a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de visión y codificador de audio; compilado con MLC LLM / Apache TVM |
| Parámetros totales | no disponible (modelo base de 2B, designación "E2B") |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (prefill chunk de 512, max batch 1) |
| Tipos de cuantización | q4f16_1 (pesos de texto y audio en 4 bits; torre de visión y proyector en float16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el empaquetado; pesos base bajo Gemma Terms of Use |
| Formato de pesos | MLC (`params_shard_0–94.bin`), wasm compilado para WebGPU, manifiesto `mlc-model-manifest.json` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer multimodal instruction-tuned de la familia Gemma 4. Esta conversión no entrena ni ajusta el modelo: recompila los pesos al formato MLC `q4f16_1` y añade un parche de visión sobre MLC-LLM (`mlc-ai/mlc-llm@44fd06d`) que incorpora el codificador visual, un adaptador `image_embed` y una tarea `image` en el manifiesto. La torre de visión y el proyector se mantienen en float16 sin cuantizar para preservar la calidad de los embeddings; el autor documenta que la cuantización a 4 bits degrada gravemente los embeddings de imagen.

La entrada de imagen es fija: 768×768 estirada (no recortada), procesada en parches de 48×48 con pooling 3×3, lo que produce 256 tokens suaves. El adaptador emite embeddings `[256, 1536]` en float16 que web-llm inserta entre los tokens de inicio y fin de imagen (`255999` y `258882`) en lugar de 256 tokens placeholder (`258880`). El redimensionado anti-aliased lo realiza el navegador con `createImageBitmap` y OffscreenCanvas. La compilación usa TVM `apache/tvm@e345029` (generación v0_2_87), MLC-LLM con el parche de visión y web-llm 0.2.89 con `@mlc-ai/web-runtime` 0.28.0-dev2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en modo instrucción.
- Procesamiento de imagen: descripción, respuesta a preguntas visuales y chat multimodal con imágenes en formato base64 (`data:image/...`) o URL HTTP(S).
- Procesamiento de audio: el paquete conserva las entradas de audio del paquete oficial de MLC.
- Conversaciones multi-turno dentro de la ventana de 4096 tokens.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico en la información disponible.
- No se documenta modo de razonamiento explícito ("thinking") ni etiquetas think en esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual en navegador sin backend: una aplicación web puede cargar el paquete con `CreateMLCEngine` y describir o responder preguntas sobre imágenes que el usuario sube, sin enviar los datos a ningún servidor, gracias a los 4096 tokens de contexto y a la inferencia local en WebGPU.
- Privacidad de datos sensibles: aplicaciones que procesan documentos, capturas o fotos con información personal pueden hacer la inferencia íntegramente en el cliente, evitando el envío de imágenes a APIs externas.
- Demos y prototipos de multimodalidad en el navegador: el paquete está pensado para `@mlc-ai/web-llm` 0.2.89 y permite montar una demo interactiva de chat con imagen y audio sin infraestructura de servidor.
- Clasificación y descripción de imágenes en flujos de trabajo offline: con cuantización `q4f16_1` y ~3,7 GB de VRAM, puede ejecutarse en equipos con GPU consumer compatibles con WebGPU y `shader-f16` para tareas de etiquetado o descripción automática.
- Educación y experimentación con modelos multimodales: útil para investigadores que quieran estudiar el comportamiento de Gemma 4 E2B con visión en un entorno controlado y reproducible, con builds y revisiones documentadas.
- Integración en extensiones de navegador o PWA: al ser un paquete wasm más manifiesto, puede integrarse en extensiones o aplicaciones web progresivas que necesiten capacidades de visión sin dependencias de red.
- Procesamiento de audio en cliente: el paquete conserva las entradas de audio del paquete oficial, por lo que puede emplearse para transcripción o comprensión de audio local en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí documenta una verificación de precisión del adaptador de imagen frente a la referencia de `transformers` 5.15 (`Gemma4VisionModel` + `Gemma4MultimodalEmbedder`, float16): similitud coseno de 0,999998 en una imagen sintética de formas y 0,999905 en una fotografía, frente a 0,999999 y 0,999938 de la propia referencia fp16 frente a fp32. También indica que las respuestas de chat sobre ambas imágenes y las completaciones solo de texto fueron correctas.

## Requisitos de hardware

- VRAM estimada: ~3,7 GB (3728 MB según el manifiesto), de los cuales ~2,9 GB corresponden a parámetros de texto y audio y ~337 MB a la torre de visión.
- `buffer_size_required_bytes`: 201 326 592 bytes (192 MiB).
- Requisito de WebGPU: `shader-f16` obligatorio.
- GPU recomendadas: no disponible en la información proporcionada; el requisito real es un navegador con WebGPU y soporte de `shader-f16`, no una GPU concreta.
- Cabe en GPU consumer: no se especifican modelos concretos, pero el requisito de ~3,7 GB de VRAM es compatible con GPUs consumer modernas con WebGPU; no hay lista de modelos verificados.
- Opciones de despliegue: `@mlc-ai/web-llm` 0.2.89 sobre WebGPU (vía `CreateMLCEngine` con `model_manifest`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `skkut/gemma-4-E2B-it-vision-q4f16_1-MLC` | ~2B (E2B) | 4096 | texto, audio, imagen | Apache-2.0 (empaquetado) / Gemma Terms (pesos) | Hugging Face, MLC/WebLLM |
| `mlc-ai/gemma-4-E2B-it-q4f16_1-MLC` (oficial) | ~2B (E2B) | no disponible | texto, audio (sin visión) | Gemma Terms | Hugging Face, MLC/WebLLM |
| `google/gemma-4-E2B-it` (base) | ~2B (E2B) | no disponible | texto, audio, imagen | Gemma Terms of Use | Hugging Face |

La diferencia principal frente al paquete oficial de MLC es la inclusión de la torre de visión y el adaptador `image_embed`, ausentes en el paquete oficial. Frente al modelo base de Google, esta conversión está cuantizada a `q4f16_1` y compilada para WebGPU, lo que reduce el requisito de memoria a ~3,7 GB pero limita el despliegue al entorno web-llm.

## Limitaciones y advertencias

- La entrada de imagen es fija a 768×768 estirada: las imágenes no cuadradas se deforman en lugar de recortarse, lo que puede afectar a la precisión en imágenes con proporciones extremas.
- La torre de visión y el proyector están en float16 sin cuantizar; el autor advierte que la cuantización a 4 bits degrada gravemente los embeddings de imagen.
- Ventana de contexto limitada a 4096 tokens, con prefill chunk de 512 y max batch 1, lo que restringe conversaciones largas y el procesamiento por lotes.
- Requiere WebGPU y `shader-f16`, por lo que no funciona en navegadores o dispositivos sin esas capacidades.
- Licencia: los pesos base están bajo Gemma Terms of Use, no Apache-2.0; el uso comercial debe revisarse contra esos términos, aunque el empaquetado MLC sea Apache-2.0.
- Riesgo de alucinación: no se documenta evaluación específica; al ser un modelo de 2B, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño.
- Idiomas soportados: no disponibles en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión comunitaria sin validación amplia de la comunidad.
- No se documentan benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/gemma-4-E2B-it-vision-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revisión del modelo base usada en la build: https://huggingface.co/google/gemma-4-E2B-it/tree/3e22461f65e89153144f8adb70e3b8c2cc9845a7
- WebLLM: https://github.com/mlc-ai/web-llm
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
- Apache TVM: https://github.com/apache/tvm
