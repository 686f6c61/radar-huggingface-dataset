# Ouinche/kromoss-mlx-q4

## Resumen

Kromoss 5B (MLX 4-bit Q4-G64) es una cuantizacion de 4 bits en formato MLX del modelo de difusion texto-a-imagen `lodestones/Kromoss`, un fine-tune de `OpenMOSS-Team/MOSS-Image-SFT`. Lo publica el desarrollador Ouinche dentro del proyecto DiffusionBear, un estudio grafico para macOS, y su objetivo es hacer viable la generacion de imagenes de un modelo de 5.000 millones de parametros en Macs con Apple Silicon y 16 GB de memoria unificada, un hardware que de otro modo no podria cargar los pesos en BF16 (10,16 GB solo el transformer).

El paquete incluye el transformer DiT cuantizado a 4 bits afines con `group_size=64`, un LoRA DMD2 de 8 pasos de rango 128, el VAE FLUX.2 en BF16 y el tokenizer Qwen 3.5; en total unos 4,02 GiB. El text encoder se distribuye aparte como repositorio hermano (`Ouinche/moss-image-qwen3.5-te-mlx-q8g64`, en Q8, ~10 GB), de modo que quien ya tenga instalado MOSS-Image no lo vuelva a descargar.

Es relevante porque demuestra que la inferencia de modelos de difusion de escala media es posible en hardware de consumo Apple sin GPU dedicada, a costa de tiempos de generacion altos: 354 s para 1024x1024 en 8 pasos y 149 s para 512x768 en 8 pasos sobre un M1 de 16 GB. La licencia es Apache-2.0 y los idiomas declarados son ingles, chino y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE FLUX.2 (`AutoencoderKLFlux2`, decoder de 4 canales `[96,192,384,384]`) y text encoder Qwen 3.5 |
| Parametros totales | 5B (transformer DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el contexto lo fija el text encoder Qwen 3.5) |
| Tipos de cuantizacion | MLX 4-bit afines, `group_size=64` (transformer); BF16 (VAE); Q8-G64 en el text encoder hermano |
| Idiomas soportados | en, zh, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); transformer 2,66 GiB, LoRA DMD2 1,11 GiB, VAE 238 MiB, tokenizer 19 MiB |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de 5.000 millones de parametros que genera latentes que decodifica un VAE de FLUX.2 en BF16. El scheduler es FlowMatch con `shift=5.0` y `training_shift=1.0`. El text encoder es Qwen 3.5 con plantilla de chat, distribuido en Q8 como repositorio separado. La decodificacion se hace en tres etapas (`te -> dit -> vae`) en ejecucion pura MLX.

El checkpoint base `lodestones/Kromoss` es un fine-tune de `OpenMOSS-Team/MOSS-Image-SFT`, e incluye un LoRA DMD2 de rango 128 entrenado para destilar la generacion en 8 pasos. Esta version no entrena nada nuevo: solo cuantiza el transformer a 4 bits afines con grupo de 64 y empaqueta el resto de componentes. La model card no detalla el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo upstream y no se reproducen aqui.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de 512x768 y 1024x1024.
- Generacion rapida en 8 pasos con CFG 1.0 usando el LoRA DMD2 incluido.
- Generacion estandar en 50 pasos con CFG 3.0 y `uncond_skip_layers=[22]` sin LoRA.
- Soporte de prompts en ingles, chino y frances.
- Renderizado de texto dentro de la imagen (el ejemplo de referencia genera un cartel con la palabra KROMOSS).
- Estilos ilustrados complejos: el ejemplo botanico produce linea de tinta fina, aguadas de acuarela y tipografia limpia.
- Control de semilla para reproducibilidad (con la salvedad de que MLX y torch generan ruido latente distinto para la misma semilla).
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es un modelo puramente generativo de imagen.

## Casos de uso

