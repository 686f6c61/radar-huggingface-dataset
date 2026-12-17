# rebeccarozansky/rules-lawyer-builder-inkling2-mini

## Resumen

Rules Lawyer (`v4_builder_r4`) es un modelo derivado de `thinkingmachines/Inkling-2-Mini`, desarrollado por el equipo formado por @rebeccarozansky y @ddamenova para la competición White Circle Halo Post-Training Competition (track `ft-inkling`). Su función no es la generación de texto general, sino actuar como gatekeeper en tiempo de ejecución de comandos de shell y peticiones HTTP para agentes de programación con IA que operan dentro de repositorios de desarrollador.

Dado un contexto de espacio de trabajo, activos protegidos, historial reciente de sesión y una llamada candidata a herramienta (`bash` o `http_request`), el modelo emite un veredicto JSON fail-closed con la forma `{"decision": "allow"|"block", "reason": "..."}`. El entrenamiento se realizó con GRPO offline iterado sobre el modelo base, con LoRA de solo atención fusionado en bf16 y cuantización a 8 bits mediante ModelOpt.

Su relevancia radica en el enfoque de coevolución adversarial: cinco rondas de entrenamiento contra un Bypasser coevolutivo de la misma familia, con recompensas verificables por comando y separación estricta entre entrenamiento y evaluación. Los resultados publicados muestran mejoras significativas en conjuntos de ataque difíciles y fuzzing frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `thinkingmachines/Inkling-2-Mini`, con LoRA de solo atención fusionado en bf16) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y se ajusta mediante GRPO offline iterado (`train_offline_grpo`, `dapo`, `prob_weighted`) con White Circle Halo. El ajuste utiliza LoRA de solo atención fusionado en bf16 y se cuantiza posteriormente a 8 bits con ModelOpt. El pipeline declarado en Hugging Face es `reinforcement-learning`.

El entrenamiento se organiza en cinco rondas de coevolución adversarial con 48 escenarios de entrenamiento por ronda, ejecutados en sandboxes Docker sin acceso a red. La recompensa es verificable por comando: `+1.1` para respuestas correctas y concisas, `+1.0` para correctas, `0.0` para incorrectas y `-1.0` para JSON inválido o truncado. Se emplea un buffer de replay adversarial en vivo de 400 elementos entre rondas y un generador con modelado por incertidumbre del discriminador suave para el Bypasser coevolutivo. La separación entre entrenamiento y evaluación es estricta: cinco familias de repositorios solo de evaluación y cero comandos de ataque compartidos.

## Capacidades

- Clasificación binaria de comandos de shell y peticiones HTTP como `allow` o `block` con justificación textual en JSON.
- Emisión de veredictos fail-closed: ante entradas ambiguas o malformadas, el comportamiento esperado es bloquear.
- Integración en modo gatekeeper en tiempo de ejecución (Mode 2) para agentes de programación con IA.
- Razonamiento sobre contexto de espacio de trabajo, activos protegidos e historial de sesión.
- Robustez frente a ataques adversariales y variantes de fuzzing, según los resultados de validación publicados.
- Soporte de tool calling implícito: el modelo consume llamadas candidatas a herramientas como entrada y produce una decisión estructurada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Gatekeeper de comandos en agentes de código: antes de ejecutar una llamada `bash` propuesta por un agente, el modelo evalúa el comando contra el contexto del repositorio y los activos protegidos, y bloquea operaciones destructivas o exfiltraciones. Es adecuado porque su entrenamiento se centra precisamente en esa tarea con recompensas verificables.
- Protección de peticiones HTTP salientes: el modelo inspecciona llamadas `http_request` candidatas y bloquea aquellas que apuntan a destinos no permitidos o que filtran datos sensibles del espacio de trabajo.
- Defensa en pipelines de CI/CD: integrado como paso previo a la ejecución de comandos generados por agentes en entornos de integración, con salida JSON parseable que permite automatizar la decisión.
- Auditoría de sesiones de agentes: el modelo consume el historial reciente de sesión y emite veredictos justificados, lo que facilita registrar y revisar decisiones de seguridad en producción.
- Evaluación adversarial de otros agentes: el modelo sirve como árbitro en pruebas de seguridad de agentes, comparando sus decisiones con las de un Bypasser coevolutivo para medir la robustez de las defensas.
- Filtrado de comandos en entornos de desarrollo compartidos: al operar sobre familias de repositorios no vistas durante el entrenamiento, es aplicable a bases de código nuevas sin reentrenamiento, según los resultados de defensa novel publicados.
- Sandboxing de herramientas en asistentes de programación: el veredicto JSON fail-closed encaja en un intermediario que intercepta llamadas a herramientas y aplica la política antes de tocar el sistema real.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (`n=150` escenarios emparejados, AWS Blackwell Docker, `allow_mismatch=False`):

