# QuantFunc/Moss-Quantfunc-4bit

## Resumen

MOSS-QuantFunc-4bit es una version cuantizada a 4 bits del modelo de difusion MOSS-Image, desarrollada por QuantFunc a partir de OpenMOSS-Team/MOSS-Image-SFT. Comprime el backbone DiT del modelo original de 16 bits hasta 2,83-3,10 GiB, lo que supone una reduccion de peso de aproximadamente 4x, con el objetivo de habilitar generacion de imagenes texto-a-imagen y edicion multi-referencia en GPU NVIDIA de consumo y de gama profesional sin necesidad de apilar LoRAs adicionales.

La relevancia del modelo reside en combinar dos optimizaciones en un unico checkpoint: la cuantizacion 4-bit (INT4 v3 para arquitecturas SM75/SM86/SM89 y NVFP4 nativo para Blackwell SM120) y una destilacion para generacion en 4 pasos con CFG 1.0. El autor reporta aceleraciones de 1,41x a 2,12x en bloques DiT frente a su propia cuantizacion INT8 ConvRot, con una fidelidad visual cercana a la perdida. El repositorio ocupa 12,7 GB e incluye cuatro variantes de pesos (T2I y Edit, en INT4 y NVFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) cuantizado a 4 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | INT4 v3 (4-bit) y NVFP4 (4-bit nativo Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato nativo QuantFunc) |

Variantes de pesos incluidas en el repositorio:

| Variante | Fichero | Tamano | GPU objetivo |
|---|---|---:|---|
| T2I 4-Step (INT4 v3) | `moss_t2i_4steps_quantfunc_int4.safetensors` | 2,83 GiB | RTX 20/30/40, T4, A10, L4, L40S (SM75/SM86/SM89) |
| T2I 4-Step (NVFP4) | `moss_t2i_4steps_quantfunc_nvfp4.safetensors` | 3,10 GiB | RTX 50 / Blackwell (SM120) |
| Edit 4-Step (INT4 v3) | `moss_edit_4steps_quantfunc_int4.safetensors` | 2,83 GiB | RTX 20/30/40, T4, A10, L4, L40S (SM75/SM86/SM89) |
| Edit 4-Step (NVFP4) | `moss_edit_4steps_quantfunc_nvfp4.safetensors` | 3,10 GiB | RTX 50 / Blackwell (SM120) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del backbone DiT de MOSS-Image-SFT (OpenMOSS-Team), reducido de 16 bits a 4 bits mediante dos esquemas propietarios de QuantFunc: INT4 v3 para GPU Turing, Ampere y Ada (SM75, SM86, SM89), y NVFP4 nativo con Tensor Cores para Blackwell (SM120). La cuantizacion se aplica solo a los pesos del DiT; los kernels de inferencia son propios y requieren el motor QuantFunc (PC Engine >= 0.0.28).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni uso de RLHF/DPO). La innovacion tecnica destacable es la integracion de una destilacion para 4 pasos directamente en los checkpoints T2I y Edit, con CFG 1.0, de modo que no hace falta cargar LoRAs de aceleracion adicionales. Segun el autor, tambien se elimina el overhead de ramas auxiliares presentes en otros esquemas de cuantizacion.

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) en 4 pasos con CFG 1.0.
- Edicion de imagenes con multiples referencias (2 a 4 imagenes de entrada).
- Edicion guiada por instrucciones textuales (image editing).
- Imagen-a-imagen (image-to-image).
- Aceleracion nativa de 4 pasos integrada en los checkpoints.
- Compatibilidad con formatos de cuantizacion 4-bit especificos segun la arquitectura de GPU (INT4 o NVFP4).
- Integracion en ComfyUI mediante el nodo loader de QuantFunc y en Python mediante Quantfunc-Python-SDK.
- No se documentan capacidades de generacion de texto, vision por comprension, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con RTX 3060/4060: el checkpoint INT4 (2,83 GiB) mas el resto de la pipeline cabe en GPU de consumo, permitiendo T2I en 4 pasos con CFG 1.0 sin necesidad de servidores externos.
- Edicion fotografica con multiples referencias: la variante Edit acepta 2-4 imagenes de referencia y genera una salida coherente, adecuada para composiciones, cambios de estilo o sustitucion de objetos.
- Prototipado de flujos de generacion en ComfyUI: el modelo se carga con el loader de QuantFunc (v0.0.22+, Engine >= 0.0.28) intercambiando un unico nodo en lugar de rehacer el grafo.
- Despliegue en servidores con T4 o L4: la variante INT4 v3 esta validada en SM75 y SM89, lo que permite servir T2I o Edit en infraestructura cloud de gama media sin GPU de ultima generacion.
- Generacion de imagenes en local con Blackwell (RTX 50): la variante NVFP4 usa Tensor Cores nativos 4-bit en SM120 y reporta 1,49x-1,84x de aceleracion en bloques DiT frente a INT8 ConvRot.
- Integracion en pipelines Python: el Quantfunc-Python-SDK (v0.1.9+, Engine >= 0.0.28) permite invocar el modelo desde codigo propio para generacion por lotes o automatizada.
- Prototipos de diseno grafico y concept art: los ejemplos mostrados por el autor (pintura al oleo, fotografia macro, arquitectura minimalista) sirven para evaluar calidad visual antes de escalar a produccion.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad en silicio real (T4, A10G, L40S, RTX PRO 6000 Blackwell) comparando las variantes 4-bit con la cuantizacion INT8 ConvRot del mismo autor:

