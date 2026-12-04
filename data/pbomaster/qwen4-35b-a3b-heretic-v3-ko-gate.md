# pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario pbomaster en Hugging Face. Se trata de una variante orientada al idioma coreano (ko) a la que se ha aplicado la metodologia del proyecto Heretic, cuyo objetivo declarado en la model card es reducir la tendencia del modelo a rechazar respuestas (es decir, disminuir el comportamiento de rechazo o "refusal"). El modelo se distribuye con licencia Apache 2.0 y formato safetensors.

El modelo base es una arquitectura MoE (mixture of experts) identificada por el tag qwen4_moe, con un total de 56.823.261.843 parametros segun los pesos reales en safetensors, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El repositorio ocupa 113,7 GB, coherente con pesos en precision alta (probablemente bf16) para ese volumen de parametros.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada mas alla de la model card en coreano. Es un artefacto de investigacion mas que un modelo listo para produccion, y su uso esta declarado como exclusivamente de investigacion por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag qwen4_moe; detalles de capas y atencion no disponibles |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B segun el nombre "A3B"; cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | coreano (ko) declarado; capacidades multilingues del base no confirmadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen4-35B-A3B, una red de tipo mixture of experts segun el tag qwen4_moe. No se dispone de informacion detallada sobre el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni la longitud de contexto nativa, ya que la model card no los documenta y no se ha proporcionado documentacion adicional del modelo base.

En cuanto al entrenamiento, la model card indica unicamente que se ha aplicado la metodologia del proyecto Heretic sobre una variante "KO-Gate" del modelo base, con el fin de reducir el sesgo de rechazo de respuestas. No se especifican el volumen de datos de ajuste, la composicion del dataset, si hubo RLHF, DPO u otra tecnica de alineacion, ni hiperparametros de entrenamiento. Tampoco se detalla que es exactamente "KO-Gate" mas alla de la referencia al idioma coreano. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en coreano, segun el idioma declarado en la model card.
- Reduccion del comportamiento de rechazo respecto al modelo base, gracias a la metodologia Heretic aplicada.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (razonamiento, codigo, matematicas, tool calling, agentes) presumiblemente presentes, pero no verificadas ni documentadas en esta variante.
- Soporte de plantilla de chat y tokenizador propios, segun indica la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo sirve para estudiar como la metodologia Heretic modifica la tasa de rechazo respecto al base, comparando respuestas en el mismo conjunto de prompts.
- Evaluacion comparativa de seguridad: util para medir el equilibrio entre utilidad y seguridad en un modelo con rechazo reducido, dentro de un entorno controlado de laboratorio.
- Generacion de texto en coreano para experimentos linguisticos: permite probar la calidad del coreano en un MoE de gran tamano, aunque sin garantias de produccion.
- Analisis de robustez de filtros: estudiar como se comportan los sistemas de moderacion frente a un modelo con menor tendencia a rechazar, para calibrar politicas.
- Reproduccion de experimentos del proyecto Heretic: el repositorio permite descargar los pesos y replicar o extender los resultados del autor.
- Docencia e investigacion academica: como ejemplo de finetune sobre un MoE grande con licencia permisiva, para estudiar tecnicas de modificacion de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 113 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de gran memoria.
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB (2 unidades como minimo para bf16), H100 80 GB, o GPUs con mayor memoria; no cabe en una sola GPU consumer.
- GPU consumer: no es viable en RTX 4090 (24 GB) ni en GPUs de 48 GB sin cuantizacion agresiva, y no se publican pesos cuantizados.
- Opciones de despliegue: runtimes que soporten la arquitectura qwen4_moe (vLLM, TGI o transformers con soporte del modelo base); llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate | 56,8B totales (aprox. 3B activos) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | aprox. 35B totales (aprox. 3B activos) | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo declarado por el autor como exclusivamente de investigacion; no apto para produccion sin evaluacion propia.
- La reduccion del comportamiento de rechazo puede aumentar el riesgo de generar contenido inapropiado o danoso; requiere moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- Capacidades multilingues no confirmadas: solo el coreano esta declarado, y el comportamiento en castellano u otros idiomas es incierto.
- Sin benchmarks, sin evaluaciones de seguridad y con cero descargas: no hay evidencia publica de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor restringe el uso a investigacion; conviene revisar la compatibilidad legal antes de cualquier despliegue.
- Longitud de contexto y requisitos de memoria no documentados; el despliegue requiere planificacion manual.
- El termino "KO-Gate" no esta definido tecnicamente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Heretic: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
