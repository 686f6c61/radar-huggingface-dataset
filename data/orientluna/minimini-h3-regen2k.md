# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K es un checkpoint derivado de MiniMax-H3, publicado por OrientLuna, especializado en superresolucion y refinado latente de video (video-to-video) para llevar contenido a 1080p y 2K. Se construye sobre el modelo base `MiniMaxAI/MiniMax-H3` e incorpora los adaptadores de refinado de `Efficient-Large-Model/Open-H3-Regenerate-2K`, combinando ambos en una base podada con cuantizacion mixta W3A8/W4A8 y SVDQuant. El resultado es un motor compacto de 8,8 GiB que ejecuta una etapa de refinado Stage-2 sobre latentes ya escalados en una pasada previa (Pass-1).

Su relevancia practica esta en el equilibrio entre calidad y coste: reduce el peso del modelo frente al base y permite ejecutar refinado a 1080p en una RTX 4090 con un consumo de VRAM que, en modo streaming, se mantiene por debajo de 16 GiB. Ademas incorpora perfiles de ruido (`regen_profiles.json`) que permiten priorizar la fidelidad de texto CJK en rotulos (por ejemplo, `居酒屋` o `ラーメン`) frente a la generacion de microtextura, un problema habitual en pipelines de superresolucion de video cuando se reinyecta ruido de forma agresiva.

