# Tonic/halo-kernel-w-sft-fast-merged

## Resumen

halo-kernel-w-sft-fast-merged es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competicion White Circle Halo Competition (pista ft-hf). Se trata de un modelo de generacion de texto de 4.022 millones de parametros que incorpora un adaptador LoRA entrenado sobre trayectorias verificadas de escritura de kernels (dataset Tonic/halo-kernel-traj-v2), fusionado directamente en los pesos base. El resultado es un artefacto completo listo para inferencia con transformers.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y su ventana de contexto, pero su especializacion es muy concreta: la generacion y asistencia en tareas de escritura de kernels (codigo de bajo nivel para GPU/aceleradores). No se trata de un modelo de proposito general mejorado, sino de una variante orientada a una competicion especifica con metricas de evaluacion acotadas (perplejidad y un examen tipo MMLU sobre el conjunto halo).

Es relevante ahora por dos motivos: primero, porque demuestra un flujo de trabajo reproducible de ajuste fino con LoRA sobre un modelo base abierto y su fusion posterior; segundo, porque sus resultados publicados en la model card muestran una degradacion en la tarea de QA (MMLU) respecto al ancestro, lo que lo convierte en un caso interesante para estudiar el coste del ajuste fino especializado. La licencia Apache 2.0 facilita su reutilizacion, aunque su rendimiento medido aconseja precaucion en usos generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se entreno un adaptador LoRA (identificado como Tonic/halo-kernel-w-sft-fast, subcarpeta checkpoint-596) utilizando el framework Halo y el dataset Tonic/halo-kernel-traj-v2, compuesto por trayectorias verificadas de escritura de kernels. Posteriormente, el adaptador se fusiono en los pesos base mediante el script competition/daytona_materialize.py (merge) ejecutado en Daytona, dando lugar a este artefacto completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion tecnica destacable es el propio pipeline de ajuste fino con LoRA sobre trayectorias verificadas y su fusion limpia en el modelo base, un patron reproducible para especializacion de modelos abiertos. No se mencionan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Escritura y asistencia en la generacion de kernels (codigo de bajo nivel para aceleradores), que es la especializacion principal del ajuste fino.
- Razonamiento y codigo general, en la medida en que el modelo base los conserva tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en escritura de kernels para GPU: el modelo puede generar y completar fragmentos de codigo de bajo nivel (por ejemplo, kernels CUDA o similares) a partir de descripciones, aprovechando su entrenamiento sobre trayectorias verificadas de escritura de kernels.
- Prototipado rapido en entornos de investigacion de compiladores: util para generar esqueletos de kernels que luego se validan y optimizan manualmente, reduciendo el tiempo inicial de desarrollo.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de sugerencia de codigo en repositorios de codigo de bajo nivel, siempre con revision humana dado el riesgo de alucinacion.
- Educacion y formacion tecnica: sirve como herramienta de explicacion y generacion de ejemplos de kernels para materiales docentes sobre programacion de aceleradores.
- Experimentacion con ajuste fino especializado: como artefacto de referencia para estudiar el efecto de LoRA sobre un modelo base abierto y comparar la degradacion en tareas generales (ver benchmarks).
- Evaluacion comparativa en competiciones: util como linea base en la pista ft-hf de la White Circle Halo Competition para medir perplejidad y QA frente a otros participantes.
- Chat conversacional de proposito general: aunque posible, no es recomendable por la degradacion observada en QA respecto al ancestro.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de la competicion, medidos sobre las ejecuciones de esta submission:

| Metrica | Producido | Ancestro (Qwen3-4B-Instruct-2507) | Diferencia |
|---|---|---|---|
| Perplejidad (head-to-head) | 1,1079 | 1,1079 | ratio 1,0000 |
| MMLU QA (halo exam_qa, n=300) | 0,3230 (acc) | 0,4130 (acc) | -0,0900 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a la evaluacion interna de la competicion y no deben interpretarse como rendimiento general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.022 millones de parametros en precision completa (fp16/bf16) se requieren aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 4-5 GB y en 4 bits los 2,5-3 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con contexto largo; RTX 4090 o RTX 3090 para inferencia en fp16 en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, o 16 GB o mas en fp16 (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-fast-merged | 4.022 M | no disponible | MMLU QA 0,3230 (halo) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (ancestro) | ~4.000 M | no disponible | MMLU QA 0,4130 (halo) | Apache 2.0 | Hugging Face |
| Alternativas de 4B especializadas en codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. El ancestro supera a este ajuste en la metrica de QA publicada, mientras que la perplejidad es identica.

## Limitaciones y advertencias

- Degradacion en tareas generales: el MMLU QA cae de 0,4130 a 0,3230 (delta -0,0900) respecto al modelo base, lo que indica perdida de capacidad en conocimiento general tras el ajuste fino.
- Especializacion estrecha: el ajuste esta orientado a escritura de kernels; su uso como modelo conversacional general no esta respaldado por los datos publicados.
- Riesgo de alucinacion: como todo modelo de generacion de codigo, puede producir kernels sintacticamente plausibles pero incorrectos o no compilables; requiere validacion automatica y revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- Caveat para produccion: el modelo fue creado para una competicion con fecha de corte (10 de diciembre de 2026); su mantenimiento y soporte no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-fast-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA de origen: https://huggingface.co/Tonic/halo-kernel-w-sft-fast
- Dataset de trayectorias: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de la competicion (repo de demo): https://huggingface.co/Tonic/halo-demo-v1
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la busqueda web proporcionada.
