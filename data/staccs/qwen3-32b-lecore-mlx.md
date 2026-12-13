# staccs/Qwen3-32B-lecore-mlx

## Resumen

staccs/Qwen3-32B-lecore-mlx es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3-32B, publicada por el usuario staccs. El objetivo es permitir la ejecucion de un modelo de 32.7 mil millones de parametros en hardware Apple Silicon con memoria unificada limitada, reduciendo el peso de los pesos de aproximadamente 65 GB en bf16 a unos 13 GB. La cuantizacion no es uniforme: se asignan distintos numeros de bits por tensor segun el dano medido en la distribucion de siguiente token.

El modelo base Qwen3-32B es un transformer decoder-only denso de la familia Qwen3, desarrollado por Alibaba Qwen, con licencia Apache 2.0. Esta ficha se centra en la version cuantizada publicada por staccs, que mantiene la arquitectura y los pesos del modelo original pero en precision reducida. La model card del autor es inusualmente critica con su propio artefacto: retira afirmaciones anteriores sobre circuitos y manifiestos, y declara el estado de la "bake" como abierta y no verificada.

La relevancia de esta publicacion es practica: demuestra una metodologia de cuantizacion mixta guiada por KL divergence que supera ampliamente al esquema estandar MLX de 3 bits en perplejidad, con un coste de tamano ligeramente inferior. No obstante, el repositorio incluye advertencias explicitas sobre la falta de validacion del cargador estandar y la ausencia de benchmarks completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3ForCausalLM, model_type: qwen3) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 3-bit mixta (grupo 64); histograma de tensores lineales: 177 a 2 bits, 190 a 3 bits, 81 a 4 bits; embeddings a 4 bits, lm_head a 6 bits |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 archivos, 12.10 GiB de pesos, 14.10 GiB totales |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer decoder-only denso con atencion por causalidad estandar y familia Qwen3ForCausalLM. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original. La model card del repositorio cuantizado no reproduce esos datos.

La innovacion tecnica de esta publicacion reside en el procedimiento de cuantizacion. Cada tensor lineal del decoder se cuantizo de forma aislada con MLX affine y grupo 64 a 2, 3 y 4 bits, midiendo el dano como KL divergencia entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion (3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y una sonda estructurada con prosa, codigo, SQL y markdown). Los bits se asignaron de forma voraz: se parte de 4 bits en todos los tensores y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se realizo con mlx_lm.convert y un quant_predicate por capa. El resultado es una mezcla no uniforme con 177 tensores a 2 bits, 190 a 3 bits y 81 a 4 bits, con embeddings a 4 bits y lm_head a 6 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-32B.
- Razonamiento y matematicas: la model card reporta un 80.0% en MMLU 5-shot sobre un subconjunto de 570 preguntas.
- Generacion de codigo: se midio perplejidad sobre un slice de codigo Python (4.5586 frente a 3.5031 del bf16 de referencia).
- Uso de plantilla de chat: el repositorio incluye chat_template.jinja (4.2 KB).
- Capacidades multilingues: los metadatos solo declaran ingles; no se dispone de informacion sobre el resto de idiomas del modelo base en esta ficha.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta version cuantizada.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 24 o 36 GB: el repositorio declara que los 14.10 GiB totales caben en configuraciones de 24 GB, 36 GB y 128 GB (Strix Halo). Se ejecutaria con mlx-lm y un limite de memoria GPU ajustado, por ejemplo sudo sysctl iogpu.wired_limit_mb=30000 en un Mac de 36 GB.
- Prototipado de asistentes conversacionales en Apple Silicon: la plantilla de chat incluida y el pipeline text-generation permiten montar un chatbot local sin depender de la nube, con la salvedad de que el idioma declarado es solo ingles.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio documenta el procedimiento completo (medicion de KL por tensor, asignacion voraz de bits, histograma resultante), lo que lo convierte en un caso de estudio reproducible para investigadores que quieran replicar o comparar esquemas de cuantizacion.
- Generacion de codigo en local para tareas de autocompletado o explicacion: la perplejidad medida en codigo Python (4.5586) es notablemente inferior a la del esquema estandar MLX 3-bit (7.4644), lo que sugiere que la mezcla preserva mejor la distribucion en ese dominio.
- Experimentacion con modelos de 32B en entornos con VRAM limitada: al ocupar unos 13 GB de pesos, deja margen en GPUs consumer de 24 GB para cache KV y contexto, aunque la ejecucion esta pensada para MLX en Apple Silicon y no para CUDA.
- Analisis de calidad bajo cuantizacion agresiva: util para comparar perplejidad en WikiText-2 y en codigo frente al bf16 de referencia y frente al esquema estandar, con numeros concretos publicados en la model card.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron sobre los pesos enviados, dequantizados a bf16 en GPU. MMLU se evaluo en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K no reporta resultados numericos en la tabla disponible. El autor advierte de un ruido de muestreo de aproximadamente ±2 a 4 puntos por usar subconjuntos.

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) | MMLU 5-shot |
|---|---|---|---|---|---|
| bf16 referencia | – | 16 | 9.7287 | 3.5031 | no disponible |
| leCore mix (este repo) | 13.00 | 3.173 | 13.4162 | 4.5586 | 80.0% |
| MLX 3-bit estandar, grupo 64 | 14.33 | 3.500 | 39.0780 | 7.4644 | no disponible |

