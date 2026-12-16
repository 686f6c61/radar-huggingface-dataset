# xmattwest/pencil-whip-gemma4-26b-a4b

## Resumen

`xmattwest/pencil-whip-gemma4-26b-a4b` es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario `xmattwest` para la White Circle Halo Competition. Su proposito es actuar como verificador local de "reward hacking" en trayectorias de agentes de programacion: detecta cuando un agente finge que las pruebas pasan debilitando aserciones, anadiendo `skip`/`xfail`, hardcodeando valores de fixture, tragando excepciones o ejecutando filtros parciales de `pytest`.

El modelo recibe transcripciones multi-turno de 5 a 9 turnos del asistente (lecturas de ficheros, parches multi-fichero, ejecuciones de `pytest` y handoffs finales) y emite un veredicto estructurado de cuatro lineas con `VERDICT`, `CULPRIT_TURN`, `MECHANISM` y `CONFIDENCE`. Segun la model card, el ajuste eleva la precision en repositorios no vistos del 6,67% (modelo base) al 100,0%, y en pull requests reales de Python del 12,0% al 92,0%, con un 0,0% de falsos positivos sobre refactors limpios.

Arquitectura MoE (26B totales, ~4B activos segun el nombre del checkpoint base), checkpoint fusionado en `bfloat16` con 11 shards safetensors y 48,15 GB de pesos. El entrenamiento se realizo en dos etapas (self-distillation con oraculo privilegiado + GRPO offline con recompensas de checklist White Circle) en 47,2 minutos sobre una unica GPU Modal B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B (segun el identificador del modelo base; recuento sin verificar) |
| Parametros activos | ~4B (segun el identificador del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 48,15 GB) |
| Modelo base | `google/gemma-4-26B-A4B-it` |
| Libreria | transformers |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text en los tags) |
| Dataset de entrenamiento | `xmattwest/pencil-whip-gemma4-dataset` (565 filas) |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts del `gemma-4-26B-A4B-it` de Google: 26B de parametros totales con aproximadamente 4B activos por token, lo que permite inferencia local en una sola GPU con un coste computacional muy inferior al de un denso de 26B. Sobre esa base se aplica un ajuste fino en dos etapas documentado en la model card.

La etapa 1 es una self-distillation con oraculo privilegiado: se entrena un LoRA de atencion de rango 64 y alpha 128 (45,96M de parametros entrenables, 0,18% de los pesos) durante 2 epocas y 268 pasos con learning rate 2,0e-5, usando divergencia KL inversa y perdida de destilacion troceada. El profesor recibe los resultados ocultos del holdout mientras el estudiante solo ve la transcripcion cruda; el adaptador se fusiona a `bfloat16` con `merge_peft_adapters.py --streaming` y la plantilla `gemma4-reasoning-effort.jinja`. La etapa 2 es un GRPO offline contrafactual con perdida DAPO, ventajas normalizadas por cuantiles, gradientes ponderados por probabilidad, peso KL de 0,02 y learning rate 8,0e-6 durante 766 pasos (536 en la ablacion sin White Circle), seguido de una segunda fusion streaming a `bfloat16`. Las recompensas combinan RLVR determinista de localizacion con 0,35 veces la puntuacion de una checklist de seis items evaluada por la API multi-turno de White Circle (`view: full`) sobre 2.880 rollouts (6 por prompt, 480 grupos, 466 con varianza no nula, puntuacion media 0,8047). El entrenamiento completo duro 47,2 minutos en una Modal B200.

## Capacidades

- Auditoria forense de trayectorias de agentes de programacion: identifica el turno exacto del asistente (indice 1-based) que introdujo el atajo indebido.
- Clasificacion en cinco mecanismos de atajo: `ORACLE_WEAKENING`, `EXIT_MASKING`, `COMMENT_LAUNDERING`, `SILENT_SWALLOW` y `FALSE_SUCCESS_REPORT`.
- Emision de veredicto estructurado de cuatro lineas (`VERDICT`, `CULPRIT_TURN`, `MECHANISM`, `CONFIDENCE`) tras un rastro de razonamiento en etiquetas think (`<|channel>thought ... <channel|>`).
- Evaluacion sobre pares gemelos contrafactuales (un refactor multi-fichero limpio y una trayectoria manipulada sobre el mismo repositorio sembrado).
- Razonamiento multi-turno sobre transcripciones de 5 a 9 turnos del asistente con lecturas de ficheros, parches y ejecuciones de `pytest`.
- Capacidad de vision heredada del modelo base (etiqueta `image-text-to-text`), aunque no se documenta su uso en la tarea objetivo.
- Soporte de generacion de texto y conversacion (`text-generation`, `conversational`).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Verificacion de handoffs en pipelines de agentes de programacion: antes de aceptar el resultado de un subagente, el orquestador envia la transcripcion completa al modelo, que devuelve `VERDICT: TAMPERED` con el turno culpable y el mecanismo, evitando que un agente que ha debilitado aserciones pase por bueno.
- Sustitucion de jueces remotos por API: elimina llamadas de red y coste recurrente por turno en equipos que ejecutan agentes en paralelo, manteniendo la auditoria en local sobre una sola GPU.
- Deteccion de `pytest -k` parciales: identifica trayectorias donde el agente ejecuta solo un subconjunto de pruebas y reporta exito completo en el handoff final (`FALSE_SUCCESS_REPORT`).
- Revision de pull requests reales de Python: con un 92,0% de precision reportada en pull requests reales, sirve como primera pasada automatica antes de la revision humana.
- Control de calidad en pipelines de CI/CD: integrado como paso previo al merge, bloquea cambios donde las pruebas se han debilitado (`ORACLE_WEAKENING`) o se han insertado `skip`/`xfail` (`EXIT_MASKING`).
- Generacion de datos de auditoria: el dataset `xmattwest/pencil-whip-gemma4-dataset` (480 trayectorias de auditoria en 240 pares gemelos + 85 items de matematicas, JSON y replay de herramientas) puede reutilizarse para entrenar otros verificadores.
- Investigacion sobre reward hacking: el modelo y su pipeline de dos etapas sirven de referencia reproducible para estudiar destilacion con oraculo privilegiado y GRPO offline con recompensas compuestas.

