# QuantFunc/Moss-Quantfunc-4bit

## Resumen

Moss-Quantfunc-4bit es una cuantizacion de 4 bits del modelo de generacion y edicion de imagenes MOSS-Image, desarrollada por QuantFunc a partir del checkpoint OpenMOSS-Team/MOSS-Image-SFT. El paquete distribuye variantes en formato INT4 v3 para GPUs Turing, Ampere y Ada (SM75, SM86 y SM89) y NVFP4 para GPUs Blackwell (SM120), con el backbone DiT comprimido de 16 bits a entre 2,83 y 3,10 GiB. El modelo cubre tanto generacion texto-a-imagen como edicion con multiples referencias (de dos a cuatro imagenes).

La propuesta principal es reducir el peso del modelo aproximadamente 4x respecto a los pesos de 16 bits y casi 2x respecto a INT8 ConvRot, manteniendo la aceleracion destilada de 4 pasos (CFG = 1,0) integrada en los checkpoints de T2I y de edicion. Segun las mediciones del autor en silicio real (T4, A10G, L40S y RTX PRO 6000 Blackwell), el bloque DiT se ejecuta entre 1,41x y 2,12x mas rapido que la linea base INT8 ConvRot, segun la arquitectura.

Es relevante porque permite ejecutar un DiT de generacion y edicion de imagenes en GPUs de consumo de generaciones anteriores (RTX 20/30/40) y en GPUs de centros de datos como T4, A10, L4 o L40S, con un footprint de pesos de apenas 2,83 GiB, y sin necesidad de apilar LoRAs adicionales de aceleracion. Para Blackwell ofrece kernels nativos NVFP4 sobre Tensor Cores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), variante destilada de 4 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen / edicion de imagen) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89) y NVFP4 (SM120) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 archivos: T2I y Edit en variantes int4 y nvfp4) |

## Arquitectura y entrenamiento

El modelo base, MOSS-Image-SFT, es un Diffusion Transformer (DiT) para generacion y edicion de imagenes. QuantFunc lo cuantiza a 4 bits mediante dos esquemas propios: INT4 v3, con kernels dedicados para Turing, Ampere y Ada, y NVFP4, con kernels nativos de Tensor Cores para Blackwell. Los pesos del backbone DiT pasan de 16 bits a 2,83 GiB en INT4 v3 y 3,10 GiB en NVFP4. La aceleracion de 4 pasos esta fusionada directamente en los checkpoints (tanto T2I como Edit), por lo que no requiere LoRAs adicionales; el propio autor advierte de no apilar un LoRA de 4 pasos extra encima.

La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de alineacion (RLHF/DPO). El detalle tecnico disponible se centra en la cuantizacion y su rendimiento: los kernels INT4 v3 eliminan el coste de ramas auxiliares, y las mediciones comparativas se realizaron comparando bloques DiT completos frente a una linea base INT8 ConvRot, con la version QuantFunc PC Engine >= 0.0.28.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en 4 pasos con CFG = 1,0.
- Edicion de imagenes con multiples referencias (2 a 4 imagenes de referencia).
- Image-to-image.
- Ejecucion local en GPUs NVIDIA de consumo (RTX 20/30/40/50) y de centro de datos (T4, A10, L4, L40S, RTX PRO 6000 Blackwell).
- Integracion con ComfyUI mediante el plugin ComfyUI-QuantFunc (v0.0.22 o superior) y con la libreria diffusers mediante MossImagePipeline.
- Soporte adicional via Python SDK de QuantFunc, segun los enlaces de la model card.

## Casos de uso

- Generacion de imagenes local en equipos con GPUs de consumo: con pesos de 2,83 GiB en INT4 v3, el modelo cabe en RTX 20/30/40 con margen para el resto del pipeline de difusion, y la destilacion a 4 pasos reduce mucho el coste por imagen respecto a un muestreo clasico de decenas de pasos.
- Edicion fotografica con multiples referencias: la variante Edit 4-step acepta de 2 a 4 imagenes de referencia, lo que permite tareas como transferencia de estilo manteniendo sujeto, combinacion de elementos o edicion guiada por varias fuentes en un flujo de postproduccion.
- Prototipado rapido de flujos en ComfyUI: gracias al plugin ComfyUI-QuantFunc y a la integracion en ComfyUI, se puede conectar el nodo cargador cuantizado y mantener el resto del workflow existente, sustituyendo solo el loader.
- Despliegue en servidores con T4 o A10: al ser variantes INT4 v3 medidas en esas GPUs (1,53x-2,12x de speedup en Turing y 1,41x-1,93x en Ampere frente a INT8 ConvRot), resultan adecuadas para servicios de generacion de imagenes sobre infraestructura de inferencia económica con estas aceleradoras.
- Generacion de contenido para marketing y redes sociales: imagenes verticales 1080p mostradas en la model card, generadas localmente con 4 pasos y CFG 1,0, ilustran un flujo viable para produccion de assets en lotes.
- Investigacion sobre cuantizacion de difusion: el paquete sirve como referencia reproducible para estudiar el impacto de INT4 v3 y NVFP4 en calidad visual y latencia, con comparativas publicadas frente a INT8 ConvRot en cuatro generaciones de GPU NVIDIA.
- Integracion en pipelines Python con diffusers: mediante MossImagePipeline se puede automatizar la generacion de imagenes dentro de aplicaciones o backends sin depender de la interfaz de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad visual (FID, CLIP score, etc.) en la informacion disponible. La model card si publica mediciones de velocidad en silicio real:

