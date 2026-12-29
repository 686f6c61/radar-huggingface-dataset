# zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8550

## Resumen

Stable Diffusion v1.5 QNN SM8550 es un re-hosting sin modificaciones de los binarios de contexto QNN (Quantized Neural Network) de Qualcomm AI Hub para ejecutar Stable Diffusion v1.5 en el acelerador HTP (Hexagon Tensor Processor) del SoC Snapdragon 8 Gen 2 (SM8550 / QCS8550). Lo publica el usuario zelusmeetai para su uso en la aplicación Android Túi AI, y se distribuye junto con los archivos del tokenizador de CLIP ViT-L/14 (vocab.json y merges.txt).

El paquete incluye tres binarios cuantizados en w8a16 (8 bits de peso, 16 bits de activación): text_encoder.bin (tokens int32[1,77] a embeddings uint16[1,77,768]), unet.bin (latente uint16[1,64,64,4] con timestep y embedding de texto a latente de salida) y vae.bin (latente uint16[1,64,64,4] a imagen uint16[1,512,512,3]). Los parámetros de cuantización se recogen en metadata.json.

Su relevancia radica en que permite ejecutar generación texto-a-imagen de 512x512 íntegramente en dispositivo en hardware Qualcomm SM8550 mediante el runtime QNN (QAIRT 2.51, release v0.70.0 del AI Hub), sin depender de la nube. El modelo conserva la licencia CreativeML Open RAIL-M del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (UNet + VAE + text encoder CLIP ViT-L/14), compilada como binarios de contexto QNN para HTP |
| Parametros totales | no disponible (modelo base Stable Diffusion v1.5; el repo ocupa 1.1 GB en binarios cuantizados w8a16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (ventana del text encoder CLIP) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits); salidas uint16 en los binarios |
| Idiomas soportados | no disponible (prompts en ingles por herencia de CLIP ViT-L/14) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | binarios de contexto QNN (.bin) para runtime QNN/QAIRT 2.51; tokenizador JSON/TXT (vocab.json, merges.txt) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: es un re-host de los binarios precompilados w8a16 de Qualcomm AI Hub (`stable_diffusion_v1_5-qnn_context_binary-w8a16-qualcomm_qcs8550_proxy`, release v0.70.0, QAIRT 2.51). La arquitectura subyacente es la de Stable Diffusion v1.5: un text encoder CLIP ViT-L/14 que proyecta 77 tokens a embeddings de dimensión 768, una UNet que opera sobre latentes de 64x64x4 con condicionamiento por timestep y embedding de texto, y un VAE que decodifica el latente a imagen 512x512x3.

Los binarios están adaptados al HTP del SoC SM8550/QCS8550 y usan tensores uint16 en la frontera de cada subgrafo (text_encoder, unet, vae). El tokenizador se toma de openai/clip-vit-large-patch14 (MIT). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO; corresponden al modelo base original y no se detallan en esta ficha.

## Capacidades

- Generación de imágenes texto-a-imagen a 512x512 con latentes de 64x64x4.
- Entrada de prompt limitada a 77 tokens (ventana de CLIP ViT-L/14).
- Ejecución en dispositivo sobre el HTP de Qualcomm SM8550/QCS8550 mediante runtime QNN.
- Tokenización integrada mediante vocab.json y merges.txt de CLIP ViT-L/14.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni soporte de visión/audio.
- Multilingüe: no disponible (el modelo base de CLIP está orientado a inglés).

## Casos de uso

- Generación de imágenes offline en móviles con Snapdragon 8 Gen 2: el paquete permite ejecutar SD 1.5 en el HTP local sin conexión, usando 77 tokens de prompt y salida 512x512.
- Integración en aplicaciones Android tipo editor creativo: los binarios .bin se cargan con el SDK QNN y se encadenan text_encoder, unet (N pasos de denoising) y vae para producir imágenes en el dispositivo.
- Prototipado de funcionalidades de IA generativa en edge: útil para validar latencia y consumo en hardware SM8550 antes de decidir un despliegue cloud o híbrido.
- Aplicaciones de privacidad: al no enviar prompts a servidores externos, se genera contenido sensible sin salida de datos del dispositivo.
- Demos y pruebas de cuantización w8a16 en HTP: permite comparar fidelidad visual y tiempos frente a ejecuciones fp16/GPU en el mismo dispositivo.
- Fines educativos y de investigación sobre despliegue de difusión en NPU/HTP: sirve como referencia de particionado de los tres subgrafos y de manejo de tensores uint16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm SM8550 / QCS8550 con accelerador HTP; no está pensado para GPU de escritorio ni CPU genérica.
- VRAM equivalente: no disponible; el repo ocupa 1.1 GB en binarios w8a16, y la memoria en dispositivo dependerá del runtime QNN y de los buffers intermedios (latentes 64x64x4 uint16 e imagen 512x512x3 uint16).
- GPU recomendadas: no aplica; requiere HTP de Qualcomm (Snapdragon 8 Gen 2 o derivados QCS8550). No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en móvil: sí, en dispositivos con SM8550/QCS8550 provistos de runtime QNN/QAIRT 2.51.
- Opciones de despliegue: runtime QNN (QAIRT 2.51) mediante binarios de contexto; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Stable Diffusion v1.5 QNN SM8550 (este) | no disponible (binarios w8a16 de 1.1 GB) | 77 tokens | Binarios QNN (.bin) | CreativeML Open RAIL-M | Qualcomm SM8550/QCS8550 HTP |
| Stable Diffusion v1.5 original | no disponible en la card | 77 tokens | Safetensors/diffusers | CreativeML Open RAIL-M | GPU/CPU genérica |
| Otros paquetes QNN del AI Hub para SD | no disponible | 77 tokens | Binarios QNN | según modelo base | HTP Qualcomm |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este paquete con alternativas.

## Limitaciones y advertencias

- Re-host sin modificaciones: la calidad y los sesgos son los de Stable Diffusion v1.5; el autor no ha entrenado ni ajustado el modelo.
- Riesgo de alucinación visual y de artistas/marcas: SD 1.5 puede reproducir sesgos y asociaciones del dataset original.
- Restricción de contexto: solo 77 tokens de prompt, lo que limita la complejidad de las instrucciones.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso en el Attachment A (usos prohibidos); revisar antes de cualquier despliegue comercial.
- Dependencia fuerte de hardware: los binarios están compilados para SM8550/QCS8550 y no son portables a otras plataformas sin recompilación.
- El tokenizador se redistribuye desde openai/clip-vit-large-patch14 con licencia MIT; mantener el aviso de licencia correspondiente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria conocida.
- No se documentan métricas de fidelidad ni tiempos de ejecución en la model card; conviene medirlos antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8550
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Tokenizador CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Qualcomm AI Hub: https://aihub.qualcomm.com (referencia para los binarios precompilados)
- Licencia CreativeML Open RAIL-M: incluida en el repo como LICENSE-CreativeML-OpenRAIL-M.txt
