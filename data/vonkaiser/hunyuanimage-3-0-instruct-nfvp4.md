# vonkaiser/HunyuanImage-3.0-Instruct-NFVP4

## Resumen

HunyuanImage-3.0-Instruct-NFVP4 es una cuantizacion del checkpoint tencent/HunyuanImage-3.0-Instruct, un modelo de generacion y edicion de imagenes de tipo Mixture of Experts (MoE) desarrollado originalmente por Tencent. Esta version, publicada por el usuario vonkaiser, aplica una cuantizacion mixta NVFP4/FP8 mediante TorchAO y kernels MSLK para reducir el peso residente de aproximadamente 169 GB en BF16 a unos 51,1 GB, permitiendo su ejecucion en una unica GPU NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM.

El modelo conserva en un mismo checkpoint tanto la generacion texto-a-imagen como la edicion por instrucciones (image-to-image), lo que simplifica los despliegues que necesitan ambas capacidades. La cuantizacion afecta selectivamente a las proyecciones de los expertos enrutados (NVFP4) y a la atencion del backbone y MLP compartido (FP8), mientras que embeddings, normas, router, cabeza de salida, vision tower y VAE mantienen su precision original.

Es relevante ahora porque demuestra que un modelo MoE de imagen de ~49.000 millones de parametros puede desplegarse en hardware profesional de una sola tarjeta manteniendo un pico de memoria de 60,5 GB en generacion 1024x1024 a 30 pasos y 62,0 GB en edicion. El repo ocupa 220,3 GB e incluye codigo personalizado (`custom_code`) necesario para reconstruir los tensores empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hunyuan_image_3_moe) con vision tower y VAE |
| Parametros totales | 49.186.336.227 (~49,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, escala dinamica por tensor) + FP8 (activacion dinamica por tensor) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (heredada del modelo base) |
| Formato de pesos | safetensors con layout empaquetado (.qdata, .scale, .per_tensor_scale) y codigo custom |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts orientado a generacion y edicion de imagenes, con un vision tower y un VAE para la ruta de imagen. Esta version cuantizada no reentrena el modelo: parte de los pesos BF16 originales de tencent/HunyuanImage-3.0-Instruct (unos 169 GB) y los cuantiza shard a shard con TorchAO y kernels MSLK. Los 4096 tensores de expertos enrutados (`gate_and_up_proj` y `down_proj`) pasan a NVFP4 con escala dinamica por tensor, mientras que los 128 tensores de atencion (`qkv_proj`, `o_proj`) y el MLP compartido pasan a FP8 con activacion dinamica. El resto de componentes se copia en su dtype original.

La innovacion tecnica principal es el esquema de empaquetado: cada peso cuantizado se descompone en `.qdata`, `.scale` y, en el caso de NVFP4, `.per_tensor_scale`, documentado en `quantization_schema.json`. La carga requiere construir el modelo en el dispositivo meta con `trust_remote_code=True`, `moe_impl="eager"` y atencion SDPA, y reconstruir cada parametro cuantizado mediante `torchao.prototype.mx_formats.nvfp4_tensor.NVFP4Tensor` (con `use_dynamic_per_tensor_scale=True` y `use_triton_kernel=True`) o `torchao.quantization.Float8Tensor`. No se debe recuantizar (`do_not_requantize: true`). El autor advierte que la ruta FlashInfer fused-MoE no funciona con estos expertos empaquetados y que no debe usarse `torch.compile` hasta que un forward eager haya generado una imagen.

## Capacidades

- Generacion texto-a-imagen en el mismo checkpoint que la edicion por instrucciones.
- Edicion de imagen guiada por instrucciones (image-to-image).
- Ruta de atencion con mascara explicita en el camino de imagen (se uso PyTorch SDPA en la ejecucion verificada).
- Soporte de atencion sin mascara mediante el modulo SM120 FlashAttention-4, cargable de forma opcional.
- Vision tower y VAE integrados para el procesamiento de imagenes de entrada.
- Ejecucion en una sola GPU Blackwell SM120 de 96 GB.
- Capacidades multilingues: no disponible.
- Tool calling, agentes o modo thinking: no disponible.

## Casos de uso

