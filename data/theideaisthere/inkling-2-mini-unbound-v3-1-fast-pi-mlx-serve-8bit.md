# theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit

## Resumen

Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit es un modelo multimodal de tipo image-text-to-text publicado por el usuario theideaisthere en Hugging Face. Se trata de un merge a tres bandas que combina el modelo base nokeepai/Inkling-2-Mini-Unbound v3.1, el delta de bucle "Lucebox Fast" y el adaptador LoRA pi de harness-hub, todo ello reempaquetado en el formato `inkling2_loop` de mlx-lm para su uso con la librería mlx-serve (version minima 26.11.4). El resultado es un modelo de arquitectura MoE con 33.268.353.576 parametros totales, 24 capas y dimension oculta de 2304, distribuido en 21,2 GB de pesos en safetensors.

El objetivo del autor es responder a una pregunta concreta: si el LoRA pi (que aporta una mejora medida de +7 en evaluacion dura) y el delta Fast (que reduce a la mitad los tokens de razonamiento) se apilan correctamente y si la doble proteccion anti-bucle (el RL de v3.1 mas Fast) provoca un razonamiento insuficiente. Segun las mediciones del autor, la respuesta es que se apilan y que no hay infra-razonamiento.

La relevancia actual del modelo reside en su eficiencia de tokens: en un conjunto de 50 preguntas dificiles obtiene 41 aciertos con solo 99.866 tokens totales, cero paradas por presupuesto y una mediana de 416 tokens por respuesta. Incorpora decodificacion especulativa mediante un drafter propio y un cabezal MTP (multi-token prediction), con un ratio especulativo medido de 2,08 y 6,00 tokens por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`), 24 capas, hidden 2304 |
| Parametros totales | 33.268.353.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (pack nativo); expertos enrutados pre-cuantizados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); tensores densos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.243 tensores de tronco, 54 de draft, 81 de selector) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con arquitectura de bucle (`inkling2_loop`), de 24 capas y dimension oculta 2304. Los expertos enrutados no se han tocado en ningun merge: se distribuyen pre-cuantizados en NVFP4 para las capas 0 a 19 y en MXFP8 para las capas 20 a 23, y esos bytes viajan verbatim desde el modelo original thinkingmachines/Inkling-2-Mini. Los tensores densos se mantienen en BF16.

El proceso de construccion consta de tres merges verificados byte a byte. Primero se integra el LoRA pi de harness-hub (rango 32, alfa 64, escala 2,0) en 96 tensores de atencion BF16 (wq_du, wk_dv, wv_dv, wo_ud por 24 capas) mediante la formula W + (alfa/r)·B·A en F32 con redondeo unico a BF16. Despues se aplica el delta de Lucebox Fast sobre los 24 tensores wo_ud, calculado como la diferencia entre los pesos de LuceLoop-26B-Fast UD-Q8_K_XL y los del release, con norma relativa entre 0,025 y 0,074 que crece con la profundidad. Finalmente se reempaqueta al layout `inkling2_loop` de mlx-lm: 96 tensores cambian y 1.148 quedan identicos byte a byte. El fichero `mtp.safetensors` se copia con sha identico al de otros packs Inkling.

La innovacion tecnica principal es la decodificacion especulativa con un drafter dedicado (0,99 GB) mas un cabezal MTP, que permite generar 6,00 tokens por paso. El autor advierte que el ratio especulativo de 2,08 subestima la ganancia real porque la fase de razonamiento produce tokens novedosos (marcado como `reasoningCaveat: true`). No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think y esfuerzo de razonamiento configurable (el autor recomienda `reasoning effort high` para uso agentico).
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Razonamiento matematico y resolucion de problemas de competicion (evaluado en OlympiadBench).
- Razonamiento de conocimiento general y profesional (evaluado en MMLU-Pro).
- Razonamiento cientifico y de actualidad (evaluado en LiveBench).
- Deteccion de vulnerabilidades y analisis de seguridad en codigo (evaluado en NIST Juliet).
- Tool calling y function calling: el delta Fast estabiliza la ruta de llamadas a herramientas del adaptador pi.
- Uso agentico multi-paso: evaluado con un conjunto de 88 tareas agenticas.
- Decodificacion especulativa integrada para acelerar la inferencia.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento agentico con llamadas a herramientas: el pack esta entrenado en el punto de entrenamiento del adaptador pi y el delta Fast estabiliza la ruta de tool calling, por lo que es adecuado para agentes que encadenan varias llamadas a funciones con esfuerzo de razonamiento alto.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraer informacion estructurada.
- Resolucion de problemas matematicos de competicion: obtiene 5 de 10 en OlympiadBench y converge en las respuestas largas sin agotar el presupuesto de tokens, lo que lo hace util en entornos con limite de contexto.
- Auditoria de seguridad de codigo: los 4 aciertos sobre 5 en NIST Juliet indican capacidad para identificar patrones de vulnerabilidad en fragmentos de codigo.
- Evaluacion de conocimiento profesional: con 27 de 30 en MMLU-Pro, sirve para tareas de pregunta-respuesta especializada en dominios academicos y profesionales.
- Asistente conversacional multi-turno en local: el formato MLX y el tamano de 21,2 GB permiten desplegarlo en un Apple Silicon de gama alta sin depender de la nube.
- Generacion de respuestas largas con presupuesto controlado: la mediana de 416 tokens por respuesta y cero paradas por longitud lo hacen adecuado para pipelines donde el coste por token es critico.
- Prototipado rapido de agentes en macOS: mlx-serve expone el modelo como servidor compatible con la sonda llmprobe, lo que facilita la evaluacion continua durante el desarrollo.

## Benchmarks y rendimiento

Mediciones del autor con llmprobe 0.6.18 sobre mlx-serve 26.12.2, en un Apple M5 Max de 128 GB, muestreo greedy (temperatura 0), 2026-12-08:

| Metrica | Resultado |
|---|---|
| Agentico (88 tareas) | 67/88 (76,1%) |
| Conformidad | 99% |
| Capacidad | 37/37 |
| Fidelidad | 100% (36/36) |
| Cobertura | core 9/9 · extended 14/15 · frontier 6/10 |
| Decodificacion | 77,9 tok/s (mediana) |
| Prefill | 2.113,2 tok/s |
| TTFT | 273 ms |
| Ratio especulativo | 2,08 |
| Tokens por paso especulativo | 6,00 |
| Tokens/s predecibles / novedosos | 132,6 / 63,9 |
| Tiempo total | 26,4 min (2.064.238 entrada / 68.156 salida) |

Conjunto duro de 50 preguntas:

| Metrica | Resultado |
|---|---|
| Puntuacion dura | 41/50 |
| Tokens totales del conjunto | 99.866 |
| Media por respuesta | 1.997 |
| Mediana por respuesta | 416 |
| Maximo | 20.707 |
| Paradas por `finish_reason: length` | 0 |
| MMLU-Pro | 27/30 |
| LiveBench | 5/5 |
| NIST Juliet | 4/5 |
| OlympiadBench | 5/10 |

El autor senala que la cobertura mide el servidor y no los pesos, y que el patron es identico en todos los packs que sirve mlx-serve. Tambien advierte que la puntuacion agentica de 67/88 refleja que el conjunto premia troncos mas profundos (40 capas) frente a las 24 capas de este modelo.

## Requisitos de hardware

- VRAM/unificada estimada: el repo ocupa 21,2 GB (19,55 GB de tronco, 0,64 GB de mtp.safetensors, 0,99 GB de drafter). En memoria unificada de Apple Silicon se necesita espacio para los pesos mas el estado de inferencia; el autor lo ejecuta en 128 GB, aunque el modelo cabe en configuraciones menores.
- GPU recomendadas: el formato es MLX, por lo que esta pensado para Apple Silicon (serie M). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada suficiente; no se documenta soporte para GPU de consumo NVIDIA en este pack.
- Opciones de despliegue: mlx-serve (version minima 26.11.4), con el comando `mlx-serve --model theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit --serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 77,9 tok/s de decodificacion mediana, 2.113,2 tok/s de prefill y 273 ms de TTFT en un M5 Max de 128 GB. El ratio especulativo es 2,08 con 6,00 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (v3.1 + Fast + pi, 8-bit) | 33,27 B | 24 | MLX safetensors | Apache 2.0 | Combinacion de los tres ingredientes a precision nativa |
| fritskarl (v3 + Fast + pi, oQ4e) | no disponible | no disponible | no disponible | no disponible | Toma dos de los tres ingredientes; cuantizacion oQ4e |
| vanch007 (v3.1 + pi, oQ8e) | no disponible | no disponible | no disponible | no disponible | Toma dos de los tres ingredientes; sin delta Fast |
| nokeepai/Inkling-2-Mini-Unbound v3.1 (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del merge |

El autor indica que este es el unico pack publicado que combina los tres ingredientes. La comparacion cuantitativa con modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento agentico es de 67/88: el conjunto de tareas premia troncos mas profundos (40 capas) y este modelo tiene 24, por lo que queda por debajo de alternativas mas grandes en ese eje.
- OlympiadBench es el punto debil: 5 de 10, aunque el autor destaca que converge en esas preguntas en lugar de gastar el presupuesto sin emitir respuesta.
- El ratio especulativo de 2,08 subestima la ganancia real porque la fase de razonamiento genera tokens novedosos; no debe interpretarse como una medida directa de aceleracion en tareas de pensamiento.
- La cobertura frontier es 6/10: faltan superficies del servidor como `messages/count_tokens`, herramientas MCP, eleccion con n>1, limitacion de tasa y respuestas en segundo plano. Esto afecta al servidor, no a los pesos.
- Requiere mlx-serve 26.11.4 o superior y esta ligado al ecosistema MLX; no hay evidencia de funcionamiento en otros runtimes.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de lo implicito en un modelo de este tamano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes del merge (LoRA pi, delta Fast) podrian tener condiciones propias no detalladas en la informacion disponible; conviene verificar las licencias de cada componente antes de un despliegue en produccion.
- El autor recomienda temperatura 0,6, top_p 1,0 y esfuerzo de razonamiento alto para uso agentico; las mediciones se hicieron con muestreo greedy, por lo que el rendimiento en produccion puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original de la familia: thinkingmachines/Inkling-2-Mini (referenciado en la model card, sin URL directa)
- LuceLoop-26B-Fast UD-Q8_K_XL (referenciado en la model card, sin URL directa)
- Adaptador LoRA pi de harness-hub (referenciado en la model card, sin URL directa)
- Scripts de merge de fritskarl: merge_lora_into_original.py y apply_delta.py (referenciados, sin URL directa)
- Script de reempaquetado: repack_inkling2_unbound.py (referenciado, sin URL directa)
