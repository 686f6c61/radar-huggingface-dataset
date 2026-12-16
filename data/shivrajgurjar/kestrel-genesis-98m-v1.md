# shivrajgurjar/kestrel-genesis-98m-v1

## Resumen

Kestrel Genesis 98M v1 es un modelo de lenguaje recurrente de caracter experimental, entrenado desde cero por el usuario shivrajgurjar y publicado en Hugging Face. El nombre indica un tamano de aproximadamente 98 millones de parametros, lo que lo situa en la categoria de modelos pequenos, adecuados para experimentacion, prototipado y despliegue en hardware muy limitado. Segun la model card, esta entrenado en ingles y utiliza una arquitectura recurrente propia, no un transformer estandar.

El modelo se distribuye con un codigo de inferencia propio (`modeling_kestrel.py`) que expone una funcion `reply(directory, prompt)` basada en PyTorch, safetensors y tokenizers, con decodificacion greedy para inspeccion. El repositorio ocupa 41.8 GB, un tamano desproporcionado para 98M de parametros, lo que sugiere la presencia de checkpoints intermedios, estados de entrenamiento u otros artefactos no documentados.

Su relevancia es limitada: se trata de un lanzamiento experimental sin descargas ni likes, sin licencia declarada y con advertencias explicitas del autor sobre posibles salidas inexactas o inseguras. No dispone de benchmarks publicados ni de documentacion tecnica detallada, por lo que debe considerarse un artefacto de investigacion preliminar mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente (custom recurrent language model), no transformer |
| Parametros totales | ~98M (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo si el entrenamiento se completo) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "custom recurrent language model" entrenado desde cero. No se especifica si emplea celdas RNN clasicas, LSTM, GRU, SSM o una variante hibrida propia; tampoco se detallan capas, dimensiones ocultas ni mecanismo de atencion. La inferencia se realiza mediante la funcion `reply(directory, prompt)` definida en `modeling_kestrel.py`, que depende de PyTorch, safetensors y tokenizers, con decodificacion greedy unicamente para inspeccion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor remite a `run.json` para consultar el progreso del entrenamiento y a `shivrajgurjar/kestrel-genesis-98m-v1-data/manifest.json` para la procedencia y revisiones del dataset privado. La model card advierte de que solo un run completado incluye `model.safetensors`, lo que implica que el repositorio podria contener estados parciales.

## Capacidades

- Generacion de texto en ingles, con decodificacion greedy para inspeccion.
- Modelo experimental orientado a investigacion, no a uso general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- El autor advierte de que las salidas pueden ser inexactas o inseguras.

## Casos de uso

- Experimentacion academica con arquitecturas recurrentes: el modelo permite estudiar el comportamiento de un LM recurrente entrenado desde cero en un regimen de 98M de parametros, util para comparar frente a transformers pequenos en tareas controladas.
- Prototipado de pipelines de inferencia personalizados: la funcion `reply(directory, prompt)` sirve como base para integrar un LM minimo en scripts de PyTorch sin depender de frameworks de servido complejos.
- Pruebas de decodificacion greedy: al estar pensada para inspeccion, la decodificacion greedy permite analizar la distribucion de salidas y detectar modos de fallo en un modelo pequeno.
- Educacion y docencia: un modelo de 98M con codigo de inferencia propio es adecuado para explicar el ciclo completo de carga de pesos safetensors, tokenizacion y generacion en un aula o taller.
- Investigacion sobre provenance de datos: el manifiesto en `kestrel-genesis-98m-v1-data` permite estudiar trazabilidad de datasets privados en modelos pequenos.
- Evaluacion de riesgos en modelos no alineados: al no documentarse RLHF ni filtros de seguridad, puede usarse en estudios sobre alucinacion y salidas inseguras en modelos experimentales.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran contexto largo, dado que no hay datos que respalden esas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~98M de parametros en fp32 se estimarian en torno a 0.4 GB de pesos, mas overhead de activaciones y tokenizador; en fp16 o bf16, aproximadamente 0.2 GB. Estas cifras son estimaciones tecnicas basadas en el tamano nominal, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, segun la estimacion por tamano, aunque no hay confirmacion oficial.
- Opciones de despliegue: la model card solo documenta inferencia via `modeling_kestrel.py` con PyTorch, safetensors y tokenizers. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 41.8 GB, muy por encima de lo esperable para 98M de parametros, lo que puede afectar al almacenamiento y a la descarga aunque no a la VRAM de inferencia.

## Comparativa con modelos similares

No hay datos suficientes del modelo (contexto, licencia, benchmarks, arquitectura detallada) para establecer una comparativa rigurosa. A modo orientativo por tamano, se podria comparar con modelos de ~100M de parametros como GPT-2 small (124M, transformer, licencia MIT, contexto 1024) o SmolLM-135M (135M, transformer, licencia Apache 2.0), pero no se dispone de metricas de Kestrel Genesis para contrastar rendimiento.

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Kestrel Genesis 98M v1 | ~98M (nominal) | Recurrente custom | no disponible | no disponible | no disponible |
| GPT-2 small | 124M | Transformer | 1024 | MIT | si |
| SmolLM-135M | 135M | Transformer | 2048 | Apache 2.0 | si |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y advierte de salidas inexactas o inseguras.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion, lo que impide su adopcion en produccion.
- Solo ingles: no hay soporte multilingue documentado.
- Sin benchmarks: no existe evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Sin datos de contexto: se desconoce la longitud maxima de secuencia soportada.
- Sin alineacion documentada: no se menciona RLHF, DPO ni filtros de seguridad.
- Repositorio de 41.8 GB para un modelo nominal de 98M: posible presencia de checkpoints intermedios o artefactos no documentados; conviene revisar `run.json` antes de descargar.
- La model card indica que solo un run completado incluye `model.safetensors`, por lo que el repositorio podria no contener pesos utilizables.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.
- Decodificacion greedy unicamente documentada: no se describe soporte de sampling, beam search ni parametros de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/shivrajgurjar/kestrel-genesis-98m-v1
- Repositorio de datos y manifiesto: https://huggingface.co/shivrajgurjar/kestrel-genesis-98m-v1-data
- Manifiesto de procedencia: https://huggingface.co/shivrajgurjar/kestrel-genesis-98m-v1-data/manifest.json
- Codigo de inferencia: `modeling_kestrel.py` (incluido en el repositorio del modelo)
- Estado de entrenamiento: `run.json` (incluido en el repositorio del modelo)
