# skeptikaltechie/Muse-Glimmer-1.5-30B-INT4-Two-Pass-Loop-Adapter

## Resumen

Muse-Glimmer-1.5-30B-INT4-Two-Pass-Loop-Adapter es un adaptador de tipo loop (122 MiB, 494 tensores) publicado por el usuario skeptikaltechie bajo la familia experimental Skeptikal Strata 2026.12.1. Se aplica sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-INT4, que permanece congelado, y ensena a las capas 18-33 a ejecutarse dos veces antes de predecir cada token, de modo que el modelo sigue generando una unica respuesta.

El adaptador esta disenado para un runtime especifico (Skeptikal Strata loop worker) sobre AMD Strix Halo (Radeon 8060S, gfx1151) con ROCm; no es compatible con cargadores LoRA genericos. Su proposito es mejorar la precision en tareas de seguimiento de instrucciones con orden implicito (por ejemplo, actualizaciones de registros que llegan desordenadas en resultados de herramientas), a costa de un mayor tiempo de inferencia (483,13 s frente a 331,43 s en el conjunto de prueba del autor).

Es relevante ahora porque demuestra una tecnica de profundidad recurrente aplicada sobre pesos cuantizados en INT4 (W4A8 nativo) y porque documenta un procedimiento reproducible de entrenamiento y verificacion en hardware de consumo de gama alta con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente (loop adapter); capas fisicas 18-33 ejecutadas dos veces (visitas 18-33 y 34-49) |
| Parametros totales | No disponible (modelo base de 30B; adaptador de 122 MiB, 494 tensores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (base en W4A8 nativo) |
| Idiomas soportados | No disponible (la model card indica "text only") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador introduce una segunda visita a las capas fisicas 18-33, de modo que el recorrido efectivo del modelo pasa a ser: capas 0-17 (visita unica), capas 18-33 (primera visita), capas 18-33 (segunda visita) y capas 34-51 (visita unica). Cada visita mantiene su propio estado KV. El adaptador anade una transformacion de entrada de rango 32, cuatro mixers y actualizaciones de rango 16 en siete proyecciones de cada capa repetida. Los pesos del modelo base se mantienen congelados en INT4 y el adaptador se aplica solo en la segunda visita.

El entrenamiento se realizo con 900 ejemplos verificados programaticamente, en el mismo orden, con cuatro ejemplos por actualizacion y 225 actualizaciones en total. El checkpoint seleccionado fue la actualizacion 150 (600 ejemplos vistos), elegida con 20 ejemplos de desarrollo antes de las comparativas independientes. El autor ejecuto la misma receta tanto en una H100 (7 min 12 s) como en una Strix Halo (1 h 37 min 30 s); el adaptador publicado es el entrenado en la Radeon. En 70 de 72 preguntas archivadas, el adaptador entrenado en H100 y el entrenado en Strix Halo produjeron secuencias de tokens identicas al ejecutarse sobre la Radeon. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generacion de texto en modo "immediate" y modo de razonamiento estandar (el runtime usa xhigh por defecto; el modo immediate emplea un lector separado).
- Seguimiento de instrucciones con orden implicito, como actualizacion de registros afirmados mediante resultados de herramientas desordenados.
- Reejecucion de capas intermedias (profundidad recurrente) para mejorar la coherencia de la respuesta final.
- Compatibilidad opcional con el asistente de decodificacion especulativa DFlash-2.
- Verificacion criptografica del adaptador mediante SHA256SUMS y scripts de validacion del runtime.
- Modo de comparacion controlada (activar o desactivar el adaptador) manteniendo prompt, modo y presupuesto de salida fijos.

## Casos de uso

- Reconciliacion de registros comerciales: el modelo puede aplicar secuencias de instrucciones (sumar cantidades, fijar valores, anadir importes) que aparecen desordenadas dentro de resultados de herramientas, escenario en el que el adaptador paso de 131/144 a 144/144 respuestas correctas en la prueba del autor.
- Sistemas de agentes con tool calling: al recibir resultados de multiples herramientas con notas irrelevantes intercaladas, la segunda pasada sobre las capas 18-33 permite consolidar el orden real de las operaciones antes de emitir la respuesta.
- Evaluacion de tecnicas de profundidad recurrente: sirve como banco de pruebas reproducible para investigadores que quieran medir el impacto de reejecutar capas en modelos cuantizados INT4, con scripts de verificacion y reporte incluidos en el runtime.
- Despliegue local en hardware AMD de consumo: su diseno para Ryzen AI Max+ 395 con 128 GB de memoria unificada y ROCm lo hace adecuado para entornos de investigacion sin GPU NVIDIA.
- Experimentos de decodificacion especulativa: la integracion opcional con DFlash-2 permite evaluar el equilibrio entre latencia y precision en un mismo worker (no-draft frente a draft).
- Validacion de pipelines de entrenamiento en hardware heterogeneo: la receta documenta la reproduccion de un entrenamiento H100 en Strix Halo con resultados casi identicos, util para equipos que trabajan solo con hardware AMD.
- Prototipado de control de revisiones: casos como "la revision mas reciente gana" con valores alternativos (Rev 9 frente a Rev 7) permiten construir pruebas unitarias del comportamiento del agente.

## Benchmarks y rendimiento

Datos publicados por el autor en dos conjuntos de 72 preguntas sinteticas cada uno (144 en total), con resultados de herramientas fijados y cabecera de respuesta final forzada, decodificacion greedy con DFlash-2 sobre Radeon 8060S:

| Configuracion | Correctas | Tokens de salida | Tiempo total |
|---|---:|---:|---:|
| Glimmer base (R5.3, una pasada) | 131/144 | 395 | 331,43 s |
| Dos pasadas con este adaptador | 144/144 | 395 | 483,13 s |

En un conjunto adicional de 42 problemas, ambos workers obtuvieron 33 aciertos, resolviendo cada uno dos que el otro fallo. El autor indica explicitamente que estas pruebas no permiten afirmar nada general sobre calidad en codigo o conversacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: entorno probado con 128 GB de memoria unificada; memoria especifica de inferencia no disponible.
- GPU verificada: Radeon 8060S (gfx1151) en Ryzen AI Max+ 395; otras GPU no estan verificadas.
- Cabe en GPU de consumo: si, en un equipo AMD Strix Halo con 128 GB de memoria unificada; en GPU de consumo NVIDIA no hay datos de soporte.
- Software: ROCm 7.14.1, Python 3.12, sistema de archivos sensible a mayusculas (el release contiene dos ficheros distintos llamados ADAPTER.json y adapter.json).
- Despliegue: exclusivamente mediante el Skeptikal Strata loop worker (release v2026.12.1) y la CLI de Hugging Face para la descarga; no compatible con vLLM, llama.cpp, Ollama, TGI ni cargadores LoRA genericos.
- Latencia observada: 483,13 s para 72 preguntas encadenadas frente a 331,43 s en configuracion base (coste adicional de 152 s por las 13 respuestas correctas extra).
- Entrenamiento: H100 en 7 min 12 s; Strix Halo en 1 h 37 min 30 s.

## Comparativa con modelos similares

| Aspecto | Este adaptador | Glimmer 1.5 30B INT4 (base) | Alternativas de loop adapter |
|---|---|---|---|
| Parametros | Adaptador de 122 MiB sobre base de 30B | 30B (INT4) | No disponible |
| Arquitectura | Capas 18-33 con doble visita | Una sola visita por capa | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento documentado | 144/144 en el conjunto del autor | 131/144 en el mismo conjunto | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Despliegue | Runtime Skeptikal Strata en Strix Halo | Runtime Skeptikal Strata | No disponible |

No se conocen en la informacion disponible otros adaptadores de profundidad recurrente comparables.

## Limitaciones y advertencias

- Estado experimental y text-only; el autor no recomienda generalizar sobre calidad en codigo o conversacion.
- Requiere el runtime Skeptikal Strata loop worker y el modelo base; los cargadores LoRA genericos no pueden aplicarlo.
- Solo verificado en AMD Strix Halo con ROCm 7.14.1 y Python 3.12; comportamiento en otras GPU desconocido.
- Necesita sistema de archivos sensible a mayusculas por la coexistencia de ADAPTER.json y adapter.json.
- Coste de inferencia mayor: 152 segundos adicionales en el conjunto de 144 preguntas, con peor caso documentado en una comprobacion SQLite perdida durante una ejecucion de codigo.
- La model card no documenta sesgos, idiomas soportados ni riesgo de alucinacion de forma explicita; dado que es un adaptador sobre un modelo base cuantizado INT4, heredaria las limitaciones del base, que no estan detalladas en la informacion disponible.
- Aunque la licencia declarada es Apache-2.0, la disponibilidad y condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4 no aparecen detalladas; conviene verificarlas antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/skeptikaltechie/Muse-Glimmer-1.5-30B-INT4-Two-Pass-Loop-Adapter
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Runtime (release v2026.12.1): https://github.com/LeoStehlik/skeptikal-strata/releases/tag/v2026.12.1
- Guia de instalacion y experimento: https://github.com/LeoStehlik/skeptikal-strata/blob/v2026.12.1/docs/GLIMMER_T2.md
- Resultados de entrenamiento y pruebas: https://github.com/LeoStehlik/qwen4-vs-qwen3.8-flash-next-coding-bakeoff/blob/6ad9c0839c1e965ad818399b6128b9655d8e8cc0/docs/glimmer-two-pass.md
- Codigo del runtime: https://github.com/LeoStehlik/skeptikal-strata/tree/v2026.12.1
- Discusion sobre diferencias entre adaptadores: https://github.com/LeoStehlik/skeptikal-strata/discussions/1
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
