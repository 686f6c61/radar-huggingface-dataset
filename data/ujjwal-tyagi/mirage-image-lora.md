# Ujjwal-Tyagi/Mirage-Image-LoRA

## Resumen

Mirage-Image-LoRA es un adaptador LoRA de ajuste fino para el modelo de generación de imágenes texto-a-imagen MiniMax-H3-Image, un transformer de difusión (DiT) de 33.100 millones de parámetros desarrollado por MiniMax. El adaptador lo publica el usuario Ujjwal-Tyagi y se entrena sobre el denominado dataset Higgsfield, compuesto por 9.731 imágenes. Su propósito es especializar el modelo base hacia un estilo o distribución visual concreta sin necesidad de reentrenar los 33.100 millones de parámetros del modelo original, que permanecen congelados.

El adaptador emplea un rango LoRA de 64 con alpha 64 y dropout 0, aplicado sobre 312 módulos de las 50 capas del transformer más 2 bloques de refinado. Esto supone 345,9 millones de parámetros entrenables, aproximadamente el 1,05 % del modelo base. El entrenamiento usa precisión mixta bf16, optimizador AdamW con tasa de aprendizaje 1e-4 y scheduler coseno, durante 4.000 pasos (unas 1,6 épocas) con un tamaño de lote de 4.

Es relevante para desarrolladores e investigadores que quieran reproducir o adaptar el ajuste fino de un DiT de gran escala con recursos moderados, ya que el repositorio ocupa 0,7 GB y contiene únicamente los pesos del adaptador, no el modelo base. La información pública disponible es escasa: no se especifican licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusion (DiT) MiniMax-H3-Image |
| Parametros totales | 345,9 M en el adaptador; 33,1 B en el modelo base congelado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en fp16, entrenamiento en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `.pt` (diccionario PyTorch con claves `step`, `config`, `targets`, `lora`) |
| Rango LoRA | 64 (alpha 64, dropout 0) |
| Modulos objetivo | `attn.to_q`, `attn.to_k`, `attn.to_v`, `attn.to_out.0`, `ff.net.0.proj`, `ff.net.2` |
| Numero de modulos adaptados | 312 (50 bloques transformer + 2 bloques refiner) |
| Tamano del repositorio | 0,7 GB |
| Modelo base | MiniMaxAI/MiniMax-H3-Image |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion (DiT) de 33.100 millones de parámetros que genera imágenes a partir de texto. El adaptador LoRA se inserta en los módulos de atención (`to_q`, `to_k`, `to_v`, `to_out.0`) y en las capas feed-forward (`ff.net.0.proj`, `ff.net.2`) de los 50 bloques del transformer y los 2 bloques del refinador, sumando 312 módulos adaptados. Con rango 64 y alpha 64, el adaptador entrena 345,9 millones de parámetros, un 1,05 % del total del modelo base.

El entrenamiento se realizó con precisión mixta bf16 y el modelo base congelado, usando un objetivo de flow matching sobre el schedule fijo de 6 pasos PDD (el mismo que emplea el modelo publicado). Se entrenó sobre el dataset Higgsfield de 9.731 imágenes, con un lienzo de aproximadamente 1 megapíxel (`max_area` 1048576), durante 4.000 pasos (unas 1,6 épocas), con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno y tamaño de lote de 4. No se documenta si hubo RLHF, DPO ni filtrado adicional del dataset.

## Capacidades

- Generación de imágenes a partir de descripciones textuales, heredando las capacidades del DiT MiniMax-H3-Image.
- Especialización de estilo o distribución visual concreta mediante el ajuste fino sobre el dataset Higgsfield.
- Integración como adaptador PEFT sobre el modelo base, sin modificar los pesos originales.
- Compatible con el código de inferencia del repositorio `mirage-image` (`mirage.infer`).
- Los pesos del adaptador pueden leerse directamente desde la clave `ckpt["lora"]` del archivo `.pt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Investigación en ajuste fino de DiT de gran escala: sirve como referencia reproducible de un LoRA de rango 64 sobre un modelo de 33,1 B, con hiperparámetros y número de pasos documentados.
- Adaptación de estilo visual: el adaptador desplaza la distribución de salida del modelo base hacia el estilo del dataset Higgsfield, útil para generar imágenes coherentes con una estética concreta.
- Prototipado rápido de variantes: al ocupar 0,7 GB y requerir solo el adaptador, permite probar distintas especializaciones sin duplicar los 33,1 B del modelo base.
- Integración en pipelines de generación de imágenes: puede cargarse junto al modelo base en un servicio de texto-a-imagen para producir contenido con el estilo ajustado.
- Estudio de eficiencia de PEFT: con un 1,05 % de parámetros entrenables, es un caso práctico para analizar la relación entre rango, módulos objetivo y calidad de generación.
- Reproducción de experimentos: el archivo `.pt` incluye `step`, `config` y `targets`, lo que facilita auditar la configuración exacta del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,7 GB en disco; la VRAM necesaria depende casi por completo del modelo base MiniMax-H3-Image de 33,1 B, no del LoRA.
- Para el modelo base en bf16 se estiman del orden de 66 GB de VRAM solo para pesos, más memoria para activaciones y el codificador de texto; no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponibles en la información; por tamaño del modelo base, se requiere hardware de clase centro de datos (A100, H100) o configuraciones multi-GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) sin cuantización o descarga a CPU, y no se documentan opciones de cuantización para este adaptador.
- Despliegue: el autor indica el código `mirage` del repositorio `mirage-image` (`mirage.infer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirage-Image-LoRA | 345,9 M (adaptador) + 33,1 B (base) | LoRA sobre DiT texto-a-imagen | no disponible | no disponible | Hugging Face (repo de 0,7 GB) |
| MiniMax-H3-Image | 33,1 B | DiT texto-a-imagen | no disponible | no disponible | Modelo base en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros adaptadores LoRA o modelos texto-a-imagen de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede confirmarse el uso comercial ni la redistribución.
- No se documentan los idiomas soportados ni la composición lingüística del dataset de entrenamiento.
- El dataset Higgsfield (9.731 imágenes) puede introducir sesgos visuales, de estilo o demográficos no evaluados.
- Al ser un ajuste fino sobre un modelo generativo, persiste el riesgo de generar contenido inexacto, estereotipado o no fiel a la descripción textual.
- El adaptador requiere el modelo base MiniMax-H3-Image y el código de inferencia del repositorio `mirage-image`; no es autónomo.
- El archivo se distribuye como `.pt` (no safetensors ni GGUF), lo que implica cargar tensores PyTorch y requiere confiar en el origen del archivo.
- No hay resultados de evaluación publicados que permitan estimar la mejora o el deterioro respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Ujjwal-Tyagi/Mirage-Image-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Código de inferencia: https://gitlab.com/ujjwal-tyagi/mirage-image
