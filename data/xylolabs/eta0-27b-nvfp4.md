# Xylolabs/ETA0-27B-NVFP4

## Resumen

ETA0-27B-NVFP4 es una version cuantizada en formato NVFP4 del modelo multimodal OpenMOSS-Team/ETA0-27B, publicada por Xylolabs. Se trata de un checkpoint de 27.000 millones de parametros de la familia Qwen3.5 (tag `qwen3_5`), orientado a tareas de imagen-texto-a-texto (`image-text-to-text`), es decir, entrada conjunta de imagenes y texto con salida textual. La cuantizacion se ha realizado con la tecnica OBS/GPTQ sobre las 64 capas del decodificador, dejando en BF16 los embeddings, la cabeza de salida, las proyecciones `linear_attn.in_proj_a/b`, las normalizaciones y el codificador visual completo.

El resultado es un repositorio de 19,744 GB (dos shards en safetensors) que reduce de forma sustancial el peso del modelo original manteniendo una fidelidad alta respecto al BF16 de referencia: en WikiText-2 la divergencia KL es de 0,0186 con un 94,28 % de coincidencia top-1, y en datos de chat la KL sube a 0,0389 con un 94,85 % de top-1. Es relevante ahora porque permite desplegar un modelo multimodal de 27B en GPUs con menos memoria que las requeridas por el BF16, y porque el formato `compressed-tensors` con NVFP4 esta ganando soporte en los principales motores de inferencia.

La licencia es Apache-2.0, heredada del checkpoint original, lo que facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`) con codificador visual y decodificador de 64 capas |
| Parametros totales | 27B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 en la medicion reportada); pesos en `compressed-tensors` `nvfp4-pack-quantized`; embeddings, `lm_head`, `linear_attn.in_proj_a/b`, normas y encoder visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 19,744 GB) |

## Arquitectura y entrenamiento

El modelo base es OpenMOSS-Team/ETA0-27B, con tag de arquitectura `qwen3_5` y pipeline `image-text-to-text`. El decodificador consta de 64 capas y la arquitectura incluye atencion lineal (`linear_attn.in_proj_a/b`), lo que sugiere un diseno hibrido entre atencion estandar y mecanismos de atencion lineal para gestionar contextos largos con menor coste cuadratico. El codificador visual (`model.visual.*`) se conserva integro en BF16 tras la cuantizacion, de modo que la rama de vision no sufre perdida por cuantizacion.

La cuantizacion de Xylolabs aplica OBS/GPTQ (quantization-aware con correccion de error basada en observacion) a las matrices lineales de las 64 capas del decodificador en formato NVFP4, un formato de 4 bits con escala de bloque pensado para GPUs Blackwell. Los pesos MTP (multi-token prediction) del modelo original estan inicializados a cero y se han omitido en este checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes y texto conjuntamente y produce respuestas textuales (pipeline `image-text-to-text`).
- Comprension de imagenes: el codificador visual se mantiene en BF16, por lo que la calidad de percepcion visual no se ve degradada por la cuantizacion.
- Conversacion multi-turno: el tag `conversational` indica soporte para dialogos.
- Razonamiento de multiples pasos y agentes: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, escaneos o paginas de PDF como imagen junto a una pregunta en texto y devolver una respuesta textual, aprovechando el codificador visual intacto en BF16 para tareas de OCR y extraccion de informacion.
- Asistente de soporte con entrada visual: en atencion al cliente, el usuario puede adjuntar una captura de error o una foto de un producto y el modelo responde en conversacion multi-turno, gracias al tag `conversational` y a la naturaleza imagen-texto del pipeline.
- Descripcion y etiquetado automatico de imagenes a escala: el modelo puede generar descripciones, alt-text o etiquetas para catalogos de productos y bases de datos de imagenes, desplegado con vLLM o TGI sobre GPUs con soporte NVFP4.
- Moderacion de contenido multimodal: clasificacion de imagenes y texto combinados para detectar contenido no permitido, usando la ventana de contexto del modelo para incluir historial de conversacion.
- Prototipado de agentes visuales en investigacion: al ser un checkpoint cuantizado de 19,7 GB, permite experimentar con un modelo multimodal de 27B en entornos con memoria limitada, comparando su fidelidad frente al BF16 mediante las metricas KL y top-1 publicadas.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con mediciones de KL y coincidencia top-1, lo que lo convierte en una referencia practica para estudiar el impacto de NVFP4 en modelos multimodales.
- Despliegue en produccion con requisitos de memoria reducidos: la reduccion a 19,744 GB frente al BF16 permite servir el modelo en GPUs de menor VRAM o aumentar el batch size en GPUs de gama alta, manteniendo un 94 % de coincidencia top-1 respecto al original.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16) comparando la version NVFP4 frente al BF16 de referencia:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,018646 | 94,28 % |
| Chat | 0,038864 | 94,85 % |
| Held-out text | 0,035709 | 93,96 % |

Ademas, la comprobacion de respuestas ("Answer check") obtiene 38/40. El autor indica que existen resultados W4A4, comprobaciones completas de respuestas y comparativas con baselines en `BENCHMARKS.md` y `accuracy-by-size.csv`, pero esos datos no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 19,744 GB en disco; en W4A16 los pesos NVFP4 ocupan aproximadamente 4 bits por parametro en el decodificador, con embeddings, `lm_head`, proyecciones de atencion lineal, normas y encoder visual en BF16. Como referencia orientativa, el peso total del repositorio (19,8 GB) mas la cache KV y los buffers de activacion situa el requisito practico por encima de 24 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA H200 es la GPU usada por el autor para las mediciones. NVFP4 esta disenado para GPUs Blackwell (serie B200/GB200), donde el formato tiene soporte nativo; en GPUs Hopper y anteriores el soporte depende del motor de inferencia.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el formato NVFP4 no tiene aceleracion nativa en RTX 40xx y el tamano de 19,7 GB excede la VRAM de la mayoria de tarjetas de consumo de 24 GB una vez anadida la cache KV.
- Opciones de despliegue: el modelo usa `transformers` y `compressed-tensors`; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No se detalla soporte en vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-NVFP4 | 27B | No disponible | NVFP4 (W4A16), safetensors | Apache-2.0 | Hugging Face (54 descargas) |
| OpenMOSS-Team/ETA0-27B | 27B | No disponible | BF16, safetensors | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos multimodales de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es con el modelo base OpenMOSS-Team/ETA0-27B en BF16: misma arquitectura y mismos parametros, pero el checkpoint NVFP4 reduce el peso a 19,744 GB con una coincidencia top-1 del 94 % respecto al BF16. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: la KL en chat (0,0389) es aproximadamente el doble que en WikiText-2 (0,0186), por lo que las tareas conversacionales son las mas afectadas.
- El recuento de parametros de 27B no esta verificado por el autor del repositorio; no debe usarse para inferir el tamano exacto de los pesos ni la VRAM.
- Los pesos MTP del modelo original estan inicializados a cero y se han omitido, por lo que no hay soporte de decodificacion especulativa con esas cabezas.
- El soporte de NVFP4 depende del hardware y del motor de inferencia; en GPUs sin aceleracion nativa (no Blackwell) el rendimiento puede degradarse o requerir kernels de emulacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de OpenMOSS-Team/ETA0-27B.
- El repositorio tiene solo 54 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- No hay resultados de benchmarks estandar publicados en la informacion disponible, solo metricas de fidelidad frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-top1-dark.png
