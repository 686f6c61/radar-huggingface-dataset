# QuantFunc/Moss-Quantfunc-4bit

## Resumen

Moss-QuantFunc-4bit es una cuantizacion de 4 bits del modelo de difusion MOSS-Image-SFT, desarrollado por QuantFunc a partir del checkpoint base de OpenMOSS-Team. Se trata de un modelo de generacion de imagenes texto-a-imagen (T2I) y edicion de imagenes con multiples referencias (2-4 imagenes), disenado para ejecutarse en GPUs NVIDIA de consumo con una huella de pesos muy reducida.

La propuesta principal es comprimir el backbone DiT de MOSS-Image de 16 bits a formatos INT4 v3 (para arquitecturas Turing, Ampere y Ada, SM75/SM86/SM89) y NVFP4 (para Blackwell, SM120), reduciendo el peso del DiT a entre 2,83 y 3,10 GiB. El modelo incorpora aceleracion de 4 pasos destilada directamente en los checkpoints, tanto para T2I como para edicion, con CFG = 1.0.

Es relevante porque permite ejecutar generacion y edicion de imagenes de forma local en GPUs de consumo (RTX 20/30/40/50) sin necesidad de apilar LoRAs adicionales de aceleracion, manteniendo una fidelidad visual cercana a la cuantizacion INT8 ConvRot segun los benchmarks del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del modelo MOSS-Image, cuantizado a 4 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89) y NVFP4 (SM120) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors nativo de QuantFunc |

## Arquitectura y entrenamiento

El modelo se basa en el backbone DiT de MOSS-Image (checkpoint base OpenMOSS-Team/MOSS-Image-SFT), cuantizado por QuantFunc a 4 bits mediante dos variantes: INT4 v3, orientada a GPUs Turing, Ampere y Ada (SM75, SM86, SM89), y NVFP4, orientada a Blackwell (SM120). La cuantizacion reduce el peso del DiT de 16 bits a 2,83 GiB (INT4 v3) o 3,10 GiB (NVFP4), aproximadamente 4 veces menos que los pesos en 16 bits y 2 veces menos que INT8 ConvRot.

La aceleracion de 4 pasos esta fusionada en los checkpoints de T2I y de edicion, de modo que no es necesario aplicar LoRAs adicionales de destilacion. Segun el autor, las mediciones en silicio real (T4, A10G, L40S y RTX PRO 6000 Blackwell) muestran una aceleracion de inferencia de bloques DiT de entre 1,41x y 2,12x frente a INT8 ConvRot. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) con 4 pasos de muestreo y CFG = 1.0.
- Edicion de imagenes con multiples referencias (2-4 imagenes de entrada).
- Generacion de imagenes en formato vertical 1080p, segun los ejemplos del autor.
- Ejecucion local en GPUs NVIDIA de consumo y profesionales (T4, A10, L4, L40S, RTX 20/30/40/50, RTX PRO 6000 Blackwell).
- Integracion con ComfyUI mediante el nodo QuantFunc y con Python SDK.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, por tratarse de un modelo de difusion.

## Casos de uso

- Generacion de imagenes local en estaciones de trabajo con RTX 20/30/40: el modelo cabe en 2,83 GiB de pesos DiT, permitiendo T2I de 4 pasos en GPUs de consumo sin depender de servicios en la nube.
- Edicion de imagenes con multiples referencias en flujos de diseno: la variante Edit acepta 2-4 imagenes de referencia, adecuada para composicion, cambio de estilo o edicion guiada en pipelines creativos.
- Prototipado rapido en ComfyUI: al integrarse con el nodo QuantFunc, permite sustituir el loader y mantener los flujos de trabajo existentes con 4 pasos y CFG 1.0.
- Despliegue en GPUs profesionales de inferencia (L4, L40S, A10): la aceleracion de 1,41x-1,80x frente a INT8 ConvRot reduce la latencia en entornos de produccion con multiples peticiones.
- Generacion de imagenes en Blackwell (RTX 50 / RTX PRO 6000): la variante NVFP4 aprovecha los Tensor Cores nativos de 4 bits para T2I y edicion con 3,10 GiB de pesos.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de INT4 v3 y NVFP4 frente a INT8 ConvRot en fidelidad visual y velocidad.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de bloques DiT frente a INT8 ConvRot en silicio real:

| Arquitectura GPU | Formato 4-bit | Aceleracion vs INT8 ConvRot | Tamano pesos DiT |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 | 1,53x - 2,12x | 2,83 GiB |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 | 1,41x - 1,93x | 2,83 GiB |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 | 1,47x - 1,80x | 2,83 GiB |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 | 1,49x - 1,84x | 3,10 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos DiT ocupan 2,83 GiB (INT4 v3) o 3,10 GiB (NVFP4); el repositorio completo pesa 35,8 GB, por lo que se requiere espacio en disco adicional para el resto de componentes del pipeline.
- GPUs recomendadas: RTX 20/30/40 series, T4, A10, L4, L40S y RTX 6000 Ada para INT4 v3; RTX 50 series y RTX PRO 6000 Blackwell para NVFP4.
- Cabe en GPU de consumo: si, en RTX 20/30/40/50 series segun la variante de cuantizacion.
- Opciones de despliegue: ComfyUI-QuantFunc (v0.0.22+, Engine >= 0.0.28), Quantfunc-Python-SDK (v0.1.9+, Engine >= 0.0.28) y la libreria diffusers con MossImagePipeline.
- Latencia y throughput: no se proporcionan cifras absolutas; solo aceleraciones relativas frente a INT8 ConvRot (1,41x-2,12x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moss-QuantFunc-4bit | no disponible (DiT 2,83-3,10 GiB en 4 bits) | no aplica | 1,41x-2,12x vs INT8 ConvRot en bloques DiT | apache-2.0 | Hugging Face, ComfyUI, Python SDK |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible | no aplica | referencia sin cuantizar | no disponible | Hugging Face |
| INT8 ConvRot (variante de referencia del autor) | no disponible | no aplica | linea base 1,0x | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinacion del modelo.
- La fidelidad visual se describe como "cercana a INT8 ConvRot", pero no se aportan metricas cuantitativas de calidad de imagen.
- Los pesos usan un formato safetensors nativo de QuantFunc y requieren ComfyUI-QuantFunc o Quantfunc-Python-SDK; no son cargables directamente con diffusers estandar sin el soporte correspondiente.
- No se debe apilar un LoRA adicional de 4 pasos, ya que la aceleracion esta fusionada en los checkpoints.
- Es necesario seleccionar la variante correcta segun la GPU: NVFP4 para Blackwell (SM120) e INT4 v3 para Turing/Ampere/Ada (SM75/SM86/SM89).
- La licencia apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base MOSS-Image-SFT.
- No se proporcionan datos sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/QuantFunc/Moss-Quantfunc-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Web oficial: https://www.quantfunc.com/
- ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
