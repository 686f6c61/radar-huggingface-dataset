# SUSSYEATING/SDXL-Lightning-ConvRot

## Resumen

SDXL-Lightning-ConvRot es una familia de checkpoints cuantizados de tipo single-file para ComfyUI, derivados de ByteDance/SDXL-Lightning, un modelo de difusion de texto a imagen de 4 pasos basado en la arquitectura SDXL. El autor, SUSSYEATING, aplica una tecnica propia de cuantizacion denominada ConvRot, que combina rotacion de Hadamard por bloques, GPTQ con compensacion de error de Hessian, busqueda de clips por fila ponderada por Hessian y correccion de sesgo por calibracion, con el objetivo de reducir el peso del UNet sin degradar de forma apreciable la calidad de generacion. El modelo resuelve el problema del coste de VRAM y de almacenamiento de SDXL en entornos de produccion e inferencia local, ofreciendo tres niveles de precision: INT8, INT6 (W6A8) e INT4 (W4A8).

La relevancia actual reside en que mantiene intactos en FP16 los text encoders (CLIP-L y OpenCLIP-G), las capas Conv2d y el VAE, cuantizando unicamente las capas lineales del UNet, y en que los ficheros se cargan directamente en ComfyUI estandar (version 0.45.0 o superior) mediante kernels CUDA nativos, sin nodos adicionales. El repositorio ocupa 12,8 GB e incluye los tres checkpoints, comparativas visuales y metricas de fidelidad frente al modelo FP16 original.

La ficha se centra en las caracteristicas tecnicas verificables de la model card. No se dispone de informacion sobre el proceso de entrenamiento del modelo base mas alla de su naturaleza de modelo de difusion SDXL destilado a 4 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion SDXL (base SDXL-Lightning, destilado a 4 pasos); capas lineales cuantizadas, Conv2d y text encoders en FP16 |
| Parametros totales | no disponible (no se indica el recuento de parametros en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto a imagen; no hay ventana de contexto de tokens) |
| Tipos de cuantizacion | INT8 (W8A8), INT6 (W6A8), INT4 (W4A8 asimetrico); GPTQ con compensacion de error; ConvRot (rotacion de Hadamard por bloques) |
| Idiomas soportados | no disponible (el prompt textual depende de los text encoders CLIP-L y OpenCLIP-G, que no se detallan) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors single-file para ComfyUI (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base es SDXL-Lightning de ByteDance, un modelo de difusion latente con arquitectura UNet de SDXL destilado para generar imagenes en 4 pasos de muestreo. Sobre esa base, el autor aplica un pipeline de cuantizacion post-entrenamiento (PTQ) denominado ConvRot, que actua exclusivamente sobre las capas lineales del UNet. El proceso combina cuatro componentes: rotacion de Hadamard por bloques (ConvRot) para redistribuir la energia de activaciones y pesos, GPTQ con compensacion de error basada en la matriz de Hessian y orden de activaciones, busqueda de clips por fila ponderada por Hessian en el caso de INT8, busqueda de escalas de grupo en rejilla FP8 y codebooks Lloyd-Max para INT6 e INT4, y finalmente una correccion de sesgo calibrada.

Los text encoders (CLIP-L y OpenCLIP-G), las capas Conv2d y el VAE permanecen en FP16, de modo que la cuantizacion afecta solo a las 739 capas lineales del UNet. En los niveles INT6 e INT4, 658 de esas 739 capas se cuantizan en 6 o 4 bits, mientras que 81 capas pequenas con K=640 y la clave de deteccion de arquitectura `to_k` se mantienen en INT8 porque los kernels `w6a8` y `w4a8` de comfy-kitchen requieren que K sea multiplo de 256. No se documenta en la model card el dataset de calibracion, el numero de muestras usado ni si hubo entrenamiento adicional o fine-tuning; se trata, por tanto, de un proceso de cuantizacion post-entrenamiento sobre pesos ya destilados.

## Capacidades

- Generacion de imagenes texto a imagen en 4 pasos de muestreo, con resolucion de 1024x1024 en las evaluaciones publicadas.
- Compatibilidad directa con ComfyUI estandar mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0), usando kernels CUDA nativos de comfy-kitchen.
- Tres niveles de precision intercambiables (INT8, INT6, INT4) que permiten ajustar el equilibrio entre fidelidad y tamano del fichero.
- Inferencia con scheduler `sgm_uniform` documentada en las comparativas visuales.
- Mantiene intactos los text encoders CLIP-L y OpenCLIP-G y el VAE, por lo que conserva la interfaz de prompt del modelo base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.
- No se documentan capacidades multilingues especificas ni modos especiales como thinking, vision o audio.

## Casos de uso

- Generacion de imagenes en produccion con requisitos de VRAM ajustados: el checkpoint INT4 ocupa 3,77 GB frente a los 6,94 GB del FP16, lo que permite desplegar SDXL-Lightning en GPUs con menos memoria manteniendo el flujo de 4 pasos.
- Prototipado rapido en ComfyUI: al cargarse con el nodo `Load Checkpoint` nativo y sin nodos extra, se puede sustituir el checkpoint FP16 por el cuantizado sin rehacer el grafo.
- Servicios de generacion de imagenes por API con latencia baja: la velocidad medida en caliente es de 0,39 s por imagen en INT8, 0,44 s en INT6 y 0,43 s en INT4, adecuada para endpoints interactivos.
- Entornos de escritorio con GPU de consumo: el tamano reducido de los ficheros permite almacenar y cargar varias variantes en un mismo equipo sin agotar disco ni VRAM.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye scripts (`scripts/verify_sdxl_quant.py`) y metricas JSON que permiten reproducir la comparacion frente al FP16, util para investigadores que estudien PTQ en modelos de difusion.
- Pipelines de generacion por lotes donde el coste de almacenamiento importa: la reduccion del 32,0 % (INT8), 37,8 % (INT6) y 45,6 % (INT4) frente al FP16 abarata el despliegue de multiples instancias.
- Integracion en flujos de trabajo existentes de SDXL Base, Refiner o Turbo del mismo autor, ya que comparten el mismo esquema de cuantizacion ConvRot.