- Generacion de imagenes en produccion sobre una unica RTX PRO 6000 Blackwell: el checkpoint cuantizado cabe en 96 GB con un pico de 60,5 GB a 1024x1024 y 30 pasos, lo que permite servir generacion de alta resolucion sin granjas de GPU.
- Edicion de imagenes por instrucciones en flujos creativos: el mismo modelo acepta una imagen y una instruccion de edicion, con un pico de 62,0 GB, adecuado para herramientas de retoque asistido o variaciones de producto.
- Prototipado e investigacion en imagen: al reducir el peso residente de 169 GB a 51,1 GB, un equipo con una sola tarjeta profesional puede experimentar con un MoE de ~49.000 millones de parametros.
- Pipelines de image-to-image para marketing: generar variantes de un creativo base aplicando instrucciones textuales sin cambiar de modelo ni de infraestructura.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica de NVFP4 y FP8 con TorchAO y kernels MSLK para estudiar el impacto de la cuantizacion mixta en modelos de difusion/MoE.
- Despliegue en entornos con restricciones de memoria: el esquema de pesos empaquetados y el codigo custom permiten reconstruir el modelo en el dispositivo meta, util en servidores con VRAM limitada pero suficiente para 51,1 GB de pesos.
- Generacion de assets para videojuegos o diseno: iterar sobre conceptos visuales con generacion y edicion en el mismo checkpoint, reduciendo el cambio de contexto entre herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de memoria: pesos residentes de 51,1 GB, pico de 60,5 GB asignados en generacion 1024x1024 a 30 pasos y pico de 62,0 GB asignados (64,2 GB reservados) en la edicion correspondiente.

## Requisitos de hardware

- VRAM estimada: 51,1 GB de pesos residentes; pico de 60,5 GB en generacion 1024x1024 a 30 pasos y 62,0 GB (64,2 GB reservados) en edicion.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB), unico hardware verificado por el autor.
- Cabe en GPU de consumo: no disponible; el pico de memoria supera la VRAM de las tarjetas consumer habituales.
- Opciones de despliegue: carga con Transformers y `trust_remote_code=True`, `moe_impl="eager"` y atencion SDPA; modulo opcional SM120 FlashAttention-4 para atencion sin mascara. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de instalacion: descargar en un directorio cuyo nombre no contenga puntos, ya que Transformers gestiona mal rutas locales con puntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanImage-3.0-Instruct-NFVP4 (esta ficha) | ~49,2 mil millones | no disponible | NVFP4 + FP8 | tencent-hunyuan-community | Hugging Face, 103 descargas |
| tencent/HunyuanImage-3.0-Instruct (base) | ~49,2 mil millones (BF16, ~169 GB) | no disponible | BF16 | tencent-hunyuan-community | Hugging Face |
| Otros modelos de generacion de imagen de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion NVFP4/FP8 puede degradar la fidelidad visual respecto al checkpoint BF16 original; no se han publicado evaluaciones comparativas.
- No se debe recuantizar el checkpoint (`already_quantized: true`, `do_not_requantize: true`); hacerlo rompe el layout empaquetado.
- Un `from_pretrained` convencional no reconstruye los tensores empaquetados: es obligatorio usar el codigo custom y el procedimiento de reconstruccion descrito.
- La ruta FlashInfer fused-MoE no es compatible con los expertos empaquetados; debe usarse `moe_impl="eager"`.
- Los expertos vacios deben omitirse, ya que una capa linear NVFP4 rechaza un lote de cero tokens.
- No usar `torch.compile` hasta que un forward eager haya generado una imagen correctamente.
- Las rutas locales con puntos en el nombre provocan fallos de carga en Transformers.
- Licencia tencent-hunyuan-community: revisar las restricciones de uso comercial antes de desplegar en produccion.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinacion visual y limitaciones de contexto: no documentados en la informacion disponible.
- El repo ocupa 220,3 GB, muy por encima del peso residente, lo que exige espacio de almacenamiento considerable durante la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vonkaiser/HunyuanImage-3.0-Instruct-NFVP4
- Modelo base: https://huggingface.co/tencent/HunyuanImage-3.0-Instruct
- Licencia Tencent Hunyuan Community: incluida como LICENSE en el repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
