# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm

## Resumen

Qwen3.5-9B-Brainwaves-X-SmolSwarm es un merge experimental publicado por el usuario nightmedia sobre dos modelos derivados de la familia Qwen3.5: `nightmedia/Qwen3.5-9B-Brainwaves-X` y `HuggingFaceSwarms/SmolSwarm-9B`. El resultado es un modelo multimodal de tipo image-text-to-text con 9.619.549.936 parametros totales, pesos en bf16 y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales declaradas.

El modelo combina la base de razonamiento y codigo de Qwen3.5 con las capacidades de escritura creativa, narracion larga y roleplay del componente SmolSwarm. El autor lo describe como un merge orientado a generacion de ficcion, continuidad de escenas, generacion de tramas y sub-tramas, prosa vivida y conversacion multi-idioma, con soporte declarado de contexto largo (etiquetas de 256k y 1M de tokens) y decodificacion especulativa mediante multi-token-prediction.

Su relevancia ahora es limitada pero concreta: es un modelo pequeno (9.6B) que cabe en GPUs de consumo con cuantizacion y que ofrece una receta de merge reproducible (`nuslerp`, pesos 1.6/0.4) documentada junto con evaluaciones de perplexidad y memoria pico por cuantizacion. El propio autor lo marca como experimental y los revisores de la model card advierten de que el uso es bajo responsabilidad del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.619.549.936 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | No confirmada en la model card; las etiquetas declaran 256k y 1M de contexto |
| Tipos de cuantizacion | bf16, q8-hi, oQ8e-mtp, mxfp8, qx86-hi, q6-hi, oQ6e-mtp, oQ5e-mtp, oQ4e-mtp |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. La receta declarada usa el metodo `nuslerp` con `dtype: bf16` y dos componentes: `Qwen3.5-9B-Brainwaves-X` con peso 1.6 y `HuggingFaceSwarms/SmolSwarm-9B` con peso 0.4. Herramientas citadas: mergekit, con etiquetas adicionales de omlx y mlx que sugieren flujos de trabajo en Apple Silicon.

Los datos de entrenamiento originales no estan documentados en la informacion disponible: no se indica numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Las etiquetas del modelo mencionan distillation, coder-flash, claude, polaris y polaris-alpha, lo que apunta a que los modelos base pudieron usar datos destilados de modelos mayores, pero no hay detalles verificables.

La innovacion tecnica destacable es el soporte declarado de multi-token-prediction para decodificacion especulativa (variantes `oQ*-mtp`), asi como las variantes de cuantizacion `oQ` y `qx86` con evaluacion comparativa de perplexidad y memoria pico. Los resultados propios del merge muestran perplexidades entre 4.086 (bf16) y 4.122 (oQ4e-mtp), con memoria pico que baja de 24.69 GB en bf16 a 12.21 GB en oQ4e-mtp y throughput de 618 a 800 tokens por segundo segun la variante.

## Capacidades

- Generacion de texto conversacional y multi-turno en ingles, chino, japones y espanol.
- Razonamiento con cadena de pensamiento y modo de deliberacion extendida (etiquetas think en la model card).
- Generacion de codigo y matemticas, heredada de la base Qwen3.5 y reforzada por etiquetas de coder y STEM.
- Escritura creativa: generacion de ficcion, ciencia ficcion, tramas, sub-tramas, continuacion de escenas y storytelling en todo genero.
- Roleplay y personificacion de personajes con estilos narrativos diferenciados.
- Capacidades visuales de nivel image-text-to-text segun el pipeline declarado (sin detalles de arquitectura visual en la informacion disponible).
- Multilingue declarado (en, zh, ja, es); no hay evaluaciones por idioma publicadas.
- Decodificacion especulativa por multi-token-prediction en las cuantizaciones que incluyen el sufijo `mtp`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.

## Casos de uso

