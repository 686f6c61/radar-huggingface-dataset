# neulab/muse-glimmer-30b-tbs-diag-vals-mswe

## Resumen

Muse-Glimmer-30B TBS diag vals mswe es un checkpoint de ajuste fino supervisado (SFT) de tipo diagnostico derivado del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el grupo neulab. Su proposito no es el uso general ni la publicacion de resultados, sino servir como ablacion interna: se entreno sobre 60 trayectorias exitosas de mini-swe-agent resueltas por otros modelos (gpt-6.1-sol, familia Claude, Gemini y otros) sobre 33 tareas del benchmark TBS v0.1.0 (TBS70). Por tanto, es un modelo contaminado por construccion respecto a ese benchmark.

El modelo conserva la arquitectura, tokenizador, configuracion y plantilla de chat del modelo base, con pesos exportados en safetensors en bf16 y un total de 29.776.626.688 parametros. El repositorio ocupa 59,6 GB. No se declaran idiomas soportados ni resultados de benchmarks, y la licencia es "other" heredada del modelo base.

Su relevancia es metodologica, no de producto: ilustra como se aisla el efecto de entrenar sobre trayectorias de agente con observaciones reales de herramientas bash, ponderando a cero el token de eleccion de canal de razonamiento en cada turno del asistente. Cualquier uso fuera de ese contexto de diagnostico interno debe considerarse fuera de alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Muse-Glimmer-30B; el autor no la detalla) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (exportados desde Megatron torch-DCP con TP4) |

## Arquitectura y entrenamiento

El checkpoint parte de la revision base `a4e59da52a7bc87ae7251dd5545c0dd437c44b68` de Muse-Glimmer-30B y mantiene identicos los nombres de tensores, formas y dtype (bf16) respecto al modelo original; config, tokenizador y plantilla de chat se copian del base. El ajuste es de parametros completos (full-parameter SFT) con learning rate constante de 1e-6, batch de 4, semilla 42 y grad clip de 1.0, ejecutado sobre 8 GPU AMD MI350X (job 590109, run V-full).

Los datos de entrenamiento son 60 trayectorias exitosas de mini-swe-agent 2.4.6 (version publica de Vals.ai) sobre 33 tareas TBS70: 29 de gpt-6.1-sol, 24 de la familia Claude, 4 de Gemini y 3 de otros modelos. Se conservan como llamadas a la herramienta bash con sus observaciones reales y se re-renderizan al prompt exacto de la evaluacion propia. El razonamiento se mantiene donde la fuente lo tiene (2.592 de 5.360 turnos). En cada turno del asistente, el token de eleccion de destinatario inmediatamente posterior al ` to` de inicio de turno se pondera a 0, de modo que el modelo no aprende ni a abrir ni a omitir su canal de razonamiento. El entrenamiento son 3 epocas (180 filas, 45 actualizaciones, 7.508.646 tokens supervisados), implementadas como una epoca Platoon sobre 180 filas dispuesta para equivaler a 3 pasadas barajadas. Los datos de entrenamiento no se publican.

## Capacidades

- Generacion de texto y razonamiento en el formato del modelo base, con el canal de razonamiento preservado segun la fuente de cada turno.
- Ejecucion de trayectorias de agente con la herramienta bash: el modelo ha visto llamadas reales a mini-swe-agent con sus observaciones, por lo que reproduce ese patron de interaccion.
- Resolucion de tareas de ingenieria de software del estilo TBS70, pero solo en la medida en que reejecuta soluciones ya vistas en entrenamiento.
- Soporte de tool calling en el esquema concreto de mini-swe-agent 2.4.6.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo thinking: heredado del base, con etiquetas think, aunque el ajuste no refuerza ni penaliza su uso.

## Casos de uso

- Ablacion metodologica interna: medir cuanto del rendimiento en TBS70 proviene de la memorizacion de trayectorias frente a la capacidad real, comparando este checkpoint con el base sin ajustar en el mismo harness de evaluacion.
- Estudio de contaminacion de benchmarks: servir como control positivo de contaminacion, ya que el autor advierte que los datos incluyen la cadena canaria del benchmark; util para calibrar detectores de contaminacion.
- Analisis de ponderacion del canal de razonamiento: evaluar el efecto de poner a cero el token de eleccion de destinatario en cada turno, comparando la tasa de apertura del canal de razonamiento frente al modelo base.
- Reproduccion de pipelines de SFT sobre trayectorias de agente: usar el manifiesto de exportacion (`export-manifest.json`, con sha256 por fichero y cambio relativo de pesos por tensor) para auditar el proceso de conversion Megatron a HF.
- Pruebas de regresion de infraestructura de evaluacion: validar que el harness de mini-swe-agent reproduce correctamente prompts, observaciones y formato de herramienta antes de lanzar evaluaciones con modelos no contaminados.
- Docencia e investigacion sobre etica de benchmarks: ilustrar en un curso o articulo por que un checkpoint entrenado sobre las soluciones de un benchmark no debe reportarse como resultado de ese benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ningun resultado y que las puntuaciones en TBS o TBS70 de este checkpoint no deben reportarse ni compararse con las de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 29.776 millones de parametros, en bf16 los pesos ocupan aproximadamente 59,6 GB, por lo que se necesita al menos una GPU de 80 GB (A100, H100) o reparto en varias.
- Cuantizacion a 8 bits: en torno a 30 GB de pesos, viable en una RTX 5090 de 32 GB o en dos RTX 4090.
- Cuantizacion a 4 bits: en torno a 15-16 GB de pesos, cabe en una RTX 4090 o RTX 4080, con margen limitado para contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, MI300X/MI350X para bf16; RTX 4090 o RTX 5090 solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF; no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-vals-mswe | 29,78 B | no disponible | Checkpoint diagnostico contaminado para ablacion interna | other | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-30B (base) | no disponible en la informacion | no disponible | Modelo base de proposito general | no disponible | Referenciado como base |
| Otros checkpoints de la familia Muse-Glimmer-30B | no disponible | no disponible | Variantes de exportacion y ajuste | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Contaminacion deliberada del benchmark: los datos de entrenamiento incluyen las soluciones completas de TBS70 y su cadena canaria; evaluar en TBS o TBS70 solo mide la capacidad de reejecutar soluciones memorizadas.
- Prohibicion explicita del autor de reportar resultados en TBS/TBS70, subirlos a un leaderboard o compararlos con otros modelos.
- Checkpoint de diagnostico interno: no esta pensado para uso en produccion ni para distribucion como modelo de proposito general.
- Los datos de entrenamiento no se liberan, lo que limita la reproducibilidad completa del ajuste.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos del modelo original antes de cualquier uso comercial, que no se documenta como permitido.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor; al derivar de trayectorias de otros modelos, puede heredar sus sesgos y estilos de error.
- El ajuste no ensena al modelo a abrir ni omitir su canal de razonamiento, por lo que el comportamiento del modo thinking depende enteramente del base.
- Longitud de contexto no disponible; no se recomienda asumir la del base sin verificarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-vals-mswe
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; no se proporciona URL)
- Benchmark TBS v0.1.0 (TBS70): no se proporciona URL en la informacion disponible
- Vals.ai, ejecuciones publicas de mini-swe-agent 2.4.6: no se proporciona URL en la informacion disponible
- Manifiesto de exportacion `export-manifest.json`: incluido en el repositorio del modelo
