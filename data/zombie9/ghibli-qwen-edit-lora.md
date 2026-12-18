# zombie9/ghibli-qwen-edit-lora

## Resumen

`zombie9/ghibli-qwen-edit-lora` es un LoRA de edicion de imagen por pares (paired image-edit) entrenado sobre el modelo base Qwen-Image-Edit-2511. Su funcion es redibujar una fotografia en un estilo anime de inspiracion Ghibli, manteniendo las personas, la pose, la ropa y la composicion original. Lo publica el usuario zombie9 en Hugging Face bajo la libreria diffusers, con un tamano de repositorio de 0,9 GB y 26 descargas en el momento de la consulta.

El LoRA se entreno con 400 pares foto-estilizado (200 paisajes de viaje y 200 fotos de personas en viaje, con 1-2 personas y encuadre frontal) mediante musubi-tuner en modo de edicion por pares, con rango/alpha 32/32, tasa de aprendizaje 5e-5 y 1600 pasos totales (4 epocas). Se distribuyen dos checkpoints: uno en bf16 (590 MB) y otro cuantizado en FP8 e4m3 (295 MB).

Es relevante para desarrolladores e investigadores interesados en transferencia de estilo controlada y en pipelines de edicion de imagen con modelos de difusion de ultima generacion, especialmente porque incluye una receta de inferencia validada y soporte documentado para diffusers, ComfyUI y stable-diffusion.cpp en GPUs de consumo de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre el modelo de difusion Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (rango/alpha del LoRA: 32/32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | bf16 y FP8 (e4m3) en los checkpoints del LoRA; el modelo base admite FP8 y GGUF Q4_K_M |
| Idiomas soportados | no disponible (las instrucciones de edicion se documentan en ingles) |
| Licencia | other (uso personal y no comercial segun la model card) |
| Formato de pesos | safetensors (bf16 y FP8) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de edicion de imagen por pares aplicado sobre Qwen-Image-Edit-2511, un modelo de difusion para edicion de imagenes. El entrenamiento se realizo con musubi-tuner en modo de edicion por pares (control/target), usando `--model_version edit-2511`, un dataset de 400 pares foto-estilizado y una instruccion fija como caption. Los hiperparametros documentados son rango/alpha 32/32, learning rate 5e-5, 4 epocas equivalentes a 1600 pasos, precision bf16, semilla 42, bucket de 768, resolucion de control 1024, base en FP8 con `blocks_to_swap 16` y optimizador adamw8bit. La perdida media final reportada es 0,0448.

Los datos de entrenamiento se generaron con un modelo de edicion de imagen aplicando una instruccion fija: 200 paisajes de viaje y 200 fotos de personas en viaje (1-2 personas, encuadre frontal), y las imagenes objetivo estilizadas se produjeron por lotes con esa misma instruccion. La receta de inferencia validada por el autor es: fuerza de LoRA 1.0, 20 pasos, true CFG 3.0, semilla 7 y la instruccion fija textual.

## Capacidades

- Edicion de imagen por pares: transforma una foto de entrada en una version redibujada en estilo anime hand-painted de inspiracion Ghibli.
- Preservacion de estructura: mantiene personas, pose, ropa y composicion de la foto original.
- Transferencia de estilo controlada mediante una instruccion fija en ingles y un negative prompt especifico.
- Integracion con diffusers mediante `QwenImageEditPlusPipeline` y `load_lora_weights`.
- Compatibilidad con ComfyUI (`LoraLoaderModelOnly`, `TextEncodeQwenImageEditPlus`, `KSampler`).
- Compatibilidad con stable-diffusion.cpp para entornos de baja VRAM usando el modelo base en GGUF Q4_K_M.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es exclusivamente un adaptador de edicion de imagen.

## Casos de uso

- Redibujado estilizado de fotos de viaje: aplicar el LoRA con la instruccion fija convierte una foto de paisaje en una ilustracion anime manteniendo la composicion, util para proyectos creativos personales.
- Retratos y fotos familiares con estilo anime: el LoRA preserva pose y ropa en fotos de 1-2 personas con encuadre frontal, adecuado para avatares o recuerdos estilizados (con identidad aproximada).
- Prototipado de pipelines de edicion de imagen: sirve como ejemplo reproducible de entrenamiento de un LoRA paired-edit con musubi-tuner sobre Qwen-Image-Edit-2511, incluida la receta de hiperparametros.
- Evaluacion de transferencia de estilo en investigacion: permite comparar tecnicas de edicion por pares y medir fidelidad estructural frente a estilizacion.
- Despliegue en GPU de consumo: con stable-diffusion.cpp y el base en GGUF Q4_K_M funciona en una RTX 4060 Ti de 8 GB a unos 6 minutos por imagen, viable para experimentacion local.
- Flujos en ComfyUI: integrable en grafos de edicion de imagen para usuarios que ya trabajan con Qwen-Image-Edit-2511 y quieren anadir el estilo Ghibli como capa LoRA.
- Generacion de material visual para proyectos no comerciales: ilustraciones estilizadas para blogs personales, maquetas o presentaciones, respetando la restriccion de uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor valida ejecucion en una RTX 4060 Ti de 8 GB con el modelo base en GGUF Q4_K_M y `--offload-to-cpu`.
- GPU recomendadas: no se documentan modelos de gama alta; la unica GPU validada explicitamente es la RTX 4060 Ti de 8 GB. Para el pipeline diffusers con el base en FP8 se sugiere `enable_sequential_cpu_offload()`.
- Cabe en GPU de consumo: si, validado en RTX 4060 Ti 8 GB mediante stable-diffusion.cpp.
- Opciones de despliegue: diffusers (`QwenImageEditPlusPipeline`), ComfyUI y stable-diffusion.cpp. No se documenta vLLM, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: aproximadamente 6 minutos por imagen en RTX 4060 Ti 8 GB con stable-diffusion.cpp y base Q4_K_M; no se documenta latencia para diffusers ni ComfyUI.
- Resolucion de salida de la receta validada: 768x1024 (o 1024x768) con 20 pasos y true CFG 3.0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Qwen-Image-Edit-2511, sobre el que se aplica este LoRA.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zombie9/ghibli-qwen-edit-lora | LoRA de edicion de imagen | no disponible (rango 32/32) | no aplica | other (no comercial) | Hugging Face, diffusers |
| Qwen/Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | no disponible | no aplica | no disponible | Hugging Face |
| Alternativas de LoRA de estilo anime | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other` con restriccion explicita de uso personal y no comercial segun la model card; revisar los terminos antes de cualquier despliegue comercial.
- La model card indica que el estilo esta inspirado en anime hand-painted clasico y no tiene afiliacion con Studio Ghibli; posibles riesgos de marca o derechos de estilo en uso publico.
- La identidad facial es aproximada: las caras se estilizan y no se garantiza el parecido con la persona original.
- Funciona mejor en fotos de viaje y familiares con sujetos claros; se desconoce el comportamiento en escenas con muchas personas, grupos grandes o encuadres no frontales.
- El entrenamiento se hizo con solo 400 pares y una instruccion fija; desviarse del prompt o del negative prompt validados puede degradar el resultado.
- Riesgo de artefactos y alucinacion visual propio de los modelos de difusion: detalles inventados en fondos, manos o ropa.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento con distintos tonos de piel o tipos de cuerpo.
- La receta de inferencia validada depende de parametros concretos (fuerza 1.0, 20 pasos, CFG 3.0, semilla 7); cambios en ellos pueden alterar la fidelidad estructural.
- El repositorio tiene pocas descargas (26) y ningun "like", por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/zombie9/ghibli-qwen-edit-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Base FP8 en diffusers citada en la model card: https://huggingface.co/milan33/Qwen-Image-Edit-2511-FP8-Diffusers
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
