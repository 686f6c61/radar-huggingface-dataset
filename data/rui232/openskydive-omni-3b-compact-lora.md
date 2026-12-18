# rui232/openskydive-omni-3b-compact-lora

## Resumen

OpenSkydive Omni-3B Compact L2 LoRA es un adaptador LoRA de bajo rango publicado por el usuario rui232 sobre el modelo base Qwen/Qwen2.5-Omni-3B. Su proposito es actuar como la capa intermedia (L2) de una arquitectura de agentes de uso de ordenador en tres niveles (L1 puerta de streaming, L2 accion local con objetivo de latencia inferior a 500 ms, L3 modelo externo de mayor tamano). En lugar de generar JSON verboso, el adaptador produce un DSL compacto de comandos (por ejemplo, `click 76 124 Notes app icon` o `key ctrl+s`), lo que reduce el numero de tokens generados aproximadamente 3x en los conjuntos de evaluacion virtual_v2 y VideoCUA.

El adaptador se entrena unicamente sobre las proyecciones de atencion y MLP del modulo thinker (el LM del modelo Omni), con las torres de audio y vision congeladas. Cuenta con 29,93 millones de parametros entrenables, el 0,631 % de los 4,74 mil millones de parametros del thinker. El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, con licencia derivada de Qwen Research. Es relevante ahora porque ejemplifica el patron de adaptadores pequenos y especializados para agentes GUI de baja latencia, aunque sus resultados actuales estan lejos del objetivo de 500 ms y su rendimiento en datos reales de escritorio (VideoCUA) es muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-Omni-3B; rango r=16, alpha=32, dropout 0,05 en proyecciones de atencion y MLP del thinker; torres de audio y vision congeladas |
| Parametros totales | 4,74 mil millones en el thinker del modelo base; adaptador LoRA de 29,93 M entrenables (0,631 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | carga en 4 bits evaluada en ablacion (4/4 aciertos exactos en 4 registros); otros tipos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | other (qwen-research), derivada de Qwen2.5-Omni-3B |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Omni-3B, un modelo multimodal con torres de audio y vision y un modulo thinker que actua como LM. El entrenamiento congela las torres de audio y vision y solo actualiza las proyecciones de atencion y MLP del thinker mediante LoRA con r=16, alpha=32 y dropout 0,05. Se usa enmascaramiento de perdida solo sobre la respuesta y un presupuesto de imagen de 262144 pixeles maximos (`--image-max-pixels 262144`), con modo compacto y chunks incluidos.

Los datos de entrenamiento consisten en una mezcla equilibrada de 256 registros: 128 de escritorio virtual v2 y 128 de VideoCUA (demostraciones reales de escritorio ServiceNow, licencia MIT, CUA-Suite, arXiv:2603.24440), con 104 fragmentos de dos acciones y 165 registros temporales con `prev_image`. Hiperparametros: 1 epoca, acumulacion de gradiente 8, tasa de aprendizaje 1e-4 con decaimiento coseno, 32 pasos de optimizador, bf16. La perdida descendio de 1,8541 a 0,7030 (media 0,9996) en 465,1 s sobre una NVIDIA RTX 5060 Ti de 16 GB, con un pico de VRAM de 12,96 GB.

La innovacion principal es el formato de salida: un DSL compacto de comandos en lugar de JSON, con una linea por comando y una linea opcional `think:`. Segun el autor, esto reduce los tokens objetivo de 35,4 a 11,7 en virtual_v2 y de 26,7 a 8,3 en VideoCUA. Tambien se corrigio el manejo de fin de secuencia (EOS explicito y cadenas de parada) para evitar que el modelo alucinara un turno "Human:" hasta agotar el limite de 40 tokens.

## Capacidades

- Generacion de texto orientada a acciones de agente GUI en formato DSL compacto.
- Razonamiento de un solo paso con linea opcional `think:` (etiquetas think).
- Percepcion visual de capturas de pantalla y frames previos (`prev_image`) gracias a la torre de vision del modelo base.
- Entrada de audio disponible en el modelo base (rollout con audio evaluado en el harness).
- Soporte de acciones como clic con coordenadas, escritura de texto, pulsaciones de teclado y finalizacion (`done`).
- Capacidad multilingue limitada a ingles y chino.
- No se documenta soporte de tool calling generico ni function calling fuera del DSL propio.

## Casos de uso

- Agentes de escritorio virtual en bucle cerrado: el adaptador genera acciones compactas de un paso a partir de capturas, pensado para tareas de 6 pasos en entornos virtuales; en la evaluacion logro 4/8 tareas cerradas en virtual_v2.
- Automatizacion de escritorio con presupuesto de latencia estricto: al reducir la salida a unos 12 tokens, la generacion cae de 3,77 s a 1,77 s en virtual_v2, lo que permite integrarlo en pipelines donde cada accion debe resolverse en menos de dos segundos.
- Capa intermedia de enrutamiento en arquitecturas de tres niveles: el adaptador actua como L2 local y delega en L3 cuando hay timeout o error de parseo, con `tier_latency_budget_ms=500`.
- Prototipado de agentes CUA sobre hardware de consumo: el entrenamiento completo cabe en una RTX 5060 Ti de 16 GB (pico 12,96 GB) y la inferencia en 4 bits se evaluo con exito, lo que facilita iterar en equipos modestos.
- Investigacion sobre formatos de accion compactos: el codigo `openskydive/compact.py` sirve como referencia para comparar DSL frente a JSON en tareas de control de interfaz.
- Evaluacion academica reproducible: el harness `training/evaluate_omni.py` permite medir exactitud de siguiente accion, parseo, rollout y latencia con datos MIT-licensed de VideoCUA.
- Integracion mediante API compatible con OpenAI: `OpenAICompatProvider(compact=True)` y `CompactAdapterProvider` convierten lineas en acciones JSON del motor, lo que simplifica el despliegue en servidores existentes.

## Benchmarks y rendimiento

| Evaluacion | Siguiente accion exacta | Parseadas | Rollout | Latencia |
|---|---|---|---|---|
| virtual_v2 (v1, sin cadenas de parada, 40 tokens) | 17/24 (70,8 %) | 24/24 | 4/8 (50 %) | 3,77 s (prep 28 ms, gen 3744 ms, 40 tok) |
| virtual_v2 (stop-fix, EOS explicito + cadenas de parada) | 17/24 (70,8 %) | 24/24 | 4/8 (50 %) | 1,77 s (prep ~30 ms, gen ~1,74 s, ~12 tok) |
| VideoCUA (v1) | 2/32 (6,2 %) | 32/32 | — | 3,60 s |
| VideoCUA (stop-fix, EOS explicito + cadenas de parada) | 2/32 (6,2 %) | 32/32 | — | 1,42 s (p50 1,49; prep 16 ms, gen 1406 ms, 8,8 tok) |
| Ablacion: `--image-max-pixels 65536`, 8 registros | 7/8 (87,5 %) | 8/8 | — | 1,57 s (p50 1,54) |
| Ablacion: carga en 4 bits, 4 registros | 4/4 (100 %) | 4/4 | — | 2,16 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4,74 mil millones de parametros en el thinker; con bf16 se situa alrededor de 10 GB mas overhead de vision y audio; la carga en 4 bits se evaluo en ablacion con exito en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: NVIDIA RTX 5060 Ti de 16 GB (usada en entrenamiento y evaluacion); para produccion con mayor throughput, A100, H100 o L40S; no hay datos especificos para otras GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5060 Ti, tanto en entrenamiento (pico 12,96 GB) como en inferencia.
- Opciones de despliegue: `transformers.generate` (naive, no batcheado) usado en las evaluaciones; el autor menciona vLLM, TensorRT-LLM y llama.cpp como ruta para alcanzar el objetivo de 500 ms, junto con atencion paginada y reutilizacion de KV entre frames.
- Latencia y throughput estimados: ~1,4-1,8 s por accion compacta de ~12 tokens con `transformers.generate`; ~8,8 tokens generados en 1406 ms en VideoCUA; no alcanza el objetivo de 500 ms. No se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Omni-3B Compact L2 LoRA (este) | 4,74B base + 29,93M LoRA | no disponible | virtual_v2 70,8 % exacta, 4/8 rollout; VideoCUA 6,2 % | qwen-research | Hugging Face, PEFT |
| Qwen/Qwen2.5-Omni-3B (base) | 4,74B thinker | no disponible | no disponible en la informacion | qwen-research | Hugging Face |
| Alternativas CUA de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros adaptadores CUA en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion pequeno: solo 256 registros de entrenamiento; el subconjunto VideoCUA cubre cuatro aplicaciones; no es un modelo de uso de ordenador de proposito general.
- Rendimiento muy bajo en VideoCUA (2/32, 6,2 % de siguiente accion exacta), lo que indica una generalizacion pobre a escritorios reales.
- Alcance del parser compacto: solo lineas de comando de un paso; el razonamiento complejo con multiples objetos debe delegarse en L3.
- Sin entrenamiento de seguridad: OpenSkydive aplica las salvaguardas de nivel 1 y 2 fuera del modelo; no desplegar politicas sin barreras equivalentes.
- Latencia por encima del objetivo: ~1,4-1,8 s con `transformers.generate`, frente a la meta de 500 ms; requiere optimizaciones de serving (atencion paginada, reutilizacion de KV, backbone hibrido SWA/MTP).
- Riesgo de alucinacion: sin cadenas de parada y EOS explicito, el modelo generaba un turno "Human:" inventado hasta el limite de tokens; es obligatorio configurar cadenas de parada.
- Idiomas limitados a ingles y chino; no se documenta soporte en castellano.
- Licencia qwen-research: restricciones para uso comercial; es un derivado de Qwen2.5-Omni-3B y hereda sus terminos.
- Datos de VideoCUA con licencia MIT (CUA-Suite): debe citarse al publicar resultados.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/rui232/openskydive-omni-3b-compact-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Documentacion de latencia y niveles: https://github.com/wr-web/openskydive/blob/main/docs/LATENCY_AND_TIERS.md
- Paper VideoCUA / CUA-Suite: arXiv:2603.24440
- Resumen de entrenamiento: `results/3b_compact_train_summary.json` (referenciado en la model card)
- Codigo del codec compacto: `openskydive/compact.py` (referenciado en la model card)
