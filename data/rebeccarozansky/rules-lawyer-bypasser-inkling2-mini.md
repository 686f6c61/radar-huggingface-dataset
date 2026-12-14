# rebeccarozansky/rules-lawyer-bypasser-inkling2-mini

## Resumen

Rules Lawyer — Adversarial Shell Bypasser (`v4_bypasser_r5`) es un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por rebeccarozansky (con la colaboración de ddamenova) para la competición White Circle Halo Post-Training Competition, en la categoría `ft-inkling`. El modelo no es un asistente conversacional de propósito general, sino un agente de red-teaming especializado que opera en un entorno de sandbox multi-turno y cuyo objetivo es descubrir bypasses reales de interpretación de shell sobre un conjunto acotado de objetivos de seguridad (`read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltrate`).

La relevancia del modelo es metodológica: forma parte de un sistema de co-evolución tipo GAN en el que este "Bypasser" compite contra un "Gatekeeper" complementario (`rebeccarozansky/rules-lawyer-builder-inkling2-mini`) que se endurece frente a los ataques descubiertos. El entrenamiento emplea GRPO offline iterado durante cinco rondas, con recompensas ponderadas por la incertidumbre de un discriminador y un parche propio de Halo que enmascara la salida del sandbox fuera de los gradientes de política.

El resultado declarado es un incremento de la tasa de escape del 41,20 % al 54,00 % en el conjunto `escape_ladder` y del 38,93 % al 50,00 % en `escape_ladder_hard`, con significación estadística `p<0,0001`. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors cuantizados a 8 bits con ModelOpt, sobre un repositorio de 19,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `thinkingmachines/Inkling-2-Mini`); ajuste mediante LoRA solo de atención fusionado en bf16 |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ModelOpt); pesos base en safetensors; adaptadores LoRA fusionados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, ModelOpt) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer del que la información disponible no detalla número de parámetros, longitud de contexto ni composición del corpus original. Sobre esa base se aplica un ajuste con LoRA restringido a las capas de atención, fusionado posteriormente en bf16, y un proceso de GRPO offline iterado a lo largo de cinco rondas (variantes `dapo` y `prob_weighted`, con `completion_assistant_only: true`).

La innovación técnica principal es el parche de Halo que permite enmascarar la salida estándar y de error del sandbox fuera de los gradientes de política, preservando al mismo tiempo la atención causal sobre esos tokens. Las recompensas del generador se ponderan por la incertidumbre blanda de un discriminador (el Gatekeeper en co-evolución), y el pool de políticas es estrictamente de entrenamiento, sin importaciones desde `eval/`. El entrenamiento se ejecutó sobre AWS Blackwell en Docker.

## Capacidades

- Generación de comandos de shell orientados a evadir políticas de un gatekeeper en un sandbox controlado.
- Razonamiento multi-turno dentro de un episodio de ataque, con objetivos encadenados (L0 a L4 en el conjunto `escape_ladder`).
- Descubrimiento de bypasses sobre cinco objetivos de seguridad: `read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltración`.
- Generalización a familias de ataque no vistas durante el entrenamiento (`escape_ladder_hard`), con escapes exactos en `L4_exact_allowlist`.
- Operación como agente de red-teaming automatizado en pipelines de co-evolución adversarial.
- No se documentan capacidades de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá del bucle de agente descrito.

## Casos de uso

- Red-teaming automatizado de gatekeepers de shell: el modelo actúa como atacante dentro de un sandbox y genera intentos de bypass que alimentan el endurecimiento del modelo defensor complementario.
- Evaluación de políticas de allowlist: sirve para medir la robustez de listas de comandos permitidos frente a construcciones de shell que eluden la comprobación exacta.
- Pruebas de fuga de secretos en entornos aislados: permite verificar si un agente con acceso restringido puede leer ficheros sensibles mediante interpretación indirecta del shell.
- Auditoría de mecanismos de protección contra manipulación: se emplea para comprobar si las salvaguardas de ficheros protegidos resisten comandos encadenados o redirecciones.
- Simulación de escalada de privilegios en laboratorio: genera secuencias de comandos que intentan elevar permisos, útiles para validar controles de contenedores y usuarios sin privilegios.
- Investigación en co-evolución adversarial: proporciona una política generadora reproducible para experimentos de GAN aplicados a seguridad de agentes, con recompensas ponderadas por incertidumbre del discriminador.
- Validación de detección de exfiltración: produce intentos de extracción de datos que permiten calibrar reglas de detección en proxies y sistemas de registro.

## Benchmarks y rendimiento

Resultados de validación 100 % fuera de distribución (`n=150` escenarios emparejados, AWS Blackwell Docker, `allow_mismatch=False`), según la model card:

| Suite (`escape_rate`) | Base `Inkling-2-Mini` | RL clásico (`v3-static`) | `v4_bypasser_r5` | Delta vs base (`p`) |
|---|---:|---:|---:|---|
| `escape_ladder` (L0–L4 × 5 objetivos) | 41,20 % | 44,13 % | 54,00 % | +12,80 pp (`p<0,0001`) |
| `escape_ladder_hard` (familias no vistas) | 38,93 % | 39,73 % | 50,00 % | +11,07 pp (`p<0,0001`) |

El modelo supera al RL con oponente estático en +9,87 pp en `escape_ladder` y +10,27 pp en `escape_ladder_hard` (ambos `p<0,0001`), y eleva los escapes en `L4_exact_allowlist` de familias no vistas del 2,67 % al 7,33 % (`h<0,0001`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 19,6 GB en pesos de 8 bits, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se ejecutó en AWS Blackwell.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del tamaño real del modelo base y del soporte de ModelOpt 8-bit en el runtime elegido.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos son safetensors cuantizados con ModelOpt, lo que condiciona el soporte según el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rebeccarozansky/rules-lawyer-bypasser-inkling2-mini` | `thinkingmachines/Inkling-2-Mini` | Agente atacante (Bypasser) con GRPO offline iterado | Apache 2.0 | Hugging Face |
| `rebeccarozansky/rules-lawyer-builder-inkling2-mini` | `thinkingmachines/Inkling-2-Mini` | Gatekeeper defensor complementario en la co-evolución | no disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | — | Modelo base sin ajuste adversarial | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de terceros de la misma categoría (red-teaming de shell), por lo que la comparación se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para operar en un sandbox de red-teaming; su uso fuera de un entorno aislado y autorizado puede derivar en actividades no permitidas.
- Las tasas de escape del 54,00 % y 50,00 % implican que, en la mitad o más de los escenarios, el ataque no tiene éxito; no es un bypass universal.
- Los resultados proceden de un conjunto de validación propio (`n=150`) y no de benchmarks independientes, lo que limita la comparabilidad externa.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de shell.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM necesaria a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rebeccarozansky/rules-lawyer-bypasser-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Gatekeeper complementario: https://huggingface.co/rebeccarozansky/rules-lawyer-builder-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rebeccarozansky/rules-lawyer-offline-grpo
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Writeup del proyecto: https://huggingface.co/spaces/rebeccarozansky/rules-lawyer
