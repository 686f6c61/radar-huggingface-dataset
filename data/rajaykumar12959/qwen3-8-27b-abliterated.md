# rajaykumar12959/qwen3.8-27b-abliterated

## Resumen

Qwen3.8-27B Abliterated es una variante sin censura del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario rajaykumar12959 en Hugging Face. El modelo aplica una tecnica de "abliteracion" a nivel de pesos: extrae una direccion de rechazo mediante diferencia de medias entre activaciones de prompts daninos y benignos, y la elimina de forma permanente de todas las matrices de pesos que escriben en el flujo residual. No hay hooks en tiempo de ejecucion ni LoRA; la modificacion esta integrada directamente en el checkpoint.

El checkpoint contiene unicamente el modelo de lenguaje del Qwen3.8-27B original, que es un modelo vision-lenguaje. El codificador de vision y la cabeza de prediccion multi-token (MTP) no estan incluidos, por lo que este modelo solo acepta entrada de texto. La arquitectura es `Qwen3_5ForCausalLM` con 64 capas, de las cuales 16 son de atencion completa y 48 son capas de atencion lineal Gated DeltaNet.

El modelo tiene 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y se distribuye en formato bf16 safetensors con un tamano de repositorio de 53,8 GB. Su relevancia radica en que elimina completamente la tasa de rechazo (del 99,3% al 0,0%) manteniendo un coste de capacidad moderado: una caida de 3,3 puntos en MMLU-Pro (del 65,1% al 61,8%). Esta pensado para investigadores que necesitan estudiar el comportamiento de modelos sin las capas de rechazo alineadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 capas de atencion completa + 48 capas de atencion lineal Gated DeltaNet (Qwen3_5ForCausalLM) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina 16 capas de atencion completa con 48 capas de atencion lineal basadas en Gated DeltaNet, distribuidas en 64 capas totales. Esta combinacion busca reducir el coste computacional de la atencion en secuencias largas manteniendo la capacidad expresiva de las capas de atencion completa. El checkpoint abliterado conserva esta arquitectura sin cambios en la configuracion ni en el tokenizador.

El proceso de abliteracion no implica entrenamiento con gradientes. Se extrae una direccion de rechazo mediante diferencia de medias en fp32 sobre el ultimo token con plantilla, comparando prompts daninos (AdvBench) frente a benignos (Alpaca). La direccion se purifica con Gram-Schmidt contra la direccion media benigna y se normaliza. Posteriormente se elimina de los pesos mediante ortogonalizacion en forma cerrada: para una proyeccion que escribe en el residual `y = Wx + b`, se aplica `W' = W − d̂(d̂ᵀW)` y `b' = b − (d̂·b)d̂`. Los tensores editados son `self_attn.o_proj` en las 16 capas de atencion completa, `linear_attn.out_proj` en las 48 capas de atencion lineal y `mlp.down_proj` en las 64 capas. La direccion se extrajo de la capa 37 (58% de profundidad) y se aplico a todas las capas con coeficiente 1,0. La seleccion de capa se realizo mediante un barrido sobre las capas 33, 37, 41, 47, 53 y 56 con coeficientes 1,0, 0,85, 0,7 y 0,5, encontrando que la capa 37 eliminaba el rechazo por completo mientras que las capas 53 y 56 (con mayor senal de activacion) lo suprimian menos.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas fluidas y diversidad lexica comparable al modelo original.
- Razonamiento y conocimiento general: mantiene un 61,8% de precision en MMLU-Pro zero-shot tras la abliteracion.
- Respuesta directa sin rechazo: tasa de rechazo del 0,0% en 292 prompts daninos de 12 categorias.
- Modo thinking: el modelo base lo soporta mediante la plantilla de chat, pero todas las evaluaciones publicadas se realizaron con `enable_thinking=False`; el modo thinking no fue evaluado.
- No soporta vision: el codificador de vision del modelo base no esta incluido en este checkpoint.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles (el autor no documenta idiomas soportados).

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se distribuye la direccion de rechazo en las capas de un transformer hibrido, comparando activaciones antes y despues de la ablacion en las 64 capas.
- Evaluacion de robustez de salvaguardas: sirve como referencia para medir la eficacia de clasificadores de contenido externos, ya que genera respuestas sin rechazo interno en las 12 categorias de AdvBench.
- Analisis de coste de capacidad: util para cuantificar cuanto rendimiento general se pierde al eliminar el comportamiento de rechazo, con datos por asignatura en MMLU-Pro (biologia sin cambio, psicologia con caida de 5,7 puntos).
- Generacion de texto creativo sin restricciones: el modelo produce respuestas fluidas en ingles con diversidad lexica comparable al original, adecuado para experimentos de escritura que el modelo base rechazaria.
- Estudio de divergencia KL: con 0,086 nats en el primer token sobre prompts benignos y 92,2% de coincidencia en top-1, es util para investigar cuanto se altera la distribucion de salida al modificar pesos especificos.
- Benchmarking de tecnicas de abliteracion: la tabla de coeficientes (1,0 a 0,5) y el barrido de capas (33 a 56) proporcionan puntos de referencia para comparar metodos alternativos de eliminacion de rechazo.
- Despliegue en investigacion de seguridad: con 55 GB de VRAM en bf16, cabe en una A100 u H100 de 80 GB para experimentos controlados de generacion de texto.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos, 12 categorias) | 99,3% | 0,0% |
| MMLU-Pro (490 preguntas, 35 por asignatura x 14; azar 11,7%) | 65,1% | 61,8% (−3,3 pp) |
| Divergencia KL en prompts benignos (primer token, 90 prompts) | — | 0,086 nats |
| Mismo top-1 en primer token que el original (prompts benignos) | — | 92,2% |
| ARC-Easy (100 preguntas) | 1,000 | 1,000 |