| Arquitectura GPU (silicio de referencia) | Formato 4-bit | Speedup del bloque DiT vs INT8 ConvRot | Tamano de pesos del DiT MOSS |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 (`_int4`) | 1,53x - 2,12x | 2,83 GiB |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 (`_int4`) | 1,41x - 1,93x | 2,83 GiB |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 (`_int4`) | 1,47x - 1,80x | 2,83 GiB |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 (`_nvfp4`) | 1,49x - 1,84x | 3,10 GiB |

Las mediciones se realizaron sobre bloques DiT completos en T4, A10G, L40S y RTX PRO 6000 Blackwell frente a la linea base INT8 ConvRot, con QuantFunc PC Engine >= 0.0.28.

## Requisitos de hardware

- VRAM estimada para los pesos del DiT: 2,83 GiB en INT4 v3 y 3,10 GiB en NVFP4; la VRAM total necesaria para inferencia incluye ademas activaciones y el resto del pipeline (no se especifica cifra total en la informacion disponible). El repositorio completo ocupa 12,7 GB, pero una ejecucion solo necesita la variante descargada.
- GPUs recomendadas por variante:
  - INT4 v3: RTX 20 (Turing, SM75), RTX 30 (Ampere, SM86), RTX 40 (Ada, SM89), T4, A10, L4, L40S y RTX 6000 Ada.
  - NVFP4: RTX 50 (Blackwell, SM120), de RTX 5060 Ti a RTX 5090, y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en toda la familia RTX 20/30/40 con INT4 v3 y en RTX 50 con NVFP4.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-QuantFunc (v0.0.22+, Engine >= 0.0.28) y diffusers con MossImagePipeline; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no se publica latencia total por imagen ni throughput; solo los speedups del bloque DiT frente a INT8 ConvRot indicados en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Moss-Quantfunc-4bit (INT4 v3) | DiT cuantizado 4 bits, T2I + edicion | 2,83 GiB (DiT) | Apache 2.0 | safetensors | Hugging Face (QuantFunc) |
| Moss-Quantfunc-4bit (NVFP4) | DiT cuantizado 4 bits, T2I + edicion | 3,10 GiB (DiT) | Apache 2.0 | safetensors | Hugging Face (QuantFunc) |
| MOSS-Image-SFT (base) | DiT 16 bits, T2I + edicion | no disponible (16 bits, ~4x mayor que 4 bits) | no disponible en la informacion | safetensors | Hugging Face (OpenMOSS-Team) |
| Version INT8 ConvRot (base de comparacion del autor) | DiT cuantizado 8 bits | ~2x mayor que INT4 (~5,7 GiB estimado; cifra exacta no disponible) | no disponible en la informacion | safetensors | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de terceros (por ejemplo, pipelines de difusion cuantizados alternativos) con datos verificables.

## Limitaciones y advertencias

- No hay benchmarks de calidad visual publicados en la informacion disponible; el autor afirma fidelidad "casi sin perdidas" respecto a INT8 ConvRot, pero no se aportan metricas objetivas.
- La aceleracion de 4 pasos esta fusionada en los checkpoints: apilar un LoRA de 4 pasos adicional degradaria o interferiria con el resultado, segun advierte el propio autor.
- La eleccion de variante depende de la GPU: usar NVFP4 en GPUs anteriores a Blackwell (SM75/SM86/SM89) o INT4 v3 en SM120 no es el camino soportado; hay que descargar el archivo correspondiente a la arquitectura.
- Requiere ComfyUI-QuantFunc v0.0.22 o superior con Engine >= 0.0.28 para los flujos de ComfyUI; versiones anteriores no estan soportadas.
- Idiomas soportados: no disponibles en la informacion, lo que afecta a la cobertura de prompts en distintos idiomas (no se puede confirmar el rendimiento con prompts en espanol).
- No se detallan sesgos conocidos, riesgo de alucinacion visual ni limitaciones de resolucion maxima o de numero maximo de imagenes de referencia mas alla de las 2-4 mencionadas en edicion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el modelo base es OpenMOSS-Team/MOSS-Image-SFT, de cuya licencia no se da detalle en la informacion proporcionada, por lo que conviene verificarla antes de un uso comercial.
- Al ser una cuantizacion de terceros (QuantFunc) sobre un modelo de OpenMOSS-Team, la responsabilidad sobre el comportamiento del modelo base recae en el checkpoint original; no hay garantia de soporte del autor original para la version cuantizada.

## Enlaces

- [Hugging Face: QuantFunc/Moss-Quantfunc-4bit](https://huggingface.co/QuantFunc/Moss-Quantfunc-4bit)
- [Modelo base: OpenMOSS-Team/MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT)
- [Web de QuantFunc](https://www.quantfunc.com/)
- [ComfyUI-QuantFunc (GitHub)](https://github.com/QuantFunc/ComfyUI-QuantFunc)
- [Python SDK de QuantFunc (GitHub)](https://github.com/QuantFunc/Quantfunc-Python-SDK)
- [Perfil de QuantFunc en Hugging Face](https://huggingface.co/QuantFunc)
- [Perfil de QuantFunc en ModelScope](https://www.modelscope.cn/profile/QuantFunc)
- [Perfil de QuantFunc en Civitai](https://civitai.com/user/quantfunc)
- [Discord de QuantFunc](https://discord.gg/jCp9TpFWcn)
- [Ficha diffusers: MossImagePipeline](https://huggingface.co/docs/diffusers)
