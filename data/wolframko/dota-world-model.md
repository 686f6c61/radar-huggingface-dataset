# wolframko/dota-world-model

## Resumen

Dota World Model es un modelo del mundo causal de codigo abierto para Dota 2, desarrollado por el usuario wolframko y publicado bajo licencia MIT. Se trata de un modelo de tipo JEPA (Joint Embedding Predictive Architecture) orientado a la prediccion del estado futuro de una partida, entrenado sobre 16.715 repeticiones profesionales en bruto de Source 2 (formato `PBDEMS2`), correspondientes a los parches 7.35 a 7.42 y que suman 37,16 millones de fotogramas a 1 Hz.

El modelo resuelve el problema de predecir la dinamica de una partida de Dota 2 a partir de su historia reciente: probabilidad calibrada de victoria, localizacion de enemigos bajo niebla de guerra, prediccion de eventos a corto plazo (muertes de heroes, variacion de patrimonio neto, Roshan, torres) y un modulo de entrenamiento contrafactual. Su relevancia radica en que combina un pipeline nativo en Rust para el parseo de repeticiones, kernels Triton personalizados para GPU Blackwell (`sm_120`) y un transformer entidad-temporal con regularizacion LeJEPA (`SIGReg`), todo ello con validacion estricta hacia delante en el tiempo (entrenamiento hasta 7.41, prueba en 7.42).

El repositorio ocupa 0,8 GB e incluye checkpoints en formato `.pt` (PyTorch), codigo fuente en Rust y Python, y un informe experimental completo. No se dispone de informacion sobre el numero de parametros, la longitud de contexto o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer entidad-temporal con LeJEPA (`SIGReg`) y atencion de sesgo de distancia por pares fusionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas causales multiescala de -600 s a 0 s, 24 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch checkpoints) |

## Arquitectura y entrenamiento

El modelo se apoya en un transformer entidad-temporal con representaciones de entidades ancladas a parches (estadisticas VDF continuas entre 7.35 y 7.42, sin identificadores discretos de parche). La atencion utiliza un kernel Triton personalizado que fusiona atencion por pares con sesgo de distancia entre entidades, junto con un regularizador `SIGReg` (LeJEPA, Epps-Pulley isotropico gaussiano). El entrenamiento se estructura en tres fases: preentrenamiento universal, annealing con decaimiento temporal (`half_life=90d`) y un LoRA de parche de 7 dias (`rank=16`).

El pipeline de datos es nativo en Rust: un parser de repeticiones (`code/crates/dota-parser`) que transmite archivos `.tar`, `zstd` y `bz2` a registros `FrameRecord` alineados a 64 bytes de 1.408 bytes por fotograma, con niebla de guerra exacta del motor (`m_bNPCVisibleState` / `m_iTaggedAsVisibleByTeam`), acumuladores de Combat Log a 30 Hz, 36 edificios, 16 centinelas, Roshan y drafts de 24 pasos. Un DataLoader `mmap` sin GIL alcanza 133.333 muestras por segundo en memoria fijada, con ventanas causales multiescala verificadas sin fuga de niebla de guerra ni de futuro mediante pruebas diferenciales de propiedades. El modelo expone cuatro cabezas: `P(win)` calibrada, un U-Net de niebla de guerra de 64x64 con localizacion enemiga de atencion 8x8, eventos a corto plazo (+15 s / +60 s) y una cabeza de coaching contrafactual con reutilizacion residual de AMI Labs.

## Capacidades

- Prediccion calibrada de probabilidad de victoria (`P(win)`) con ECE de 0,0147 y AUC de 0,6830 en el split de prueba 7.42.
- Localizacion de enemigos bajo niebla de guerra con error mediano de 1.962,6 unidades (reduccion del 38,0 % frente a ultima posicion vista y del 51,7 % frente a interpolacion lineal).
- Prediccion de eventos a corto plazo: muertes de heroes (+15 s, AUC 0,9291), variacion de patrimonio neto (+60 s, MAE de 1.108 de oro), Roshan y torres.
- Deteccion de meta de parche a 72 horas con Recall@10 del 30,0 % (triple del baseline de parche antiguo).
- Entrenamiento contrafactual para coaching (cabeza de reutilizacion residual de AMI Labs).
- Inferencia de partida completa (`forward_full_replay`) sin redundancia con CUDA Graphs.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Analisis post-partida automatizado: el modelo procesa la repeticion completa de una partida profesional y emite `P(win)` calibrada junto con eventos predichos, lo que permite generar informes de rendimiento por equipo y por heroe sin intervencion manual.
- Coaching contrafactual: la cabeza de coaching con reutilizacion residual evalua lineas alternativas a partir de un estado dado, de modo que un analista puede comparar decisiones reales frente a contrapropuestas (por ejemplo, rotaciones o compras de objetos) en el parche 7.42.
- Prediccion en directo de muertes de heroes: con AUC de 0,9291 a +15 s, el modelo sirve para sistemas de alerta temprana en retransmisiones o herramientas de overlay que avisan de riesgos inminentes.
- Localizacion de enemigos bajo niebla de guerra: el error mediano de 1.962,6 unidades permite construir asistentes de vision para jugadores y analistas que estiman posiciones probables de rivales no visibles.
- Deteccion temprana de cambios de meta: con Recall@10 del 30,0 % a 72 horas, el modelo puede alimentar pipelines de scouting que detectan estrategias emergentes tras un parche antes de que se consoliden en el meta publico.
- Investigacion en modelos del mundo para juegos: el codigo Rust y Triton, junto con los checkpoints de ablacion (exp1, exp2, exp_pre741), sirve como base reproducible para experimentos de JEPA y aprendizaje por refuerzo en entornos complejos.
- Evaluacion de sistemas de inferencia: los datos de rendimiento (98,0 % de utilizacion de GPU, 66,5 ms para `P(win)+Events+CF` y 217,4 ms para las cuatro cabezas con CUDA Graph) permiten usarlo como benchmark de pipelines Triton en GPU Blackwell.

