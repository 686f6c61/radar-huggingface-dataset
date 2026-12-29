# zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8450

## Resumen

Stable-Diffusion-v1.5-QNN-SM8450 es un reempaquetado de los binarios de contexto QNN w8a16 precompilados por Qualcomm AI Hub para ejecutar Stable Diffusion 1.5 directamente en los DSP Hexagon (HTP) de los Snapdragon 8 Gen 1 (SM8450) y 8+ Gen 1 (SM8475). Lo publica el usuario zelusmeetai para su uso en la aplicacion Android Tui AI, y no modifica los pesos originales: solo redistribuye los binarios QNN junto al tokenizador de CLIP ViT-L/14 (vocab.json y merges.txt, licencia MIT, procedentes de openai/clip-vit-large-patch14).

El modelo resuelve el problema de la generacion de imagen texto-a-imagen completamente en dispositivo en telefonos Android de gama alta con chipset Snapdragon, sin depender de la nube ni de GPUs dedicadas. Al estar cuantizado en w8a16 (pesos de 8 bits, activaciones de 16 bits) y compilado para el HTP de Qualcomm, el repositorio ocupa 1,1 GB y se reparte en tres binarios: text_encoder.bin, unet.bin y vae.bin.

Es relevante porque demuestra el flujo de despliegue on-device de difusion con QAIRT 2.51 (release v0.70.0 de Qualcomm AI Hub) sobre la arquitectura base de SD 1.5, pero con una disponibilidad practicamente nula (0 descargas y 0 likes en el momento de la consulta) y limitada exclusivamente a los SoC SM8450/SM8475.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP text encoder ViT-L/14) compilada a binarios de contexto QNN para Hexagon HTP |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a la de SD 1.5: ~860 M en UNet + ~123 M en text encoder + ~83 M en VAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens (secuencia fija del text encoder de CLIP) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible (modelo texto-a-imagen, sin idiomas declarados en la model card) |
| Licencia | CreativeML Open RAIL-M (con las restricciones de uso del Attachment A) |
| Formato de pesos | Binarios de contexto QNN (.bin): text_encoder.bin, unet.bin, vae.bin; metadata.json con parametros de cuantizacion; tokenizer CLIP (vocab.json, merges.txt) |

## Arquitectura y entrenamiento

El modelo es un re-host no modificado de los binarios QNN w8a16 publicados por Qualcomm AI Hub con el identificador `stable_diffusion_v1_5-qnn_context_binary-w8a16-qualcomm_snapdragon_8gen1`, generados con QAIRT 2.51 en la release v0.70.0. La arquitectura subyacente es la de Stable Diffusion 1.5 (UNet sobre espacio latente con atencion cruzada al embedding de texto de CLIP ViT-L/14, mas VAE para codificar y decodificar), pero no se ofrece en formato PyTorch ni safetensors: cada componente se compila a un binario de contexto ejecutable por el HTP de Qualcomm.

Las entradas y salidas documentadas son concretas: `text_encoder.bin` recibe tokens int32[1,77] y devuelve uint16[1,77,768]; `unet.bin` recibe un latente uint16[1,64,64,4], el timestep uint16[1,1] y el embedding de texto uint16[1,77,768], y devuelve uint16[1,64,64,4]; `vae.bin` recibe el latente uint16[1,64,64,4] y devuelve una imagen uint16[1,512,512,3]. Los parametros de cuantizacion se detallan en `metadata.json`.

No hay informacion sobre reentrenamiento, datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas adicionales por parte del publicador; el trabajo se limita a la redistribucion de los binarios precompilados de Qualcomm y a anadir los ficheros del tokenizador CLIP (MIT).

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion fija de 512x512 en tres canales.
- Ejecucion completamente on-device sobre el HTP de Snapdragon 8 Gen 1 y 8+ Gen 1 (SM8450/SM8475), sin conexion a la nube.
- Inferencia cuantizada w8a16 con entrada de texto fija de 77 tokens (sin cadenas largas ni prompts que excedan esa ventana).
- Integracion en aplicaciones Android mediante QNN/QAIRT; no se declaran otras capacidades.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio, ni multilingues.
- No se declara modo thinking ni funcionalidades especiales de inferencia.

## Casos de uso

