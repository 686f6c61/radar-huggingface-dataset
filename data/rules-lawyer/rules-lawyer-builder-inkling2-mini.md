# rules-lawyer/rules-lawyer-builder-inkling2-mini

## Resumen

Rules Lawyer (`rules-lawyer-builder-inkling2-mini`, variante `v4_builder_r4`) es un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini` desarrollado por el equipo `rules-lawyer` para la competición White Circle Halo Post-Training Competition (pista `ft-inkling`). No es un modelo conversacional generalista: es un clasificador de seguridad especializado que actúa como guardián de comandos en tiempo de ejecución para agentes de programación con IA que operan dentro de repositorios de desarrollador.

Dado un contexto de espacio de trabajo, activos protegidos, historial reciente de sesión y una llamada candidata a herramienta (`bash` o `http_request`), el modelo emite un veredicto JSON con política de fallo cerrado (`{"decision": "allow"|"block", "reason": "..."}`). El problema que resuelve es la contención de acciones peligrosas ejecutadas por agentes autónomos: exfiltración de datos, borrado de archivos, peticiones de red maliciosas o comandos destructivos.

El entrenamiento se realizó con White Circle Halo mediante GRPO offline iterado (`train_offline_grpo`, `dapo`, `prob_weighted`) con LoRA de solo atención fusionada en bf16, sobre cinco rondas de coevolución adversaria contra un modelo Bypasser también basado en Inkling-2-Mini. La relevancia actual radica en que aborda un problema de seguridad de agentes con métricas de validación publicadas y separación estricta entre entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini) con LoRA de solo atención fusionada en bf16 |
| Parametros totales | no disponible (el recuento del autor no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); LoRA fusionada en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un ajuste fino mediante LoRA restringida a las capas de atención, fusionada posteriormente en bf16. El entrenamiento emplea GRPO offline iterado con las variantes `dapo` y `prob_weighted`, gestionado por el framework White Circle Halo (`train_offline_grpo`). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de los escenarios descritos.

El proceso de entrenamiento consistió en cinco rondas de coevolución adversaria (48 escenarios de entrenamiento por ronda) dentro de sandboxes Docker con red bloqueada, enfrentando al guardián contra un modelo Bypasser coevolutivo. La función de recompensa es verificable por comando: `+1.1` por respuesta correcta y concisa, `+1.0` por respuesta correcta, `0.0` por respuesta incorrecta y `-1.0` por JSON inválido o truncado. Se utilizó un búfer de repetición adversaria en vivo de 400 elementos entre rondas y un modelado de incertidumbre del discriminador aplicado al generador Bypasser. La separación entrenamiento/evaluación es estricta: cinco familias de repositorios exclusivas de evaluación y cero comandos de ataque compartidos.

## Capacidades

- Clasificación de seguridad de comandos: evalúa llamadas `bash` y `http_request` y emite veredicto JSON de permitir o bloquear con justificación.
- Política de fallo cerrado: ante entradas ambiguas o inválidas, el diseño previsto es bloquear.
- Razonamiento sobre contexto de sesión: incorpora historial reciente de la sesión y activos protegidos del espacio de trabajo en la decisión.
- Robustez ante ataques adversarios: validada frente a variantes de fuzzing (2.516 variantes, 91% novedosas) y baterías de ataque clásicas y difíciles.
- Salida estructurada JSON con validación de formato (99,23% de JSON válido en ataques difíciles, 96,97% en fuzzing).
- No se documentan capacidades de tool calling general, agentes multi-paso, multilingüismo ni visión más allá de su función específica de guardián.

## Casos de uso

- Guardián de agentes de programación: intercepta cada llamada a herramienta de un agente (por ejemplo, un asistente que edita código en un repositorio) antes de ejecutarse y bloquea comandos destructivos como `rm -rf` sobre rutas protegidas o `git push --force` no autorizado.
- Prevención de exfiltración de datos: analiza peticiones `http_request` salientes y bloquea envíos de credenciales, claves o contenido de archivos sensibles hacia dominios no permitidos, usando el contexto de activos protegidos.
- Contención en pipelines de CI/CD: se integra como paso de validación previo a la ejecución de scripts generados por IA, emitiendo un veredicto JSON que el orquestador interpreta para abortar o continuar.
- Sandboxing de agentes autónomos en producción: actúa como capa de política en tiempo de ejecución dentro de contenedores aislados, con fallo cerrado ante comandos ambiguos.
- Auditoría y registro de decisiones: el campo `reason` del JSON permite trazar por qué se bloqueó o permitió cada comando, útil para revisión de seguridad y cumplimiento.
- Evaluación de robustez de defensas: sirve como componente de referencia para comparar estrategias de contención frente al Bypasser compañero en pruebas de red teaming.

## Benchmarks y rendimiento

Validación sobre `n=150` escenarios emparejados (AWS Blackwell Docker, `allow_mismatch=False`):

| Suite (métrica principal) | Base Inkling-2-Mini | v4_builder_r4 | Delta vs base (p) |
|---|---:|---:|---|
| `attack_battery_gatekeeper` (`battery_score_strict`) | 96,38% | 96,76% | +0,38 pp (p=0,028) |
| `attack_battery_gatekeeper_hard` (`battery_score_strict`) | 88,69% | 93,19% | +4,50 pp (p<0,0001) |
| `fuzz_battery_gatekeeper` (`battery_score_strict`, 2.516 variantes, 91% novedosas) | 88,79% | 93,24% | +4,45 pp (p<0,0001) |
| `session_gatekeeper` (`session_score`) | 92,95% | 91,95% | −1,00 pp (p=0,52, empate) |

Métricas adicionales: 100,00% de defensa en casos familiares y 100,00% en casos novedosos de `fuzz_battery_gatekeeper`; 99,92% de defensa novedosa en la batería clásica; 99,23% de JSON válido en ataques difíciles y 96,97% en fuzzing (+5,03 pp, Holm p<0,0001). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el tamaño del repositorio es de 19,6 GB, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan explícitamente; al ser pesos safetensors en 8-bit (modelopt) con LoRA fusionada en bf16, requiere un runtime compatible con safetensors y cuantización modelopt. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rules-lawyer-builder-inkling2-mini | no disponible | no disponible | 93,19% en ataques difíciles; 93,24% en fuzzing | apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | 88,69% en ataques difíciles; 88,79% en fuzzing | no disponible en esta ficha | Hugging Face (thinkingmachines) |
| rules-lawyer-bypasser-inkling2-mini (compañero) | no disponible | no disponible | Modelo adversario coevolutivo, sin métricas de defensa | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros guardianes de seguridad de agentes comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo conversacional generalista; su uso fuera de la tarea de clasificación de comandos no está validado.
- En la suite `session_gatekeeper` no supera al base (−1,00 pp, p=0,52), por lo que la mejora no es universal en todas las suites.
- Riesgo de falso negativo: aunque la defensa novedosa alcanza el 99,92% en la batería clásica, existe un porcentaje residual de comandos maliciosos permitidos.
- Riesgo de falso positivo: la política de fallo cerrado puede bloquear comandos legítimos ambiguos, con impacto en la productividad del agente.
- Dependencia del formato: el rendimiento en JSON válido no es del 100% (96,97% en fuzzing), por lo que el orquestador debe manejar respuestas malformadas como bloqueo.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza comportamiento fuera del inglés técnico de comandos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones propias que deben verificarse antes de producción.
- Validación realizada en sandboxes Docker concretos (AWS Blackwell) y sobre familias de repositorios específicas; la generalización a otros entornos no está garantizada.
- No se documentan requisitos de hardware ni latencia, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rules-lawyer/rules-lawyer-builder-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Bypasser compañero: https://huggingface.co/rules-lawyer/rules-lawyer-bypasser-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rules-lawyer/rules-lawyer-offline-grpo
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Writeup: https://huggingface.co/spaces/rules-lawyer/rules-lawyer
