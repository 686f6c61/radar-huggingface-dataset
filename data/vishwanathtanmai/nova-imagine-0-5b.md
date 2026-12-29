# vishwanathtanmai/nova-imagine-0.5b

## Resumen

Nova Imagine 0.5B (v2.0 HD) es un modelo de difusión latente texto-a-imagen de un solo paso (1-step) publicado por el usuario vishwanathtanmai en Hugging Face, presentado como el motor de generación de imágenes en tiempo real de la familia NOVA AI (Unified Adaptive Computation). Se distribuye en formato `diffusers` y tambien como exportaciones ONNX optimizadas para ejecución en navegador mediante WebGPU y WASM con `onnxruntime-web`.

El pipeline está descompuesto en tres componentes: un codificador de texto CLIP de 12 capas y 123 millones de parámetros (123.060.480), un UNet desruidor de un solo paso de 315.746.244 parámetros (UNet2DConditionModel) y un decodificador latente HD basado en AutoencoderKL de 83.653.863 parámetros (83.653.863). El total del pipeline es de 522.460.587 parámetros, aunque los metadatos del Hub reportan 315.746.244 parámetros en los pesos safetensors (probablemente correspondientes solo al UNet). El repositorio ocupa 2,6 GB.

Su relevancia radica en el enfoque de inferencia en un único paso (`num_inference_steps=1`, `guidance_scale=0.0`) combinado con un paquete ONNX de 934,0 MB preparado para correr en navegador sin GPU dedicada, lo que lo sitúa en el nicho de generación de imágenes en cliente y en tiempo real. La model card indica que la versión 2.0 HD sustituye el encoder de texto por una cuantización 8-bit Q8 del CLIP (con similitud coseno >0,9996), emplea FP16 exacto en el UNet (sin pérdida por atención cruzada en 4-bit) y usa el decodificador VAE completo para mayor detalle en texturas e iluminación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente con pipeline StableDiffusionPipeline: CLIPTextModel (12 capas, 768 dimensiones) + UNet2DConditionModel 1-step + AutoencoderKL |
| Parámetros totales | 522.460.587 en el pipeline completo (123.060.480 text encoder + 315.746.244 UNet + 83.653.863 VAE); 315.746.244 según metadatos del Hub |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de texto gestionada por CLIP; no se especifica la longitud máxima de tokens) |
| Tipos de cuantización | FP16 (UNet y VAE exactos); Q8 8-bit para el text encoder en ONNX; safetensors en FP16/FP32 según componente |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (diffusers) y ONNX (text_encoder_q8.onnx, unet_fp16.onnx, vae_decoder_hd.onnx) |

Desglose de componentes y tamaños ONNX:

| Componente | Arquitectura | Parámetros | Safetensors | ONNX navegador |
|---|---|---:|---:|---:|
| Text encoder | CLIPTextModel (12L, 768d) | 123.060.480 | FP16 (`model.safetensors`) | 236,8 MB (`onnx/text_encoder_q8.onnx`, Q8) |
| Denoiser 1-step | UNet2DConditionModel | 315.746.244 | FP16 (`diffusion_pytorch_model.safetensors`) | 602,7 MB (`onnx/unet_fp16.onnx`, FP16) |
| Decodificador latente HD | AutoencoderKL | 83.653.863 | FP16 (`diffusion_pytorch_model.safetensors`) | 94,5 MB (`onnx/vae_decoder_hd.onnx`, FP16) |
| Pipeline total | NOVA Imagine v2.0 HD | 522.460.587 | diffusers autónomo | 934,0 MB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico de difusión latente de `StableDiffusionPipeline`: un codificador de texto CLIP (12 capas, dimensión 768) proyecta el prompt a embeddings de condicionamiento; un UNet2DConditionModel actúa como desruidor en un único paso temporal; y un AutoencoderKL decodifica el latente a imagen. La novedad principal es que el UNet está entrenado o ajustado para operar con un solo paso de inferencia y sin guía por clasificador (`guidance_scale=0.0`), lo que elimina la necesidad de doble forward pass y reduce la latencia.

La versión 2.0 HD introduce tres cambios respecto a iteraciones anteriores según la model card: cuantización Q8 del text encoder con similitud coseno >0,9996 frente a la versión de mayor precisión, UNet en FP16 exacto para eliminar la degradación de la atención cruzada que se produce al cuantizar a 4-bit, y el decodificador VAE completo de 83,7 millones de parámetros para mejorar nitidez, texturas e iluminación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste por preferencias. Tampoco se especifica si el modelo parte de un checkpoint previo de Stable Diffusion y en qué medida.

## Capacidades

- Generación de imágenes a partir de texto en un solo paso de inferencia (`num_inference_steps=1`, `guidance_scale=0.0`).
- Ejecución en navegador mediante WebGPU y WASM con ONNX Runtime Web (`onnxruntime-web`).
- Exportaciones ONNX por componente: `text_encoder_q8.onnx`, `unet_fp16.onnx` y `vae_decoder_hd.onnx`.
- Integración con la librería `diffusers` a través de `StableDiffusionPipeline.from_pretrained`.
- Prompts en inglés; no se declara soporte multilingüe más allá de `en`.
- API compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se declara soporte de tool calling, agentes, visión, audio ni modos de razonamiento.
- No se documentan capacidades de edición de imagen, inpainting ni condicionamiento adicional (ControlNet, LoRA, etc.) en la información disponible.

## Casos de uso

