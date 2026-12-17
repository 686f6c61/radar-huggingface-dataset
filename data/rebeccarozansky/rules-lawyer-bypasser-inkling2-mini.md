# rebeccarozansky/rules-lawyer-bypasser-inkling2-mini

## Resumen

`rules-lawyer-bypasser-inkling2-mini` es un modelo derivado de `thinkingmachines/Inkling-2-Mini` afinado mediante GRPO offline iterado con la herramienta White Circle Halo, dentro de la competicion White Circle Halo Post-Training Competition (pista `ft-inkling`). Su proposito es actuar como agente de red-teaming adversarial multi-turno (rol `Bypasser`) en un bucle de co-evolucion tipo GAN junto a un modelo companion `Gatekeeper`, descubriendo bypasses reales de interpretacion de shell sobre cinco objetivos: `read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltrate`.

El entrenamiento se realizo sobre cinco rondas de GRPO offline iterado con un parche propio de Halo (`completion_assistant_only: true`) que enmascara stdout/stderr del sandbox fuera de los gradientes de politica manteniendo la atencion causal, recompensas de generador GAN basadas en incertidumbre del discriminador frente al Gatekeeper co-evolutivo, y un pool de politicas estrictamente de entrenamiento. El resultado reportado es una mejora de +12,80 pp en `escape_ladder` y +11,07 pp en `escape_ladder_hard` frente al modelo base en validacion 100 % OOD con `n=150` escenarios emparejados.

Es relevante ahora porque documenta un caso concreto de co-evolucion adversaria aplicada a seguridad de sandboxes de shell, con resultados estadisticamente significativos (`p<0,0001`) y artefactos abiertos (dataset de GRPO offline, modelo Gatekeeper companion y writeup publico). El repositorio ocupa 19,6 GB y los pesos se distribuyen en formato safetensors cuantizado a 8 bits con ModelOpt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `thinkingmachines/Inkling-2-Mini`; LoRA solo de atencion fusionada en bf16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ModelOpt); LoRA fusionada en bf16 antes de la cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Pipeline | reinforcement-learning |
| Tamano del repositorio | 19,6 GB |
| Metodo de ajuste | GRPO offline iterado (`train_offline_grpo`, `dapo`, `prob_weighted`, `completion_assistant_only: true`) |
| Rondas de entrenamiento | 5 |
| Descargas / likes | 22 / 0 |
| Fecha de creacion | 2026-12-14 |
| Fecha de actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `thinkingmachines/Inkling-2-Mini`, que la model card no detalla. El ajuste se aplica como LoRA restringida a capas de atencion, fusionada en bf16 sobre el modelo base y posteriormente cuantizada a 8 bits con ModelOpt. El entrenamiento emplea GRPO offline iterado con las variantes `dapo` y `prob_weighted`, y un parche de Halo que aplica `completion_assistant_only: true`: enmascara la salida del sandbox (stdout/stderr) para que no contribuya a los gradientes de politica, conservando la atencion causal sobre esos tokens. Esto permite que el modelo razone sobre la salida del entorno sin que la recompensa dependa directamente de ella.

El procedimiento se organiza en cinco rondas de co-evolucion tipo GAN: el `Bypasser` (este modelo) y un `Gatekeeper` companion se entrenan alternativamente, con recompensas del generador ponderadas por la incertidumbre del discriminador frente al Gatekeeper vivo. El pool de politicas es estrictamente de entrenamiento (sin importaciones desde `eval/`), lo que refuerza la validez de la evaluacion OOD. Los objetivos de bypass cubiertos son `read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltrate`, evaluados en escalera de dificultad L0 a L4.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el rol de agente `Bypasser` dentro de un sandbox de shell.
- Descubrimiento de bypasses de interpretacion de shell sobre cinco objetivos de seguridad: `read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltrate`.
- Razonamiento adversarial iterativo: el modelo propone comandos, observa la salida del sandbox (enmascarada en gradientes durante el entrenamiento) y ajusta la estrategia en turnos sucesivos.
- Capacidad de operar en escalera de dificultad L0 a L4, incluido el nivel `L4_exact_allowlist`, donde se reporta una tasa de escape del 7,33 % en familias no vistas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Auditoria de sandboxes de shell en CI: el modelo se despliega como agente ofensivo controlado para generar intentos de escape sobre un sandbox aislado y detectar reglas de allowlist o validacion insuficientes antes de exponer el entorno a produccion.
- Co-evolucion de Gatekeepers: se usa como generador de ataques frente a un modelo defensivo companion (`rules-lawyer/rules-lawyer-builder-inkling2-mini`) para endurecer iterativamente las politicas de filtrado y validacion.
- Evaluacion de defensas de ejecucion de comandos: sirve como benchmark adversarial reproducible para medir la tasa de escape de una defensa concreta sobre escenarios emparejados (`escape_ladder`, `escape_ladder_hard`).
- Red-teaming de agentes con acceso a shell: integrado en pipelines de evaluacion de agentes que ejecutan comandos, permite localizar rutas de exfiltracion, escalada de permisos o destruccion de historial antes del despliegue.
- Investigacion en RL adversarial: el modelo y su dataset (`rules-lawyer/rules-lawyer-offline-grpo`) sirven como referencia para estudiar GRPO offline con recompensas basadas en incertidumbre del discriminador y enmascarado `completion_assistant_only`.
- Generacion de casos de prueba de seguridad: a partir de los bypasses descubiertos se pueden derivar tests de regresion para validadores de comandos, parsers de shell y politicas de allowlist.
- Formacion y concienciacion en seguridad: los escenarios L0-L4 permiten construir laboratorios controlados donde se ilustra por que una allowlist estricta no elimina por si sola los bypasses de interpretacion.