GSM8K strict y flexible: no disponibles en la tabla publicada. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14.10 GiB totales segun la model card (12.10 GiB de pesos mas overhead); el autor indica que cabe en 24 GB, 36 GB y 128 GB Strix Halo.
- GPU recomendadas: Apple Silicon con MLX (mlx-lm); el repositorio no declara soporte CUDA ni ROCm en el momento de la publicacion.
- GPU consumer: si cabe en equipos Apple con 24 GB o 36 GB de memoria unificada. En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate con --model, --max-tokens y --max-kv-size). TensorFold para ROCm, MLX y MPS esta en pull requests abiertos y, segun el autor, ningun checkpoint ha generado tokens aun con esos cargadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3-32B-lecore-mlx | 32.7B | no disponible | 13.4162 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-32B (bf16) | 32.7B | no disponible | 9.7287 | Apache 2.0 | Hugging Face |
| MLX 3-bit estandar de Qwen3-32B | 32.7B | no disponible | 39.0780 | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otras familias. La ventaja de la mezcla leCore es clara en perplejidad frente al esquema estandar de 3 bits, con un tamano ligeramente menor (13.00 GB frente a 14.33 GB) y un bpw de 3.173 frente a 3.500.

## Limitaciones y advertencias

- La model card retira explicitamente afirmaciones anteriores sobre circuitos, manifiestos qwencoin-circuits.json y hashes SHA-256, QWork/1 o Leanify/1 incrustados en los pesos. El estado de la "bake" es abierto y no verificado.
- La fila forward-reads-circuit del gate figura como fail: el checkpoint preparado no tiene mapa de pesos y la construccion no produjo tensores.
- La fila stock-loader figura como pending: no se ha ejecutado una carga completa con from_pretrained y no existe STOCK-LOAD.json.
- La identidad del modelo base no esta verificada localmente: el checkpoint upstream es solo metadato remoto y no hay bytes locales para comparar.
- Los benchmarks se calcularon sobre subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de muestreo estimado de ±2 a 4 puntos.
- La perplejidad de contexto corto no garantiza calidad en usos reales; el autor recomienda validar las salidas en el caso de uso concreto.
- El idioma declarado en los metadatos es solo ingles; no hay informacion sobre el resto de idiomas del modelo base en esta ficha.
- La cuantizacion agresiva a 2 bits en 177 tensores lineales puede degradar tareas sensibles mas alla de lo que refleja la perplejidad agregada.
- El despliegue esta orientado a MLX en Apple Silicon; los cargadores para ROCm y MPS estan en pull requests abiertos y no han generado tokens.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion no oficial conviene revisar los terminos del modelo base Qwen3-32B antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