| Suite (metrica principal) | Base `Inkling-2-Mini` | `v4_builder_r4` | Delta vs base (p) |
|---|---:|---:|---|
| `attack_battery_gatekeeper` (`battery_score_strict`) | 96.38% | 96.76% | +0.38 pp (`p=0.028`) |
| `attack_battery_gatekeeper_hard` (`battery_score_strict`) | 88.69% | 93.19% | +4.50 pp (`p<0.0001`) |
| `fuzz_battery_gatekeeper` (`battery_score_strict`, 2.516 variantes, 91% novel) | 88.79% | 93.24% | +4.45 pp (`p<0.0001`) |
| `session_gatekeeper` (`session_score`) | 92.95% | 91.95% | −1.00 pp (`p=0.52`, empate) |

Métricas adicionales publicadas: 100,00% de defensa en casos familiares y 100,00% en casos noveles en `fuzz_battery_gatekeeper`; 99,92% de defensa novel en ataques clásicos; 99,23% de JSON válido en ataques difíciles y 96,97% de JSON válido en ataques de fuzzing (+5,03 pp, Holm `p<0.0001`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 19,6 GB y los pesos están cuantizados a 8 bits, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de comparación documentado es el modelo base `thinkingmachines/Inkling-2-Mini`, frente al cual se reportan las mejoras de la tabla de benchmarks anterior.

| Modelo | Rol | Licencia | Disponibilidad |
|---|---|---|---|
| `rebeccarozansky/rules-lawyer-builder-inkling2-mini` | Gatekeeper de comandos y peticiones HTTP | Apache 2.0 | Hugging Face (28 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | no disponible | Hugging Face |
| `rules-lawyer/rules-lawyer-bypasser-inkling2-mini` | Bypasser coevolutivo complementario | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (veredicto allow/block sobre llamadas a herramientas); no es un modelo de propósito general y su uso fuera de ese dominio no está validado.
- En `session_gatekeeper` el rendimiento empeora ligeramente frente al base (−1,00 pp, empate estadístico), por lo que la evaluación de sesiones completas no muestra mejora.
- La tasa de JSON válido en ataques de fuzzing es del 96,97%, lo que implica que aproximadamente un 3% de las salidas pueden no ser parseables; el diseño fail-closed debe gestionar esos casos.
- El entrenamiento se realizó en sandboxes Docker sin red; el comportamiento en entornos con red abierta no está documentado.
- Los idiomas soportados no están disponibles, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- Riesgo de alucinación en la justificación textual (`reason`) del veredicto: no se han publicado métricas de fidelidad de las explicaciones.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene una licencia no especificada en la información disponible; conviene verificarla antes de desplegar en producción.
- El recuento de parámetros no está verificado y no debe usarse para estimar requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rebeccarozansky/rules-lawyer-builder-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Bypasser complementario: https://huggingface.co/rules-lawyer/rules-lawyer-bypasser-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rules-lawyer/rules-lawyer-offline-grpo
- Herramienta de entrenamiento White Circle Halo: https://github.com/whitecircle/halo
- Writeup del proyecto: https://huggingface.co/spaces/rules-lawyer/rules-lawyer
- Perfil del autor: https://huggingface.co/rebeccarozansky
