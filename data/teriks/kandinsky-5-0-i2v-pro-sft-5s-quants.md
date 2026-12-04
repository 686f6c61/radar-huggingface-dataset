# Teriks/Kandinsky-5.0-I2V-Pro-sft-5s-quants

## Resumen

Kandinsky-5.0-I2V-Pro-sft-5s-quants es un conjunto de pesos cuantizados del modelo de generacion de video imagen-a-video Kandinsky 5.0 I2V Pro, publicado por el desarrollador Teriks. No se trata de un modelo original, sino de una redistribucion optimizada del transformer del pipeline `Kandinsky5I2VPipeline` de Kandinsky Lab, generada con la herramienta dgenerate 6.0.0. El objetivo es reducir los requisitos de memoria del modelo original para hacerlo desplegable en hardware mas modesto.

El modelo base es un transformer 3D (`Kandinsky5Transformer3DModel`) orientado a la sintesis de video a partir de una imagen de referencia y una descripcion textual, con una duracion de clip de 5 segundos. El repositorio contiene 14 variantes de cuantizacion: 12 archivos GGUF (desde Q2_K hasta Q8_0, incluyendo IQ4_NL e IQ4_XS) y 2 archivos safetensors en formato ComfyUI (float8_e4m3fn e int8_tensorwise). El peso total del transformer sin cuantizar ronda los 19.300 millones de parametros.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de generacion de video de gran tamano en GPUs de consumo mediante cuantizaciones de 4 a 8 bits, con tamanos de archivo que van de 5,9 GB (Q2_K) a 19,1 GB (Q8_0). Esta orientado a flujos de trabajo con ComfyUI y dgenerate, no a inferencia de texto generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D (`Kandinsky5Transformer3DModel`), difusion imagen-a-video |
| Parametros totales | 19.311.325.248 (pesos del transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K, Q4_0, Q4_1, Q4_K, Q5_0, Q5_1, Q5_K, Q6_K, Q8_0, IQ4_NL, IQ4_XS; safetensors ComfyUI: float8_e4m3fn, int8_tensorwise |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que aplica la licencia del modelo origen) |
| Formato de pesos | GGUF y safetensors (ComfyUI) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer 3D de difusion para generacion de video condicionada por imagen (I2V). El pipeline `Kandinsky5I2VPipeline` recibe una imagen de referencia y un prompt textual, y genera un clip de 5 segundos. La variante "Pro" y el sufijo "sft" indican una version afinada mediante supervised fine-tuning sobre el modelo base de Kandinsky 5.0.

Esta ficha corresponde exclusivamente al proceso de cuantizacion, no al entrenamiento original. La herramienta dgenerate 6.0.0 se uso para convertir el transformer del repositorio origen a 12 formatos GGUF y 2 formatos safetensors compatibles con ComfyUI. Los archivos con sufijo `-comfy` usan nombres de tensor de ComfyUI; los marcados `-llama` usan nombres de tensor de llama.cpp; el resto conserva los nombres originales del componente. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base.

## Capacidades

