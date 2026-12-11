# SeeSee21/Krea-2-See-Krea2-Genesis

## Resumen

See-Krea2 Genesis V2 es un ajuste fino (fine-tune) de tipo text-to-image especializado en anime y estética pixel-art, construido sobre el modelo base Krea 2 Turbo de Krea.ai, Inc. Lo desarrolla el usuario independiente SeeSee21 y se distribuye bajo la Krea 2 Community License. No es un producto oficial de Krea ni está respaldado por la compañía. El modelo se publica también en Civitai bajo el nombre See-Krea2.

El modelo se distribuye como un conjunto de archivos de difusión (diffusion models) que requieren un text encoder Qwen3-VL y un VAE Qwen-Image como componentes separados, lo que lo integra en el ecosistema ComfyUI. Su propuesta principal es ofrecer un estilo visual propio (look pixel-art y Game Boy) mediante palabras de activación específicas, manteniendo la eficiencia del modelo base Turbo con generación en solo 8 pasos y CFG 1.0.

La relevancia actual radica en su enfoque en la eficiencia: ofrece versiones cuantizadas desde BF16 (26,28 GB) hasta INT4 (6,90 GB), lo que permite desplegarlo en GPUs de consumo de distintas generaciones. El repositorio ocupa 176,3 GB en total y, en el momento de la ficha, no registra descargas, aunque cuenta con 4 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (fine-tune de Krea 2 Turbo); text encoder Qwen3-VL y VAE Qwen-Image separados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica a text-to-image; el text encoder es Qwen3-VL) |
| Tipos de cuantizacion | BF16, INT8 ConvRot, FP8 scaled, MXFP8, NVFP4, INT4 ConvRot |
| Idiomas soportados | en (ingles) |
| Licencia | krea-2-community-license (con Acceptable Use Policy y acceso gated) |
| Formato de pesos | safetensors (checkpoint; archivos de difusion separados del text encoder y VAE) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo de difusion Krea 2 Turbo, orientado a la generacion text-to-image. No se especifica en la informacion disponible el tipo exacto de arquitectura interna (por ejemplo, si es un transformer de difusion con atencion completa o algun esquema hibrido), por lo que este dato debe considerarse no disponible. La inferencia se realiza en 8 pasos con CFG 1.0 y sampler euler / simple, lo que sugiere un modelo destilado o turbo optimizado para pocos pasos.

El entrenamiento se ha realizado como ajuste fino sobre Krea 2 Turbo, con el objetivo de incorporar un estilo anime y pixel-art propio, incluyendo palabras de activacion dedicadas (`seesee_elf`, `seesee_kitsune`) y estilos como pixel o 16Bit. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes text-to-image con estetica anime y pixel-art, incluyendo un look tipo Game Boy.
- Estilo personalizado mediante palabras de activacion: `seesee_elf` y `seesee_kitsune`.
- Control de estilo pixel-art mediante indicaciones como `pixel` o `16Bit` en el prompt.
- Generacion eficiente en 8 pasos con CFG 1.0, adecuada para iteracion rapida.
- Prompts en lenguaje natural (natural-language prompts).
- Integracion con ComfyUI mediante workflows incluidos.
- Soporte de multiples formatos y cuantizaciones para distintos tipos de GPU.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento (thinking mode); se trata de un modelo puramente generativo de imagen.

## Casos de uso

