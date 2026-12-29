# zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8650

## Resumen

Stable-Diffusion-v1.5-QNN-SM8650 es un reempaquetado de los binarios de contexto QNN precompilados por Qualcomm AI Hub para ejecutar Stable Diffusion v1.5 en el procesador neuronal Hexagon (HTP) del Snapdragon 8 Gen 3 (SM8650). Lo publica el usuario zelusmeetai para su uso en la aplicacion Android Tui AI, y no introduce ningun reentrenamiento ni modificacion de los pesos originales: se trata de un "re-host" de los binarios generados con QAIRT 2.50 (release v0.69.0 de AI Hub) en cuantizacion w8a16.

El modelo resuelve el problema de la generacion de imagenes totalmente en dispositivo (on-device), sin depender de la nube, en telefonos con Snapdragon 8 Gen 3. Al estar compilado para un backend concreto (QNN HTP), el repositorio ofrece tres binarios separados (text encoder, UNet y VAE) con interfaces de tensor fijas, lo que permite integrarlo en aplicaciones Android mediante el Qualcomm AI Engine Direct SDK.

Es relevante porque demuestra el flujo completo de despliegue de difusion text-to-image en movil: contexto fijo de 77 tokens, resolucion fija de 512x512 y cuantizacion w8a16 para reducir huella de memoria y latencia en el HTP. El repositorio ocupa 1,1 GB e incluye tambien los ficheros del tokenizador CLIP ViT-L/14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (UNet + text encoder CLIP ViT-L/14 + VAE), compilada a binarios QNN para Hexagon HTP |
| Parametros totales | no disponible (los binarios no exponen recuento de parametros; corresponde a SD 1.5, ~1.000 M en UNet+VAE+texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como "contexto" de chat; ventana fija de prompt de 77 tokens (int32[1,77]) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits); parametros en metadata.json |
| Idiomas soportados | no disponibles (prompts en texto natural, principalmente ingles segun SD 1.5 base) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | binarios QNN (.bin) para QNN HTP; no hay safetensors ni GGUF |

Interfaces de tensor declaradas:

| Binario | Entrada | Salida |
|---|---|---|
| text_encoder.bin | tokens int32[1,77] | uint16[1,77,768] |
| unet.bin | latent uint16[1,64,64,4], timestep uint16[1,1], text_emb uint16[1,77,768] | uint16[1,64,64,4] |
| vae.bin | latent uint16[1,64,64,4] | image uint16[1,512,512,3] |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion v1.5: un UNet de difusion latente condicionado por embeddings de texto de CLIP ViT-L/14 (768 dimensiones), con un VAE que codifica y decodifica entre espacio de imagen 512x512x3 y latente 64x64x4. No hay entrenamiento ni fine-tuning propio en este repositorio: es un re-host de los binarios precompilados de Qualcomm AI Hub, por lo que la calidad de generacion equivale a la de SD 1.5 en cuantizacion w8a16.

Los binarios se generaron con QAIRT 2.50 y estan altamente especializados: el text encoder recibe un tensor de tokens de longitud fija 77, el UNet trabaja sobre latentes de 64x64x4 con timestep escalar y el VAE produce directamente una imagen 512x512x3 en uint16. La cuantizacion w8a16 usa parametros de cuantizacion documentados en metadata.json. El repositorio incluye ademas vocab.json y merges.txt del tokenizador CLIP ViT-L/14 de openai/clip-vit-large-patch14 (licencia MIT). No se documenta informacion sobre dataset de entrenamiento, RLHF ni DPO (corresponderia a la model card original de SD 1.5).

## Capacidades

- Generacion de imagenes text-to-image a resolucion fija 512x512 a partir de prompts de hasta 77 tokens.
- Ejecucion completa en dispositivo sobre el HTP del Snapdragon 8 Gen 3 (SM8650), sin red.
- Interfaz por etapas (text encoder, UNet iterativo, VAE) que permite controlar el bucle de muestreo desde la aplicacion anfitriona.
- Compatibilidad con el tokenizador CLIP ViT-L/14 incluido en el repositorio (vocab.json, merges.txt).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Idiomas: no documentados; hereda el comportamiento de SD 1.5, sesgado hacia prompts en ingles.

## Casos de uso

