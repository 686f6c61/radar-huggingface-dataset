# tdtai2005/qwen3-4b_curriculum_learning

## Resumen

tdtai2005/qwen3-4b_curriculum_learning es un fine-tuning de Qwen3-4B (base `unsloth/Qwen3-4B`) entrenado mediante un plan de "curriculum learning" denominado Baby Step. Segun la model card, el adaptador de la etapa 4 se ha fusionado con los pesos base, y el repositorio distribuye tres carpetas independientes con el modelo completo en BF16, FP8 dinamico y NVFP4.

El modelo esta orientado a tareas de quimica: la evaluacion publicada en la model card se realiza sobre un conjunto de test de la etapa 3 del propio curriculum, midiendo JSON valido, coincidencia exacta y coincidencia de ecuaciones directas. El autor incluye etiquetas de `curriculum-learning`, `chemistry`, `vllm` y `llm-compressor`, lo que indica un flujo de trabajo con vLLM para inferencia y llm-compressor para cuantizacion.

Es relevante ahora por su enfoque poco habitual: en lugar de publicar un unico checkpoint, ofrece tres formatos cuantizados con metricas comparativas sobre una tarea concreta de quimica, lo que permite evaluar el coste de precision de FP8 y NVFP4 frente a BF16 en un caso real. La ficha se redacta con la informacion disponible, ya que el autor no publica detalles de entrenamiento, dataset ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-4B (hereda la arquitectura del modelo base `unsloth/Qwen3-4B`); detalles arquitectonicos no disponibles en la informacion proporcionada |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no especificada para el fine-tuning; depende del modelo base) |
| Tipos de cuantizacion | BF16, FP8 dinamico, NVFP4 (llm-compressor, `lm_head` sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (carpetas `bf16/`, `fp8/`, `nvfp4/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por stages de tipologia curriculum learning sobre `unsloth/Qwen3-4B`. El autor indica que la etapa 4 del curriculum (adapter de la etapa 4) se ha fusionado con los pesos BF16 del modelo base. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el metodo de optimizacion ni si hubo RLHF o DPO.

La cuantizacion se realizo con llm-compressor. En FP8 dinamico la cuantizacion cubre todos los modulos excepto `lm_head`; en NVFP4 la calibracion se realizo con 256 muestras del conjunto de entrenamiento, y `lm_head` tampoco se cuantiza. El repositorio ocupa 15.3 GB, coherente con la inclusion de tres formatos completos junto a los archivos base.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3-4B.
- Resolucion de tareas especificas de quimica, segun la evaluacion publicada por el autor.
- Produccion de JSON valido en las tareas evaluadas (hasta 193/200 en BF16).
- Generacion de ecuaciones directas (105/200 coincidencias en BF16).
- Compatible con decodificacion por vLLM; el autor documenta servicio con `vllm serve`.
- Capacidades de tool calling, agentes, multilingues, vision, audio o thinking mode: no disponibles en la informacion proporcionada para este fine-tuning.

## Casos de uso

- Extraccion estructurada de informacion quimica: el modelo puede recibir un enunciado o descripcion y devolver un JSON con entidades y valores, ya que el autor mide tasa de JSON valido (193/200 en BF16) en su conjunto de test.
- Resolucion de ecuaciones quimicas: para tareas de balanceo o calculo estequiometrico, el modelo genera ecuaciones directas (105/200 de coincidencia exacta en BF16); adecuado en pipelines educativos o de verificacion.
- Despliegue en GPU con vLLM: la carpeta `fp8/` puede servirse con `vllm serve`, lo que facilita integrar el modelo en un microservicio de inferencia como paso previo a automatizaciones de laboratorio o laboratorio educativo.
- Evaluacion comparativa de cuantizacion: al publicar BF16, FP8 y NVFP4 con metricas en la misma tarea, sirve como referencia interna para decidir que formato usar segun tolerancia a fallos (FP8 degrada ligeramente el exact match; NVFP4 lo degrada notablemente).
- Prototipado de curriculums de entrenamiento: el repositorio documenta una etapa concreta del curriculum Baby Step, util para equipos que buscan reproducir o analizar el efecto de un entrenamiento con curriculo en un dominio disciplinar.
- Filtrado y limpieza de respuestas para datasets de quimica: al medir JSON valido y exact match, se puede usar el modelo como generador candidato para crear pares pregunta-respuesta que luego se validan con scripts de exact match.
- Investigacion academica en dominios cientificos: dado que el modelo base es abierto y el fine-tuning es ligero (4B), cabe en una GPU consumer o de servidor de gama media, lo que lo hace adecuado para prototipos en entornos academicos con presupuestos limitados.

## Benchmarks y rendimiento

Evaluacion del autor: 200 muestras del conjunto de test de la etapa 3, temperatura 0, vLLM 0.34.0 sobre una RTX PRO 6000, medicion offline.

| Formato | JSON valido (de 200) | Exact match | Direct equations match |
|---|---|---|---|
| BF16 | 193 | 11 | 105 |
| FP8 | 191 | 12 | 100 |
| NVFP4 | 176 | 8 | 65 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de la tabla son internos del autor y corresponden a una tarea propia de quimica, no a benchmark publico.

## Requisitos de hardware

- VRAM estimada: entorno a 8-9 GB en BF16 para pesos (4B x 2 bytes), aproximadamente 4-5 GB en FP8 y en torno a 2,5-3,5 GB en NVFP4; el consumo real depende de la longitud de contexto y del batch.
- GPU recomendadas: el autor evalua con una RTX PRO 6000 (Blackwell). En la practica, el formato BF16 cabe en GPU de gama consumer con 16 GB o mas (RTX 4080/4090, RTX 5080) y en A100 40 GB / H100 80 GB sin problema.
- Caben en consumer GPU: si, BF16 cabe en 16 GB y los cuantizados FP8/NVFP4 en 8 GB; NVFP4 requiere soporte de hardware Blackwell para su maxima eficiencia.
- Opciones de despliegue: vLLM (`vllm serve ./model/fp8`) es el flujo documentado por el autor. No se indica compatibilidad con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor solo indica temperatura 0 y vLLM 0.34.0 sobre RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tdtai2005/qwen3-4b_curriculum_learning | 4B | No disponible | BF16, FP8, NVFP4 | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | BF16 (base) | Apache 2.0 en el repositorio original (no verificado en esta fuente) | Hugging Face |
| unsloth/Qwen3-4B | 4B | No disponible en esta ficha | BF16 | Hereda la del modelo base | Hugging Face |

Este modelo es un derivado directo de `unsloth/Qwen3-4B`; cualquier comparacion con otros modelos de 4B no puede apoyarse en benchmarks publicos, porque el autor solo reporta metricas de una tarea interna de quimica. Otros modelos comparables de tamano similar no resultan identificables con la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no disponibles; el fine-tuning se restringe a un dominio (quimica) y las metricas no permiten inferir comportamiento fuera de ese dominio.
- Riesgo de alucinacion: alto en tareas abiertas, ya que el modelo se evalua solo sobre un conjunto de test propio y el exact match en ecuaciones es de 11/200 en BF16, lo que indica que la mayoria de las respuestas no coinciden exactamente con la referencia.
- Limitaciones de contexto e idioma: no disponibles; el autor no publica idiomas soportados ni configuracion de ventana de contexto para el fine-tuning.
- Licencia: no disponible; el repositorio no declara licencia en la informacion proporcionada, lo que impide asumir permisos de uso comercial y obliga a verificar con el autor o con el modelo base.
- Cuantizacion: NVFP4 degrada notablemente la precision en la tarea medida (JSON valido 176/200, equations match 65/200, frente a 193 y 105 en BF16). Para produccion se recomienda BF16 o FP8.
- Uso en produccion: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia (2026-12-24) y no incluye model card detallada ni guia de fallos; se trata de un artefacto de investigacion reciente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tdtai2005/qwen3-4b_curriculum_learning
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
- Modelo original Qwen3-4B (referencia del base): https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de vLLM (herramienta de servicio citada): https://github.com/vllm-project/vllm
- Herramienta de cuantizacion llm-compressor (etiqueta del modelo): https://github.com/vllm-project/llm-compressor
