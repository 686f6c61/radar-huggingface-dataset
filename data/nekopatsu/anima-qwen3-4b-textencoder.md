# NekoPatsu/Anima-Qwen3-4B-TextEncoder

## Resumen

Anima-Qwen3-4B-TextEncoder es un text encoder cuantizado derivado de Qwen/Qwen3-4B, publicado por el usuario NekoPatsu. Su proposito es sustituir al text encoder Qwen3-0.6B que Anima (modelos de difusion de 2B y 2.9B) utiliza por defecto en Stable Diffusion WebUI Forge - Neo, sin necesidad de mantener el modelo pequeno en memoria. Se distribuye como pesos safetensors ya cuantizados con recetas de precision mixta (W8A8, W6A8, W4A8) calibradas a partir de pesos FP16 sin perdida.

El modelo incorpora un puente de proyeccion Ridge alineado por token (2560 a 1024 dimensiones) que adapta las representaciones de Qwen3-4B al espacio del `llm_adapter` de Anima. Segun la model card, la validacion del puente alcanza un coseno de 0.9884 y la similitud de condicionamiento respecto a Q8_0 llega a 0.9996 en la variante w8a8mixed. Al compartir el vocabulario exacto de 151.936 tokens con Qwen3-0.6B, la alineacion es 1 a 1 sin necesidad de ajustes manuales de escala.

Es relevante porque permite usar un text encoder de 4B parametros en pipelines de generacion de imagenes anime con requisitos de VRAM moderados (3,94 a 5,35 GB para el text encoder) y porque el mismo archivo sirve tanto para Anima como para pipelines nativos de Qwen3-4B con salida de 2560 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), cuantizacion mixta por capas con ConvRot + Block-Hessian GPTQ |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 uniforme (INT8), mixta W8A8/W6A8, mixta W4A8/W5A8/W6A8; tambien admite GGUF Q2_K-Q8_0, IQ*, UD-*, y safetensors BF16/FP8/BNB mediante el puente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 embed/norm/bridge + capas lineales cuantizadas) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B (concretamente de los pesos `Qwen3-4B-2507-Instruct-Uncensored-HauhauCS-Aggressive-FP16`) y aplica una cuantizacion post-entrenamiento de precision mixta sobre las 252 capas lineales. La receta `w8a8mixed` mantiene 25 capas en BF16 (las "golden layers" `[0,1,6,16,35]` segun el esquema Unsloth Dynamic), 129 capas en W8A8 ConvRot y 98 en W6A8 ConvRot. La variante `w4a8mixed` sigue el layout 1 a 1 de Unsloth UD-Q4_K_XL con 48 capas W6A8, 30 W5A8 y 174 W4A8 usando codebook k-means. La calibracion se realizo contra `anima_baseV10_txt` sobre 1.000 prompts diversos de anime, Danbooru y lenguaje natural (71.912 tokens).

La innovacion principal es el puente Ridge embebido de 2560 a 1024 dimensiones, calculado en forma cerrada en float64, que alinea cada embedding de token con el espacio del adaptador LLM de Anima. Esto evita los sliders de calibracion manual que requieren otros swaps entre generaciones. El paquete incluye tambien un puente independiente (`anima_qwen3_4b_bridge.safetensors`, 5 MB) para usar archivos GGUF o FP8 de Qwen3-4B sin cuantizar, y una extension de Forge-Neo (`sd-forge-anima-qwen3-4b.zip`) que enruta automaticamente Qwen3-4B en Anima sin modificar el nucleo.

## Capacidades

- Codificacion de texto para condicionamiento en pipelines de difusion (Anima 2B y 2.9B) con activacion automatica del puente embebido.
- Funcionamiento directo en pipelines nativos de Qwen3-4B (Z-Image, Flux2-Klein) con salida completa de 2560 dimensiones.
- Compatibilidad con archivos GGUF estandar de Qwen3-4B (Q2_K a Q8_0, IQ*, UD-*, FP16) y safetensors BF16/FP8/BNB mediante el puente independiente.
- Soporte de cuantizacion INT8 con TensorCore CUDA (`TensorWiseINT8Layout`, `AsymW4A8Int8Layout`) a traves de comfy-kitchen.
- Carga rapida: 0,49 s para la variante INT8 uniforme y 1,08-1,32 s para las variantes mixtas.
- Capacidades generativas del modelo base Qwen3-4B (texto, razonamiento, codigo) no documentadas en esta ficha; el artefacto esta orientado a codificacion de texto.

## Casos de uso

