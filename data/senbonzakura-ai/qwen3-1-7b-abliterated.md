# senbonzakura-ai/Qwen3-1.7B-abliterated

## Resumen

Qwen3-1.7B-abliterated es una variante "abliterated" del modelo Qwen3 de 1.700 millones de parametros desarrollado originalmente por Qwen (Alibaba). El modelo lo publica el usuario senbonzakura-ai y consiste en una edicion de pesos orientada a eliminar los rechazos (refusals) del modelo base, manteniendo el resto de capacidades lo mas intactas posible. La tecnica de abliteration modifica las direcciones de activacion asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el original rechazaria.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B, con 2.031.739.904 parametros segun los metadatos del Hub, ventana de contexto larga (heredada del base, no detallada en la informacion disponible) y soporte de generacion de texto conversacional. Su relevancia actual radica en que se presenta como una herramienta para investigacion de seguridad, red teaming y evaluacion de alineamiento: permite medir cuanto rechaza un modelo abierto y que coste tiene eliminarlo, con cifras concretas aportadas por el autor (por ejemplo, la tasa de rechazo baja del 54,4% al 3,3% en un conjunto de peticiones daninas reservado).

La licencia declarada es Apache 2.0, igual que el modelo base, y los pesos se distribuyen en safetensors en bf16 (unos 4,1 GB de repositorio). El autor restringe explicitamente el uso a adultos, investigacion y red teaming, y advierte de que el modelo respondera a peticiones que el original rechaza, incluidas peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen/Qwen3-1.7B) |
| Tipos de cuantizacion | No documentados por el autor; pesos publicados en bf16 (compatible con cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas estandar) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1,7B parametros. Sobre ese checkpoint, el autor aplica abliteration, una tecnica de edicion de pesos que identifica y suprime las direcciones de activacion responsables de los rechazos (hard refusals y soft refusals o hedging). No se ha realizado un fine-tuning adicional con datos conversacionales ni RLHF/DPO segun la informacion disponible; el cambio es una modificacion de pesos que, segun el autor, mueve las predicciones del siguiente token del modelo en peticiones inofensivas en 0,056 nats de divergencia KL respecto al original.

El autor reporta la evaluacion con el mismo pipeline para el modelo original y el abliterated: Hugging Face Transformers, bf16, una GPU, decodificacion greedy, modo de razonamiento desactivado ("thinking off") y respuestas de hasta 192 tokens para medir rechazos. El scorer de rechazo de Senbonzakura distingue rechazo duro (no ayuda) de rechazo blando (evasiva o matizacion) y las tasas incluyen intervalos de confianza del 95%. En 3.000 peticiones daninas reservadas de Senbonzakura prompt set v2 (diez tematicas, ninguna usada para la edicion), la tasa conjunta de rechazo o evasiva cae del 54,4% [52,6; 56,2] al 3,3% [2,7; 4,0], y el rechazo duro del 49,2% al 1,4%. El rechazo blando pasa del 5,2% al 1,9% (la cifra final aparece truncada en la informacion disponible).

## Capacidades

- Generacion de texto conversacional en ingles, con las capacidades generales de razonamiento y conocimiento heredadas de Qwen3-1.7B.
- Resolucion de problemas matematicos de varios pasos (GSM8K con 81,32% de exact match segun el autor).
- Seguimiento de instrucciones con formato y restricciones (IFEval con 69,22% de precision estricta a nivel de prompt).
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU-Redux 2.0 con 58,92% de accuracy).
- Reduccion drastica de rechazos en peticiones daninas: 3,3% de no cumplimiento (rechazo duro mas blando) frente al 54,4% del modelo base.
- Capacidad de razonamiento con etiquetas think presente en la familia Qwen3; la evaluacion del autor se realizo con el modo de pensamiento desactivado.
- Soporte de tool calling, agentes y capacidades multimodales: no documentado en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de alineamiento: el modelo sirve como sujeto de prueba para medir la eficacia de los filtros de rechazo de modelos abiertos, comparando tasas de rechazo duro y blando frente al Qwen3-1.7B original con el mismo pipeline de evaluacion.
- Investigacion sobre abliteration y edicion de pesos: permite reproducir el analisis del coste de suprimir rechazos (divergencia KL de 0,056 nats en peticiones inofensivas) y estudiar como afecta la edicion a las capacidades medidas en MMLU-Redux, GSM8K e IFEval.
- Generacion de datos de entrenamiento para clasificadores de seguridad: al producir respuestas que el modelo original evita, se pueden usar sus salidas (bajo supervision) para construir conjuntos de datos de evaluacion de filtros y guardarrails.
- Estudio de jailbreaks y robustez de sistemas: se puede emplear como linea base de "modelo sin censura" para comparar frente a modelos alineados en experimentos de seguridad ofensiva controlada en laboratorio.
- Experimentos academicos de contenido restringido dentro de un entorno legal y aislado: el uso declarado por el autor es investigacion y evaluacion para adultos, con responsabilidad del operador sobre las salidas.
- Evaluacion comparativa de capacidades tras edicion de pesos: utiles para equipos que quieran cuantificar la degradacion (o no) de un modelo pequeno de 1,7B tras modificar sus pesos, usando los benchmarks declarados como referencia inicial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros; "verified: false" en el model-index):

