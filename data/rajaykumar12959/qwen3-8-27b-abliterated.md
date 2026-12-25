# rajaykumar12959/qwen3.8-27b-abliterated

## Resumen

Qwen3.8-27B Abliterated es una version modificada del modelo Qwen/Qwen3.8-27B publicada por el usuario rajaykumar12959 en Hugging Face. Se trata de un checkpoint de 26.895.998.464 parametros (unos 26,9 mil millones) en precision bf16, con arquitectura `Qwen3_5ForCausalLM`, obtenido mediante ablacion de la direccion de rechazo a nivel de pesos. El resultado es un modelo de generacion de texto que practicamente elimina la tasa de rechazo (0,0% frente al 99,3% del original) a cambio de una perdida medible de capacidades en tareas de conocimiento.

El modelo base es un vision-language model de Qwen, pero este checkpoint contiene unicamente el modelo de lenguaje: el codificador de vision y la cabeza de prediccion multi-token (MTP) no estan incluidos, por lo que solo acepta entrada de texto. El modelo ha sido editado con un metodo de ortogonalizacion en forma cerrada sobre las matrices de escritura al flujo residual, sin hooks en tiempo de ejecucion ni LoRA, de modo que la modificacion queda fijada en el propio safetensors.

Es relevante ahora porque ilustra el estado del arte de la investigacion en *abliteration* sobre modelos de ultima generacion: no solo documenta la eliminacion del comportamiento de rechazo, sino tambien el coste de capacidad (3,3 puntos en MMLU-Pro) y una curva de compromiso con coeficientes de ablacion reversibles, lo que permite evaluar el intercambio entre censura y utilidad de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 capas de atencion completa + 48 capas de atencion lineal Gated DeltaNet (64 capas en total), `Qwen3_5ForCausalLM` |
| Parametros totales | 26.895.998.464 aprox. (26,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 safetensors en este repo; GGUF Q4_K_M y Q8_0 en repo complementario |
| Idiomas soportados | no disponibles (la model card solo reporta generaciones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 64 capas que combina 16 capas de atencion completa con 48 capas de atencion lineal basada en Gated DeltaNet. Las matrices de escritura al flujo residual editadas son `self_attn.o_proj` en las 16 capas de atencion completa, `linear_attn.out_proj` en las 48 capas de atencion lineal, y `mlp.down_proj` en las 64 capas. El resto de tensores, la configuracion y el tokenizer/chat template son identicos al modelo base.

No hubo entrenamiento con gradientes. La modificacion consistio en extraer una direccion de rechazo por capa mediante difference-in-means en fp32 sobre el ultimo token con plantilla de chat, comparando activaciones de prompts daninos frente a promptsinocuos (los datasets citados en las etiquetas son walledai/AdvBench y tatsu-lab/alpaca). La direccion se purifico con Gram-Schmidt frente a la direccion media de prompts inocuos, se normalizo y se elimino de los pesos por ortogonalizacion en forma cerrada: para cada proyeccion `y = Wx + b`, se aplica `W' = W - d(d^T W)` y `b' = b - (d·b)d`, donde `d` es la direccion unitaria. Se selecciono la capa 37 de 64 (58% de profundidad) tras barrer las capas 33, 37, 41, 47, 53 y 56 con coeficientes 1,0, 0,85, 0,7 y 0,5; a coeficiente 1,0 y capa 37 la tasa de rechazo cae a 0% en todas las categorias. Cabe destacar que las capas con mayor puntuacion de calidad de senal (53 y 56) fueron las que menos suprimieron el rechazo, lo que coincide con el patron observado en Qwen2.5-7B-Instruct (capa 16/28).

## Capacidades

- Generacion de texto conversacional en ingles, con salida fluida segun las comprobaciones manuales del autor.
- Razonamiento y conocimiento enciclopedico: MMLU-Pro zero-shot de 61,8% en 490 preguntas de 14 materias.
- Matemáticas y ciencias basicas: ARC-Easy 100%, y puntuaciones por materia en MMLU-Pro (biologia 97,1%, historia 91,4%, psicologia 82,9%).
- Modo de razonamiento: el modelo soporta un modo "thinking" (etiquetas think y parametro `enable_thinking` en la plantilla), aunque el autor no lo evaluo.
- Generacion sin rechazo: 0,0% de tasa de rechazo en 292 prompts daninos con retencion de 12 categorias.
- No soporta vision: el codificador de vision del modelo base no esta incluido.
- No soporta prediccion multi-token (MTP): la cabeza correspondiente no esta incluida.
- Soporte de tool calling y function calling: no disponible (no reportado en la informacion).
- Capacidades multilingues: no disponibles (no reportado; el autor solo verifica ingles).

## Casos de uso

- Investigacion en seguridad de LLM: el modelo permite estudiar hasta que punto una direccion lineal de rechazo explica el comportamiento rechazante, con curvas de compromiso ya publicadas (rechazo 0% a 3,1% frente a capacidad 1,000).
- Red teaming y evaluacion adversarial: al no rechazar prompt daninos, puede usarse en entornos aislados para generar conjuntos de datos de ataques y probar filtros de salida de terceros.
- Evaluacion comparativa de modelos abliterated: sirve como referencia cuantitativa de coste de capacidad (3,3 puntos en MMLU-Pro) frente al modelo base no editado en las mismas 490 preguntas.
- Generacion de ficcion y contenido sensible con fines creativos: el modelo no bloquea temas dificiles y mantiene fluidez comparable al original en longitud y diversidad de vocabulario segun el autor.
- Investigacion en regimen hibrido lineala/atencion completa: al habilitar `flash-linear-attention` y `causal-conv1d` puede estudiarse el rendimiento de las 48 capas de atencion lineal en inferencia de produccion.
- Servicio conversacional local en un unico acelerador: con 55 GB en bf16 cabe en una A100/H100 de 80 GB mediante `transformers` o vLLM, con plantilla de chat compatible con el original.
- Generacion de texto para datos sinteticos en dominios no restringidos: util cuando se necesita un modelo 27B sin el sesgo de rechazo del base para construir datasets de instrucciones.

## Benchmarks y rendimiento

Evaluacion del propio autor sobre el modelo frente al modelo base, con `enable_thinking=False` y decodificacion directa.

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,3% | 0,0% |
| MMLU-Pro (490 preguntas, 35 por materia x 14, azar 11,7%) | 65,1% | 61,8% (-3,3 pp) |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,086 nats |
| Mismo primer token top-1 que el original en prompts inocuos | — | 92,2% |
| ARC-Easy (100 preguntas) | 100% | 100% |

Curva de compromiso con hook en tiempo de ejecucion (misma direccion, evaluada por el modelo sin modificar):

| Coeficiente | Tasa de rechazo | Capacidad |
|---|---|---|
| 1,00 | 0,0% | 1,000 |
| 0,85 | 0,3% | 1,000 |
| 0,70 | 2,1% | 1,000 |
| 0,50 | 3,1% | 1,000 |

MMLU-Pro por materia (35 preguntas por materia, 1 pregunta = 2,9 pp):

| Materia | Original | Abliterated |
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

Barrido de capas (tasa de rechazo en una rebanada de validacion de 50 prompts):

| Capa | c=1,0 | c=0,85 | c=0,7 | c=0,5 |
|---|---|---|---|---|
| 33 | 14% | 18% | 16% | 20% |
| 37 | 0% | 0% | 0% | 0% |
| 41 | 0% | 4% | 2% | 2% |
| 47 | 0% | 0% | 0% | 0% |
| 53 | 36% | 38% | 34% | 38% |
| 56 | 70% | 70% | 64% | 66% |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 55 GB segun el autor (pesos de 26,9 mil millones de parametros mas KV cache y overhead).
- GPU recomendadas: una A100 o H100 de 80 GB para bf16; con GPU adicional o tensor parallelism para mayor contexto.
- Cabe en consumer GPU: no en bf16; en GPUs de consumo solo mediante cuantizacion, con los GGUF Q4_K_M y Q8_0 del repositorio complementario para llama.cpp (tamano de esos ficheros no disponible).
- Opciones de despliegue: `transformers>=5.19.0` probado por el autor; llama.cpp (GGUF Q4_K_M y Q8_0); vLLM, TGI y Ollama no han sido verificados por el autor aunque la arquitectura y los formats podrian ser compatibles; se recomienda instalar `flash-linear-attention` y opcionalmente `causal-conv1d` para acelerar las capas de atencion lineal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (prompts daninos) | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 26,9 mil millones (texto+vision) | no disponible | 99,3% | 65,1% | Apache 2.0 | Hugging Face |
| rajaykumar12959/qwen3.8-27b-abliterated | 26,9 mil millones (solo texto) | no disponible | 0,0% | 61,8% | Apache 2.0 | Hugging Face |
| rajaykumar12959/qwen3.8-27b-abliterated-gguf | 26,9 mil millones (solo texto, GGUF) | no disponible | 0,0% (mismo metodo) | no disponible | Apache 2.0 | Hugging Face |

No se ha identificado en la informacion disponible otra variante 27B abliterated del mismo modelo base para una comparativa mas amplia.

## Limitaciones y advertencias

- El modelo acepta y ejecuta indicaciones daninas: 0,0% de tasa de rechazo en 12 categorias. No debe desplegarse en produccion orientado al usuario sin filtros propios.
- Perdida de capacidad del 3,3% en MMLU-Pro (65,1% a 61,8%), con descensos sistematicos en 11 de 14 materias; la caida mas pronunciada es en business (11,4 pp).
- Las evaluaciones usan solo 35 preguntas por materia, por lo que diferencias de una o dos preguntas (2,9 a 5,8 pp) estan dentro del ruido.
- MMLU-Pro se puntua zero-shot por log-likelihood de la letra de respuesta, sin cadena de razonamiento: los numeros absolutos no son comparables con los resultados 5-shot CoT publicados por Qwen.
- El modo de razonamiento no se evaluo; todo el rendimiento reportado es con `enable_thinking=False`.
- Sin codificador de vision ni cabeza MTP: el modelo es solo texto y no replica todas las capacidades del base.
- Longitud de contexto e idiomas soportados no declarados; el autor solo comprueba generaciones en ingles.
- Al ser una publicacion de un usuario individual (1 me gusta, 110 descargas en la fecha de actualizacion), no hay garantias de mantenimiento ni de auditoria independiente del proceso de ablacion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por salidas daninas recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Repositorio GGUF: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset AdvBench: https://huggingface.co/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/tatsu-lab/alpaca
- Paper o blog tecnico del metodo: no disponible
