# Tonic/halo-ws-f-materialized-gemma4e2b

## Resumen

`Tonic/halo-ws-f-materialized-gemma4e2b` es un checkpoint experimental de la familia Gemma-4 E2B, publicado por el usuario Tonic dentro de la coleccion EuskalQuant y de la pista "ft-hf weight-space" de la competicion Halo. No es un modelo entrenado desde cero: es el resultado de materializar bits de pesos generados por un adaptador LoRA "weight-bit-writer" (denominado F) sobre el modelo base `google/gemma-4-E2B-it`. El objetivo declarado es demostrar que el metodo de escritura en espacio de pesos transfiere a una segunda familia de modelos, mas alla de la familia original en la que se valido.

El repositorio contiene un checkpoint completo en `safetensors` de aproximadamente 10,25 GB, con 5.123.178.051 parametros segun los metadatos del Hub, y pipeline `image-text-to-text`, lo que indica que conserva la capacidad multimodal del modelo base. La licencia declarada es Apache-2.0.

Su relevancia es metodologica mas que de producto: sirve como evidencia reproducible de que un adaptador entrenado para emitir bloques de pesos puede regenerar un checkpoint funcional con perplejidad practicamente identica al ancestro (ratio 1,0001) y una mejora marginal en MMLU (+0,010 sobre 0,387 en una evaluacion de 300 preguntas). No esta pensado como modelo de produccion, sino como artefacto de investigacion en compresion y generacion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma-4; el modelo base es `google/gemma-4-E2B-it`) |
| Parametros totales | 5.123.178.051 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 10,3 GB; fichero de pesos 10,247 GB) |

Nota: el campo "modelo base" del Hub apunta a `Qwen/Qwen3-4B-Instruct-2507`, mientras que la model card describe el materializado como derivado de `google/gemma-4-E2B-it`. Es una discrepancia de metadatos que conviene verificar antes de reutilizar el checkpoint.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (numero de capas, tipo de atencion, dimensiones, vocabulario ni contexto). Lo unico documentado es el procedimiento de generacion del checkpoint: se entrenaron dos adaptadores LoRA sobre el modelo base mediante SFT con trayectorias generadas en el marco Halo. El adaptador W (kernel-writer) se entreno para emitir kernels CUDA a partir de un prompt y se evaluo sobre un conjunto reservado de kernels. El adaptador F (weight-bit-writer) se entreno con prompts que combinan coordenadas de bloque y estadisticas para emitir los bits crudos de un bloque de pesos; segun el autor, el modo "stats-prompt" mantiene los bits bien formados con una tasa de parseo cercana al 100 %. Los bloques emitidos se parsean y se materializan en un checkpoint completo.

El checkpoint publicado corresponde al adaptador F de `Tonic/halo-ws-f-sft-gemma4e2b` materializado sobre `google/gemma-4-E2B-it`. No se informa del numero de tokens de entrenamiento, la composicion del dataset, ni de si hubo RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El codigo del pipeline esta en el repositorio `Josephrp/halo-1`, rama `submission`, con los scripts `competition/daytona_multimodel.py`, `daytona_fullgen.py`, `daytona_materialize.py` y `daytona_eval_h2h.py`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruct (`gemma-4-E2B-it`).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado en el Hub.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Soporte de carga con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, segun el ejemplo de la model card.
- Capacidad de razonamiento y codigo: no documentada de forma especifica para este checkpoint; se desconoce si conserva integramente las capacidades del ancestro.
- Tool calling, function calling y uso como agente: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Investigacion en generacion de pesos: el checkpoint sirve para reproducir el experimento de materializacion de bits con el adaptador F y comparar el resultado frente al ancestro `google/gemma-4-E2B-it` con el mismo harness de evaluacion.
- Validacion de transferencia entre familias: permite comprobar si un escritor de pesos entrenado en una familia produce checkpoints funcionales en otra, midiendo perplejidad y MMLU con semillas fijas.
- Estudio de compresion de modelos: al mantener el mismo tamano de fichero (10,247 GB) y una perplejidad casi identica (ratio 1,0001), es un punto de referencia para evaluar tecnicas de regeneracion de pesos frente a cuantizacion clasica.
- Reproduccion de benchmarks: los JSON de evaluacion publicados en `Tonic/halo-demo-v1` permiten replicar la comparativa head-to-head y auditar el delta de MMLU (+0,010 sobre n=300).
- Base para experimentos de materializacion propia: la model card indica que se puede generar una variante propia con el mismo escritor usando el Space `Tonic/euskalquant`.
- Evaluacion de pipelines multimodales: al conservar el pipeline `image-text-to-text`, puede usarse en pruebas de integracion de sistemas imagen-texto, siempre que se valide antes que las capacidades del ancestro no se han degradado.
- Docencia y divulgacion: como ejemplo practico de LoRA orientado a la emision de bits de pesos en lugar de a la prediccion de tokens.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la comparativa head-to-head frente al ancestro `google/gemma-4-E2B-it`, con el mismo harness y el mismo conjunto de semillas:

