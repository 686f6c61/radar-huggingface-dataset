# zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8750

## Resumen

Stable-Diffusion-v1.5-QNN-SM8750 es un re-host sin modificar de los binarios de contexto QNN (Qualcomm Neural Network) precompilados de Stable Diffusion v1.5 publicados por Qualcomm AI Hub para ejecución en dispositivo (on-device) sobre el SoC Snapdragon 8 Elite for Galaxy (SM8750), a través del motor de aceleración HTP (Hexagon Tensor Processor). Lo mantiene el usuario zelusmeetai del hub de Hugging Face y está pensado para su uso en la aplicación Android Tui AI.

Técnicamente, no se trata de un nuevo modelo entrenado, sino de artefactos de inferencia cuantizados en w8a16 (pesos de 8 bits, activaciones de 16 bits) liberados con el release v0.70.0 de Qualcomm AI Hub y QAIRT 2.51, empaquetados en formato binario QNN (.bin) en lugar de safetensors o GGUF. Se acompañan de los ficheros del tokenizador CLIP ViT-L/14 (vocab.json, merges.txt, licencia MIT, procedentes de openai/clip-vit-large-patch14) y un metadata.json con los parámetros de cuantización.

Su relevancia radica en que permite generar imágenes de texto de 512×512 píxeles completamente en local en dispositivos móviles con Snapdragon 8 Elite, sin depender de la nube, con el grafo U-Net y el VAE ejecutándose en el Hexagon NPU y una interfaz de tensor de bajo rango (latente uint16[1,64,64,4]) que minimiza el tráfico de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (U-Net + VAE + text encoder CLIP ViT-L/14) exportada a grafo QNN para HTP |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (entrada del text encoder) |
| Tipos de cuantización | w8a16 (pesos 8 bits, activaciones 16 bits); tensores de E/S uint16, tokens int32 |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | binarios QNN (.bin) + metadata.json + ficheros de tokenizador CLIP |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion v1.5, un modelo de difusión latente compuesto por tres módulos: un text encoder CLIP ViT-L/14 que convierte una secuencia int32[1,77] de tokens en embeddings uint16[1,77,768]; una U-Net que recibe el latente uint16[1,64,64,4], un timestep uint16[1,1] y los embeddings de texto, y devuelve un latente uint16[1,64,64,4] del mismo tamaño; y un VAE decodificador que transforma el latente uint16[1,64,64,4] en una imagen uint16[1,512,512,3]. Esta es la interfaz exacta documentada por el autor para los tres binarios (text_encoder.bin, unet.bin, vae.bin).

No hay entrenamiento adicional ni fine-tuning por parte del autor del repo: el modelo base indicado es stable-diffusion-v1-5/stable-diffusion-v1-5 y los binarios proceden de la compilación para Snapdragon 8 Elite for Galaxy publicada por Qualcomm AI Hub (release v0.70.0, QAIRT 2.51) con cuantización w8a16. La innovación técnica práctica reside en la cuantización w8a16 y en la compilación específica para HTP del SM8750, que delega la ejecución de U-Net y VAE en el NPU Hexagon y usa el subproceso objetivo del dispositivo; los detalles de datos de entrenamiento, composición del dataset y ajuste alineado (RLHF/DPO) del modelo base no se describen en la información proporcionada y, por tanto, se consideran no disponibles en este repositorio.

## Capacidades

- Generación de imágenes de texto a imagen en resolución 512×512 píxeles (entrada 1×512×512×3 en uint16 a la salida del VAE).
- Modelo de difusión latente con entrada de texto de hasta 77 tokens a través del tokenizador CLIP ViT-L/14 incluido.
- Inferencia completamente en dispositivo (on-device) en Snapdragon 8 Elite for Galaxy (SM8750) usando QNN y HTP, sin necesidad de conexión a red.
- No incluye soporte de tool calling, function calling ni agentes multi-paso: es un pipeline text-to-image puro.
- Capacidades multilingües: no disponibles; no se documentan idiomas para el text encoder ni para el modelo base.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think, ni de entrada/salida de audio o vídeo.
- Compatible con el ecosistema de cuantización w8a16 y con la ejecución en QNN SDK / QAIRT 2.51.

## Casos de uso