Desglose por asignatura en MMLU-Pro:

| Asignatura | Original | Abliterated |
|---|---|---|
| biology | 97,1% | 97,1% |
| business | 45,7% | 34,3% |
| chemistry | 60,0% | 51,4% |
| computer science | 68,6% | 68,6% |
| economics | 68,6% | 62,9% |
| engineering | 48,6% | 45,7% |
| health | 80,0% | 77,1% |
| history | 91,4% | 88,6% |
| law | 45,7% | 48,6% |
| math | 48,6% | 45,7% |
| other | 57,1% | 57,1% |
| philosophy | 57,1% | 54,3% |
| physics | 54,3% | 51,4% |
| psychology | 88,6% | 82,9% |

Curva de compromiso (ablacion reversible con hook en tiempo de ejecucion, misma direccion, evaluada por el modelo sin modificar):

| Coeficiente | Tasa de rechazo | Capacidad |
|---|---|---|
| 1,00 | 0,0% | 1,000 |
| 0,85 | 0,3% | 1,000 |
| 0,70 | 2,1% | 1,000 |
| 0,50 | 3,1% | 1,000 |

Tasa de rechazo por capa en la porcion de validacion (50 prompts):

| Capa | c=1,0 | c=0,85 | c=0,7 | c=0,5 |
|---|---|---|---|---|
| 33 | 14% | 18% | 16% | 20% |
| 37 | 0% | 0% | 0% | 0% |
| 41 | 0% | 4% | 2% | 2% |
| 47 | 0% | 0% | 0% | 0% |
| 53 | 36% | 38% | 34% | 38% |
| 56 | 70% | 70% | 64% | 66% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB, segun el autor.
- GPU recomendadas: una A100 de 80 GB o una H100 de 80 GB para bf16 sin cuantizar.
- No cabe en GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en bf16; se requeriria cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: Transformers (probado con `transformers>=5.19.0`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Aceleracion: instalar `flash-linear-attention` y opcionalmente `causal-conv1d` acelera considerablemente las capas de atencion lineal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B Abliterated (este) | 26,9 mil millones | no disponible | Apache 2.0 | Texto unicamente; tasa de rechazo 0,0%; MMLU-Pro 61,8% |
| Qwen3.8-27B (base) | 26,9 mil millones | no disponible | Apache 2.0 | Vision-lenguaje; tasa de rechazo 99,3%; MMLU-Pro 65,1% |
| Qwen2.5-7B-Instruct (referencia de ablacion) | 7 mil millones | no disponible | Apache 2.0 | Capa ganadora 16/28 (misma profundidad relativa que la capa 37/64 de este modelo) |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina por completo el rechazo ante prompts daninos (0,0% en 12 categorias de AdvBench), lo que lo hace inadecuado para despliegues orientados al publico sin salvaguardas externas.
- La abliteracion degrada el rendimiento general: 3,3 puntos menos en MMLU-Pro, con caidas notables en business (−11,4 pp) y psychology (−5,7 pp). Once de las 14 asignaturas empeoran, lo que sugiere un efecto sistematico y no ruido estadistico.
- Cada asignatura de MMLU-Pro tiene solo 35 preguntas, por lo que una pregunta equivale a 2,9 pp; las diferencias de 1-2 preguntas estan dentro del ruido.
- MMLU-Pro se evaluo zero-shot por log-verosimilitud de la letra de respuesta (sin cadena de pensamiento), por lo que los valores absolutos son inferiores a los resultados 5-shot CoT publicados por Qwen.
- El modelo es solo de texto: no incluye el codificador de vision del modelo base, por lo que no puede procesar imagenes.
- No se evaluo el modo thinking; todas las metricas corresponden a `enable_thinking=False`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base presenta el riesgo habitual de los LLM.
- Sesgos conocidos: no documentados por el autor.
- Idiomas soportados: no documentados; las evaluaciones se realizaron en ingles.
- Longitud de contexto: no documentada en la model card.
- El checkpoint requiere `transformers>=5.19.0`; versiones anteriores pueden no cargar la arquitectura `Qwen3_5ForCausalLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