- Generacion de video imagen-a-video: sintetiza clips de 5 segundos a partir de una imagen de entrada y un prompt textual.
- Control por prompt: la generacion se condiciona mediante descripcion en lenguaje natural.
- Integracion con ComfyUI: las variantes `-comfy.safetensors` usan la nomenclatura de tensores de ComfyUI para carga directa en grafos de nodos.
- Compatibilidad con dgenerate: los archivos GGUF se pueden usar con la herramienta dgenerate mediante la opcion de componente correspondiente.
- Compatibilidad con llama.cpp: los archivos con sufijo `-llama` emplean la nomenclatura de tensores de llama.cpp.
- No es un modelo de texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de video en GPU de consumo: con la variante Q4_K (10,2 GB) o IQ4_XS (9,6 GB) se puede ejecutar el transformer en GPUs con 12-16 GB de VRAM, algo inviable con los pesos completos de 19,3 mil millones de parametros.
- Prototipado rapido en ComfyUI: las variantes `float8_e4m3fn-comfy.safetensors` e `int8_tensorwise-comfy.safetensors` (18,0 GB cada una) se cargan directamente en flujos de ComfyUI para iterar sobre prompts e imagenes de referencia sin reconfigurar el pipeline.
- Produccion con restricciones de memoria: la variante Q8_0 (19,1 GB) ofrece la mayor fidelidad respecto al modelo original manteniendo un tamano manejable en GPUs de 24 GB como la RTX 4090 o la A10G.
- Investigacion sobre cuantizacion de modelos de video: el repositorio permite comparar la calidad de salida entre 12 niveles de cuantizacion GGUF y 2 formatos safetensors sobre el mismo modelo base, util para estudiar el impacto de la cuantizacion en difusion de video.
- Despliegue en entornos con VRAM limitada: la variante Q2_K (5,9 GB) permite ejecutar el transformer en GPUs de 8 GB, a costa de una perdida de calidad que debe evaluarse por caso.
- Integracion en pipelines automatizados de generacion de video: mediante dgenerate se puede orquestar la carga del modelo base y del archivo de cuantizacion por separado, manteniendo la configuracion del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. Q2_K ~5,9 GB; Q3_K ~7,8 GB; IQ4_XS ~9,6 GB; Q4_0/Q4_K/IQ4_NL ~10,2 GB; Q4_1 ~11,3 GB; Q5_0/Q5_K ~12,4 GB; Q5_1 ~13,5 GB; Q6_K ~14,8 GB; Q8_0 ~19,1 GB; float8_e4m3fn e int8_tensorwise ~18,0 GB. Hay que sumar la memoria del resto del pipeline (VAE, text encoder, buffers de activacion).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K, Q8_0 y las variantes safetensors; RTX 4080/4070 Ti (16 GB) para Q5_K o Q6_K; RTX 4060 Ti (16 GB) o RTX 3080 (10-12 GB) para Q4_K, IQ4_XS o Q4_0; GPUs de 8 GB para Q2_K o Q3_K.
- Cabe en GPU de consumo: si, en la mayoria de variantes hasta Q6_K con 16 GB de VRAM; Q8_0 y safetensors requieren 24 GB.
- Opciones de despliegue: ComfyUI (variantes `-comfy.safetensors`), dgenerate 6.0.0 (GGUF), llama.cpp (archivos con sufijo `-llama`). No se indica soporte de vLLM ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formatos de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teriks/Kandinsky-5.0-I2V-Pro-sft-5s-quants | 19,3 mil millones | I2V, 5 s | 12 GGUF + 2 safetensors | no disponible | Hugging Face |
| kandinskylab/Kandinsky-5.0-I2V-Pro-sft-5s-Diffusers (origen) | 19,3 mil millones | I2V, 5 s | safetensors sin cuantizar | no disponible | Hugging Face |
| Otros modelos I2V de la familia Kandinsky 5.0 | no disponible | I2V | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo original: es una redistribucion de pesos cuantizados. Cualquier limitacion del modelo base (sesgos, calidad de generacion, alucinaciones visuales) se hereda.
- Perdida de calidad por cuantizacion: las variantes Q2_K y Q3_K reducen significativamente la fidelidad respecto al modelo sin cuantizar; deben validarse por caso de uso antes de produccion.
- Licencia: la model card indica que aplica la licencia del modelo origen, pero no se especifica cual es. Es imprescindible consultar el repositorio `kandinskylab/Kandinsky-5.0-I2V-Pro-sft-5s-Diffusers` antes de cualquier uso comercial.
- Requiere el repositorio original: la model card indica explicitamente que se debe mantener el repositorio original como modelo y pasar el archivo de cuantizacion con la opcion de componente correspondiente, para que la configuracion siga viniendo del repositorio.
- Nomenclatura de tensores: los archivos con `-comfy` usan nombres de ComfyUI, los `-llama` usan nombres de llama.cpp y el resto conserva los nombres originales. Mezclar nomenclaturas provoca fallos de carga.
- Ambito limitado a video: no sirve para generacion de texto, codigo, razonamiento ni tool calling.
- Sin datos de benchmarks ni de rendimiento publicados: no hay evidencia cuantitativa sobre la calidad de cada nivel de cuantizacion.
- Repositorio de gran tamano (186,1 GB): descargar todas las variantes consume mucho espacio en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teriks/Kandinsky-5.0-I2V-Pro-sft-5s-quants
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-5.0-I2V-Pro-sft-5s-Diffusers
- Herramienta dgenerate: https://github.com/Teriks/dgenerate
