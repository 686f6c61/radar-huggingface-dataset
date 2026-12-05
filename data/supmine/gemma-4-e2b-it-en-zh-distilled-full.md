# supmine/gemma-4-e2b-it-en-zh-distilled-full

## Resumen

El modelo `supmine/gemma-4-e2b-it-en-zh-distilled-full` es un checkpoint publicado en Hugging Face por el usuario supmine, derivado presumiblemente de la familia Gemma 4 de Google (la nomenclatura "e2b" sugiere una variante de eficiencia de 2 mil millones de parametros activos, aunque el dato no esta confirmado en la informacion disponible). Se distribuye en formato safetensors con un total de 5.123.178.051 parametros reales medidos en los tensores, lo que indica que se trata de un modelo compacto orientado a despliegue eficiente.

El nombre del repositorio indica un proceso de destilacion ("distilled") sobre un modelo instruct ("it") con foco en los idiomas ingles y chino ("en-zh"), y el sufijo "full" sugiere que se publican los pesos completos en lugar de adaptadores. Es relevante porque representa un ejemplo de la tendencia de destilacion y ajuste fino de modelos abiertos de Google para idiomas no ingleses, aunque la documentacion publica es practicamente inexistente.

La informacion disponible es muy limitada: no hay model card, no se especifican licencia, idiomas, pipeline ni datos de entrenamiento. El repositorio tiene un tamano de 46,7 GB, lo que es coherente con pesos en precision completa (bf16 o fp32) para un modelo de aproximadamente 5.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4", presumiblemente transformer decoder-only de la familia Gemma 4) |
| Parametros totales | 5.123.178.051 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el nombre sugiere ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 46,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la informacion proporcionada. La etiqueta `gemma4` y la nomenclatura del repositorio apuntan a un modelo derivado de la familia Gemma 4 de Google, con arquitectura transformer decoder-only, pero no se confirma en la documentacion disponible. El numero de parametros medido en los tensores (5.123.178.051) indica un modelo de aproximadamente 5.000 millones de parametros, no de 2.000 millones como podria sugerir el sufijo "e2b"; esta discrepancia no se puede resolver con los datos disponibles.

Respecto al entrenamiento, el nombre indica un proceso de destilacion ("distilled") y un ajuste instruct ("it") orientado a ingles y chino ("en-zh"). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modo de razonamiento explicito.

## Capacidades

- Generacion de texto e instrucciones: el sufijo "it" sugiere un modelo ajustado para seguir instrucciones, aunque no hay evaluacion publica que lo confirme.
- Multilinguee limitado: el nombre indica soporte de ingles y chino; no se confirman otros idiomas.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio o modo de pensamiento explicito: no disponible.

## Casos de uso

Dado que no se dispone de model card ni evaluaciones, los casos de uso son inferencias razonables a partir del nombre y del tamano del modelo, no recomendaciones validadas:

- Experimentacion en investigacion sobre destilacion: el checkpoint permite estudiar como se comporta un modelo Gemma destilado en ingles y chino frente al modelo base, util para trabajos academicos sobre compresion de modelos.
- Prototipado de asistentes conversacionales bilingues ingles-chino: con aproximadamente 5.000 millones de parametros, el modelo puede ejecutarse en una sola GPU y servir como base para demos de chat en entornos controlados.
- Ajuste fino posterior (fine-tuning): al publicarse pesos completos en safetensors, es adecuado como punto de partida para LoRA o QLoRA sobre dominios especificos.
- Evaluacion comparativa de modelos destilados: util para medir degradacion de calidad respecto al modelo original en tareas de comprension y generacion.
- Despliegue en entornos con recursos limitados: el tamano compacto permite inferencia en GPUs de consumo con cuantizacion, aunque no se publican versiones GGUF ni cuantizadas.
- Generacion de texto en pipelines de investigacion: para tareas de anotacion, resumen o parafrasis en ingles y chino dentro de entornos experimentales.

No se recomienda su uso en produccion sin una evaluacion previa, dada la ausencia de documentacion y de datos de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-11 GB solo para pesos (5.123 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones teoricas, no verificadas).
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para secuencias moderadas.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y potencialmente en RTX 4080/4070 Ti Super con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: al publicarse solo safetensors, seria necesario convertirlo a GGUF para llama.cpp u Ollama, o cargarlo con vLLM, TGI o transformers. No se proporcionan configuraciones validadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos alternativos citados son referencias de la misma categoria (tamano compacto, multilinguee), no necesariamente equivalentes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| supmine/gemma-4-e2b-it-en-zh-distilled-full | 5.123 M | no disponible | no disponible | Hugging Face (1 descarga) |
| Gemma 2 2B IT (Google) | 2.614 M | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5 3B Instruct | 3.086 M | 32.768 tokens | Apache 2.0 (mayoria de variantes) | Hugging Face |
| Llama 3.2 3B Instruct | 3.212 M | 131.072 tokens | Llama 3.2 Community License | Hugging Face |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks del modelo evaluado.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos o uso previsto.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; ademas, al derivar presumiblemente de Gemma, podrian aplicar los terminos de Google, lo que requiere verificacion legal.
- Riesgo de alucinacion: sin evaluaciones, no se puede estimar la fiabilidad factual; los modelos destilados suelen degradar capacidades respecto al original.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden identificar sesgos de genero, etnia o idioma.
- Cobertura idiomatica incierta: solo se sugiere ingles y chino; el rendimiento en castellano no esta verificado.
- Repositorio practicamente sin uso (1 descarga, 0 likes): no hay evidencia de la comunidad sobre su calidad o estabilidad.
- Fecha de creacion futura (2026-12-04): el metadato indica una fecha posterior a la actual, lo que sugiere posible error de publicacion o manipulacion; conviene tratarlo con cautela.
- No se publican versiones cuantizadas ni configuraciones de despliegue validadas.

## Enlaces

- Hugging Face: https://huggingface.co/supmine/gemma-4-e2b-it-en-zh-distilled-full
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