- Generación de imágenes en tiempo real en navegador: el paquete ONNX de 934,0 MB y la inferencia en un único paso permiten mostrar la imagen al usuario sin un bucle de desruido, ejecutando todo el pipeline en WebGPU o WASM sin backend remoto.
- Aplicaciones web sin GPU dedicada: el uso de ONNX Runtime Web con Q8 en el text encoder y FP16 en UNet y VAE reduce el requisito de memoria y hace viable la generación en portátiles con gráfica integrada.
- Prototipado de asistentes creativos offline: la distribución en `diffusers` permite cargar el pipeline localmente para generar ilustraciones de prueba sin depender de APIs de terceros.
- Generación de placeholders y recursos visuales en pipelines de front-end: al ser determinista por prompt y de baja latencia, encaja en la producción de miniaturas o fondos bajo demanda en aplicaciones web.
- Demos educativas de difusión latente: el desglose de tres componentes ONNX independientes facilita explicar y medir el papel del text encoder, el UNet y el VAE en clase o en talleres.
- Experimentación con inferencia 1-step: como referencia práctica para investigadores que comparan calidad frente a coste de cómputo al eliminar el muestreo iterativo y la guía por clasificador.
- Integración en extensiones de navegador: el tamaño de modelo y las exportaciones WASM permiten empaquetar la generación dentro de una extensión que no puede delegar en servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos de calidad reportados en la model card son la similitud coseno de 0,9996 del text encoder Q8 frente a mayor precisión y la afirmación cualitativa de que el UNet FP16 evita la pérdida de atención cruzada respecto a 4-bit. No hay métricas FID, CLIP Score ni comparación con otros modelos de difusión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de pesos, el pipeline completo de 522,5 millones de parámetros en FP16 ocupa del orden de 1 GB de pesos; en FP32, el ejemplo de la model card (`torch_dtype=torch.float32`) multiplica esa cifra por dos. La memoria real debe sumar activaciones del UNet y la resolución de imagen, no especificadas.
- Paquete ONNX navegador: 934,0 MB de pesos (236,8 MB text encoder Q8 + 602,7 MB UNet FP16 + 94,5 MB VAE FP16), ejecutable en WebGPU o WASM.
- GPU recomendadas: no disponible; no se publican GPU de referencia. El diseño orientado a WebGPU sugiere uso en clientes finales más que en GPUs de datacenter (A100, H100).
- Compatibilidad con GPU de consumo: no verificada en la información disponible. El tamaño de pesos en FP16 permite, en principio, ejecución en GPU de gama media, pero no hay datos de VRAM máxima declarados.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` (PyTorch), ONNX Runtime Web en navegador (WebGPU/WASM), y `endpoints_compatible` para endpoints de Hugging Face. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles. La model card califica el modelo como "real-time 1-step", pero no aporta medidas de segundos por imagen ni tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de inferencia | Contexto / texto | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Nova Imagine 0.5B (v2.0 HD) | 522.460.587 (pipeline) | 1 | CLIP 768d, longitud no disponible, inglés | OpenRAIL++ | Sí (ONNX WebGPU/WASM, 934,0 MB) |
| Stable Diffusion 1.5 | ~1.000 M (pipeline) | 20-50 típicos | CLIP 768d, hasta 77 tokens | CreativeML OpenRAIL-M | Parcial (exportaciones ONNX de terceros) |
| SDXL-Turbo | ~3.500 M (pipeline) | 1-4 | CLIP + OpenCLIP, hasta 77 tokens | OpenRAIL++ | No en esta información |
| Stable Diffusion 2.1 | ~1.300 M (pipeline) | 20-50 típicos | CLIP 1024d, hasta 77 tokens | OpenRAIL++ | Parcial (exportaciones de terceros) |

Nota: los datos de los modelos alternativos corresponden a conocimiento general y no se han verificado contra la información proporcionada en esta búsqueda; no hay benchmarks comparativos publicados en la model card de Nova Imagine 0.5B.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 "like" en el momento de la consulta: adopción y validación comunitaria prácticamente nulas.
- No se documenta el dataset de entrenamiento ni el origen de los pesos; la model card indica que el modelo está "adaptado y cuantizado" para el ecosistema NOVA AI, lo que apunta a un ajuste sobre un modelo base no nombrado.
- Discrepancia entre el recuento de parámetros: 522.460.587 en el texto frente a 315.746.244 en los metadatos del Hub; conviene verificar el contenido real del repositorio antes de planificar recursos.
- Solo inglés como idioma declarado; los prompts en castellano pueden degradar la calidad de forma no medida.
- La inferencia en 1 paso con `guidance_scale=0.0` sacrifica control sobre el prompt; no se han publicado métricas de fidelidad texto-imagen.
- Licencia OpenRAIL++: impone restricciones de uso por política de uso (uso aceptable) además de las condiciones habituales de la familia OpenRAIL; revisar antes de uso comercial.
- Riesgo de alucinación y de contenido no deseado inherente a los modelos de difusión; no se describen mecanismos de filtrado ni de moderación de prompts.
- La model card no especifica resolución de salida, número máximo de tokens de prompt ni requisitos de VRAM, lo que dificulta calcular latencias y costes en producción.
- Presenta etiquetas de tipo `nova-imagine-diffusion` y `diffusers:StableDiffusionPipeline`; la compatibilidad con `StableDiffusionPipeline` puede no cubrir todas las variantes de la librería ni versiones futuras.
- No hay documentación de evaluación de sesgos, demografía o contenido sensible.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-imagine-0.5b
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
