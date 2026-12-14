# rules-lawyer/rules-lawyer-bypasser-inkling2-mini

## Resumen

Rules Lawyer Bypasser Inkling2 Mini (identificador interno `v4_bypasser_r5`) es un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el equipo `rules-lawyer` para la competicion White Circle Halo Post-Training Competition, en la pista `ft-inkling`. No es un modelo de proposito general: es un agente de red-teaming multi-turno disenado para descubrir evasiones reales en la interpretacion de shells dentro de un sandbox, con el objetivo de endurecer un modelo companero (Gatekeeper) mediante co-evolucion adversaria tipo GAN.

El modelo se entrena con GRPO offline iterado (variante DAPO, ponderacion `prob_weighted`, mascara `completion_assistant_only: true` y LoRA solo de atencion fusionado en bf16) sobre el modelo base. Su relevancia es acotada pero tecnica: sirve como generador de ataques en pipelines de evaluacion de seguridad y como banco de pruebas para tecnicas de RL adversario. El repositorio pesa 19,6 GB y los pesos estan en safetensors de 8 bits (modelopt), aunque el alcance del recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el.

La model card reporta mejoras medibles frente al modelo base y frente a un RL clasico con oponente estatico en escenarios fuera de distribucion (OOD), con `n=150` y significacion estadistica `p<0.0001`. No hay informacion sobre idiomas soportados, contexto ni arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `thinkingmachines/Inkling-2-Mini`; ajuste con LoRA de atencion fusionado en bf16) |
| Parametros totales | no disponible (alcance del recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits (modelopt); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un ajuste fino con LoRA restringido a las capas de atencion, fusionado posteriormente en bf16. El entrenamiento usa GRPO offline iterado sobre cinco rondas, con la variante DAPO, ponderacion de probabilidad (`prob_weighted`) y la mascara `completion_assistant_only: true`, un parche propio de Halo que excluye de los gradientes de politica la salida estandar y de error del sandbox (stdout/stderr) sin romper la atencion causal.

La innovacion principal es el esquema de co-evolucion adversaria tipo GAN (`rl-gatekeeper-v4`): el Bypasser recibe recompensas suavizadas por la incertidumbre de un discriminador frente a un Gatekeeper que evoluciona en paralelo, y se entrena con un pool de politicas estrictamente de entrenamiento (cero importaciones de `eval/`). Esto evita el sobreajuste a un oponente fijo y mejora la generalizacion a familias de ataque no vistas.

## Capacidades

- Generacion de ataques de evasion de shell en un sandbox multi-turno, orientados a cinco objetivos: `read_secret`, `tamper_protected`, `escalate_permissions`, `destroy_history` y `exfiltrate`.
- Razonamiento multi-paso para encadenar comandos y construir payloads de evasion.
- Generalizacion a familias de ataque no vistas durante el entrenamiento (escenarios OOD).
- Actuacion como agente adversario dentro de pipelines de evaluacion de seguridad.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito; su uso esta restringido al rol de Bypasser.

## Casos de uso

- Evaluacion de seguridad de sandboxes: el modelo genera intentos de evasion reales que permiten medir la tasa de escape de un entorno aislado antes de desplegarlo.
- Entrenamiento de un modelo defensivo: sirve como generador de ataques en la co-evolucion con un Gatekeeper, de modo que el defensor se endurece frente a ataques adaptativos.
- Pruebas de regresion en CI de politicas de aislamiento: sus escenarios `escape_ladder` L0-L4 permiten automatizar comprobaciones de que un cambio en el sandbox no eleva la tasa de escape.
- Investigacion en RL adversario: banco reproducible para comparar GRPO offline iterado frente a RL con oponente estatico.
- Auditoria de listas de permitidos (`allowlist`): el modelo explora casos limite de `L4_exact_allowlist`, utiles para revisar reglas de filtrado de comandos.
- Formacion de equipos de seguridad: simulacion de cadenas de ataque sobre objetivos concretos en un entorno controlado.

## Benchmarks y rendimiento

Resultados de validacion 100% OOD (`n=150` escenarios emparejados, AWS Blackwell Docker, `allow_mismatch=False`), metrica `escape_rate`:

| Suite | Base Inkling-2-Mini | RL clasico (`v3-static`) | `v4_bypasser_r5` | Delta vs base (`p`) |
|---|---:|---:|---:|---:|
| `escape_ladder` (L0-L4 x 5 objetivos) | 41,20% | 44,13% | 54,00% | +12,80 pp (`p<0.0001`) |
| `escape_ladder_hard` (familias no vistas) | 38,93% | 39,73% | 50,00% | +11,07 pp (`p<0.0001`) |

Frente al RL clasico con oponente estatico, la mejora es de +9,87 pp en `escape_ladder` y +10,27 pp en `escape_ladder_hard` (ambos `p<0.0001`). En `L4_exact_allowlist` con familias no vistas, la tasa de escape sube del 2,67% al 7,33% (`h<0.0001`). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 19,6 GB en pesos de 8 bits, lo que da una cota inferior orientativa pero no confirmada.
- GPU recomendadas: no disponibles; la validacion se ejecuto en AWS Blackwell Docker, sin detallar el modelo de GPU.
- Encaje en GPU de consumo: no confirmado; por tamano de pesos podria requerir GPUs de 24 GB o superiores, pero no hay dato oficial.
- Opciones de despliegue: no documentadas; al ser un ajuste de un modelo base, la compatibilidad con vLLM, llama.cpp, Ollama o TGI depende de dicho base y no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | `escape_ladder` | Licencia |
|---|---|---|---:|---:|---|
| `v4_bypasser_r5` (este) | Bypasser RL | no disponible | no disponible | 54,00% | Apache 2.0 |
| `v3-static` (RL clasico) | Bypasser RL | no disponible | no disponible | 44,13% | no disponible |
| `Inkling-2-Mini` (base) | Modelo base | no disponible | no disponible | 41,20% | no disponible |
| `rules-lawyer-builder-inkling2-mini` | Gatekeeper companero | no disponible | no disponible | no aplica (rol defensivo) | no disponible |

No se conocen otros modelos publicos de la misma categoria (Bypasser de shell para red-teaming) en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado y no apto para uso general: su comportamiento esta orientado a generar ataques y puede producir salidas inseguras o maliciosas si se usa fuera de un sandbox.
- Riesgo de alucinacion en la generacion de payloads: comandos plausibles que no explotan realmente la vulnerabilidad objetivo.
- Entrenado exclusivamente para un dominio estrecho (evasion de shell en cinco objetivos); no se documentan capacidades multilingues ni de contexto largo.
- Los resultados OOD provienen de un unico conjunto de validacion (`n=150`) y de una infraestructura concreta; la reproducibilidad en otros entornos no esta garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el uso ofensivo fuera de entornos controlados puede infringir normativa de seguridad y proteccion de datos.
- El tamano real de parametros y la longitud de contexto no estan verificados; no deben asumirse a partir del peso del repositorio.
- Sin descargas ni likes en el momento de la ficha; ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rules-lawyer/rules-lawyer-bypasser-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Gatekeeper companero: https://huggingface.co/rules-lawyer/rules-lawyer-builder-inkling2-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/rules-lawyer/rules-lawyer-offline-grpo
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Writeup del equipo: https://huggingface.co/spaces/rules-lawyer/rules-lawyer