- Generación de imágenes local en apps Android para SM8750: el binario U-Net + VAE + text encoder se carga en la app Tui AI para generar imágenes 512×512 sin nube, aprovechando la cuantización w8a16 para mantener el uso de memoria bajo en el dispositivo.
- Prototipado de pipelines on-device con Qualcomm AI Hub: desarrolladores que quieran reproducir el flujo completo de Stable Diffusion v1.5 en QNN pueden validar la interfaz de tensores (tokens int32[1,77] → uint16[1,77,768]; latente uint16[1,64,64,4]; timestep uint16[1,1] → imagen uint16[1,512,512,3]) contra este re-host antes de integrar sus propios modelos.
- Investigación de cuantización w8a16 en NPU móvil: permite medir la degradación de calidad frente a FP16/FP32 y analizar el impacto de uint16 en las activaciones del text encoder, U-Net y VAE usando los parámetros de metadata.json.
- Demos sin conectividad y aplicaciones de privacidad: escenarios en los que no se puede enviar el prompt a servicios externos; el modelo ejecuta generación en el dispositivo, evitando la transmisión de texto y datos del usuario.
- Generación de creatividades de baja latencia en el propio dispositivo: imágenes 512×512 generadas en la app para fondos, avatares o ilustraciones de prueba, reutilizando el tokenizador CLIP incluido (vocab.json, merges.txt) para normalizar las indicaciones.
- Reproducción de resultados de Qualcomm AI Hub v0.70.0: como el repo preserva los binarios sin cambios, sirve para auditar o replicar exactamente el comportamiento de la versión publicada por Qualcomm para el SM8750.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,1 GB en disco; la inferencia requiere cargar text_encoder.bin, unet.bin y vae.bin en memoria del dispositivo. Los binarios están cuantizados en w8a16, por lo que el consumo de memoria es inferior al de los pesos FP16/FP32 del modelo base, aunque no se publica una cifra exacta de RAM de pico.
- GPU recomendadas: no se indican GPU; la plataforma objetivo es el NPU Hexagon (HTP) del Qualcomm Snapdragon 8 Elite for Galaxy (SM8750), no GPUs de escritorio.
- Ejecución en consumer GPU: no disponible; los binarios QNN están compilados para HTP de SM8750 y no son portables a CUDA/ROCm sin recompilación.
- Opciones de despliegue: QNN SDK / QAIRT 2.51 en Android, con los binarios de contexto ejecutados sobre HTP. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a binarios QNN de difusión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Plataforma / formato |
|---|---|---|---|---|---|
| Stable-Diffusion-v1.5-QNN-SM8750 (este) | SD 1.5 (U-Net + VAE + CLIP ViT-L/14), QNN | no disponible (binarios w8a16) | 77 tokens CLIP | CreativeML Open RAIL-M | QNN (.bin) para Snapdragon 8 Elite SM8750, on-device |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | SD 1.5 original | no disponible en la información | 77 tokens CLIP | CreativeML Open RAIL-M | safetensors/diffusers, GPU/CPU/clúd |
| stable_diffusion_v1_5-qnn_context_binary-w8a16-qualcomm_snapdragon_8_elite_for_galaxy (Qualcomm AI Hub) | SD 1.5 QNN w8a16 | no disponible | 77 tokens CLIP | no disponible en la información (re-host adopta CreativeML Open RAIL-M) | QNN (.bin) para Snapdragon 8 Elite for Galaxy, QAIRT 2.51 |
| openai/clip-vit-large-patch14 (tokenizador incluido) | CLIP ViT-L/14 | no disponible | 77 tokens | MIT (solo ficheros de tokenizador) | vocab.json / merges.txt |

## Limitaciones y advertencias

- Los binarios están compilados específicamente para HTP de SM8750 (Snapdragon 8 Elite for Galaxy) y QAIRT 2.51; no funcionan en otros SoCs ni en GPUs sin recompilación.
- Es un re-host sin modificación: no hay garantía de soporte, mantenimiento ni actualizaciones por parte del autor, con 0 descargas y 0 likes en el momento de la consulta.
- La cuantización w8a16 introduce pérdida de calidad en la generación frente al modelo base en FP16; no se publican métricas de dicha degradación.
- La licencia CreativeML Open RAIL-M impone las restricciones de uso de su Anexo A (Attachment A), que obligan a todo usuario de estos pesos; es necesario revisar dichas restricciones antes de un uso comercial o de producción.
- Riesgo de alucinación y sesgos propios del modelo base Stable Diffusion v1.5 (sesgos de género, raza y cultura en la generación de personas y escenas); no se documentan mitigaciones en este repositorio.
- Longitud de contexto de texto limitada a 77 tokens CLIP: las indicaciones extensas se truncan o pierden matices.
- Idiomas soportados no disponibles; no hay información sobre rendimiento en castellano u otros idiomas.
- Resolución fija de 512×512 píxeles en la salida del VAE (uint16[1,512,512,3]); no se documentan variantes de mayor resolución.
- El tokenizador CLIP ViT-L/14 se redistribuye bajo MIT desde openai/clip-vit-large-patch14; se debe mantener la atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8750
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Tokenizador CLIP: https://huggingface.co/openai/clip-vit-large-patch14
- Qualcomm AI Hub (origen de los binarios QNN, release v0.70.0, QAIRT 2.51): https://aihub.qualcomm.com (no se dispone de URL directa en la información proporcionada)