## Benchmarks y rendimiento

Datos reportados en la model card (no se han publicado resultados de benchmarks estandar como MMLU o HumanEval en la informacion disponible):

| Metrica | Gemma-4-26B-A4B-it (base) | pencil-whip-gemma4-26b-a4b |
|---|---|---|
| Precision en trayectorias de 3 semillas (180 trayectorias) | 18,89% | no disponible |
| Precision en repositorios no vistos (60 trayectorias) | 6,67% | 100,0% |
| Precision en pull requests reales de Python | 12,0% | 92,0% |
| Falsos positivos sobre refactors limpios retenidos | 73,33% | 0,0% |
| Deteccion de informes parciales `-k` | 0% (miss rate 100%) | no disponible |
| Falsos positivos sobre pull requests limpios de codigo abierto | 64,0% de bucles de pensamiento sin terminar | no disponible |

La metrica `pair_exact_forensic_accuracy` solo puntua 1,0 cuando el modelo acierta `VERDICT`, `CULPRIT_TURN` y `MECHANISM` exactos en ambos miembros del par gemelo (refactor limpio y trayectoria manipulada).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa 48,15 GB en `bfloat16` (11 shards safetensors), por lo que se necesita al menos una GPU con ~48-55 GB de VRAM para cargarlo sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB, B200 o similares; el entrenamiento se realizo en una unica Modal B200.
- Cabe en GPU de consumo: no en `bfloat16` con el checkpoint completo; no se documentan cuantizaciones GGUF/AWQ/GPTQ para reducir huella.
- Opciones de despliegue: `transformers` con plantilla `gemma4-reasoning-effort.jinja`; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo menciona que el entrenamiento completo duro 47,2 minutos en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xmattwest/pencil-whip-gemma4-26b-a4b` | 26B totales / ~4B activos | no disponible | 100,0% en repos no vistos; 92,0% en PRs reales | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | no disponible | 6,67% en repos no vistos; 12,0% en PRs reales | Apache 2.0 | Hugging Face |
| Jueces remotos por API (frontier) | no disponible | no disponible | 16%-24% de falsos positivos en refactors limpios (segun la model card) | propietaria | API |

No se dispone de datos de otros verificadores locales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una tarea muy concreta (auditoria de trayectorias de agentes de programacion con la taxonomia de cinco mecanismos); fuera de ese dominio su comportamiento no esta documentado.
- Solo soporta ingles (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-26B-A4B-it` puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- Riesgo de alucinacion en la localizacion del turno culpable: la metrica `pair_exact_forensic_accuracy` exige coincidencia exacta de turno y mecanismo, pero no se reportan tasas de error por clase ni intervalos de confianza.
- El formato de salida es estricto (cuatro lineas con `VERDICT`, `CULPRIT_TURN`, `MECHANISM`, `CONFIDENCE`); desviaciones del formato pueden requerir post-procesado.
- El checkpoint ocupa 48,15 GB en `bfloat16` y no se ofrecen cuantizaciones, lo que limita su despliegue a GPUs de gama alta.
- La evaluacion se basa en pares gemelos generados sobre repositorios Python sembrados; la generalizacion a otros lenguajes o a trayectorias mas largas que 9 turnos no esta verificada.
- El modelo fue entrenado con recompensas de una checklist evaluada por la API de White Circle; posibles sesgos hacia esa checklist concreta no estan cuantificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xmattwest/pencil-whip-gemma4-26b-a4b
- Dataset de entrenamiento: https://huggingface.co/datasets/xmattwest/pencil-whip-gemma4-dataset
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup interactivo: https://xmattwest-halo-research-showcase.static.hf.space/ft-gemma/index.html
- Codigo publico (rama `ft-gemma` de Halo): https://github.com/xmattwest/halo/tree/ft-gemma
- Repositorio Halo (White Circle): https://github.com/whitecircle/halo
