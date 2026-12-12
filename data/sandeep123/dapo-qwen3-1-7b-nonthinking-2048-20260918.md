# sandeep123/dapo-qwen3-1.7b-nonthinking-2048-20260918

## Resumen

DAPO-Qwen3-1.7B-nonthinking-2048-20260918 es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante aprendizaje por refuerzo (RL) orientado a tareas matemáticas, empleando el algoritmo DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization) implementado sobre la librería verl de volcengine. El adaptador se entrenó en modo "nonthinking" explícito, es decir, con `enable_thinking=False` en el tokenizador, lo que desactiva el modo de razonamiento extendido nativo de Qwen3.

El objetivo declarado por el autor es una comparación controlada frente a otros experimentos (denominados STRIDE) sobre el mismo conjunto de 2048 preguntas, con semilla fija 42 y ocho respuestas generadas por pregunta. El adaptador tiene rango LoRA 16 y alpha 32, se aplica sobre las proyecciones q/k/v/o y gate/up/down, y se entrenó con un presupuesto de 128 actualizaciones del optimizador. El autor advierte explícitamente que no se trata de una reproducción exacta del paper de DAPO ni del recetario original, y que no formula ninguna afirmación de rendimiento.

El interés de esta ficha es fundamentalmente metodológico: documenta con gran detalle la receta de RL, las ecuaciones implementadas y el sistema de checkpoints verificables. No obstante, el modelo no presenta descargas ni likes, no declara licencia ni idiomas, y no publica resultados de benchmarks, por lo que su utilidad práctica en producción es limitada y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre transformer Qwen3-1.7B; targets q/k/v/o y gate/up/down |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-1.7B tiene 1,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens durante el entrenamiento (contexto del base Qwen3-1.7B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT), con tokenizer y manifiestos SHA256 |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-1.7B (revision fijada: 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Tamano del repo | 13,2 GB |
| Checkpoint seleccionado | checkpoint-000128 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros. El ajuste se realiza con LoRA de rango 16 y alpha 32, con dropout 0, aplicado a las proyecciones de atencion q/k/v/o y a las proyecciones de la MLP gate/up/down. El entrenamiento utiliza DAPO con clipping asimetrico (clip_low 0,2, clip_high 0,28), limites de ratio entre 0,8 y 1,28, dual_clip 10,0, filtrado dinamico y relleno de grupos con correccion mixta (solo se aceptan grupos con 0 < suma de aciertos < tamano de grupo), perdida normalizada globalmente por tokens reales y una recompensa de sobrelongitud suave (soft_cache_fraction 0,2).

La recompensa combina una senal de correccion (`2 * raw_answer_correct - 1`) con una penalizacion de longitud calculada como `min(0, (presupuesto_real - cache_tokens - response_tokens) / cache_tokens)`. La ventaja se normaliza por grupo: `(reward - group_mean) / (sample_std + 1e-6)`. A diferencia del paper original de DAPO, que usa KL 0,0, este experimento aplica un coeficiente KL de 0,01 contra el modelo base congelado inicial. Se realizan 128 actualizaciones del optimizador, con LR 2e-5, warmup lineal de 10 actualizaciones y luego constante. Cada actualizacion retiene 64 grupos de preguntas con ocho respuestas cada uno (512 respuestas), y el muestreo dinamico genera candidatos adicionales que se archivan. El autor senala que el presupuesto de 128 actualizaciones equivale a cuatro epocas de 2048/64 grupos aceptados, no a cuatro pasadas literales sobre las preguntas candidatas.

Una innovacion destacable es el sistema de trazabilidad: cada adaptador por actualizacion se publica en rutas inmutables `checkpoint-NNNNNN/`, con manifiestos SHA256, tokenizer, configuracion portable y estados de reanudacion completos (AdamW, estados RNG de los cuatro learners y estado del flujo de candidatos). El checkpoint final es `checkpoint-000128`.

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen3-1.7B, en modo no-thinking (sin razonamiento extendido).
- Razonamiento matematico: el entrenamiento RL se orienta a respuestas correctas en problemas matematicos mediante verificacion de respuesta entera.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles (el modelo base Qwen3 soporta multiples idiomas, pero el adaptador no declara idiomas).
- No se declara vision, audio ni otras modalidades.
- Capacidad de continuacion y reanudacion exacta del entrenamiento mediante checkpoints verificables.

## Casos de uso

- Investigacion en RL para matematicas: el adaptador sirve como referencia reproducible para estudiar el efecto de DAPO con KL no nulo sobre un modelo pequeno, comparando contra las lineas base STRIDE sobre el mismo split de 2048 preguntas.
- Analisis de recetas de RL: los ficheros de configuracion JSON publicados permiten auditar clipping asimetrico, filtrado dinamico y recompensas de longitud en un entorno controlado.
- Reproducibilidad de experimentos: el sistema de checkpoints inmutables con manifiestos SHA256 y estados de reanudacion permite replicar exactamente una ejecucion con la misma semilla, hash de dataset y versiones de runtime.
- Evaluacion de LoRA sobre modelos pequenos: util para medir como un adaptador de rango 16 afecta al comportamiento de Qwen3-1.7B en tareas de respuesta corta y verificable.
- Estudio de modos thinking vs nonthinking: al fijar `enable_thinking=False`, permite aislar el efecto del modo de razonamiento en el rendimiento matematico.
- Docencia y formacion: como ejemplo practico de pipeline de RL con verl, DAPO y publicacion verificable de artefactos en Hugging Face.
- No se recomienda su uso en produccion de atencion al cliente, generacion de codigo o agentes, dado que no hay benchmarks ni validacion externa publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el experimento "makes no performance claim" y que no es una reproduccion exacta del paper de DAPO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo denso de 1,7 mil millones de parametros en FP16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 1,7 GB y en 4 bits unos 0,9 GB, aunque el adaptador no declara cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento uso cuatro GPUs learner y cuatro GPUs sampler, sin especificar modelo.
- Compatibilidad con GPU consumer: probable en GPUs con 8 GB o mas para inferencia en FP16 del modelo base, aunque no esta verificado por el autor.
- Opciones de despliegue: PEFT con el modelo base fijado y el checkpoint seleccionado; el autor indica cargar el modelo Qwen fijado con PEFT y renderizar el tokenizador con `enable_thinking=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAPO-Qwen3-1.7B-nonthinking (este) | Adaptador LoRA sobre 1,7B | 8192 en entrenamiento | LoRA RL | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | Transformer denso | No disponible en la informacion | Hugging Face, ampliamente usado |
| Otros adaptadores STRIDE sobre el mismo split | No disponible | No disponible | LoRA RL | No disponible | Mencionados como linea base, sin enlace |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor o al modelo base.
- No se declaran idiomas soportados; el adaptador se entreno en modo nonthinking y sobre un split matematico, por lo que su comportamiento fuera de ese dominio es incierto.
- No hay benchmarks publicados ni validacion externa; el autor renuncia explicitamente a formular afirmaciones de rendimiento.
- El adaptador es un experimento de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- El entrenamiento usa KL 0,01 en lugar de 0,0 del paper original, y un presupuesto de 128 actualizaciones que no equivale a cuatro pasadas literales; los resultados no son directamente comparables con la receta original de DAPO.
- El modo nonthinking desactiva el razonamiento extendido de Qwen3, lo que puede degradar el rendimiento en problemas matematicos que requieran cadenas de razonamiento largas.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- El repo ocupa 13,2 GB por la acumulacion de checkpoints y archivos de entrenamiento, lo que complica su despliegue en entornos con almacenamiento limitado.
- La reanudacion exacta requiere coincidir hash de dataset, versiones de runtime y fuente cientifica; pequeñas discrepancias invalidan la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/dapo-qwen3-1.7b-nonthinking-2048-20260918
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de verl (volcengine/verl): https://github.com/volcengine/verl
- Commit de verl referenciado: ed498f9fa5c726a6fb46b19bc59c5c33970053c7
- Paper de DAPO: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
