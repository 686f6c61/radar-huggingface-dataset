# zoloziak/Gemma-4-26B-A4B-it-mlx-m2pro32

## Resumen

Gemma-4-26B-A4B-it-mlx-m2pro32 es una cuantización personalizada en formato MLX del modelo google/gemma-4-26B-A4B-it, publicado por el usuario zoloziak. Se trata de una conversión de un modelo MoE (mixture of experts) de la familia Gemma 4 con nomenclatura 26B-A4B, es decir, aproximadamente 26.000 millones de parámetros totales con unos 4.000 millones activos por token segun la convencion de nombres del modelo base. El objetivo de esta variante es ejecutar el modelo en una maquina Apple con chip M2 Pro y 32 GB de memoria unificada.

La cuantizacion es de tipo mixta: cuantizacion afin de bits variables con los tensores mas sensibles (atencion, embeddings, lm_head, experto compartido y MTP si existe) en 8 bits, y las capas MLP y los expertos en 4 a 6 bits, con tamanos de grupo por tensor definidos en una receta propia (recipe-m2pro32.json). El repositorio ocupa 21,9 GB y usa la libreria mlx. Es relevante para desarrolladores que quieren evaluar un modelo MoE de la familia Gemma 4 en hardware Apple sin GPU dedicada.

La evaluacion del autor esta pendiente: no hay afirmaciones ni datos de benchmarks publicados. La licencia sigue a la del modelo base (licencia "other", correspondiente a los terminos de Gemma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun el modelo base; cuantizacion para MLX |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit mixta: 8-bit en atencion, embeddings, lm_head, experto compartido y MTP; 4-6 bit en MLP/expertos; cuantizacion afin con tamanos de grupo por tensor |
| Idiomas soportados | no disponibles |
| Licencia | other (sigue la del modelo base google/gemma-4-26B-A4B-it) |
| Formato de pesos | mlx / safetensors |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un modelo MoE de la familia Gemma 4, con 26B de parametros totales y 4B activos segun la denominacion A4B. La model card no detalla la arquitectura interna, la atencion, ni el proceso de entrenamiento o la cantidad de tokens de entrenamiento, y tampoco si hubo RLHF o DPO, asi que esos datos no estan disponibles en la informacion proporcionada.

La adaptacion de zoloziak aplica una cuantizacion afin mixta (afine quantization) en formato MLX. Los tensores considerados sensibles se mantienen en 8 bits: la atencion, los embeddings, la cabeza de salida (lm_head), el experto compartido y, si existe, el modulo MTP (multi-token prediction). Las capas MLP y los expertos restantes se cuantizan a 4-6 bits con tamanos de grupo especificos por tensor. La receta completa se publica en recipe-m2pro32.json. El repo tiene 21,9 GB y la libreria de uso indicada es mlx/MLX.

## Capacidades

- Generacion de texto y respuestas conversacionales, al ser una variante instruct (sufijo -it).
- Razonamiento y resolucion de tareas complejas derivadas del modelo base.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no hay benchmarks publicados que la cuantifiquen.
- Capacidades multilingues: no disponibles; los idiomas no estan listados en la informacion proporcionada.
- Tool calling / function calling y agentes: no disponibles; no se confirma su soporte en la informacion del repo.
- Capacidad de vision: no disponible (la model card menciona mlx-vlm como opcion de ejecucion, pero no especifica si el modelo base incluye vision).
- Modulo MTP (multi-token prediction) si esta presente en el modelo base, segun la receta de cuantizacion.

## Casos de uso

- Inferencia local en portatil Apple con 32 GB: permite ejecutar un modelo MoE de 26B totales en un M2 Pro con memoria unificada mediante MLX y mlx-lm, sin GPU externa ni servidor.
- Prototipado de aplicaciones conversacionales en local: el modelo es instruct y permite probar prompts y flujos de chat directamente con mlx-lm antes de llevarlos a produccion.
- Generacion de codigo en entorno de escritorio: util para asistentes de programacion integrados en el flujo de trabajo del desarrollador, aunque el rendimiento no esta medido ni publicado.
- Evaluacion y experimentacion con cuantizacion mixta: la receta recipe-m2pro32.json sirve como referencia para reproducir o personalizar esquemas mixtos (8-bit/4-6 bit) en futuras cuantizaciones MLX.
- Trabajo sobre privacidad de datos: al ejecutarse en local, evita enviar contenido sensible a APIs externas; adecuado para documentos y prompts internos.
- Comparacion frente al modelo base en tareas de razonamiento: permite medir la perdida de calidad introducida por la cuantizacion mixta frente al original en 8-bit o en precision completa (la evaluacion del autor esta pendiente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que la evaluacion esta pendiente y no aporta cifras comparativas.

## Requisitos de hardware

- Memoria necesaria: el repo ocupa 21,9 GB, lo que da una cota inferior de memoria unificada para cargar los pesos. Con el overhead de ejecucion, encaja en 32 GB de memoria unificada, objetivo declarado (M2 Pro de 32 GB).
- GPU recomendadas: Apple M2 Pro 32 GB (objetivo principal); otros Apple Silicon con al menos 32 GB unificados son candidatos razonables, aunque no estan garantizados.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon de 32 GB o mas; no se confirma compatibilidad con GPUs NVIDIA/AMD porque el formato es MLX, no GGUF ni CUDA.
- Opciones de despliegue: mlx-lm y mlx-vlm (indicados por el autor). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-mlx-m2pro32 | 26B totales / 4B activos | no disponible | other (base) | MLX / safetensors | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B / 4B activos | no disponible | other | safetensors | Hugging Face |
| TheBloke/Llama-2-7B-GGUF | 7B | 4096 | Llama 2 | GGUF | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma familia y cuantizacion en la informacion proporcionada. La comparativa se limita a la referencia del modelo base, que es el antecesor directo de esta cuantizacion.

## Limitaciones y advertencias

- Sin evaluacion: no hay datos de calidad, perdida por cuantizacion ni rendimiento; el autor indica que la evaluacion esta pendiente.
- Contexto no disponible: no se especifica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Formato propietario de Apple: solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a GGUF sin reconversion.
- Licencia "other": consultar los terminos de Gemma antes de uso comercial; la cuantizacion hereda las restricciones del modelo base.
- Riesgo de alucinacion: como cualquier LLM, no existe un control especifico en esta cuantizacion; la cuantizacion a 4-6 bits en partes del modelo puede incrementar errores frente al modelo en precision completa.
- No se han documentado sesgos; al ser una variante heredada del base, sus sesgos y limitaciones coincidiran con los del modelo original.
- El autor es un usuario individual, no el equipo de Google; la calidad de la receta y su reproducibilidad no estan avaladas por un proceso oficial.

## Enlaces

- https://huggingface.co/zoloziak/Gemma-4-26B-A4B-it-mlx-m2pro32
- https://huggingface.co/google/gemma-4-26B-A4B-it
- recipe-m2pro32.json (dentro del repositorio de Hugging Face del autor)