- Generacion de imagenes en apps Android sin conexion: la app Tui AI (u otras) puede invocar los binarios QNN directamente en el HTP del telefono para producir imagenes 512x512 sin enviar prompts a un servidor, gracias a que el modelo esta cuantizado w8a16 y ocupa 1,1 GB.
- Privacidad de prompts y contenido: al ejecutarse en el dispositivo, el texto del usuario y la imagen generada no salen del telefono, un requisito relevante para aplicaciones de edicion personal o contenido sensible.
- Prototipado de features de generacion en telefono de gama alta: el repositorio permite a desarrolladores Android probar el pipeline SD 1.5 en SM8450/SM8475 sin compilar ellos mismos los contextos QNN con QAIRT.
- Integracion en asistentes ofimaticos moviles: generacion de ilustraciones o avatares a partir de una descripcion, siempre que el prompt quepa en los 77 tokens de CLIP.
- Demostraciones tecnicas de inferencia cuantizada w8a16 sobre Hexagon HTP: los tres binarios separados permiten perfilar el coste de cada etapa (text encoder, UNet, VAE) dentro del flujo on-device.
- Uso como referencia de despliegue: sirve de punto de partida para comparar el rendimiento de SD 1.5 compilado con QAIRT 2.51 frente a otras rutas como NPU de otros fabricantes o ejecucion en GPU de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC obligatorio: Qualcomm Snapdragon 8 Gen 1 (SM8450) o Snapdragon 8+ Gen 1 (SM8475), por los binarios QNN compilados para su HTP.
- No cabe en consumer GPU externa ni en CPU convencional: los ficheros son binarios de contexto QNN, no pesos PyTorch ni GGUF, por lo que no se pueden ejecutar en A100, H100, RTX 4090 ni via vLLM, llama.cpp, Ollama o TGI.
- Tampoco es ejecutable en GPUs integradas Android o en SoC de otros fabricantes (MediaTek, Exynos, Tensor) sin recompilar.
- Despliegue esperado: QNN / QAIRT 2.51 o compatible con la release v0.70.0 de Qualcomm AI Hub, dentro de una app Android que cargue los binarios y los ejecute en el HTP.
- VRAM estimada: no disponible (depende del DRAM del telefono y de la gestion de QNN/HTP; el repositorio pesa 1,1 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Stable-Diffusion-v1.5-QNN-SM8450 | No disponible (base SD 1.5: ~860 M UNet + CLIP + VAE) | 77 tokens; 512x512 | QNN .bin (w8a16) | CreativeML Open RAIL-M | Atado a SM8450/SM8475; 0 descargas, 0 likes |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~1,07 B en total (UNet + text encoder + VAE) | 77 tokens; 512x512 | Safetensors PyTorch | CreativeML Open RAIL-M | Modelo base original; ejecutable en GPU y CPU, no optimizado para HTP |
| `stable_diffusion_v1_5-qnn_context_binary-w8a16-qualcomm_snapdragon_8gen1` (Qualcomm AI Hub) | No disponible | 77 tokens; 512x512 | QNN .bin (w8a16) | CreativeML Open RAIL-M | Publicado por Qualcomm en AI Hub v0.70.0; origen de estos binarios |

## Limitaciones y advertencias

- Disponibilidad muy baja del repositorio (0 descargas, 0 likes en la consulta), sin comunidad ni mantenimiento declarado.
- Compatibilidad restringida exclusivamente a los SoC SM8450 y SM8475; cualquier otro chipset Android requiere recompilacion con QAIRT.
- No se puede ejecutar en GPU externa ni con herramientas habituales (vLLM, llama.cpp, Ollama, TGI) porque el formato es binario de contexto QNN, no pesos estandar.
- La cuantizacion w8a16 puede introducir perdida de calidad en la imagen frente a la version en punto flotante de SD 1.5; no se documenta el impacto.
- La longitud de prompt esta limitada a 77 tokens de CLIP y la resolucion de salida es fija en 512x512.
- Los binarios no van acompanados de una model card con avisos de sesgo; como modelo de difusion hereda los sesgos de los datos de entrenamiento de SD 1.5, y no hay evaluacion propia.
- Aplican las restricciones de uso de CreativeML Open RAIL-M (Attachment A), que prohiben usos contemplados en dicha licencia; cualquier uso comercial debe revisarlas.
- El repositorio no incluye documentacion sobre latencia, memoria necesaria en telefono ni sobre la app Tui AI referenciada; y el tokenizador CLIP incluido procede de openai/clip-vit-large-patch14 con licencia MIT, distinta de la CreativeML Open RAIL-M de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8450
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Tokenizer de origen (CLIP ViT-L/14): https://huggingface.co/openai/clip-vit-large-patch14
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
