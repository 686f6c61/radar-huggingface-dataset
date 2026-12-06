# vonkaiser/HunyuanImage-3.0-Instruct-NVFP4

## Resumen

HunyuanImage-3.0-Instruct-NVFP4 es una cuantizacion del checkpoint oficial tencent/HunyuanImage-3.0-Instruct, un modelo generativo de imagenes de tipo Mixture-of-Experts (MoE) con arquitectura `hunyuan_image_3_moe` que unifica generacion texto-a-imagen y edicion de imagen por instrucciones en un unico modelo. La cuantizacion la publica el usuario vonkaiser (no es un release oficial de Tencent) y su objetivo es hacer viable la inferencia en una unica GPU NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB de VRAM), algo imposible con los pesos originales en BF16, que ocupan unos 169 GB.

El checkpoint combina dos formatos numericos: NVFP4 (E2M1, FP4 de NVIDIA) para los expertos enrutados del MoE y FP8 dinamico para la atencion del backbone y el MLP compartido. El resultado son unos 51,1 GB de pesos residentes, con picos medidos de 60,5 GB en una generacion de 1024x1024 a 30 pasos y 62,0 GB en la edicion equivalente. El modelo cuenta con 49.186.336.227 parametros totales segun los safetensors del repositorio.

Es relevante porque demuestra que un modelo de imagen MoE de casi 50.000 millones de parametros puede desplegarse en hardware profesional de una sola tarjeta, manteniendo generacion y edicion en el mismo checkpoint. La contrapartida es un proceso de carga no estandar que exige reconstruir manualmente los tensores empaquetados y una licencia de comunidad de Tencent con condiciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_image_3_moe` (transformer MoE con backbone de atencion, torre de vision y VAE) |
| Parametros totales | 49.186.336.227 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1) para expertos enrutados; FP8 dinamico para atencion y MLP compartido; resto en dtype original |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (heredada del modelo base) |
| Formato de pesos | safetensors con layout empaquetado (`.qdata`, `.scale`, `.per_tensor_scale`), `custom_code` |

## Arquitectura y entrenamiento

El modelo base es un MoE especializado en generacion y edicion de imagenes con un backbone de atencion, una torre de vision, un VAE y una cabeza de salida. En esta cuantizacion, 4096 tensores correspondientes a `gate_and_up_proj` y `down_proj` de los expertos enrutados se almacenan en NVFP4 con escala dinamica por tensor y kernel MSLK; 128 tensores del backbone (`qkv_proj`, `o_proj` y MLP compartido) se guardan en FP8 con activacion FP8 dinamica por tensor mediante `torchao.quantization.Float8Tensor`. Embeddings, normas, router, cabeza de salida, torre de vision, VAE y capas pequenas conservan el dtype original copiado del checkpoint BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; la model card de esta cuantizacion no los detalla. La innovacion tecnica principal de este checkpoint es el esquema de empaquetado documentado en `quantization_schema.json` y la obligacion de reconstruir cada parametro cuantizado en el dispositivo meta: NVFP4 mediante `torchao.prototype.mx_formats.nvfp4_tensor.NVFP4Tensor` con `use_dynamic_per_tensor_scale=True` y `use_triton_kernel=True`, y FP8 mediante `torchao.quantization.Float8Tensor`. La carga requiere `trust_remote_code=True`, `moe_impl="eager"` y atencion SDPA, ya que la ruta FlashInfer fused-MoE apila pesos BF16 crudos y no admite los expertos empaquetados.

## Capacidades

- Generacion de imagenes texto-a-imagen.
- Edicion de imagen guiada por instrucciones (image-to-image) en el mismo modelo.
- Pipeline declarado en Hugging Face: `image-to-image`.
- Procesamiento de imagenes de al menos 1024x1024 con 30 pasos de muestreo, segun las mediciones de la model card.
- Soporte de atencion con mascara explicita en la ruta de imagen (verificado con PyTorch SDPA) y modulo FlashAttention-4 SM120 para atencion sin mascara.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo, audio o thinking mode: no disponibles (el modelo es de generacion de imagenes, no de texto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de imagenes en produccion con una sola GPU: el checkpoint cabe en una RTX PRO 6000 Blackwell de 96 GB con picos de 60,5 GB, lo que permite servir texto-a-imagen a 1024x1024 sin infraestructura multi-GPU.
- Edicion iterativa de imagenes por instrucciones: el mismo modelo acepta imagen de entrada y prompt de edicion, adecuado para herramientas de retoque asistido donde el usuario describe cambios en lenguaje natural.
- Prototipado de pipelines de diseno grafico: generacion de variantes visuales a partir de descripciones textuales en un entorno de investigacion con hardware Blackwell.
- Pruebas de concepto de cuantizacion extrema en modelos generativos: sirve como referencia para evaluar la calidad de NVFP4 + FP8 en un MoE de imagen de gran tamano frente al BF16 original.
- Generacion de assets para entornos controlados: creacion de imagenes de relleno o placeholders en pipelines internos donde la licencia de comunidad de Tencent es aceptable.
- Investigacion sobre edicion de imagen condicionada: el checkpoint permite comparar la fidelidad de edicion entre la version cuantizada y el modelo base en tareas de image-to-image.
- Despliegue en estaciones de trabajo con SM120: al requerir una arquitectura Blackwell concreta, encaja en laboratorios que ya disponen de RTX PRO 6000 y quieren evitar clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de memoria: 51,1 GB de pesos residentes, 60,5 GB de pico asignado en generacion 1024x1024 a 30 pasos y 62,0 GB de pico asignado (64,2 GB reservados) en la edicion correspondiente.

## Requisitos de hardware

- VRAM estimada: 51,1 GB de pesos residentes; picos medidos de 60,5 GB (generacion) y 62,0 GB (edicion), con 64,2 GB reservados en el peor caso.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB), unica configuracion verificada por el autor.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100 de 40 GB; una A100 de 80 GB o H100 de 80 GB no estan verificadas y ademas carecen de soporte SM120 para el modulo FlashAttention-4.
- Opciones de despliegue: carga manual con Transformers y `trust_remote_code=True`, construccion en dispositivo meta y reconstruccion de parametros con TorchAO; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta el consumo de memoria por generacion y edicion.
- Advertencias de despliegue: usar `moe_impl="eager"`, evitar `torch.compile` hasta que un forward en eager haya producido una imagen, descargar en un directorio sin puntos en el nombre y no recuantizar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanImage-3.0-Instruct-NVFP4 (este) | 49.186.336.227 | no disponible | NVFP4 + FP8 empaquetado | tencent-hunyuan-community | Hugging Face, 103 descargas |
| tencent/HunyuanImage-3.0-Instruct (base) | no disponible en la informacion | no disponible | BF16 (~169 GB) | tencent-hunyuan-community | Hugging Face, oficial |
| Otros modelos de generacion de imagen de gran tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion NVFP4/FP8 puede degradar la fidelidad visual respecto al checkpoint BF16 original; no se publican metricas de calidad comparativas.
- El proceso de carga no es estandar: `from_pretrained` no reconstruye los tensores empaquetados y es obligatorio reconstruir cada parametro cuantizado manualmente.
- Requiere hardware Blackwell SM120; no es portable a GPUs Ampere o Hopper sin verificar compatibilidad de kernels.
- La ruta FlashInfer fused-MoE no funciona con estos expertos empaquetados; hay que usar `moe_impl="eager"`.
- No se debe recuantizar el checkpoint (`do_not_requantize: true` en `config.json`).
- La licencia tencent-hunyuan-community impone condiciones propias para uso comercial que deben revisarse en el archivo LICENSE antes de desplegar.
- Es una cuantizacion de terceros (vonkaiser), no un release oficial de Tencent; el soporte y las garantias dependen del autor del repositorio.
- Riesgo de alucinacion visual y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados y longitud de contexto no disponibles; el modelo esta orientado a imagen, no a texto.
- El repositorio ocupa 220,3 GB, muy por encima de los 51,1 GB de pesos residentes, lo que exige espacio de almacenamiento considerable para la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vonkaiser/HunyuanImage-3.0-Instruct-NVFP4
- Modelo base: https://huggingface.co/tencent/HunyuanImage-3.0-Instruct
- Licencia Tencent Hunyuan Community: incluida como archivo LICENSE en el repositorio
- Repositorio de TorchAO (referenciado para NVFP4Tensor y Float8Tensor): no disponible en la informacion proporcionada
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada
