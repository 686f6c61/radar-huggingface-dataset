# psychometrics-ai/seedling-124m-llama-deep-seed2015

## Resumen
seedling-124m-llama-deep-seed2015 es un modelo de generacion de texto de la serie Seedling, desarrollado por psychometrics-ai y publicado en Hugging Face bajo licencia MIT. Por su nomenclatura (124m, llama), se trata presumiblemente de un transformer de tipo Llama con unos 124 millones de parametros, orientado a generacion de texto en ingles. La model card indica que el entrenamiento esta en curso y que se completara cuando finalice, por lo que la informacion tecnica disponible es minima y el modelo debe considerarse un checkpoint intermedio de investigacion.

El modelo se distribuye con la libreria transformers y la etiqueta de pipeline text-generation, lo que permite cargarlo con las utilidades estandar de Hugging Face. Su relevancia actual es limitada: no hay benchmarks publicados, descargas ni likes, y el repositorio ocupa 13,0 GB, un tamano desproporcionado para 124 millones de parametros que sugiere que contiene artefactos adicionales (checkpoints, optimizador o datos) y no solo pesos finales.

Dada la ausencia de datos de entrenamiento, arquitectura detallada y evaluacion, esta ficha recoge unicamente lo disponible y marca explicitamente como no disponible el resto de campos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Llama (inferida de la nomenclatura; no confirmada en la model card) |
| Parametros totales | ~124 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria transformers; probablemente safetensors o pytorch, sin confirmar) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura. El nombre "llama" sugiere una implementacion de tipo Llama (decoder-only, atencion causal, RoPE probablemente), pero no hay confirmacion del numero de capas, dimensiones, cabezas ni vocabulario. El sufijo "deep-seed2015" sugiere que es una variante de una suite de experimentos con semillas aleatorias, sin mas detalle publico.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO o alguna tecnica de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica indicacion es que el entrenamiento sigue en curso.

## Capacidades
- Generacion de texto basica en ingles (etiqueta text-generation).
- Compatibilidad con transformers y endpoints_compatible, lo que permite servirlo con la libreria estandar.
- Razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision o audio: no disponible o no documentado.
- Modo de pensamiento (etiquetas think): no documentado.
- Cualquier capacidad adicional: no disponible.

## Casos de uso
- Prototipado de pipelines de generacion de texto: sirve como modelo ligero de 124M para validar integraciones con transformers antes de escalar a modelos mayores.
- Investigacion en entrenamiento de transformers pequenos: al ser un checkpoint intermedio, puede usarse para estudiar dinamica de entrenamiento o ablar comparativas con otras semillas de la suite.
- Pruebas de despliegue en entornos con recursos limitados: con 124M de parametros cabe en CPU y en GPUs de consumo, por lo que es util para ensayar servicios de inferencia sin coste de GPU grande.
- Experimentos de fine-tuning academico: el tamano reducido y la licencia MIT facilitan ajustar el modelo en tareas especificas de investigacion.
- Base para comparativas de semillas: el nombre "seed2015" invita a comparar variantes de la misma suite bajo distintas semillas.
- Generacion de datos sinteticos de baja exigencia: si el training se completa, podria usarse para producir texto auxiliar en ingles en tareas de clasificacion o etiquetado.
- No se recomienda para uso en produccion orientado a usuarios finales debido a la falta de evaluacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: en torno a 500 MB para 124M de parametros; en fp16/bf16, aproximadamente 250 MB; en int8, unos 125 MB (estimacion basada en el tamano nominal, no confirmada).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente, como RTX 3060, RTX 4090 o incluso integradas modernas; tambien es viable en CPU.
- GPUs de datacenter (A100, H100): sobredimensionadas para este modelo.
- Opciones de despliegue: transformers, vLLM (con soporte para Llama), llama.cpp y Ollama si existiera conversion a GGUF; TGI posible con adaptacion. No se confirma ninguna conversion publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento para comparar, pero por tamano y categoria se pueden citar alternativas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-llama-deep-seed2015 | ~124M | no disponible | MIT | Hugging Face, training en curso |
| GPT-2 small | 124M | 1024 tokens | MIT | Ampliamente disponible |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Disponible |
| Qwen2.5-0.5B | 0.5B | 32K tokens | Apache 2.0 | Disponible |

La comparativa de rendimiento no esta disponible porque el modelo no publica benchmarks.

## Limitaciones y advertencias
- Entrenamiento en curso: el modelo puede estar incompleto o tener pesos parciales.
- Sin benchmarks ni evaluacion publica: no hay evidencia de calidad.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y sesgos: no evaluado.
- Longitud de contexto desconocida, lo que limita su uso en tareas de contexto largo.
- Tamano del repo de 13,0 GB para 124M de parametros: posiblemente incluye checkpoints intermedios, estados del optimizador o datos; conviene revisar los archivos antes de descargar.
- Licencia MIT: permisiva para uso comercial, pero el estado experimental del modelo desaconseja su uso en produccion sin validacion previa.
- No hay garantia de soporte ni mantenimiento por parte del autor.

## Enlaces
- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
