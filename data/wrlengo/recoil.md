# wrlengo/ReCoIL

## Resumen

ReCoIL (Recognition–Control Inertia in Looped Language Models) es un conjunto de artefactos de investigacion publicado por Wang Rui (wrlengo) junto al paper del mismo nombre. No es un modelo base entrenado desde cero, sino una coleccion de diez adaptadores LoRA de rango 32 que se aplican sobre los checkpoints Ouro de ByteDance (`ByteDance/Ouro-2.6B-Thinking` y `ByteDance/Ouro-1.4B-Thinking`), junto con los registros de evaluacion por celda y el codigo que genera las tablas y figuras del articulo.

El objeto de estudio es un fenomeno que el autor denomina inercia reconocimiento-control: en los transformers con bucles (looped transformers), donde un mismo bloque se reutiliza a lo largo de la profundidad, el modelo llega a afirmar que falta una premisa y aun asi sigue computando hacia una respuesta. La propuesta tecnica, Pre-Commitment Distillation (PCD), corta el prefijo del estudiante en el primer n-grama repetido, empalma la cola de rechazo del profesor y entrena con entropia cruzada solo sobre la respuesta mas un objetivo de terminacion ponderado por EOS, situando la supervision antes de que aparezca la inercia.

El interes practico es acotado pero claro: sirve para reproducir y auditar los resultados del paper sobre el comportamiento de abtencion en modelos con bucles, no como modelo de proposito general. El repositorio ocupa 1,9 GB y contiene pesos de inferencia, registros JSON de evaluacion, scripts de entrenamiento y evaluacion, y logs de Slurm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformers con bucles (base Ouro-2.6B-Thinking y Ouro-1.4B-Thinking) |
| Parametros totales | No disponible como cifra propia; hereda los del modelo base (2,6B o 1,4B) |
| Parametros activos | No es MoE; los adaptadores LoRA son de rango 32 |
| Longitud de contexto | Limite de evaluacion de 768 tokens por defecto; barrido hasta 2048 |
| Tipos de cuantizacion | No disponible (pesos guardados en el formato del adaptador, `inference_mode: true`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA compatibles con PEFT) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA con `r=32`, `alpha=64`, dropout 0, aplicados sobre las proyecciones de atencion y MLP y sobre la compuerta de bucle (`early_exit_gate`). El entrenamiento consiste en 120 actualizaciones con `lr=2e-4` sobre doce trayectorias muestreadas. Los ficheros se guardan en modo de inferencia, sin estado de optimizador, planificador ni entrenador.

La innovacion central es Pre-Commitment Distillation: se corta el prefijo del estudiante en el primer n-grama repetido, se empalma la cola de rechazo del profesor y se entrena con entropia cruzada solo sobre la respuesta mas un objetivo de terminacion ponderado por EOS. El conjunto incluye brazos de ablacion del punto de corte (en la pregunta, en el diagnostico, en el inicio de repeticion y aleatorio), una ablacion del objetivo de terminacion (con peso EOS 5 y sin objetivo EOS) y una comprobacion de alcance sobre el modelo de 1,4B con cinco pasos, en version normal y con clamping. Las evaluaciones usan la lectura de profundidad `d=4` con tope de 768 tokens salvo que se indique lo contrario; el barrido repite los pares MiP a 2048. Temperatura 1,0 en los brazos muestreados y decodificacion voraz donde se marca.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ouro en modo thinking (etiquetas think).
- Abtencion calibrada: el objetivo declarado es que el modelo reconozca premisas ausentes y se detenga, en lugar de seguir computando hacia una respuesta.
- Terminacion controlada mediante el objetivo EOS, con ablaciones que comparan su efecto.
- Evaluacion de robustez ante cortes de contexto en distintas posiciones.
- Analisis de perfil de profundidad en transformers con bucles.
- Comprobacion de falsa abtencion sobre elementos de entrenamiento.
- No se documentan tool calling, capacidades de agente, vision, audio ni soporte multilingue explicito.