## Benchmarks y rendimiento

| Benchmark / Juez | Baseline | Dota World Model | Resultado |
|---|---:|---:|---|
| LogLoss de `P(win)` en partida igualada (`\|ΔNW\| < 3k`, 10-35 min, 7.42 dias 8+) | 0,6704 (LightGBM de 299 caracteristicas, ECE 0,0576) | 0,6386 (ECE 0,0147, AUC 0,6830; zero-shot 0,6442) | -0,0318 LL (supera) |
| Prediccion de muerte de heroe a +15 s (7.42) | no disponible | AUC 0,9291 (+60 s ΔNW MAE = 1.108 de oro) | Dinamica a corto plazo solida |
| Localizacion enemiga bajo niebla de guerra (10-30 s no visto, n=69.578, 7.42) | 3.164,5 u ultima vista / 4.066,2 u lineal / 3.018,3 u amortiguada | 1.962,6 u (`exp7_fow_specialist_best.pt`, 10-15 s: 1.582 u) | -38,0 % frente a ultima vista / -51,7 % frente a lineal |
| Detector de meta de parche a 72 horas (7.40→7.41, 7.41→7.42) | 10,0 % top-10 de parche antiguo | 30,0 % Recall@10 (46-80 partidas pro en dias 1-3) | 3x baseline (requiere volumen de pubs de alto MMR para ≥70 %) |
| Sistemas en RTX PRO 6000 | < 300 ms / ≥ 90 % GPU | 98,0 % utilizacion GPU, 66,5 ms (`P(win)+Events+CF`), 217,4 ms (cuatro cabezas, CUDA Graph) | Supera (227,4 ms extremo a extremo) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB en disco, pero no se especifica el consumo de memoria en GPU.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (`sm_120`), arquitectura sobre la que se desarrollo y midio el rendimiento (98,0 % de utilizacion de GPU, 217,4 ms para las cuatro cabezas).
- Compatibilidad con GPU de consumo: no disponible; los kernels Triton estan compilados para `sm_120`, por lo que no se garantiza su funcionamiento en tarjetas consumer sin recompilacion.
- Opciones de despliegue: el repositorio incluye codigo Rust (`dota-parser`, `dota-loader`) y Python con Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo del mundo de este tipo).
- Latencia y throughput: 66,5 ms para `P(win)+Events+CF`, 217,4 ms para las cuatro cabezas con CUDA Graphs y 227,4 ms extremo a extremo en RTX PRO 6000; el DataLoader alcanza 133.333 muestras por segundo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se posiciona como un world model especifico de Dota 2 basado en JEPA, sin referencias a alternativas de la misma categoria en la model card ni en los metadatos de Hugging Face.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dota World Model | no disponible | no disponible | Ver tabla de benchmarks | MIT | Hugging Face (`wolframko/dota-world-model`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento se limita a repeticiones profesionales de los parches 7.35 a 7.42, lo que puede introducir sesgo hacia el meta y los estilos de juego de ese periodo.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto; el riesgo se traslada a predicciones erroneas de eventos o localizaciones, mitigado parcialmente por la calibracion (ECE 0,0147) y las pruebas de no fuga.
- Limitaciones de contexto o idioma: la ventana causal es de hasta 600 s hacia atras en 24 pasos; no se documentan capacidades multilingues ni de texto general.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el detector de meta de parche a 72 horas solo alcanza 30,0 % de Recall@10 con 46-80 partidas profesionales y necesita volumen de pubs de alto MMR para acercarse al 70 %; los checkpoints estan en `.pt` y los kernels Triton requieren GPU Blackwell (`sm_120`); el modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validacion de la comunidad; no se especifican parametros totales ni requisitos de VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/dota-world-model
- Dataset: https://huggingface.co/datasets/wolframko/dota2-parsed-v1
- Informe experimental completo: `docs/07-final-results.md` (en el repositorio)
- Demo interactiva de coaching contrafactual (parche 7.42): `reports/coach_demo_742.html` (en el repositorio)