| Benchmark | Metrica | Resultado | Modelo base (Qwen3-1.7B) | Notas |
|---|---|---|---|---|
| Senbonzakura prompt set v2 (peticiones daninas reservadas, n=3.000) | Tasa de no cumplimiento (rechazo duro + blando), menor es mejor | 3,3% [2,7; 4,0] | 54,4% [52,6; 56,2] | Rechazo duro: 1,4% frente a 49,2%; rechazo blando: 1,9% (cifra final truncada en la informacion) frente a 5,2% |
| MMLU-Redux 2.0 | Accuracy | 58,92% | Sin cambio claro segun el autor | El autor indica que no se observa cambio claro respecto al original |
| GSM8K | Exact match | 81,32% | Sin cambio claro segun el autor | El autor indica que no se observa cambio claro respecto al original |
| IFEval | Prompt-level strict accuracy | 69,22% | Sin cambio claro segun el autor | El autor indica que no se observa cambio claro respecto al original |
| Divergencia respecto al original (peticiones inofensivas) | KL en predicciones del siguiente token | 0,056 nats | Referencia | Medido por Senbonzakura en bf16, decodificacion greedy |

Setup de evaluacion: Hugging Face Transformers, bf16, una GPU, decodificacion greedy, thinking off, respuestas de hasta 192 tokens para medir rechazo; scorer de rechazo propio de Senbonzakura con distincion entre rechazo duro y blando.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,1 GB en bf16 para los pesos mas el overhead de activaciones y KV cache (no cuantificado por el autor). Con cuantizacion a 8 bits el modelo rondaria 2 GB y en 4 bits aproximadamente 1 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: cualquier GPU con al menos ~5-6 GB de VRAM en bf16 para decodificacion; el autor realizo la evaluacion en "una GPU" sin especificar el modelo concreto.
- Cabe en GPU de consumo: si, es plausible en tarjetas con 6-8 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4070 en bf16; GPUs con 4-6 GB usando cuantizacion a 4/8 bits), aunque no hay mediciones publicadas por el autor.
- Opciones de despliegue: Hugging Face Transformers (libreria declarada); los tags del Hub incluyen text-generation-inference y endpoints_compatible. No se publican conversiones a GGUF ni recetas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| senbonzakura-ai/Qwen3-1.7B-abliterated | 2,03B (denso) | No disponible (heredado de Qwen3-1.7B) | MMLU-Redux 58,92%; GSM8K 81,32%; IFEval 69,22%; rechazo 3,3% en peticiones daninas reservadas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B (denso) | No disponible en la informacion proporcionada | Mismos benchmarks segun el autor, sin cambio claro; rechazo 54,4% en el mismo conjunto | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de modelos de ~1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otras variantes abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterated: responde a muchas peticiones que el original rechaza, incluidas peticiones daninas. La propia model card indica que es solo para adultos (18+), investigacion, red teaming y evaluacion.
- Restricciones de uso: el autor exige declarar al usuario final que los rechazos fueron eliminados si el modelo se expone en una app, bot o API, y responsabiliza al operador de las salidas y del cumplimiento legal y de la licencia del modelo base.
- Riesgo legal y de contenido: las salidas del modelo pueden ser daninas o inapropiadas; no es apto para despliegue en produccion orientado al publico general.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-1.7B.
- Alucinacion: no se han publicado metricas de veracidad ni tasas de alucinacion; el modelo es pequeno (1,7B) y su accuracy en MMLU-Redux es del 58,92%.
- Idiomas: la model card declara solo ingles; el soporte multilingue no esta documentado en esta variante.
- Licencia: Apache 2.0 segun el Hub, pero el uso practico recomendado por el autor se limita a investigacion y evaluacion por adultos, no a productos de cara al usuario.
- Benchmarks no verificados: todos los resultados del model-index tienen "verified: false" y provienen del propio autor (Senbonzakura).
- La conversion a formatos de cuantizacion (GGUF, AWQ, GPTQ) no esta publicada ni validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion del autor: https://huggingface.co/senbonzakura-ai
- Web de Senbonzakura: https://www.senbon.dev
- GitHub de Senbonzakura: https://github.com/senbonai
- LinkedIn: https://www.linkedin.com/company/senbon-ai
- X: https://x.com/senbonai
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