- Escritura asistida de ficcion: el modelo puede continuar escenas, mantener coherencia de personajes y generar tramas y sub-tramas en un mismo hilo gracias al componente SmolSwarm y a su contexto largo declarado.
- Generacion de guiones y narrativa interactiva: util para prototipos de narrativa ramificada o videojuegos conversacionales donde se requiere prosa vivida y variedad de registros.
- Roleplay y agentes conversacionales tematicos: los resultados de benchmark del merge (arc 0.692, boolq 0.904, piqa 0.805) indican una competencia razonable en tareas de sentido comun, adecuada para chatbots con personaje.
- Asistente multilingue para documentacion o soporte: con en, zh, ja y es declarados, sirve para borradores y conversaciones en esos idiomas, aunque sin evaluaciones publicadas por idioma.
- Experimentacion con tecnicas de merge y cuantizacion: el modelo publica tablas reproducibles de perplexidad, memoria pico y tokens/s por variante, lo que lo convierte en un banco de pruebas util para quienes estudian `nuslerp` y cuantizacion `oQ`.
- Prototipado de inferencia local en Apple Silicon o consumer GPU: con variantes oQ4e-mtp cerca de 12 GB de memoria pico, cabe en configuraciones domesticas de gama alta.
- Base para fine-tuning de estilos narrativos concretos: la licencia Apache 2.0 permite derivar modelos comerciales sin obligaciones copyleft.

## Benchmarks y rendimiento

Tabla de benchmarks proporcionada por el autor para el merge (formato "brainwaves", valores de accuracy):

| Cuant | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| bf16 | 0.692 | 0.877 | 0.904 | 0.768 | 0.514 | 0.805 | 0.710 |
| q8-hi | 0.694 | 0.875 | 0.903 | 0.767 | 0.514 | 0.805 | 0.710 |
| oQ8e-mtp | 0.694 | 0.876 | 0.904 | 0.767 | 0.512 | 0.805 | 0.711 |
| mxfp8 | 0.692 | 0.872 | 0.903 | 0.768 | 0.510 | 0.805 | 0.712 |
| qx86-hi | 0.690 | 0.874 | 0.904 | 0.767 | 0.510 | 0.803 | 0.709 |
| q6-hi | 0.696 | 0.873 | 0.905 | 0.766 | 0.514 | 0.806 | 0.710 |
| oQ6e-mtp | 0.691 | 0.876 | 0.904 | 0.767 | 0.512 | 0.803 | 0.710 |
| oQ5e-mtp | 0.695 | 0.872 | 0.905 | 0.766 | 0.516 | 0.800 | 0.715 |
| oQ4e-mtp | 0.695 | 0.869 | 0.902 | 0.767 | 0.508 | 0.801 | 0.715 |

Perplexidad, memoria pico y throughput del merge:

| Cuant | Perplexidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4.086 ± 0.026 | 24.69 GB | 800 |
| q8-hi | 4.087 ± 0.026 | 16.86 GB | 666 |
| oQ8e-mtp | 4.086 ± 0.026 | 16.30 GB | 682 |
| mxfp8 | 4.090 ± 0.026 | 16.02 GB | 658 |
| qx86-hi | 4.091 ± 0.026 | 15.72 GB | 725 |
| q6-hi | 4.093 ± 0.026 | 14.62 GB | 635 |
| oQ6e-mtp | 4.088 ± 0.026 | 14.29 GB | 671 |
| oQ5e-mtp | 4.095 ± 0.026 | 13.17 GB | 634 |
| oQ4e-mtp | 4.122 ± 0.026 | 12.21 GB | 618 |

Los componentes registran estas cifras (bf16 y mxfp8): `Qwen3.5-9B-Brainwaves-X` obtiene arc 0.696, arc/e 0.877, boolq 0.905, hswag 0.775, obkqa 0.522, piqa 0.804 y wino 0.725; `SmolSwarm-9B` obtiene arc 0.602, arc/e 0.776, boolq 0.891, hswag 0.697, obkqa 0.450, piqa 0.776 y wino 0.669. El merge rinde por debajo de Brainwaves-X en casi todas las metricas, a excepcion de las diferencias dentro del margen de ruido.

