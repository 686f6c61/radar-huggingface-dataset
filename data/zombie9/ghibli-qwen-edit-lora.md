# zombie9/ghibli-qwen-edit-lora

## Resumen

`zombie9/ghibli-qwen-edit-lora` es un LoRA de edicion de imagen por pares (paired image-edit) para el modelo base Qwen-Image-Edit-2511, publicado por el usuario zombie9. Su funcion es convertir una fotografia de entrada en una ilustracion de estilo anime pintado a mano inspirado en la animacion clasica de Ghibli, manteniendo la composicion original: en fotos con personas conserva sujetos, pose y vestuario; en paisajes vacios evita anadir figuras.

El repositorio contiene la tercera edicion "limpia" (checkpoint del epoch 3, 1245 pasos), publicada el 15 de diciembre de 2026 y actualizada el 30 de diciembre de 2026, que sustituye a una version anterior con un fallo conocido: la generacion de personas inexistentes en paisajes. La correccion se abordo con limpieza del dataset (415 pares: 200 de paisaje y 215 de personas) y captions diferenciados por escenario.

Es relevante porque demuestra un flujo de trabajo de bajo coste (LoRA rank 32, 1.8 GB de repositorio) sobre un modelo de edicion de imagen de gran tamano, con dos formatos de pesos (bf16 y FP8) y soporte tanto en diffusers como en stable-diffusion.cpp y ComfyUI, lo que permite ejecutarlo en GPUs de consumo de 8 GB con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen-Image-Edit-2511; rank 32, alpha 32 |
| Parametros totales | No disponible (adaptador de 590 MB en bf16); el modelo base Qwen-Image-Edit-2511 no reporta cifra en la informacion disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen); resolucion de trabajo recomendada: lado mayor 1024, lados multiplos de 16 |
| Tipos de cuantizacion | bf16 y FP8 (e4m3fn); el modelo base admite GGUF Q4_K_M en el flujo con stable-diffusion.cpp |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | other (uso personal / no comercial segun la model card) |
| Formato de pesos | safetensors (`ghibli-grok-paired-lora-bf16.safetensors`, `ghibli-grok-paired-lora-fp8.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 32 acoplado a Qwen-Image-Edit-2511, un modelo de edicion de imagen condicionada por texto e imagen. El entrenamiento se realizo con musubi-tuner en modo de edicion por pares (`--model_version edit-2511`), sobre el modelo base en fp8 (base y scaled), en bf16 con precision mixta, gradient checkpointing y `blocks_to_swap` en 20. Los hiperparametros son learning rate 5e-5, optimizador AdamW 8bit, 768 buckets de resolucion con control a 1024 y semilla 42; se entrenaron 4 epochs (1660 pasos) y se publica el checkpoint del epoch 3 (1245 pasos).

El conjunto de datos final tiene 415 pares control/target con captions diferenciados por escenario. Respecto a la version del 15 de diciembre, se depuraron los pares de paisaje (eliminando aquellos en los que la imagen objetivo anadia personas que no estaban en la original y reclasificando los que si las tenian) y se separaron las instrucciones de texto: los pares de paisaje usan explicitamente "Empty landscape, no people, no person" y los de personas "Keep the same people...". El objetivo de esa remodelacion del texto condicional fue corregir el sesgo aprendido de que la instruccion implicaba presencia de figuras.

## Capacidades

- Edicion de imagen por pares: transforma una foto en ilustracion de estilo anime pintado a mano conservando la composicion.
- Transferencia de estilo: colores planos suaves, cel shading moderado y luz calida, sin sobresaturacion, controlable mediante prompt negativo.
- Preservacion de sujetos: en fotos con personas mantiene pose, vestuario y disposicion de los elementos.
- Generacion de paisajes vacios: con la instruccion adecuada evita inventar figuras.
- Control condicional dual: acepta prompt positivo y negativo, escala true CFG y semilla.
- Compatible con varias rutas de inferencia: diffusers (`QwenImageEditPlusPipeline`), stable-diffusion.cpp y ComfyUI (`LoraLoaderModelOnly` + `TextEncodeQwenImageEditPlus`).
- Soporte de cuantizacion FP8 del adaptador para reducir memoria.

## Casos de uso

- Conversion de albumes de viaje: procesar fotos de paisaje de forma por lotes con el prompt de paisaje, resolucion 1024 en el lado mayor, 20 pasos y true CFG 3.0, para obtener ilustraciones homogeneas de toda la coleccion sin figuras anadidas.
- Retratos y fotos de familia: aplicar el prompt de personas para convertir retratos manteniendo pose y vestuario; la model card advierte que la identidad se preserva de forma aproximada, por lo que es adecuado para uso artistico y no forense.
- Prototipado de estetica para producto editorial: generar pruebas de estilo a partir de fotografias propias antes de encargar ilustraciones finales, con el LoRA a fuerza 1.0 y seed fija para reproducibilidad.
- Integracion en flujos de ComfyUI: montar un nodo con el `.safetensors` en `models/loras`, `LoraLoaderModelOnly` a 1.0 y KSampler de 20 pasos / CFG 3.0 / denoise 1.0, para encadenar preprocesado y posprocesado.
- Procesamiento en equipos sin GPU de datacenter: con stable-diffusion.cpp, base GGUF Q4_K_M, encoder `Qwen2.5-VL-7B-Instruct` cuantizado y offload a CPU, obtener una imagen en aproximadamente 6 minutos por imagen en una RTX 4060 Ti de 8 GB.
- Personalizacion de fondos y cabeceras: usar el prompt de paisaje para convertir fotos de entornos sin personas en fondos ilustrados de una web o presentacion, manteniendo proporciones con lados multiplos de 16.
- Estudio de investigacion sobre sesgos de instruccion: emplear las dos versiones (antigua y limpia) y los dos prompts para analizar como influye el caption de entrenamiento en la generacion no deseada de personas en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 590 MB (bf16) o 295 MB (FP8); debe sumarse la memoria del modelo base Qwen-Image-Edit-2511.
- Rutas con base cuantizada: el ejemplo con stable-diffusion.cpp usa base GGUF Q4_K_M, `Qwen2.5-VL-7B-Instruct-Q4_K_M` como encoder, `mmproj-Q8_0` para vision y VAE `qwen_image_vae.safetensors`, con `--offload-to-cpu`; la model card reporta unos 6 minutos por imagen en una RTX 4060 Ti de 8 GB.
- Ruta diffusers: el ejemplo carga `milan33/Qwen-Image-Edit-2511-FP8-Diffusers` en `torch.bfloat16` y activa `enable_sequential_cpu_offload()`, lo que indica que sin offload el requisito de VRAM es alto y no se cuantifica en la informacion disponible.
- GPUs recomendadas: no disponible explicitamente; por las indicaciones de la model card, el flujo funciona en GPUs de consumo de 8 GB con cuantizacion y offload, y en GPUs de gama alta o datacenter con el modelo base en BF16/FP8.
- Opciones de despliegue: diffusers (`QwenImageEditPlusPipeline` + `load_lora_weights`), stable-diffusion.cpp (`sd-cli`), ComfyUI. No se mencionan vLLM, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: aproximadamente 6 minutos por imagen en RTX 4060 Ti de 8 GB con Q4_K_M y offload a CPU; no se proporcionan cifras para GPUs de datacenter.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ghibli-qwen-edit-lora (este) | LoRA sobre Qwen-Image-Edit-2511 | rank 32 (590 MB bf16) | lado mayor 1024, 16×N | sin benchmarks publicados | other (personal / no comercial) | Hugging Face, 370 descargas |
| Version anterior del mismo repo (2026-12-15) | LoRA sobre Qwen-Image-Edit-2511 | igual | igual | sin benchmarks; fallo conocido de personas en paisajes | other | retirada y sustituida |
| Qwen-Image-Edit-2511 (modelo base) | Difusion de edicion de imagen | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face: `Qwen/Qwen-Image-Edit-2511` y `milan33/Qwen-Image-Edit-2511-FP8-Diffusers` |
| Otros LoRA de edicion de imagen | LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": la model card indica uso personal y no comercial; la inspiracion estilistica se atribuye a la animacion clasica y no existe relacion con Studio Ghibli. Antes de cualquier uso comercial conviene revisar los terminos exactos de la licencia del repositorio y del modelo base.
- Identidad facial: la model card advierte de que los rostros se estilizan y la conservacion de la identidad es aproximada; no apto para reconstruccion fiel de personas.
- Paisajes con personas lejanas: el prompt de paisaje incluye `no people`, que puede eliminar figuras pequenas presentes en la imagen original; si se quieren conservar, hay que usar el prompt de personas.
- Variabilidad por semilla: pueden aparecer figuras no deseadas en paisajes segun la semilla; la recomendacion es cambiarla o confirmar que se usa el prompt de paisaje.
- Formato de entrada: la imagen de entrada debe redimensionarse a lado mayor 1024 con lados multiplos de 16; no respetarlo puede degradar el resultado.
- Documentacion de prompts: la model card insiste en no mezclar los prompts de paisaje y personas, porque el entrenamiento separo ambos casos de forma explicita.
- No hay benchmarks ni evaluaciones cuantitativas publicadas, ni informacion sobre sesgos demograficos del adaptador.
- El flujo con diffusers necesita offload de CPU en el ejemplo, lo que implica requisitos de RAM del sistema no especificados.

## Enlaces

- Hugging Face: https://huggingface.co/zombie9/ghibli-qwen-edit-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Base FP8 para diffusers: https://huggingface.co/milan33/Qwen-Image-Edit-2511-FP8-Diffusers
- Ejemplos del repositorio: `examples/pair1_landscape_cornfield.jpg`, `examples/pair2_landscape_bay_town.jpg`, `examples/pair3_people_mountain.jpg`, `examples/pair4_landscape_desert.jpg`
- No se han incluido otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