- Generacion de imagenes offline en Android: la aplicacion llama al text encoder, ejecuta el bucle de difusion sobre unet.bin y decodifica con vae.bin, todo en el HTP local, sin enviar prompts a un servidor.
- Edicion y composicion en apps de fotografia: como el VAE decodifica un latente 64x64x4 a 512x512x3, se puede integrar difusion img2img si la aplicacion codifica previamente la imagen a latente con el mismo VAE.
- Generacion controlada de recursos graficos en juegos moviles: produccion de fondos y sprites 512x512 durante el desarrollo o en tiempo de ejecucion en el dispositivo, sin coste de inferencia en la nube.
- Demos y prototipos de IA generativa en ferias o entornos sin conectividad: el conjunto de 1,1 GB cabe en el almacenamiento del telefono y funciona en modo avion.
- Privacidad de prompts: escenarios donde la descripcion del usuario no puede salir del dispositivo (por ejemplo, creacion de imagenes para menores o entornos regulados).
- Integracion en SDK de Qualcomm: como referencia de los tensores de entrada/salida y de la cuantizacion w8a16 para construir pipelines QNN equivalentes con otros modelos de difusion.
- Evaluacion comparativa de rendimiento on-device: permite medir latencia real por iteracion del UNet y cuantificar la perdida de calidad w8a16 frente a FP16 en un mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: Snapdragon 8 Gen 3 (SM8650) con acceso al Hexagon HTP v75; los binarios QNN no son portables a otras GPU/SoC.
- VRAM/almacenamiento: conjunto de binarios de 1,1 GB en disco; el uso en memoria depende de la reserva de buffers HTP y del runtime QNN (no disponible como cifra en la informacion).
- GPU/SoC recomendado: exclusivamente dispositivos con SM8650 (telefonos flagship Android). No cabe en GPUs consumer tipo RTX 4090 porque el formato es QNN para DSP, no CUDA.
- Opciones de despliegue: runtime de Qualcomm AI Engine Direct (QNN) con backend HTP; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato de binarios.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Resolucion fija: 512x512 (VAE entrenado/salida fija); no admite otras resoluciones sin recompilar los binarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| Stable-Diffusion-v1.5-QNN-SM8650 (esta ficha) | no disponible (SD 1.5) | prompt 77 tokens, 512x512 fijos | CreativeML Open RAIL-M | QNN HTP en SM8650 | Hugging Face (zelusmeetai) |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~1.000 M (UNet+VAE) | prompt 77 tokens, 512x512 (configurable) | CreativeML Open RAIL-M | Diffusers / PyTorch, PC | Hugging Face |
| Binario original de Qualcomm AI Hub (release v0.69.0) | no disponible | 512x512, 77 tokens | CreativeML Open RAIL-M | AI Hub / QNN HTP | Qualcomm AI Hub (requiere acceso) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en Snapdragon 8 Gen 3 (SM8650); no hay versiones para otros SoC, PC o GPU.
- Resolucion y prompt fijos: 512x512 y 77 tokens; no admite configuracion dinamica sin recompilar.
- Cuantizacion w8a16: puede introducir perdida de calidad frente a FP16 (no cuantificada en el repositorio).
- Sesgos heredados de SD 1.5, especialmente en prompts en ingles; comportamiento multilingue no documentado.
- Riesgo de alucinacion visual y de representaciones estereotipadas o desaconsejadas propias de los modelos de difusion generativa.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso de Attachment A que vinculan a todo usuario de los pesos; revisar antes de uso comercial.
- Repositorio de terceros con 0 descargas: es un re-host informal, no un artefacto oficial de Qualcomm ni de Stability AI; su mantenimiento no esta garantizado.
- No hay informacion sobre metadata.json verificable en la informacion recibida; validar los parametros de cuantizacion antes de integrarlo en produccion.
- Requiere el SDK de Qualcomm para mezclar los binarios con la aplicacion Android; la integracion no es inmediata como con Diffusers.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8650)
- [Modelo base: stable-diffusion-v1-5/stable-diffusion-v1-5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)
- [Tokenizador de origen: openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14)
- Qualcomm AI Hub (origen de los binarios precompilados, release v0.69.0, QAIRT 2.50): no se proporciona URL en la informacion disponible.
- Paper y repositorio de Stable Diffusion: no se proporcionan URL en la informacion disponible.