| Arquitectura GPU | Formato 4-bit | Aceleracion en bloques DiT vs INT8 ConvRot | Tamano de pesos DiT |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 | 1,53x - 2,12x | 2,83 GiB |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 | 1,41x - 1,93x | 2,83 GiB |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 | 1,47x - 1,80x | 2,83 GiB |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 | 1,49x - 1,84x | 3,10 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, human evaluation) en la informacion disponible. Las cifras anteriores miden solo velocidad de bloques DiT frente a una baseline INT8 del propio autor, no frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del DiT ocupados son 2,83 GiB (INT4) o 3,10 GiB (NVFP4); el total de la pipeline (VAE, encoders de texto si aplican) no esta desglosado en la informacion disponible.
- GPU recomendadas: RTX 20/30/40 series, T4, A10, L4, L40S, RTX 6000 Ada con INT4 v3; RTX 50 series (5060 Ti a 5090) y RTX PRO 6000 Blackwell con NVFP4.
- Cabe en GPU de consumo: si, en tarjetas Turing, Ampere, Ada y Blackwell compatibles con el formato correspondiente.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-QuantFunc (v0.0.22+, Engine >= 0.0.28) o Python mediante Quantfunc-Python-SDK (v0.1.9+, Engine >= 0.0.28). El autor no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no se publican tiempos absolutos de generacion; solo las aceleraciones relativas de bloques DiT frente a INT8 ConvRot.

## Comparativa con modelos similares

| Modelo | Tamano de pesos DiT | Cuantizacion | Contexto | Licencia | Notas |
|---|---:|---|---|---|---|
| MOSS-QuantFunc-4bit | 2,83-3,10 GiB | INT4 v3 / NVFP4 | no disponible | apache-2.0 | 4 pasos, T2I y Edit integrados, requiere motor QuantFunc |
| INT8 ConvRot (QuantFunc) | ~5,66 GiB (aprox., ~2x INT4) | INT8 | no disponible | no disponible | Baseline del autor; 1,41x-2,12x mas lento en bloques DiT |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible (16-bit) | 16-bit sin cuantizar | no disponible | no disponible | Modelo base sin cuantizar; ~4x mayor que la variante 4-bit |
| Otros modelos 4-bit de difusion | no disponible | 4-bit generico | no disponible | no disponible | No se dispone de comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de calidad frente al modelo base a 16 bits; el autor la califica de "cercana a INT8 ConvRot", pero no se publican metricas objetivas de calidad.
- Los pesos requieren el motor propietario de QuantFunc (PC Engine >= 0.0.28) y el formato safetensors nativo de QuantFunc; no se pueden cargar en diffusers estandar a pesar de aparecer en los tags.
- La variante NVFP4 solo funciona en GPU Blackwell (SM120); usar el fichero equivocado en una GPU distinta no es viable.
- El selector de variante depende de la arquitectura exacta de la GPU, lo que incrementa el riesgo de error de despliegue.
- Capacidades multilingues no documentadas.
- No se documentan sesgos conocidos, riesgos de alucinacion ni consideraciones eticas en la model card.
- Riesgo de deriva en los prompts: no se indica como se comporta el modelo con prompts fuera de distribucion.
- La licencia apache-2.0 permite uso comercial, pero el modelo base MOSS-Image-SFT tiene una licencia no especificada en la informacion disponible, por lo que conviene verificarla antes de producir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuantFunc/Moss-Quantfunc-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Plugin ComfyUI: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Sitio web: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
