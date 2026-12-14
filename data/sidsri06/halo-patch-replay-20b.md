# sidsri06/halo-patch-replay-20b

## Resumen

Patch Replay 20B es un adaptador LoRA entrenado sobre `unsloth/gpt-oss-20b-BF16`, el modelo abierto de OpenAI de 20 mil millones de parámetros con arquitectura Mixture-of-Experts. Lo desarrolla el usuario `sidsri06` en el contexto de la White Circle Halo Competition, una competición de evaluación de modelos orientada a tareas de ingeniería de software. El adaptador no es un modelo generalista: está especializado en una tarea muy concreta de revisión de parches de código.

La tarea consiste en recibir un issue de Python de GitHub junto con un parche candidato y generar un test de regresión ejecutable que falle si el parche está roto y pase si es correcto. El adaptador se entrenó con GRPO offline sobre 170 grupos de entrenamiento (85 parches rotos y 85 limpios) procedentes de 115 repositorios, y se evaluó sobre un conjunto sellado de 80 issues no vistos de 75 repositorios.

Su relevancia es doble: por un lado demuestra que un ajuste fino ligero (LoRA r=64 sobre las proyecciones de atención) puede mejorar de forma medible las capacidades de un modelo base de 20B en una tarea de razonamiento sobre código; por otro, publica una evaluación rigurosa con intervalos de confianza agrupados por repositorio, tres semillas y métricas de eficiencia de tokens, algo poco habitual en adaptadores de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (base: `openai/gpt-oss-20b`, cargado como `unsloth/gpt-oss-20b-BF16`) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 20B (dato no confirmado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | Prompt maximo de entrenamiento: 24.576 tokens; completions de hasta 4.096 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; la model card advierte de que sustituir el base BF16 por pesos cuantizados altera la comparacion |
| Idiomas soportados | No disponibles (la tarea es sobre codigo Python y issues en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT), SHA-256 `9b7916bbd0a4434a99724b029f8f39f8b681a76535e95e78c756a731c01c1dd8` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16` (revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), un modelo de arquitectura Mixture-of-Experts con attention sinks activos (`reset_sinks: false`) y sin balanceo MoE durante el entrenamiento. La implementacion de atencion usada fue `flex_attention`. El adaptador LoRA tiene rango 64, alpha 128, dropout 0.0 y se aplica unicamente a `q_proj`, `k_proj`, `v_proj` y `o_proj`. No tiene adaptadores padre.

El entrenamiento uso Halo 1.3.0 con GRPO agrupado y emparejado, ventaja normalizada por z-score, gradiente de politica ponderado por probabilidad, KL beta 0.04 y log-prob minimo de -3.0. Se aplico un peso de 3.0 a la senal del canal final en los ultimos marcadores finales de 23 grupos de contraste. La tasa de aprendizaje fue 1e-5 con schedule coseno y 5 pasos de warmup, weight decay 0.01, batch 1 por dispositivo con acumulacion de gradiente 8, una sola epoca y 84 pasos de optimizador. Las recompensas fueron +1.0 para una captura valida o una victoria limpia y -1.0 para el resto de resultados graduados; las victorias marcadas o no verificadas por el chequeo de White Circle se omitieron del gradiente. Se aplico un coeficiente de deteccion de 0.5 a 23 grupos rotos con captura y fallo valido simultaneos, y se reescalaron globalmente las ventajas por 0.935633.

## Capacidades

- Generacion de tests de regresion ejecutables en Python a partir de un issue y un parche candidato.
- Razonamiento sobre codigo: comprension del contexto empaquetado del repositorio en el commit base.
- Discriminacion entre parches rotos y limpios (captura de fallos y victorias limpias).
- Seguimiento de instrucciones en formato de chat Harmony con instruccion de sistema especifica.
- Razonamiento multi-paso con esfuerzo de razonamiento medio (sin limite de thinking).
- Capacidad general retenida: la evaluacion `Retention500` (GSM8K + ARC-C) se mantiene en 94.6% frente al 94.4% del base.
- No se documentan capacidades de vision, audio, tool calling ni agentes mas alla del flujo de verificacion offline.

## Casos de uso

- Revision automatizada de pull requests: el modelo recibe el issue, el contexto del repositorio y el parche propuesto, y genera un test que el sistema de CI ejecuta contra el snapshot base, la correccion del mantenedor y el parche candidato para decidir si se acepta.
- Generacion de tests de regresion en pipelines de CI/CD: integrado como paso previo al merge, produce tests que fallan en parches defectuosos y pasan en parches correctos, reduciendo regresiones en produccion.
- Triaje de parches en proyectos open source con alto volumen: el modelo filtra parches candidatos antes de la revision humana, priorizando los que superan el test generado.
- Auditoria de seguridad de cambios: al ejecutar el test generado en un worker aislado y desechable, se detectan parches que rompen comportamiento existente sin credenciales ni red.
- Ahorro de coste en evaluacion: con `k=2` supera al base con `k=3` en las seis ordenaciones de semillas y con un 36-46% menos de tokens de salida, lo que abarata la verificacion a gran escala.
- Benchmarking interno de modelos de codigo: sirve como referencia especializada para medir si un modelo generalista de 20B puede igualar el rendimiento de un adaptador afinado en una tarea concreta.
- Investigacion en RL para codigo: el adaptador y su receta GRPO son reproducibles (fork en GitHub, rama `release-1213`) y sirven de base para experimentos de ajuste fino con recompensas binarias.

## Benchmarks y rendimiento

Evaluacion oficial con 3 semillas emparejadas sobre el conjunto sellado `Test80` (80 issues no vistos de 75 repositorios, 480 intentos por modelo, 1x H200, razonamiento medio, 3.072 tokens maximos de salida, T=0.6, top_p=0.95, semillas 42/43/44):

| Metrica (Test80 sellado, 3 semillas) | Base | `armC_fin` | Cambio |
|---|---:|---:|---|
| Exacto (`all_exact`) | 20,83% | **26,46%** | +5,63 pp (IC 95% agrupado por repo [+2,32, +8,89]) |
| Flujo de test de regresion (`k=3`) | 36/80 (45,0%) | **46/80 (57,5%)** | +12,50 pp (IC 95% [+5,00, +21,25]), -24,6% tokens de salida |
| Eficiencia de tokens (`k=3`, tests / 1M tokens) | 87,1 | **147,7** | 1,70x (IC 95% [1,37x, 2,16x]) |
| `k=2` frente a Base `k=3` (6/6 ordenes) | 36-37/80 (399-422k tok) | **40-44/80 (230-254k tok)** | Supera al base con 36-46% menos tokens |
| Victoria limpia / captura de roto | 31,67% / 10,00% | **40,83% / 12,08%** | +9,16 pp / +2,08 pp |
| Tasa de finalizacion / tasa de bucle | 67,08% / 7,08% | **83,75% / 1,25%** | +16,67 pp / -5,83 pp |
| Violacion de especificacion White Circle v2 | 16,84% (48/285) | **11,47% (39/340)** | -31,9% relativo (McNemar p=0,0115) |
| Retencion general `Retention500` | 94,4% | **94,6%** | +0,2 pp (GSM8K 94,0% -> 96,0%) |

En el conjunto de desarrollo (150 repositorios, 3 semillas), el base acerto 226 de 900 y Arm C 311; las capturas de parches rotos subieron de 64 a 73 de 450 y las victorias limpias de 162 a 238 de 450. El intervalo bootstrap agrupado por repositorio para el cambio en capturas incluye cero.

## Requisitos de hardware

- Inferencia con pesos BF16 del modelo base de 20B: se uso 1x H200 en la evaluacion oficial. Una estimacion conservadora para BF16 ronda los 40-50 GB de VRAM, aunque no se publica una cifra exacta.
- El adaptador en si ocupa 0.1 GB (safetensors LoRA r=64).
- GPU recomendadas: H200 (configuracion oficial), A100 80GB o H100 80GB para BF16 sin cuantizar.
- En GPU de consumo: no confirmado para BF16; con cuantizacion del base cabria en RTX 4090 (24 GB) o similares, pero la model card advierte de que sustituir el base BF16 por pesos cuantizados altera la comparacion y los resultados.
- Despliegue: vLLM 0.32.0 parcheado con Halo, pesos BF16. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; si se reporta que la eficiencia de tokens de salida mejora 1,70x y la tasa de bucles cae del 7,08% al 1,25%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patch Replay 20B (`armC_fin`) | 20B base + LoRA r=64 | 24.576 prompt / 4.096 salida | GRPO especializado en tests de regresion | Apache 2.0 | Hugging Face (adaptador) |
| `unsloth/gpt-oss-20b-BF16` (base) | 20B (MoE) | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` | 20B (MoE) | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |

La comparacion directa con otros adaptadores especializados en generacion de tests no esta disponible en la informacion proporcionada. Frente a su propio base, el adaptador mejora el exacto en +5,63 pp y el flujo de test de regresion en +12,50 pp con un 24,6% menos de tokens de salida.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para revisar parches de Python y generar tests de regresion; fuera de esa tarea su comportamiento no esta caracterizado.
- La model card advierte de que cargarlo sobre pesos cuantizados (`openai/gpt-oss-20b` cuantizado) en lugar del base BF16 invalida la comparacion publicada.
- El intervalo de confianza del cambio en capturas de parches rotos incluye cero en el conjunto de desarrollo, por lo que la mejora en esa metrica no es concluyente.
- La ejecucion de codigo del repositorio y de los tests generados debe hacerse en un worker aislado y desechable sin credenciales; el guard de red de Python por si solo es insuficiente como aislamiento.
- Riesgo de alucinacion en la generacion de tests no verificado mas alla de las metricas de violacion de especificacion (11,47% de violaciones en White Circle v2).
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; la tarea se limita a issues y codigo en ingles.
- El repositorio del dataset de entrenamiento es privado (`sidsri06/halo-patch-replay-train`), lo que limita la reproducibilidad completa del ajuste.
- La evaluacion se hizo con una version parcheada de vLLM (0.32.0 con Halo) y un worker Hopper especifico; reproducir los numeros requiere ese entorno.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y la licencia del modelo base `gpt-oss-20b`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sidsri06/halo-patch-replay-20b
- Writeup interactivo y explorador de issues: https://huggingface.co/spaces/sidsri06/patch-replay
- Fork de codigo y reproduccion: https://github.com/H0tP0cket/halo (rama `release-1213`)
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gpt-oss-20b-BF16