- Ilustracion editorial en Mac: un disenador con un MacBook de 16 GB puede generar ilustraciones botanicas o de estilo acuarela a 512x768 en unos 149 s, suficiente para iterar bocetos sin salir del portatil.
- Prototipado de conceptos en estudio pequeno: con la ruta de 8 pasos y CFG 1.0 se obtienen variantes rapidas de una idea antes de encargar el render final a un modelo mayor en la nube.
- Generacion de carteles y rotulos: el modelo compone texto legible dentro de la imagen, util para mockups de carteles, portadas o materiales promocionales con tipografia integrada.
- Localizacion de creatividades para mercados en, zh y fr: el soporte multilingue permite generar la misma escena con prompts en los tres idiomas sin cambiar de modelo.
- Integracion en DiffusionBear: al seleccionar Kromoss 5B en la GUI se descargan solo ~3,8 GiB incrementales si ya se tiene el text encoder, VAE y tokenizer de MOSS-Image, lo que simplifica el flujo en produccion interna.
- Experimentacion e investigacion en Apple Silicon: sirve para medir el coste real de cuantizar un DiT de 5B a 4 bits y comparar calidad frente al BF16 oficial con la misma semilla y prompt.
- Generacion por lotes en segundo plano: con 354 s por imagen a 1024x1024 en 8 pasos, es viable dejar colas nocturnas en un M1 de 16 GB para producir un lote pequeno de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tiempos de inferencia medidos en un MacBook Pro M1 de 16 GB:

| Configuracion | Resolucion | Pasos | CFG | Tiempo total | Carga del modelo |
|---|---|---|---|---|---|
| MLX Q4-G64 + LoRA DMD2 | 1024x1024 | 8 | 1.0 | 353,90 s | 6,08 s |
| MLX Q4-G64 sin LoRA | 1024x1024 | 50 | 3.0 | 4125,85 s | 6,92 s |
| MLX Q4-G64 + LoRA DMD2 | 512x768 | 8 | 1.0 | 148,65 s | 4,76 s |

## Requisitos de hardware

- Memoria unificada: disenado para Macs con 16 GB; el paquete ocupa ~4,02 GiB y el text encoder Q8 hermano ~10 GB, por lo que conviene tener ambos en disco y cargarlos por etapas.
- GPU: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte CUDA en este repositorio.
- Cabe en GPU de consumo Apple: si, el objetivo declarado es un M1 de 16 GB. En GPUs NVIDIA no aplica el formato MLX.
- Despliegue: libreria MLX y la aplicacion DiffusionBear (macOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este formato.
- Latencia: ~354 s por imagen a 1024x1024 en 8 pasos y ~149 s a 512x768 en 8 pasos en un M1 de 16 GB; la ruta de 50 pasos supera los 68 minutos por imagen.
- Throughput: no disponible mas alla de los tiempos por imagen citados.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kromoss 5B MLX Q4-G64 (este) | 5B | safetensors MLX 4-bit | 512x768 y 1024x1024 | Apache-2.0 | Hugging Face, DiffusionBear |
| lodestones/Kromoss (BF16) | 5B | safetensors BF16 | 512x768 y 1024x1024 | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | safetensors | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre estas variantes; la unica comparacion documentada es visual (imagenes de referencia del gato con cartel) y de tiempos.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar el detalle fino frente al BF16 oficial; la model card solo ofrece comparacion visual, no metricas.
- Los tiempos de generacion son muy altos para uso interactivo: 354 s por imagen a 1024x1024 en el modo rapido y mas de una hora en el modo de 50 pasos.
- La misma semilla no produce la misma imagen que en torch, porque MLX y torch generan ruido latente distinto; la reproducibilidad entre implementaciones no esta garantizada.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin conversion.
- Idiomas limitados a en, zh y fr; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion visual y de texto mal formado en rotulos, comun en modelos de difusion; no se aportan evaluaciones cuantitativas.
- Sesgos del dataset de entrenamiento del modelo upstream no documentados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero se deben mantener los avisos de atribucion a lodestones/Kromoss, OpenMOSS, Alibaba Cloud (tokenizer Qwen 3.5) y Ouinche/DiffusionBear recogidos en el fichero NOTICE.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Ouinche/kromoss-mlx-q4
- Modelo base: https://huggingface.co/lodestones/Kromoss
- Modelo upstream de arquitectura: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Text encoder hermano: https://huggingface.co/Ouinche/moss-image-qwen3.5-te-mlx-q8g64
- Tokenizer Qwen 3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio DiffusionBear: https://github.com/OuincheWinch/DiffusionBear
- Sitio web: https://www.diffusionbear.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
