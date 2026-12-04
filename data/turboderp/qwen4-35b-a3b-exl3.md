# turboderp/Qwen4-35B-A3B-exl3

## Resumen

Esta ficha describe `turboderp/Qwen4-35B-A3B-exl3`, una coleccion de cuantizaciones EXL3 del modelo base `Qwen/Qwen4-35B-A3B`, publicada por turboderp (autor de ExLlamaV2 y ExLlamaV3) el 4 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos con el formato EXL3, pensada para ejecutar el modelo original en GPUs con memoria limitada mediante el motor de inferencia ExLlamaV3. El repositorio ocupa 124,5 GB e incluye seis variantes de cuantizacion entre 2,17 y 5,13 bits por peso.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base acepta entradas multimodales de imagen y texto. La licencia del modelo base y de esta cuantizacion es Apache 2.0.

La relevancia de esta publicacion radica en que permite desplegar un MoE multimodal de 35B en hardware de consumo mediante cuantizacion agresiva, manteniendo el soporte de ExLlamaV3. Al estar creada apenas unas horas despues del modelo base, el autor advierte de que los benchmarks y comparativas de cuantizacion se publicaran mas adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text (segun metadatos del modelo base) |
| Parametros totales | 35B (aproximadamente 35.000 millones, segun el nombre del modelo base) |
| Parametros activos | 3B (aproximadamente 3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2,17 bpw (H3, NG8), 2,65 bpw (H4, NG8), 3,17 bpw (H4, NG8), 3,65 bpw (H5, NG8), 4,17 bpw (H5, NG8), 5,13 bpw (H6, NG8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.0 o rama `dev`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. El pipeline `image-text-to-text` indica que integra un codificador visual y procesa imagenes junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion no incluye esos detalles y no se ha proporcionado la ficha del modelo base.

La innovacion tecnica de esta publicacion es el formato EXL3, un esquema de cuantizacion con calibracion propia (self-calibrated) desarrollado por turboderp para ExLlamaV3. Las variantes usan niveles de cuantizacion H3 a H6 con grupos de 8 (NG8), lo que permite ajustar el equilibrio entre tamano y fidelidad. El autor indica que se publicaran benchmarks y comparativas de cuantizacion en el futuro; por ahora solo se incluyen dos graficos (KLD y perplejidad frente a VRAM) sin valores numericos en el texto.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card de la cuantizacion.
- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes como entrada.
- Mezcla de expertos con 3B parametros activos: inferencia mas rapida que un modelo denso de 35B equivalente.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo thinking, vision o audio adicional: solo se confirma vision por el pipeline; no hay informacion sobre modo thinking ni audio.

## Casos de uso

- Despliegue local de un modelo multimodal de 35B en GPUs de consumo: con la variante de 2,17 bpw y ExLlamaV3, el modelo puede caber en GPUs con 24 GB de VRAM, permitiendo experimentar con un MoE multimodal sin infraestructura de datacenter.
- Prototipado de asistentes que combinan imagen y texto: al aceptar entradas image-text-to-text, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados.
- Evaluacion de cuantizacion en investigacion: las seis variantes (2,17 a 5,13 bpw) permiten estudiar la degradacion de calidad frente a VRAM y bits por peso, util para trabajos sobre compresion de modelos.
- Servicio de inferencia con ExLlamaV3: integrable en un servidor con API compatible con OpenAI mediante el ecosistema ExLlamaV3, adecuado para entornos donde se prioriza el rendimiento en GPU sobre la portabilidad.
- Fine-tuning o experimentacion con modelos MoE multimodales: al estar bajo Apache 2.0, se puede usar como base para investigacion academica o desarrollos internos sin restricciones de licencia.
- Razonamiento asistido por computadora con presupuesto de VRAM ajustado: la variante de 5,13 bpw ofrece mayor fidelidad para tareas que requieren precision, mientras que las variantes bajas permiten iterar rapido en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos graficos (KLD frente a VRAM y perplejidad frente a VRAM) sin valores numericos en el texto, y el autor indica que las comparativas de cuantizacion se publicaran mas adelante.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Con 35B parametros totales, a 2,17 bpw el peso ronda los 9,5 GB; a 3,17 bpw unos 13,9 GB; a 4,17 bpw unos 18,2 GB; a 5,13 bpw unos 22,4 GB. Hay que sumar overhead de contexto, cache KV y el codificador visual, por lo que la variante de 2,17 bpw puede requerir alrededor de 12-14 GB en total y la de 5,13 bpw alrededor de 26-30 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para las variantes de 2,17 a 4,17 bpw; A100 40/80 GB o H100 para las variantes altas y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con 24 GB o mas para las variantes bajas y medias; las variantes de 5,13 bpw pueden requerir 32 GB o mas.
- Opciones de despliegue: exclusivamente ExLlamaV3 v1.7.0 o rama `dev`; no es compatible con llama.cpp, Ollama, vLLM ni TGI en formato EXL3.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, se espera un throughput superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-exl3 (esta ficha) | 35B | 3B | no disponible | Apache 2.0 | EXL3 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 35B | 3B | no disponible | Apache 2.0 | GGUF/AWQ/GPTQ | no confirmado en la informacion disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere ExLlamaV3 v1.7.0 o la rama `dev`; no funciona con otros motores de inferencia, lo que limita la portabilidad.
- La cuantizacion introduce perdida de fidelidad respecto al modelo base; las variantes de 2,17 y 2,65 bpw son las mas agresivas y pueden degradar tareas de razonamiento o vision.
- No hay benchmarks publicados que cuantifiquen la degradacion; el autor indica que se publicaran mas adelante.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los terminos del modelo base Qwen4-35B-A3B.
- El repositorio ocupa 124,5 GB, por lo que la descarga completa requiere espacio en disco considerable; se puede descargar solo la rama de la variante deseada.
- Fecha de creacion muy proxima a la del modelo base, sin validacion comunitaria extensa (4 likes, 0 descargas en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama 2,17 bpw H3 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Rama 2,65 bpw H4 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.65bpw_h4_ng8
- Rama 3,17 bpw H4 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.17bpw_h4_ng8
- Rama 3,65 bpw H5 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.65bpw_h5_ng8
- Rama 4,17 bpw H5 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Rama 5,13 bpw H6 NG8: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/5.13bpw_h6_ng8
