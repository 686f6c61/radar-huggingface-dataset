# SLM-Records/SupraLabs__SupraElegans-500k

## Resumen
SupraElegans-500K es un modelo de lenguaje causal experimental de aproximadamente 500.000 parámetros desarrollado por SupraLabs (publicado en el Hub bajo el espacio SLM-Records). Su singularidad reside en que no es un Transformer: sustituye la atención, la codificación posicional y la caché KV por un grafo neuronal recurrente disperso y con signo, inspirado libremente en la conectividad dispersa del sistema nervioso de *C. elegans*.

Resuelve una pregunta de investigación acotada: si una arquitectura de este tipo puede hacer modelado de lenguaje útil a escala muy pequeña. El contexto se transporta mediante un potencial de membrana persistente por neurona que se actualiza token a token, de modo que el estado `(v, a)` actúa como memoria de secuencia sin caché KV ni matrices densas materializadas.

Es relevante ahora como checkpoint de referencia reproducible para estudiar alternativas post-Transformer en el régimen de 0,5 millones de parámetros. El propio autor advierte de que es una primera versión experimental sin ajuste de calidad, sin seguimiento de instrucciones y sin comparación publicada frente a un Transformer de parámetros equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente dispersa (grafo dirigido y con signo), estilo causal LM; sin atención, sin codificación posicional y sin caché KV |
| Parametros totales | Aproximadamente 500.000 (612,391 según metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto se define por la persistencia del estado; no se publica ventana numérica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con código propio (`modeling_supraelegans.py`, `model_type: "supraelegans"`), etiqueta `custom_code` |

## Arquitectura y entrenamiento
El flujo es `token → embedding → neuronas sensoriales → grafo recurrente disperso → neuronas de salida → logits de vocabulario`. Las neuronas se organizan en poblaciones contiguas (sensoriales, interneuronas/asociación y salida) sobre un pool fijo. La conectividad es una lista de aristas dispersas, dirigidas y con signo, con un fan-in/fan-out del orden de 10 a 20 por neurona; no se materializa ninguna matriz densa y la propagación se realiza como un scatter-add sobre aristas escalado por `1/sqrt(fan-in medio)` para controlar la varianza entre neuronas con distinto grado de entrada.

La dinámica por neurona en cada micro-paso de propagación es `v[t+1] = clamp(leak_i * v[t] + incoming[t] + bias_i, -6, 6)` y `a[t+1] = tanh(v[t+1] - threshold_i)`, con `leak`, `bias` y `threshold` aprendidos por neurona. Por token, el embedding se proyecta a la población sensorial, el grafo ejecuta un número fijo de micro-pasos (3 por defecto) y la población de salida se lee y proyecta a logits. El potencial de membrana no se reinicia entre tokens: esa persistencia es lo que confiere contexto al modelo. La generación es autoregresiva y el único estado a conservar son los tensores `(v, a)`.

No se detalla en la información disponible la composición del corpus de entrenamiento, el número de tokens vistos ni la existencia de fases de ajuste como RLHF o DPO; el autor indica únicamente que el presupuesto de tokens es pequeño. Tampoco se especifica optimizador, semillado ni metodología de búsqueda de hiperparámetros.

## Capacidades
- Generación de texto autoregresiva en inglés a partir de un prompt, con muestreo configurable (`temperature`, `top_k`, `top_p`).
- Modelado de lenguaje causal con memoria de secuencia basada en estado recurrente persistente, sin caché KV.
- Control manual del estado: `model.init_state(batch_size=1)` y `model.nervous_system.step_token(token_id, state)` permiten avanzar token a token, inspeccionar o reiniciar el estado.
- Capacidad de razonamiento, matemáticas, código, visión o audio: no disponible; el autor no declara ninguna de ellas.
- Tool calling y function calling: no disponibles (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Multilingüismo: limitado al inglés declarado.
- Capacidad especial: arquitectura biológicamente inspirada por *C. elegans*, con poblaciones neuronales diferenciadas y señalización excitatoria/inhibitoria; el autor aclara que no es una simulación biológica ni pretende equivalencia biológica.

## Casos de uso
- Investigación en arquitecturas post-Transformer: uso como banco de pruebas a escala mínima para medir cómo evoluciona una red recurrente dispersa frente a un Transformer de parámetros equivalentes en tareas de continuación de texto.
- Estudio de estados recurrentes como sustituto de la caché KV: el acceso directo a `(v, a)` y a `step_token` permite instrumentar cómo se degrada o se conserva la información a lo largo de la secuencia.
- Docencia y divulgación sobre dinámica neuronal artificial: las ecuaciones de fuga, umbral y saturación a `[-6, 6]` son inspeccionables y reproducibles, lo que facilita explicar la difusión dispersa frente al mecanismo de atención.
- Prototipado de sistemas de generación con estado explícito: en escenarios donde se requiere manipular, congelar o restablecer la memoria de forma determinista, el manejo directo del estado ofrece un control que una caché KV no expone por defecto.
- Experimentos de ablación de conectividad: la lista de aristas dispersas y con signo permite estudiar el efecto del fan-in, del número de micro-pasos (3 por defecto) o del clamp sobre la calidad de la generación.
- Base para reentrenamientos controlados: dado su tamaño (aproximadamente 0,5 millones de parámetros) y licencia Apache 2.0, sirve como punto de partida para iteraciones propias sin coste de licencia.
- Evaluación de despliegue en entornos muy restringidos: el requisito de memoria es mínimo y no exigir caché KV simplifica la gestión de memoria en inferencia, útil para comparar latencias con modelos de tamaño similar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor señala explícitamente que el checkpoint no se ha comparado todavía con una línea base Transformer de parámetros equiparables y que cualquier afirmación sobre capacidades de esta versión debe considerarse no verificada hasta que exista dicha comparación.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con aproximadamente 0,5 millones de parámetros, el peso en precisión completa ocupa del orden de 2 MB y los tensores de estado `(v, a)` son igualmente reducidos, por lo que la VRAM efectiva queda dominada por el runtime de PyTorch.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte PyTorch es suficiente, y la ejecución en CPU es viable.
- GPU consumer: cabe con holgura en cualquier GPU de consumo actual y con toda probabilidad también en tarjetas integradas, dado que no hay matrices densas ni caché KV.
- Opciones de despliegue: carga mediante `transformers` más registro local de `SupraElegansConfig`/`SupraElegansForCausalLM` (o `trust_remote_code=True`), y script CLI incluido `inference.py` con modos `--prompt` e `--interactive`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, etiquetado como `custom_code`.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares
No se dispone de comparativa publicada por el autor. Como referencias cualitativas de la misma categoría (modelos de lenguaje causales de escala muy pequeña), sin datos verificados de rendimiento de este checkpoint:

| Modelo | Arquitectura | Parametros | Licencia | Comparacion disponible |
|---|---|---|---|---|
| SupraElegans-500K | Recurrente dispersa inspirada en *C. elegans* | Aprox. 500.000 | Apache 2.0 | Referencia |
| Transformer denso arbitrario de ~0,5 M | Transformer con atención | ~500.000 | No disponible | El autor indica que la comparación con un baseline emparejado aún no existe |
| Otros modelos sub-millón del Hub | No disponible | No disponible | No disponible | No disponible |

El autor no identifica alternativas concretas ni proporciona cifras comparativas; la comparativa cuantitativa queda, por tanto, no disponible.

## Limitaciones y advertencias
- Quality degradada: el autor advierte de que la coherencia esperada es inferior a la de un Transformer de tamaño y presupuesto de tokens similares, y que el modelo no está ajustado para calidad, seguimiento de instrucciones ni factualidad.
- Sin baseline: no existe comparación con un Transformer de parámetros equiparables, por lo que las afirmaciones de capacidad sobre este checkpoint son no verificadas.
- Alucinación: no se han publicado evaluaciones; en un modelo de ~0,5 millones de parámetros entrenado con presupuesto pequeño, la generación puede producir texto incoherente o factualmente incorrecto.
- Idioma: únicamente inglés declarado; no hay soporte multilingüe documentado.
- Contexto: no se publica longitud de contexto numérica; la memoria depende del estado recurrente persistente y de su saturación a `[-6, 6]`, sin mediciones de cuánta información retiene a lo largo de una secuencia.
- Sesgos: no se han publicado análisis de sesgos ni detalles sobre la composición del corpus de entrenamiento.
- Código requerido: es obligatorio disponer de `modeling_supraelegans.py` junto al script para cargar el modelo; conviene registrar las clases localmente en lugar de confiar en la carga remota, y usar `PreTrainedTokenizerFast` en vez de `AutoTokenizer` para evitar errores de versiones antiguas de `transformers`.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero no existe garantía del autor sobre idoneidad para producción; el modelo está etiquetado como `experimental`.
- Estado de publicación: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria disponible.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__SupraElegans-500k
- Model card en el Hub (misma URL): https://huggingface.co/SLM-Records/SupraLabs__SupraElegans-500k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
