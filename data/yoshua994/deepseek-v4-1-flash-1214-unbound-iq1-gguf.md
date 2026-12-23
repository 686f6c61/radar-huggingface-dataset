# yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF es una cuantizacion GGUF de muy bajo bit (UD-IQ1_S con 94 tensores elevados a UD-IQ1_M) del modelo DeepSeek-V4.1-Flash-1214 en su variante comunitaria "Unbound", publicada por el usuario yoshua994. El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision, desarrollado por DeepSeek, y la variante Unbound procede de nokeep.ai, que aplica una capa de modificacion del comportamiento de rechazo (overlay). Esta ficha describe la version cuantizada para un despliegue respaldado por SSD y dos GPU.

El paquete se distribuye en cinco shards GGUF que suman 217,73 GiB, mas dos ficheros auxiliares (proyector de vision BF16 y drafter DSpark Q8_0) de 8,33 GiB adicionales. Los metadatos del Hub indican 748.494.643.824 parametros totales (unos 748,5 mil millones) y una arquitectura MoE con 384 expertos por capa y 6 seleccionados por token en 40 capas. El modelo es relevante porque permite ejecutar un MoE de este tamano en hardware de consumo (dos RTX 5070 Ti de 16 GB) mediante offload de expertos a NVMe y decodificacion especulativa con DSpark, aunque con calidad degradada por la cuantizacion extrema y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal (vision) con drafter DSpark |
| Parametros totales | 748.494.643.824 (segun metadatos del Hub) |
| Parametros activos | no disponible (6 expertos seleccionados por token de 384 por capa, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_S base con 94 tensores UD-IQ1_M; IQ4_NL (tabla Engram); Q8_0 y MXFP4 en el drafter DSpark; BF16 en el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | other (mit-and-apache-2-0) |
| Formato de pesos | GGUF (5 shards) + mmproj BF16 GGUF + dspark Q8_0 GGUF; empaquetado alternativo .basalt |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 40 capas, 384 expertos por capa y 6 expertos activados por token. La variante Unbound aplica un overlay comunitario que modifica el comportamiento de rechazo del modelo; segun la model card, el overlay se aplico sobre los tensores originales en CUDA y afecta a 1.941 tensores objetivo (27 salidas de atencion y 29 proyecciones down compartidas codificadas en Q8_0, 29 sesgos de enrutamiento de texto en F32 y 64 slices de expertos down en cada una de las capas 10 a 38). La cuantizacion se realizo con la importance matrix de Unsloth sin recuantizar pesos de bajo bit.

El paquete incluye ademas una tabla "Engram" en IQ4_NL de unos 103 GiB y un drafter DSpark de tres etapas (78 tensores, con expertos MXFP4, matrices Q8_0 y tensores BF16/F32) para decodificacion especulativa. El proyector de vision BF16 tiene 298 tensores. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Razonamiento con "thinking mode": la model card menciona etiquetas think y modo de razonamiento con esfuerzo configurable (thinking off, low reasoning effort).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con reconocimiento de texto en imagenes.
- Generacion de codigo y aritmetica basica en Python (con resultados mixtos en las pruebas locales del autor).
- Decodificacion especulativa mediante el drafter DSpark (54 de 60 tokens propuestos aceptados en la prueba del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes y documentos escaneados: el modelo acepta entrada imagen-texto mediante el proyector BF16 y puede extraer texto de imagenes; en las pruebas del autor supero la comprobacion de reconocimiento de texto en imagen.
- Razonamiento asistido con modo thinking: activando el modo de razonamiento con esfuerzo bajo o alto se pueden resolver tareas que fallan en modo directo (el autor verifico que dos preguntas fallidas con thinking off pasaron con low reasoning effort).
- Despliegue experimental en hardware de consumo: con dos RTX 5070 Ti de 16 GB y 64 GB de RAM, el modelo puede servirse colocando parte de los expertos en SSD mediante un runtime que soporte el formato Basalt o GGUF con offload.
- Investigacion sobre cuantizacion extrema: el paquete incluye tensor-policy.csv, build.json y validation.json que permiten estudiar el impacto de IQ1 en un MoE de gran escala.
- Evaluacion de overlays de comportamiento: al incorporar la variante Unbound, sirve para estudiar como cambia el comportamiento de rechazo tras la modificacion de pesos.
- Prototipado de pipelines multimodales: integrable en aplicaciones de vision-lenguaje mediante el pipeline image-text-to-text, siempre que el entorno soporte la arquitectura DeepSeek 4.1 y el layout de shards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones funcionales locales del autor: 9 de 11 pruebas funcionales superadas con decodificacion greedy y thinking off (incluido reconocimiento de texto en imagen), fallos en conteo de claves y aritmetica Python; 2 de 2 superadas al reintentar con low reasoning effort; y 5 de 6 correctas en seis preguntas adicionales con thinking off. El autor indica que estas muestras son demasiado pequenas para establecer calidad general. Tampoco hay KLD, top-1 agreement ni ratio de perplejidad medidos, ni comparativa de velocidad controlada.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 217,73 GiB en disco mas 8,33 GiB de auxiliares; con 32 GB de VRAM combinada y 64 GB de RAM el autor espera acceso continuo a SSD.
- GPU recomendadas: el autor probo dos RTX 5070 Ti de 16 GB a 300 W con 59,37 GiB de RAM Linux, colocacion peer de expertos, vision dinamica, DSpark y lectura directa de NVMe; Basalt coloco 7.320 expertos (51,1 GiB) en SSD.
- Cabe en consumer GPU solo con offload a SSD/RAM; no cabe completo en una GPU de consumo.
- Opciones de despliegue: runtime Basalt (checkout concreto indicado en la model card) para el formato .basalt; GGUF con un runtime que soporte la arquitectura DeepSeek 4.1 y el layout de 5 shards; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que no se realizo comparativa de velocidad controlada y que con 32 GB de VRAM y 64 GB de RAM se debe esperar acceso continuo a SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF (este) | 748,5 mil millones (MoE) | no disponible | other (mit-and-apache-2-0) | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | Hugging Face (variante Unbound) |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | Hugging Face (GGUF de Unsloth, base de esta cuantizacion) |

No se dispone de datos de rendimiento comparado entre estas variantes; la model card indica que no habia referencia BF16 emparejada de 1214 Unbound y que KLD, top-1 agreement y ratio de perplejidad no se midieron.

## Limitaciones y advertencias

- La cuantizacion IQ1 anade ruido considerable: en 1.856 ediciones enrutadas la proyeccion mediana del cambio desplegado sobre el cambio nativo fue 0,937, la coseno mediana 0,120 y el residuo relativo mediano 8,11; el comportamiento puede diferir sustancialmente del overlay original.
- El overlay Unbound modifica el comportamiento de rechazo; el autor recomienda evaluar el modelo antes de exponerlo a usuarios.
- No hay benchmarks publicados ni mediciones de KLD, top-1 agreement o perplejidad; las pruebas funcionales del autor son muestras pequenas (9/11, 2/2 y 5/6).
- Se observaron fallos en conteo de claves, aritmetica Python y un slice de cadena Python en modo thinking off.
- Requiere acceso continuo a SSD con 32 GB de VRAM y 64 GB de RAM; el rendimiento depende del prompt y del hardware.
- La licencia es "other" (mit-and-apache-2-0); las condiciones exactas de uso comercial deben consultarse en el fichero LICENSE del repositorio.
- Los idiomas soportados no estan documentados.
- La cuantizacion se hizo sin recuantizar pesos de bajo bit, pero las diferencias frente a los bytes de Unsloth incluyen variacion del codificador, cuyos ajustes exactos se desconocen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un build comunitario sin validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt/tree/7b464b7274e017b09860ffa774bef4b0ef018c71
- Repositorio Basalt (pack preconstruido): https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt
- Proyector de vision: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/mmproj-BF16.gguf
- Drafter DSpark: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf
- Tensor policy: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/tensor-policy.csv
- Build record: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/build.json
- Validation report: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/validation.json
- Checksums SHA-256: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/blob/main/SHA256SUMS