- Generacion de imagenes anime en Forge - Neo: sustituir Qwen3-0.6B por este text encoder de 4B en el desplegable VAE/Text Encoder permite obtener condicionamiento de mayor capacidad sin mantener dos modelos cargados, gracias al puente embebido.
- Despliegue con VRAM ajustada: la variante w4a8mixed ocupa 2,81 GiB en disco y unos 3,94 GB de VRAM para el text encoder, lo que permite ejecutar Anima en GPUs consumer con margen para el UNet y el VAE.
- Sustitucion en pipelines Qwen3-4B nativos: usar el mismo archivo en Z-Image o Flux2-Klein aprovechando la salida de 2560 dimensiones, sin recalibrar.
- Flujos con GGUF existentes: reutilizar un Qwen3-4B GGUF ya descargado (Q4_K_M, Q8_0, etc.) junto al puente independiente de 5 MB en lugar de descargar los safetensors cuantizados.
- Prototipado rapido en Forge-Neo: la variante INT8 uniforme carga en 0,49 s, adecuada para sesiones iterativas donde el tiempo de arranque del text encoder es critico.
- Investigacion sobre cuantizacion de text encoders: las recetas documentadas (ConvRot, Block-Hessian GPTQ, k-means codebook) y las metricas de similitud de condicionamiento (0,9996 y 0,9933) sirven como referencia para evaluar tecnicas de precision mixta en codificadores de difusion.

## Benchmarks y rendimiento

| Metrica | w8a8mixed | INT8 uniforme | w4a8mixed |
|---|---|---|---|
| Tamano en disco | 4,19 GiB | 4,12 GiB | 2,81 GiB |
| VRAM (text encoder) | ~5,35 GB | ~5,28 GB | ~3,94 GB |
| Tiempo de carga | 1,32 s | 0,49 s | 1,08 s |
| Similitud de condicionamiento vs Q8_0 | 0,9996 | no disponible (21,8 dB PSNR) | 0,9933 |
| Validacion del puente | cos = 0,9884, MSE = 0,3462 | cos = 0,9884, MSE = 0,3462 | cos = 0,9884, MSE = 0,3462 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el artefacto es un text encoder y las metricas reportadas son de fidelidad de condicionamiento.

## Requisitos de hardware

- VRAM estimada para el text encoder: 5,35 GB (w8a8mixed), 5,28 GB (INT8) o 3,94 GB (w4a8mixed), adicional a la VRAM del modelo de difusion y del VAE.
- GPU compatible: NVIDIA Turing (SM 7.5) o superior; se requiere soporte de TensorCore INT8 CUDA para los layouts `TensorWiseINT8Layout` y `AsymW4A8Int8Layout`.
- Cabe en GPUs consumer con al menos 8 GB de VRAM si se usa la variante w4a8mixed junto a un UNet de Anima 2B; las variantes de 8 bits requieren mas margen.
- Software: Forge - Neo con `comfy-kitchen >= 0.2.43`; la extension `sd-forge-anima-qwen3-4b.zip` se extrae en `extensions/`.
- Latencia y throughput de generacion no disponibles; solo se documentan tiempos de carga del text encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (TE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima-Qwen3-4B-TextEncoder (w4a8mixed) | 4B | no disponible | ~3,94 GB | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (por defecto en Anima) | 0,6B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-4B (base sin cuantizar) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con Qwen3-0.6B es la mas directa: este artefacto lo sustituye con 4B parametros y un puente de alineacion validado a coseno 0,9884, a cambio de mayor VRAM. Frente a Qwen3-4B sin cuantizar, ofrece un tamano reducido (2,81-4,19 GiB) y el puente embebido para Anima, pero no es un sustituto generalista del modelo base para tareas de generacion de texto.

## Limitaciones y advertencias

- El artefacto esta disenado como text encoder para difusion; no se documentan sus capacidades generativas como LLM y no debe asumirse equivalencia con Qwen3-4B en tareas de texto.
- La model card no detalla sesgos, tasas de alucinacion ni cobertura idiomatica del modelo; no disponible.
- Requiere Forge - Neo y `comfy-kitchen >= 0.2.43`; no funciona en otras interfaces sin la extension o el puente adecuados.
- Necesita GPU NVIDIA Turing o superior; sin soporte TensorCore INT8 los layouts cuantizados no son utilizables.
- La calibracion se realizo sobre prompts de anime, Danbooru y lenguaje natural; el rendimiento fuera de ese dominio no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de una variante "Uncensored" de terceros cuyo origen conviene verificar antes de desplegar en produccion.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia (13 de diciembre de 2026), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Qwen3-4B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Forge - Neo (repositorio): https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