| Metrica | Materializado (este repo) | Modelo origen | Delta |
|---|---|---|---|
| Tamano del fichero de pesos | 10,247 GB | 10,247 GB | identico |
| Perplejidad | 1,2870 | 1,2869 | ratio 1,0001 |
| MMLU val QA (n=300) | 0,397 | 0,387 | +0,010 |

No se han publicado resultados de MMLU completo, HumanEval, GSM8K ni de otras tareas en la informacion disponible. Los JSON de evaluacion estan en el dataset `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.123.178.051 parametros en precision completa (16 bits) el peso ronda los 10,25 GB, por lo que se necesita al menos ese espacio mas margen para activaciones y cache KV; en cuantizacion de 8 bits serian aproximadamente 5,1 GB y en 4 bits unos 2,6 GB, aunque no se publican ficheros cuantizados.
- GPU recomendadas: no disponible. Por tamano, el checkpoint en 16 bits cabe en GPUs de 16 GB o mas (por ejemplo, RTX 4090, A10G, L4 de 24 GB) y en A100/H100 sin problema; en GPUs de 8-12 GB solo cabria con cuantizacion, que no esta publicada.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores en precision completa; en 8-12 GB requeriria cuantizacion no disponible en el repo.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo de la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al no haber GGUF no es directamente desplegable en llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-ws-f-materialized-gemma4e2b` (este) | 5.123.178.051 | no disponible | PPL 1,2870; MMLU val QA 0,397 (n=300) | Apache-2.0 | Hugging Face, 378 descargas |
| `google/gemma-4-E2B-it` (ancestro) | no disponible en la informacion | no disponible | PPL 1,2869; MMLU val QA 0,387 (n=300) | no disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base declarado en metadatos del Hub) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria (mismo tamano o misma tarea de generacion de pesos).

## Limitaciones y advertencias

- Es un artefacto de investigacion de una competicion (Halo, pista ft-hf weight-space), no un modelo afinado para uso en produccion.
- Discrepancia de metadatos: el campo "modelo base" del Hub indica `Qwen/Qwen3-4B-Instruct-2507`, mientras que la model card describe el materializado como derivado de `google/gemma-4-E2B-it`. Hay que resolverla antes de confiar en el linaje del checkpoint.
- La evaluacion publicada es muy limitada: MMLU con n=300 y perplejidad; no hay datos de HumanEval, GSM8K, tareas multimodales ni evaluaciones de seguridad.
- El delta de MMLU (+0,010 sobre n=300) es pequeno y no se reporta intervalo de confianza ni significancia estadistica.
- No se documentan idiomas soportados; el campo de idiomas del Hub esta vacio, por lo que no se puede asumir cobertura multilingue.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- No se documenta la longitud de contexto, dato critico para aplicaciones de contexto largo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo conversacional derivado de un base instruct, cabe esperar el comportamiento tipico de un modelo de su escala, pero no hay mediciones.
- La licencia Apache-2.0 se declara en el Hub, pero conviene verificar que es compatible con la licencia del modelo base `google/gemma-4-E2B-it` antes de un uso comercial.
- El ejemplo de la model card usa `AutoModelForCausalLM`, aunque el pipeline declarado es `image-text-to-text`; puede requerir clases especificas para el procesador multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4e2b
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Codigo del pipeline Halo: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Adaptador escritor F (LoRA): https://huggingface.co/Tonic/halo-ws-f-sft-gemma4e2b
- Grafica de perplejidad: https://huggingface.co/datasets/Tonic/halo-demo-v1/resolve/main/charts/ppl_comparison.png
- Grafica de delta MMLU: https://huggingface.co/datasets/Tonic/halo-demo-v1/resolve/main/charts/mmlu_delta.png
- Grafica de tamano: https://huggingface.co/datasets/Tonic/halo-demo-v1/resolve/main/charts/size_comparison.png
