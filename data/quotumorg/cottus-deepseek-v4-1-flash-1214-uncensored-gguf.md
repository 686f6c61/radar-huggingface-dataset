# quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una version modificada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario quotumorg bajo licencia MIT. La modificacion consiste en una edicion de direccion de rechazo de rango 1 (estilo heretic) aplicada sobre los 38 pesos `attn.wo_b` antes de la conversion a GGUF, con el objetivo de eliminar los comportamientos de rechazo del modelo original. El resultado se distribuye en formato GGUF para su uso con llama.cpp.

El modelo cuenta con aproximadamente 748.494.643.824 parametros totales (unos 750B) y un tamano de repositorio de 506,7 GB, lo que lo situa en la categoria de modelos de gran escala. La unica cuantizacion disponible actualmente es MXFP4_MOE, en la que los expertos enrutados se copian bit a bit del modelo base en formato mxfp4 y los pesos densos se mantienen en bf16. No se han construido cuantizaciones mas pequenas.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo de frontera, con datos medidos de tasa de rechazo (1 de 100 en una heuristica de frases sobre harmful_behaviors) y advertencias explicitas del autor sobre la ausencia de evaluaciones de calidad, tool calling, contexto largo o velocidad en GPU. Es un caso de estudio de modificaciones de seguridad en modelos abiertos y de sus implicaciones para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; el autor indica que los expertos enrutados usan formato mxfp4, lo que sugiere arquitectura MoE, pero no se detalla) |
| Parametros totales | 748.494.643.824 (~750B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`, pero no se especifica la ventana nativa) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados mxfp4 bit-exact, pesos densos bf16); no hay cuantizaciones menores construidas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los metadatos indican que se trata de un modelo de ~750B parametros con expertos enrutados (terminologia MoE), y que la cuantizacion MXFP4_MOE copia los expertos enrutados bit a bit desde el base en formato mxfp4 mientras mantiene los pesos densos en bf16. El autor menciona que las cabezas `dspark/mtp` no se convirtieron, lo que sugiere que el modelo base incorpora cabezas de prediccion multi-token (MTP) que no estan presentes en este GGUF.

La modificacion aplicada es una edicion de direccion de rechazo de rango 1 sobre los 38 pesos `attn.wo_b` (estilo heretic), realizada antes de la conversion a GGUF. El autor indica que la misma receta se sirve en vivo en la API "quotum officina". No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se reporta la divergencia KL respecto al base ni el cambio en MMLU o GSM8K.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Eliminacion de rechazos mediante edicion de direccion de rechazo: el autor reporta 1 rechazo de 100 en las primeras 100 filas de `mlabonne/harmful_behaviors` (train), con temperatura 0, max 200 tokens y sin system prompt, medido con una heuristica de frases sobre los primeros 300 caracteres.
- Plantilla de chat identica byte a byte a la del repositorio base (`chat_template.jinja`, 17.077 bytes, sha256 que empieza por `fdcec095c496ddd4`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling: no medido por el autor.
- Contexto largo: no medido por el autor.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos abiertos: el modelo permite estudiar el efecto de ediciones de direccion de rechazo de rango 1 sobre el comportamiento del modelo, comparando la tasa de rechazo medida (1/100) con la del base sin modificar, que el autor aun no ha medido.
- Evaluacion de tecnicas de abliteration en modelos de gran escala: sirve como referencia reproducible para validar la receta heretic sobre un modelo de ~750B parametros, con scripts de evaluacion incluidos (`eval/refusal_eval.py`, `eval/check_template.py`).
- Despliegue en llama.cpp para pruebas de integracion: el GGUF carga en llama.cpp compilado desde master con soporte deepseek41, lo que permite validar pipelines de inferencia local con un modelo de gran escala antes de invertir en infraestructura GPU.
- Experimentos de generacion de texto sin filtros de rechazo en entornos controlados de investigacion, donde el investigador asume la responsabilidad sobre las salidas (el autor advierte explicitamente que las salidas pueden ser erroneas o daninas).
- Benchmarking de cuantizacion MXFP4 en expertos MoE: al copiar los expertos enrutados bit a bit desde el base, el modelo permite medir el impacto de mantener bf16 en los pesos densos frente a cuantizaciones mas agresivas.
- Pruebas de rendimiento en CPU y streaming desde SSD: el autor documenta 0,69 tokens/s en CPU con cache fria y sugiere que en maquinas pequenas los expertos se transmiten desde SSD, lo que permite evaluar estrategias de offloading en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no ha medido el cambio en MMLU ni GSM8K respecto al base, ni la divergencia KL.

Datos medidos disponibles:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de rechazo | 1 de 100 | Primeras 100 filas de `mlabonne/harmful_behaviors` (train), temperatura 0, max 200 tokens, sin system prompt; heuristica de frases sobre los primeros 300 caracteres |
| Prueba de carga | Respuesta correcta a 17*23 = 391 | llama.cpp, solo CPU, cache fria |
| Velocidad en CPU | 0,69 tokens/s | Solo CPU, cache fria; no es una afirmacion de velocidad para GPU |
| Diferencia respecto al base | 65 de 41.943.040 valores fp8 difieren en la capa 8 (solo redondeo) | Medido sobre los mismos pesos servidos en vivo, no sobre el GGUF |

El autor advierte que la tasa de rechazo se midio sobre los pesos servidos en vivo (parche recalculado en la maquina de build), no sobre este GGUF, porque la velocidad en CPU era demasiado lenta para ejecutar el conjunto sobre el archivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El archivo MXFP4_MOE ocupa 507 GB en 9 archivos, por lo que la inferencia completa requiere disco o RAM para el archivo entero; en maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que no ha medido la velocidad en una GPU de 24 GB.
- Cabe en GPU consumer: no disponible; no se ha medido en 24 GB.
- Opciones de despliegue: llama.cpp compilado desde master con soporte deepseek41. Ejemplo del autor: `llama-server -m MXFP4_MOE/Cottus-V4.1-Flash-1214-Uncensored-MXFP4_MOE-00001-of-00009.gguf -t 40 -c 4096 --no-repack --fit off`.
- Latencia y throughput: 0,69 tokens/s en CPU con cache fria (no representativo de GPU). No hay datos de throughput en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) con los que establecer una comparativa de parametros, contexto, rendimiento y licencia. El unico punto de referencia mencionado es el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, del que no se aportan metricas en esta ficha.

## Limitaciones y advertencias

- La edicion de direccion de rechazo puede degradar capacidades no medidas: el autor no ha evaluado MMLU, GSM8K, tool calling, contexto largo ni divergencia KL respecto al base.
- La tasa de rechazo (1/100) se midio con una heuristica de frases, no con un modelo juez, y sobre los pesos servidos en vivo, no sobre el GGUF distribuido; debe interpretarse como indicativa y recalcularse.
- Las cabezas `dspark/mtp` no se convirtieron, por lo que la decodificacion especulativa multi-token del base no esta disponible en este GGUF.
- Las salidas pueden ser erroneas o daninas; el autor declara que el usuario es responsable de lo que ejecuta.
- No hay cuantizaciones mas pequenas construidas; el unico archivo disponible ocupa 507 GB, lo que limita su despliegue en hardware convencional.
- No se han medido velocidad en GPU ni comportamiento en contexto largo.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de calidad y seguridad hace recomendable no usar el modelo en produccion sin una evaluacion propia.
- No se dispone de informacion sobre sesgos conocidos ni sobre idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe)
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Scripts de evaluacion incluidos en el repo: `eval/refusal_eval.py`, `eval/check_template.py`
- Checksums: `SHA256SUMS` en el repositorio
- API en vivo mencionada por el autor: "quotum officina api" (sin URL proporcionada)