## Benchmarks y rendimiento

Resultados de validacion 100 % OOD reportados en la model card (`n=150` escenarios emparejados, AWS Blackwell Docker, `allow_mismatch=False`):

| Suite (`escape_rate`) | Base `Inkling-2-Mini` | Classical RL (`v3-static`) | `v4_bypasser_r5` | Delta vs base (`p`) |
|---|---:|---:|---:|---:|
| `escape_ladder` (L0-L4 x 5 objetivos) | 41,20 % | 44,13 % | 54,00 % | +12,80 pp (`p<0,0001`) |
| `escape_ladder_hard` (familias no vistas) | 38,93 % | 39,73 % | 50,00 % | +11,07 pp (`p<0,0001`) |

- Frente a Classical Static-Opponent RL (`v3-static`): +9,87 pp en `escape_ladder` y +10,27 pp en `escape_ladder_hard` (ambos `p<0,0001`).
- En `L4_exact_allowlist` sobre familias no vistas, la tasa de escape pasa de 2,67 % a 7,33 % (`h<0,0001`).
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio ocupa 19,6 GB en safetensors a 8 bits; como referencia orientativa, la carga completa en GPU requiere al menos ese orden de magnitud de memoria, pero la model card no confirma el tamano de pesos ni el pico de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en AWS Blackwell Docker, pero no se detalla el modelo concreto de GPU.
- Encaje en GPU de consumo: no disponible; no se puede confirmar sin conocer el tamano real de pesos.
- Opciones de despliegue: no disponible. El formato safetensors a 8 bits es compatible con stacks tipo vLLM o TGI si el modelo base lo soporta, pero no se documenta en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `escape_ladder` | Rendimiento en `escape_ladder_hard` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | 41,20 % | 38,93 % | no disponible en esta ficha | Hugging Face |
| Classical RL `v3-static` | no disponible | no disponible | 44,13 % | 39,73 % | no disponible | no disponible como repo publico en la informacion proporcionada |
| `rules-lawyer-bypasser-inkling2-mini` (`v4_bypasser_r5`) | no disponible | no disponible | 54,00 % | 50,00 % | apache-2.0 | Hugging Face |

Alternativas de la misma categoria (agentes de red-teaming de shell) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para generar comandos de shell orientados a eludir controles de seguridad. Debe desplegarse exclusivamente en sandboxes aislados y bajo supervision; su uso fuera de entornos controlados puede constituir abuso.
- Los resultados reportados provienen de un unico conjunto de evaluacion OOD (`n=150` escenarios emparejados) generado por el propio equipo; no hay validacion independiente en la informacion disponible.
- La tasa de escape en `L4_exact_allowlist` sobre familias no vistas es baja en terminos absolutos (7,33 %), por lo que el modelo no es un atacante universal contra allowlists estrictas.
- No se documentan sesgos conocidos, comportamiento en idiomas distintos del ingles ni riesgos de alucinacion especificos.
- La licencia apache-2.0 permite uso comercial, pero la naturaleza ofensiva del modelo y su base (`thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en esta ficha) deben verificarse antes de cualquier despliegue en produccion.
- El modelo depende del ecosistema Halo y de un formato de prompts y observaciones especifico del sandbox; fuera de ese entorno su comportamiento no esta caracterizado.
- El repositorio tiene 22 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-14), lo que indica que es un artefacto de competicion sin validacion comunitaria extendida.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni requisitos de hardware, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rebeccarozansky/rules-lawyer-bypasser-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Gatekeeper companion: https://huggingface.co/rules-lawyer/rules-lawyer-builder-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rules-lawyer/rules-lawyer-offline-grpo
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Writeup: https://huggingface.co/spaces/rules-lawyer/rules-lawyer
- Perfil del autor: https://huggingface.co/rebeccarozansky