## Casos de uso

- Reproduccion de resultados academicos: cargar los adaptadores con PEFT sobre el checkpoint Ouro correspondiente y regenerar las tablas MiP y AbstentionBench a partir de los registros JSON incluidos.
- Auditoria de etiquetas: los ficheros de resultados guardan `pred`, `gold`, `abstain`, `hit_cap`, `correct` y un extracto de cola, lo que permite re-verificar las etiquetas sin reejecutar la inferencia.
- Investigacion sobre abtencion: comparar el brazo PCD principal con los brazos de corte (`cut_question`, `cut_diagnosis`, `cut_repeat`, `cut_random`) para aislar el efecto de la posicion del corte en el comportamiento de rechazo.
- Estudio de terminacion: usar `splice_sft_eos` y `splice_sft_fast` para medir el impacto del objetivo EOS en la longitud y el cierre de las respuestas.
- Analisis de arquitecturas con bucles: emplear el perfil de profundidad y la comprobacion de alcance ARLoop sobre el modelo de 1,4B para estudiar como escala el fenomeno con el tamano.
- Extension metodologica: reutilizar `scripts/` como base para aplicar PCD a otros transformers con bucles, ajustando semillas, temperaturas, topes y profundidades segun lo registrado en el paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye registros de evaluacion por celda (MiP, AbstentionBench, brazos de posicion de corte, barrido de tope 768 a 2048, perfil de profundidad y sondas), pero las cifras concretas no se detallan en la model card. La evaluacion se basa en abtencion por cola (presencia de `cannot be determined` o `not provided` en los ultimos 400 caracteres) mas una comprobacion de correccion de la respuesta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base elegido (2,6B o 1,4B) y de la precision. En bfloat16, un modelo de 2,6B requiere del orden de 5-6 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el base de 2,6B es viable en GPUs de consumo con memoria suficiente; el de 1,4B es aun mas ligero.
- Cabe en GPU de consumo: previsiblemente si para ambos tamanos base, aunque el autor no lo confirma.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `trust_remote_code=True` y `peft.PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReCoIL (adaptadores) | Hereda 2,6B / 1,4B | 768 por defecto, hasta 2048 en evaluacion | LoRA sobre Ouro con PCD para abtencion | No disponible | Hugging Face (wrlengo/ReCoIL) |
| ByteDance/Ouro-2.6B-Thinking | 2,6B | No disponible en esta ficha | Transformer con bucles, modo thinking | No disponible | Hugging Face |
| ByteDance/Ouro-1.4B-Thinking | 1,4B | No disponible en esta ficha | Transformer con bucles, modo thinking | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint base Ouro y la libreria PEFT para funcionar.
- Los adaptadores se entrenaron con solo 120 actualizaciones sobre doce trayectorias; el alcance es experimental, no de produccion.
- No se incluyen trazas completas de las rollouts: solo se conservan extractos de cola (100 caracteres en MiP, 200 en AbstentionBench), aunque el juez lee los ultimos 400 caracteres del texto en vivo. Las trazas son regenerables con los scripts y el checkpoint base, pero no se distribuyen.
- No se incluyen brazos piloto de parametros completos, logits por token, estados ocultos, checkpoints intermedios ni pilotos obsoletos.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Idiomas no documentados; no hay garantia de comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la model card; el propio fenomeno de inercia reconocimiento-control es una forma de fallo de calibracion que el metodo intenta mitigar, no eliminar.
- La evaluacion se limita a topes de 768 y 2048 tokens y a la lectura de profundidad `d=4`; el comportamiento fuera de ese regimen no esta caracterizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrlengo/ReCoIL
- Modelo base Ouro-2.6B-Thinking: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Modelo base Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Contacto del autor: r-wang18@tsinghua.org.cn
- ORCID del autor: 0000-0002-2362-3214