- Ilustracion anime para proyectos personales: el modelo genera imagenes con estetica anime coherente usando prompts en lenguaje natural y las palabras de activacion, lo que resulta adecuado para creadores que necesitan un estilo consistente sin entrenar su propio modelo.
- Creacion de assets pixel-art para videojuegos indie: gracias a las indicaciones `pixel` o `16Bit` y al look Game Boy, se pueden generar sprites y fondos con una estetica retro coherente para prototipos.
- Generacion rapida de conceptos en estudios pequenos: con solo 8 pasos y CFG 1.0, el modelo permite iterar bocetos visuales en segundos, lo que encaja en fases de exploracion de direccion artistica.
- Integracion en pipelines de ComfyUI: los workflows incluidos (`See-Krea2-Ultimate-v1.1.json`) permiten automatizar la generacion dentro de flujos de trabajo existentes, reutilizando el text encoder Qwen3-VL y el VAE Qwen-Image.
- Despliegue en GPUs de consumo: las versiones INT8 (13,15 GB), NVFP4 (7,67 GB) e INT4 (6,90 GB) permiten ejecutar el modelo en tarjetas RTX 30, 40 y 50 series, lo que facilita su uso en estaciones de trabajo locales.
- Prototipado de contenido para redes o comunidades: la generacion de variaciones estilizadas con palabras de activacion permite producir material visual rapido para publicaciones, siempre respetando la licencia comunitaria.
- Exploracion artistica de estilos retro: la combinacion de prompts naturales con indicaciones de pixel-art permite experimentar con esteticas de 8 y 16 bits sin necesidad de un pipeline adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica de forma explicita; como referencia, el peso de los archivos va de 6,90 GB (INT4 ConvRot) a 26,28 GB (BF16 master), a lo que hay que sumar el text encoder Qwen3-VL y el VAE Qwen-Image.
- GPU recomendadas segun build: INT8 ConvRot para RTX 30-series y posteriores; FP8 scaled para RTX 40-series y posteriores; MXFP8 para GPUs NVIDIA mas recientes con soporte de MXFP8; NVFP4 para RTX 50-series (Blackwell); INT4 ConvRot para VRAM baja o descarga minima; BF16 master como referencia sin cuantizar.
- Cabe en GPU de consumo: si, en las versiones INT8, FP8, NVFP4 e INT4, siempre que se disponga del soporte de cuantizacion correspondiente.
- Opciones de despliegue: ComfyUI (flujo principal documentado), con carpetas especificas para `diffusion_models/`, `text_encoders/` y VAE. No se documentan otros entornos como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| See-Krea2 Genesis V2 | Fine-tune text-to-image (anime/pixel-art) | no disponible | no aplica | krea-2-community-license | Hugging Face y Civitai |
| Krea 2 Turbo (base) | Modelo de difusion text-to-image | no disponible | no aplica | Krea 2 Community License | Hugging Face (`krea/Krea-2-Turbo`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre See-Krea2 Genesis V2 y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un fine-tune de un modelo base, puede heredar sesgos del modelo original.
- Riesgo de alucinacion visual: como modelo generativo de imagen, puede producir detalles incoherentes o artefactos, especialmente en composiciones complejas.
- Limitaciones de idioma: solo se declara soporte de ingles (`en`), por lo que los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: se rige por la Krea 2 Community License Agreement y la Acceptable Use Policy; el acceso es gated y requiere aceptar ambas. No es un producto oficial de Krea ni esta respaldado por la compania.
- El prompt negativo no tiene efecto con CFG 1.0, lo que limita el control fino sobre lo que se quiere evitar.
- Requiere componentes externos (text encoder Qwen3-VL y VAE Qwen-Image) que deben descargarse por separado.
- Algunas versiones cuantizadas (MXFP8, NVFP4, INT4 ConvRot) requieren loaders o soporte de hardware especifico, lo que puede limitar su despliegue en equipos antiguos.
- El modelo no cuenta con descargas registradas en el momento de la ficha, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SeeSee21/Krea-2-See-Krea2-Genesis
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Perfil del autor en Hugging Face: https://huggingface.co/SeeSee21
- Civitai (modelo): https://civitai.red/models/2846618
- Civitai (workflows): https://civitai.red/models/2936142
- YouTube del autor: https://www.youtube.com/@SeeSee-AI
- GitHub del autor: https://github.com/seesee75-commits
- Informacion de licencia de Krea 2: https://krea.ai/krea-2-licensing