## Benchmarks y rendimiento

Metricas de fidelidad frente al FP16 sin cuantizar (`sdxl_lightning_4step.safetensors`), medidas sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3. La referencia BF16 sin cuantizar obtiene cosine 0,99348 (minimo 0,97744), SSIM 0,94868 (minimo 0,90096) y PSNR 32,76 dB (minimo 29,26 dB).

| Nivel de precision | Cosine media / min | SSIM media / min | PSNR media / min | Velocidad en caliente | Tamano |
|---|---|---|---|---|---|
| Full INT8 ConvRot | 0,99498 / 0,98800 | 0,95632 / 0,91929 | 33,38 / 27,99 dB | 0,39 s/imagen | 4,72 GB (-32,0 %) |
| Full INT6 ConvRot | 0,98989 / 0,95676 | 0,93520 / 0,84038 | 32,03 / 26,34 dB | 0,44 s/imagen | 4,31 GB (-37,8 %) |
| Full INT4 ConvRot | 0,96818 / 0,93316 | 0,85894 / 0,78216 | 25,44 / 22,99 dB | 0,43 s/imagen | 3,77 GB (-45,6 %) |

No se han publicado resultados de benchmarks estandar de generacion (FID, CLIP score, etc.) en la informacion disponible; las metricas anteriores son de fidelidad respecto al modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no se detalla en la model card; el tamano del fichero (3,77 a 4,72 GB) es un limite inferior orientativo, pero la VRAM real depende de la resolucion, el batch y el runtime de ComfyUI.
- GPU recomendadas: no especificadas por el autor. Los kernels CUDA de comfy-kitchen requieren una GPU NVIDIA compatible; no se documentan modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido de los checkpoints, pero no se confirma en la informacion disponible.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels nativos comfy-kitchen. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este formato).
- Latencia y throughput: 0,39 s/imagen (INT8), 0,44 s/imagen (INT6) y 0,43 s/imagen (INT4) en caliente, segun la medicion del autor sobre 8 prompts a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Lightning-ConvRot INT8 | no disponible | no aplica | safetensors 4,72 GB | Open RAIL++-M | Hugging Face, 158 descargas |
| SDXL-Lightning-ConvRot INT6 | no disponible | no aplica | safetensors 4,31 GB | Open RAIL++-M | Hugging Face |
| SDXL-Lightning-ConvRot INT4 | no disponible | no aplica | safetensors 3,77 GB | Open RAIL++-M | Hugging Face |
| ByteDance/SDXL-Lightning (FP16) | no disponible | no aplica | safetensors 6,94 GB | Open RAIL++-M | Hugging Face (modelo base) |
| SUSSYEATING/SDXL-Turbo-ConvRot | no disponible | no aplica | safetensors cuantizado | Stability AI Community License | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparativos frente a otras tecnicas de cuantizacion de SDXL (por ejemplo, variantes GGUF o diffusers con bitsandbytes) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: en INT4 el SSIM medio cae a 0,85894 y el PSNR a 25,44 dB, con minimos de 0,78216 y 22,99 dB, lo que puede producir diferencias visibles frente al FP16 en algunas imagenes.
- No se documenta el dataset de calibracion ni su cobertura, por lo que el sesgo de calibracion y el comportamiento fuera de la distribucion de prompts evaluados son desconocidos.
- El modelo hereda los sesgos del modelo base SDXL-Lightning y de sus datos de entrenamiento, no descritos en la model card.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion, especialmente en INT4.
- Restricciones de licencia: CreativeML Open RAIL++-M incluye restricciones de uso (uso prohibido para determinadas finalidades recogidas en la licencia); cualquier redistribucion debe incluir `LICENSE.md` y `NOTICE`.
- Requiere ComfyUI >= v0.45.0 y kernels comfy-kitchen; no es un checkpoint generico compatible con diffusers sin conversion.
- Las 81 capas con K=640 y la clave `to_k` permanecen en INT8 en los niveles INT6 e INT4 por limitaciones de los kernels, por lo que la reduccion de tamano no es proporcional al numero de bits.
- No hay informacion sobre idiomas soportados en los prompts ni sobre el rendimiento con prompts no ingleses.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Modelo base: https://huggingface.co/ByteDance/SDXL-Lightning
- SDXL Base 1.0 ConvRot (mismo autor): https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- SDXL Refiner 1.0 ConvRot (mismo autor): https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- SDXL Turbo ConvRot (mismo autor): https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/LICENSE.md
- Aviso de atribuciones: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/NOTICE
- Script de verificacion: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/scripts/verify_sdxl_quant.py
- Metricas INT8: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/g4_lightning_int8_summary.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/g4_lightning_int6_summary.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/g4_lightning_int4_summary.json
