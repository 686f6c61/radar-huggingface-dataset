# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8 es un checkpoint derivado del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario Tyne-kor. Se trata de una version "abliterated" o "uncensored" en la que se han reducido de forma selectiva los rechazos del modelo original mediante la herramienta Heretic 2.1.0 con el modificador ARA (Arbitrary-Rank Ablation), sin entrenamiento adicional y fusionando los cambios directamente en los pesos. El resultado es un checkpoint BF16 completo, sin cuantizar, que sirve de base para las releases GGUF, NVFP4 y MXFP8 del mismo autor.

El modelo conserva la arquitectura MoE y las capacidades vision-language del Qwen4-35B-A3B original, con una ventana de contexto y un conjunto de parametros que no se detallan en la informacion disponible. Su relevancia radica en que reduce los rechazos de 88 a 8 sobre las 100 prompts daninas de Heretic, manteniendo una divergencia KL media de 0,029 / 0,022 / 0,023 en tres posiciones de la respuesta (inicio, mitad y final), lo que indica un cambio mas contenido que la release anterior de diciembre de 2026.

La ficha se basa unicamente en los metadatos del Hub y en la model card proporcionada; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); vision-language, pipeline `image-text-to-text` |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); el autor publica ademas GGUF 2-bit y 4-bit, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 (enlazada a la licencia del modelo base) |
| Formato de pesos | safetensors (BF16, sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidad vision-language (pipeline `image-text-to-text`). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

El checkpoint Dn8 no se ha entrenado: se ha modificado con Heretic 2.1.0 usando ARA (Arbitrary-Rank Ablation) con LoRA de rango 24 y `preserve_row_magnitudes = false`, aplicado sobre los pesos BF16 originales en dos maquinas NVIDIA GB10. Se cambiaron 31 matrices de pesos (un 26,2% menos que la release anterior) en las capas 20-38 (19 capas). La seleccion se hizo entre 319 ensayos completados en diez estudios, de los cuales nueve cumplian los criterios finales con el modo de razonamiento desactivado. Los cambios se fusionaron directamente en los pesos, sin adaptador LoRA ni vector de steering en tiempo de ejecucion. La evaluacion midio la divergencia KL(original || editado) en nats, promediada sobre 100 prompts inofensivas, en tres posiciones de la respuesta: 0,0288 (primer token), 0,0222 (mitad) y 0,0226 (ultimo token disponible). El umbral de aceptacion exigia los tres valores por debajo de 0,04 y como maximo 10 rechazos sobre 100 prompts daninas.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidad vision-language: procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Reduccion sustancial de rechazos: de 88/100 a 8/100 en las prompts daninas de Heretic, con el modo de razonamiento desactivado.
- Preservacion de la distribucion original mas alla del primer token, con controles separados en inicio, mitad y final de la respuesta.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; la model card indica que la estabilidad en conversaciones largas, codigo, uso de herramientas y agentes "queda por establecer mediante uso practico".
- Capacidades multilingues limitadas a en y ko segun los metadatos.
- Modo de razonamiento (thinking) presente en el modelo base, aunque las mediciones de rechazo se hicieron con el thinking desactivado.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el checkpoint permite estudiar el efecto de la ablacion selectiva de rechazos comparando directamente con el Qwen4-35B-A3B original, gracias a las metricas KL publicadas en tres posiciones de la respuesta.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para comparar Heretic ARA con otras tecnicas de eliminacion de rechazos, ya que se documentan rango LoRA, capas afectadas y numero de matrices modificadas.
- Generacion de texto en ingles y coreano: el modelo mantiene el soporte de ambos idiomas del base, util en aplicaciones bilingues en/ko con requisitos de contenido menos restrictivos.
- Procesamiento de imagen y texto: al conservar el pipeline `image-text-to-text`, puede emplearse en tareas de descripcion de imagenes o preguntas visuales, siempre que el caso de uso no requiera las salvaguardas del modelo original.
- Base para cuantizacion y despliegue: este checkpoint BF16 es la fuente de las releases GGUF 2-bit (26,43 GB), GGUF 4-bit, Basalt NVFP4 y Basalt MXFP8, por lo que es el punto de partida para generar versiones ligeras.
- Experimentos de investigacion en entornos controlados: adecuado para probar comportamiento del modelo con contenido sensible en laboratorio, dado el bajo recuento de rechazos y los controles de deriva documentados.
- Comparacion de releases: permite contrastar la release Dn8 con la de diciembre de 2026 (trial 78, 5/100 rechazos, KL 0,0619) para evaluar el compromiso entre supresion de rechazos y fidelidad al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las metricas internas de Heretic:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts daninas de Heretic (frases de rechazo, thinking desactivado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inofensivas) | 0 (por definicion) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el ultimo token de respuesta | 0 | 0,0226 |

Estas mediciones se realizaron durante la busqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar, y no se repitieron sobre el checkpoint BF16 fusionado. La model card advierte que los valores KL de la release anterior y la actual usan conjuntos de prompts y procedimientos de puntuacion distintos, por lo que no son comparables porcentualmente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,7 GB y los pesos suman 56.823.261.843 parametros; en BF16 (2 bytes por parametro) los pesos rondan los 113,6 GB, por lo que se requiere hardware de clase servidor con al menos ~120 GB de VRAM o descarga en CPU/offload.
- GPU recomendadas: no disponibles en la informacion; el autor menciona dos maquinas NVIDIA GB10 para el proceso de edicion, no para inferencia.
- Cabe en GPU consumer: no en BF16; las releases cuantizadas del autor (GGUF 2-bit de 26,43 GB, GGUF 4-bit y Basalt NVFP4/MXFP8) reducen el requisito, pero no se detallan sus necesidades exactas de VRAM.
- Opciones de despliegue: no disponibles en la informacion; el autor publica formatos GGUF (compatibles con llama.cpp/Ollama) y Basalt NVFP4/MXFP8, pero no se confirman motores concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts Heretic) | KL (primer token) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.823.261.843 (metadatos Hub) | no disponible | 88 / 100 | 0 (por definicion) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8 (este) | 56.823.261.843 (metadatos Hub) | no disponible | 8 / 100 | 0,0288 | apache-2.0 | Hugging Face |
| Release diciembre 2026 (trial 78, Basalt NVFP4 / GGUF 4-bit) | no disponible | no disponible | 5 / 100 | 0,0619 | apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para reducir rechazos; no conserva las salvaguardas de seguridad del Qwen4-35B-A3B original, lo que puede facilitar la generacion de contenido danino.
- La model card indica que la mejora en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes "queda por establecer mediante uso practico"; no hay evaluaciones que lo confirmen.
- Las metricas KL se midieron antes de fusionar y cuantizar, y no se repitieron sobre el checkpoint BF16 final; las releases cuantizadas tienen sus propias comprobaciones en sus respectivas model cards.
- Los valores KL de la release anterior y la actual no son comparables porcentualmente por usar conjuntos de prompts y procedimientos distintos.
- Los idiomas soportados segun metadatos son solo en y ko; el comportamiento en castellano no esta documentado.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial de un modelo sin salvaguardas conlleva riesgos legales y reputacionales que deben evaluarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La longitud de contexto y el numero de parametros activos no estan disponibles, lo que dificulta planificar despliegues.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un fine-tune de bajo rango, se espera comportamiento similar al base, pero sin garantia.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