El modelo no es un generador de video de texto a video, sino una pieza de un pipeline mayor: requiere el runtime OrbitX2V y el plugin de ComfyUI `ComfyUI-OrbitX2V`, ademas de VAE y upscaler companeros. Su licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint derivado de MiniMax-H3 con adaptadores de refinado de Open-H3-Regenerate-2K; base podada con FFN de anchura `[8960, 14336]`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta W3A8 / W4A8 con SVDQuant |
| Idiomas soportados | No disponible (el modelo opera sobre video; se documenta preservacion de texto CJK e ingles en rotulos) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-regen2k-svdq-v1.0.safetensors`, 8,8 GiB) + `regen_profiles.json` |

## Arquitectura y entrenamiento

El checkpoint es un refinador latente de segunda etapa: toma latentes escalados por un upscaler 3D convolucional (`minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors`) y aplica un proceso de re-ruido y denoizado controlado por una programacion de sigmas. La base esta podada y cuantizada en precision mixta W3A8/W4A8 con SVDQuant, con anchuras de FFN de `[8960, 14336]`, lo que explica el tamano compacto de 8,8 GiB frente al modelo original. Los adaptadores de refinado provienen de Open-H3-Regenerate-2K y se integran en esa base podada.

La innovacion principal documentada es la gestion del ruido de arranque de la etapa Stage-2. Con `t_start = 0.909375` (perfil `creative`) se reinyecta ruido de forma agresiva sobre los latentes de Pass-1, lo que degrada rotulos CJK. Bajando el ruido inicial a `t_start = 0.50` (`balanced`) o `t_start = 0.30` (`text_preserve`) se preserva la legibilidad del texto con el mismo coste de 3 pasos de refinado, a cambio de algo de microtextura sintetizada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Superresolucion y refinado de video de 1080p y 2K a partir de latentes ya escalados (video-to-video).
- Refinado latente en 3 pasos con programacion de sigmas configurable mediante `regen_profiles.json`.
- Preservacion de texto CJK e ingles en rotulos y carteles (perfiles `balanced` y `text_preserve`).
- Perfil `creative` orientado a mayor sintesis de microtextura, con riesgo de distorsion de texto.
- Integracion en ComfyUI mediante el plugin `ComfyUI-OrbitX2V` y el nodo `OrbitX2VLoadH3UNET`.
- Decodificacion VAE rapida con `fast_h3_vae_noncausal_24l_bf16.safetensors` (unos 10,5 s para 1080p frente a unos 33,8 s con el VAE estandar de 36 capas).
- Modo streaming por ventanas para reducir el pico de VRAM.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Restauracion y escalado de metraje a 1080p: el modelo refina latentes previamente escalados y devuelve video de mayor resolucion con detalle reconstruido, adecuado para archivos o material de baja resolucion.
- Escalado a 2K en produccion con VRAM limitada: el modo streaming (`keep=8` a 2K, unos 14,06 GiB; `window3 keep=36`, unos 13,08 GiB) permite ejecutar la etapa Stage-2 en GPUs de 16 GiB.
- Postproduccion de escenas con rotulacion: usando el perfil `text_preserve` se mantiene la legibilidad de carteles y letreros en chino, japones e ingles, critico en planos de calle o entornos urbanos.
- Pipelines de video en ComfyUI: el flujo `minimini_h3_regen2k_1080p_balanced.json` conecta el upscaler latente y la programacion manual de sigmas, lo que facilita integrarlo en grafos de postproduccion existentes.
- Refinado de material generado por IA: se puede aplicar como segunda etapa sobre video sintetizado para recuperar detalle y coherencia en texturas finas (por ejemplo, ceramica sin vidriar, documentado en las demos).
- Prototipado e investigacion en superresolucion de video: el checkpoint compacto y los perfiles de sigma permiten experimentar con el equilibrio entre fidelidad de texto y microtextura sin reentrenar.
- Validacion de calidad en entornos con GPU de consumo: al caber en una RTX 4090 con perfil `balanced`, sirve para pruebas de calidad antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de tiempo y VRAM del autor, no benchmarks academicos estandar.

| Perfil | Sigmas (3 pasos) | VAE | Refinado + decodificacion 1080p (RTX 4090) | VRAM pico |
|---|---|---|---|---|
| `creative` | `[0.9094, 0.8571, 0.6667, 0.0]` | Fast 24L | 176,26 s + 10,46 s (`keep=50`) / 175,76 s + 9,71 s (`keep=32`) | 14,38 GiB / 12,92 GiB |
| `balanced` | `[0.50, 0.30, 0.12, 0.0]` | Fast 24L | 176,04 s + 10,54 s (`keep=50`) | 18,07 GiB |
| `text_preserve` | `[0.30, 0.18, 0.08, 0.0]` | Fast 24L | 176,01 s + 10,54 s (`keep=50`) | 18,07 GiB |

Mediciones adicionales de VRAM en streaming: `keep=32` a 1080p, 12,92 GiB; `keep=8` a 2K, 14,06 GiB; `window3 keep=36` a 2K, 13,08 GiB. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,07 GiB en modo completo sin chunking (`keep=50`) a 1080p en RTX 4090; 12,92 GiB con `keep=32` a 1080p; 14,06 GiB con `keep=8` a 2K; 13,08 GiB con `window3 keep=36` a 2K.
- GPU recomendadas: RTX 4090 para los datos medidos; para 2K sin streaming se requiere mas de 18 GiB, por lo que conviene una A100 o H100 si no se usa streaming.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GiB) con cualquiera de los perfiles documentados; en GPUs de 16 GiB solo con modos streaming.
- Opciones de despliegue: runtime `OrbitX2V` v0.4.0 (`pip install orbit-x2v[dense]`) y plugin de ComfyUI `ComfyUI-OrbitX2V`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: refinado de unos 176 s mas decodificacion de unos 10,5 s para 1080p en RTX 4090; la decodificacion con VAE rapido de 24 capas es aproximadamente 3,2 veces mas rapida que con el VAE estandar de 36 capas (10,5 s frente a 33,8 s).
- Modelos companeros necesarios: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `minimax_h3_audio_vae_fp32.safetensors` de `Comfy-Org/MiniMax-H3`; upscaler latente y VAE rapido de `Efficient-Large-Model/Open-H3-Regenerate-2K`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniMini-H3-Regen2K | Refinador latente video-to-video | 8,8 GiB (checkpoint) | No disponible | MiniMax H3 Community License | Base podada W3A8/W4A8 + SVDQuant, perfiles de sigma |
| Open-H3-Regenerate-2K | Refinador Stage-2 (origen de adaptadores) | No disponible | No disponible | No disponible | Fuente de los adaptadores de refinado y del VAE rapido |
| MiniMax-H3 | Modelo base de video | No disponible | No disponible | MiniMax H3 Community License | Modelo completo del que deriva el checkpoint |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el runtime OrbitX2V v0.4.0, el plugin de ComfyUI y varios modelos companeros (VAE de video, VAE de audio, upscaler latente, VAE rapido).
- Opera solo sobre latentes ya escalados por una etapa Pass-1; no genera video desde cero ni desde texto.
- El perfil `creative` distorsiona texto CJK (documentado: `RAMEN` pasa a `RARIEN`); para escenas con rotulacion hay que usar `balanced` o `text_preserve`.
- Licencia MiniMax H3 Community License Agreement con restricciones territoriales; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones multilingues; los idiomas soportados figuran como no disponibles.
- El checkpoint es una modificacion de terceros (OrientLuna) sobre modelos de MiniMax y Efficient-Large-Model; la calidad depende de la compatibilidad exacta con las versiones de runtime y modelos companeros indicadas.
- El consumo de VRAM en modo completo supera los 16 GiB, lo que excluye GPUs de consumo de gama media sin streaming.
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelos companeros Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