## Requisitos de hardware

- VRAM estimada: 24.69 GB de memoria pico en bf16, 16.02-16.86 GB en cuantizaciones de 8 bits, 12.21 GB en oQ4e-mtp.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; L40S o RTX 4090 (24 GB) para cuantizaciones de 8 bits con margen y para bf16 con contexto contenido.
- Cabe en GPU de consumo: si, en variantes q6-hi, oQ6e-mtp, oQ5e-mtp y oQ4e-mtp (12-15 GB), lo que permite ejecucion en RTX 3090, RTX 4080/4090 y similares.
- Despliegue: el autor cita transformers, mergekit, omlx y mlx (orientado a Apple Silicon). Para servidores con GPU, vLLM o TGI son opciones compatibles con safetensors bf16, aunque no hay documentadas en la informacion disponible. llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Throughput declarado: 800 tokens/s en bf16 y 618-725 tokens/s en las variantes cuantizadas, siempre segun la metodologia del autor (no especificada).
- Contexto: aunque las etiquetas hablan de 256k y 1M de contexto, no se indica en la model card el modelo de atencion ni la memoria adicional en KV cache a esas longitudes; a efectos practicos hay que planificar con el contexto habitual de la familia Qwen3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm | 9.62B | 256k/1M (etiqueta, no confirmado) | arc 0.692, boolq 0.904, piqa 0.805 | Apache 2.0 | safetensors |
| Qwen3.5-9B-Brainwaves-X | 9.62B (mismo orden) | no disponible | arc 0.696, boolq 0.905, piqa 0.804 | no disponible | safetensors/mxfp8 |
| HuggingFaceSwarms/SmolSwarm-9B | no disponible | no disponible | arc 0.602, boolq 0.891, piqa 0.776 | Apache 2.0 (el merge hereda esa licencia) | safetensors/mxfp8 |
| Modelo Qwen3.5-9B original | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Dentro de la informacion disponible, el merge no supera a ninguno de sus dos componentes en las metricas publicadas: se situa por debajo de Brainwaves-X y por encima de SmolSwarm-9B, con una ventaja marginal en wino (0.710 frente a 0.669). No se han publicado comparaciones con modelos externos a la familia.

## Limitaciones y advertencias

- Modelo experimental: la propia model card incluye una advertencia del revisor (atribuida a Claude) de que la revision de trazas esta en curso y el uso es bajo responsabilidad del usuario.
- Riesgo de confabulacion: la model card discute explicitamente la tendencia del modelo a "rellenar" informacion cuando no tiene herramientas externas, con ejemplos de compresion de conocimiento historico potencialmente imprecisa.
- Inestabilidad en trazas largas: los ejemplos de la model card muestran pasadas de pensamiento de 28-29 segundos y errores foneticos dentro de las etiquetas think, lo que indica que el modo de razonamiento largo puede derivar en contenido divagatorio.
- Contexto: las cifras de 256k y 1M proceden de etiquetas y no aparecen confirmadas por documentacion tecnica; no hay evaluaciones de calidad a esas longitudes.
- Rendimiento inferior al componente dominante: el merge degrada ligeramente los benchmarks respecto a Brainwaves-X, por lo que no existe justificacion empirica publicada para elegirlo en tareas de razonamiento o sentido comun.
- Idiomas: las evaluaciones publicadas son en ingles; no hay resultados para zh, ja ni es, aunque se declaren como soportados.
- Licencia Apache 2.0: permite uso comercial y derivados, pero hereda las condiciones de los componentes base no verificadas en la informacion disponible (en particular para SmolSwarm-9B, cuya licencia no consta explicitamente).
- Metodologia de los benchmarks: los datos "brainwaves" no corresponden a una tabla estandar publicada; conviene tratarlos con cautela y sin compararlos directamente con cifras oficiales de MMLU o HumanEval.
- Sin soporte documentado de tool calling: no hay evidencia en la model card de que el modelo implemente function calling de forma fiable pese a la base Qwen3.5.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base 2: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
