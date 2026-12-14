# sadraetaei/neurips26-efla-exact-flow-qwen25-coder14b-grpo

## Resumen

EFLA exact-flow v5 es un adaptador LoRA experimental publicado por el usuario sadraetaei sobre el modelo base Qwen2.5-Coder-14B-Instruct. No se trata de un modelo nuevo, sino de un artefacto de post-entrenamiento con GRPO (Group Relative Policy Optimization) orientado a una familia de tareas muy concreta: resolver problemas de flujo exacto (ODE lineales) mediante generación de código Python que cumpla restricciones de complejidad. El adaptador se entrenó durante 36 pasos de GRPO sobre 7 tareas de entrenamiento y se evaluó contra 3 tareas held-out.

La relevancia de esta ficha es fundamentalmente metodológica: el propio autor declara explícitamente que no se observó generalización estricta en held-out (media 0.00000 tanto en base como en entrenado), y que la mejora en train (+0.04339) no es estadísticamente concluyente con el intervalo de confianza bootstrap del 95% [-0.00713, 0.09522]. Se publica como reproducción de un paper (arXiv:2512.12602) y como ejemplo de entorno RL auditable, no como modelo listo para producción.

El repositorio contiene únicamente los pesos del adaptador (0.3 GB en safetensors), no el modelo base. Requiere cargar Qwen2.5-Coder-14B-Instruct por separado para poder utilizarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct |
| Parametros totales | 14B en el modelo base; adaptador LoRA r=16, alpha=32 (tamano del adaptador no disponible en numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-14B-Instruct) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite las cuantizaciones habituales de Qwen2.5 (no detalladas en la model card) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT 0.22.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14B parametros especializado en código. El entrenamiento utiliza LoRA con r=16, alpha=32 y dropout=0.05, optimizado mediante GRPO con TRL. La configuración concreta: learning rate 1e-5, KL beta 0.02, temperatura de generación 0.85, límite de completion de 1280 tokens, 36 pasos de entrenamiento, 2 prompts por paso, 8 generaciones por prompt (576 rollouts totales), 7 tareas de entrenamiento con 56 variantes de prompt. No hubo SFT sobre soluciones de referencia.

La función de recompensa combina tres componentes: 0.10 por casos ejecutables, 0.30 por precisión sobre Euler y 0.60 por recompensa estricta (verificador de corrección numérica y de complejidad). El entrenamiento se ejecutó en una única H100 con un tiempo registrado de 4.780,7 s (excluyendo carga de modelo y evaluaciones). El adaptador se copió sin cambios desde `final_adapter/adapter_model.safetensors` en la revisión privada `80d324bb1e48d2b490580c3116ee414e0c908517`; es el checkpoint final planificado, no un intermedio seleccionado por held-out. Las tres tareas held-out se excluyeron del entrenamiento, pero se habían evaluado en iteraciones anteriores del proyecto, por lo que no constituyen un test final limpio.

## Capacidades

- Generación de código Python para resolver ODEs lineales de la familia exact-flow (tareas `decay`, `erase`, `gated_T`, `decoupled_T`, `delta`, `gated`, `decoupled`, `affine`, `asym`, `gated_decoupled`).
- Razonamiento matemático acotado al dominio de flujos exactos y operadores matriciales.
- Generación de programas con restricciones de complejidad computacional (el verificador comprueba timing como proxy de O(d·n)).
- No se documentan capacidades de tool calling, function calling ni uso como agente general.
- No se documentan capacidades multimodales (visión, audio) ni modo thinking explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- El adaptador conserva las capacidades del base Qwen2.5-Coder-14B-Instruct en la medida en que el LoRA no las degrade, pero la model card no reporta evaluaciones fuera del dominio exact-flow.

## Casos de uso

- Reproducción de investigación en RL: sirve como artefacto auditable para replicar el experimento del paper arXiv:2512.12602, con scripts de entrenamiento, recompensa y evaluación incluidos en el repositorio.
- Estudio de reward hacking: los 32 probes scripted y las cinco completions de alto reward inspeccionadas documentan un caso real de limitación del verificador (una completion de `erase` construye una matriz d×d y aun así obtiene recompensa completa), útil para investigar robustez de verificadores.
- Benchmark de generalización en RL: permite medir la brecha train/held-out en tareas de código con verificación estricta, con métricas y CIs bootstrap ya calculados.
- Docencia y formación en post-entrenamiento: ejemplo compacto (36 pasos, 576 rollouts, una H100) de pipeline GRPO + LoRA + TRL con logs completos.
- Evaluación de transferencia entre tareas de ODEs: útil para comprobar empíricamente si el ajuste en `decay`/`erase` transfiere a `delta`, `asym` o `gated_decoupled` (resultado observado: no transfiere).
- Auditoría de verifiers basados en timing: el caso del `erase` con matriz d×d documenta por qué el chequeo de coste por tiempo no garantiza complejidad O(d·n), útil para diseñar verificadores más robustos.
- No se recomienda su uso en producción para resolución de ODEs reales: la media estricta held-out es 0.00000 en las tres tareas.

## Benchmarks y rendimiento

Datos reportados en la model card (verificador estricto; 16 completions estocásticas por tarea a temperatura 0.6 más una completion greedy):

| Metrica | Base | Entrenado |
|---|---:|---:|
| Media estricta train (7 tareas) | 0.05911 | 0.10250 |
| Media estricta held-out (3 tareas) | 0.00000 | 0.00000 |
| Fraccion de casos ejecutables held-out (metrica densa secundaria) | 0.30208 | 0.39583 |

Desglose por tarea (media estricta):

| Tarea | Split | Base | Entrenado | Greedy base / entrenado |
|---|---|---:|---:|---:|
| `decay` | train | 0.36688 | 0.58937 | 1.000 / 1.000 |
| `erase` | train | 0.04688 | 0.11889 | 0.000 / 0.000 |
| `gated_T` | train | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `decoupled_T` | train | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `delta` | heldout | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `gated` | train | 0.00000 | 0.00923 | 0.000 / 0.000 |
| `decoupled` | train | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `affine` | train | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `asym` | heldout | 0.00000 | 0.00000 | 0.000 / 0.000 |
| `gated_decoupled` | heldout | 0.00000 | 0.00000 | 0.000 / 0.000 |

Las 48 completions estocásticas y las 3 greedy en held-out puntuaron cero en ambos modelos. La diferencia en train es +0.04339 con IC bootstrap 95% [-0.00713, 0.09522], por lo que no se establece mejora a ese nivel de confianza. El intervalo [0, 0] en held-out describe estas muestras, no prueba de recompensa poblacional cero.

## Requisitos de hardware

- El adaptador LoRA pesa 0.3 GB; el modelo base Qwen2.5-Coder-14B-Instruct requiere cargarse aparte.
- VRAM estimada para inferencia del base en fp16/bf16: aproximadamente 28 GB de pesos más overhead de activaciones y KV cache (cifra orientativa; no reportada en la model card).
- GPU recomendadas para el base en precisión completa: A100 40/80 GB, H100 80 GB.
- En consumer GPU: el base en 4-bit (por ejemplo, con bitsandbytes o GGUF Q4) puede caber en RTX 4090 (24 GB) con cuantización agresiva; no confirmado en la información proporcionada.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento registró 4.780,7 s en una H100 para 36 pasos, dato no extrapolable a inferencia.
- El propio autor advierte que los programas generados deben ejecutarse en contenedores aislados de red del entorno.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información proporcionada: se trata de un adaptador experimental de dominio muy restringido, no de un modelo publicado con benchmarks estándar. Como referencia del base sobre el que se aplica:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EFLA exact-flow v5 (este) | 14B base + LoRA r=16 | no disponible | Adaptador GRPO para ODEs exact-flow | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-14B-Instruct | 14B | no disponible en esta ficha | Modelo base de código | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se observó generalización estricta en held-out: media 0.00000 en las tres tareas held-out tanto en base como en entrenado.
- La mejora en train (+0.04339) no es concluyente: IC bootstrap 95% [-0.00713, 0.09522].
- Las tareas held-out se habían evaluado en iteraciones anteriores del proyecto, por lo que no constituyen un test final limpio.
- Limitación documentada del verificador: una completion de `erase` construye explícitamente una matriz d×d y aun así obtiene recompensa completa; superar el chequeo de coste por timing no prueba complejidad O(d·n).
- Los ejemplos de `decay` usan `(1-exp(-gamma*beta))/gamma` sin guardas, frágil fuera de los casos testeados.
- Los 32 probes scripted puntuaron cero bajo el verificador estricto, pero el autor advierte que el éxito de los probes no excluye otros exploits de recompensa.
- Riesgo de alucinación en código: no evaluado fuera del dominio exact-flow; no hay datos de comportamiento en tareas generales.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-Coder-14B-Instruct tiene su propia licencia que debe verificarse por separado.
- No apto para producción como resolvedor de ODEs: el propio autor lo describe como "artefacto experimental de post-entrenamiento sin generalización estricta observada, no un solver de ODEs exitoso".
- El repositorio contiene solo el adaptador; cargar el base de 14B requiere memoria adecuada.
- Los programas generados deben ejecutarse en contenedores aislados de red; no ejecutar código generado en el host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadraetaei/neurips26-efla-exact-flow-qwen25-coder14b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Dataset del entorno (Harbor): https://huggingface.co/datasets/sadraetaei/neurips26-rl-env-efla-2512.12602
- Dataset de trazas de sesiones de agente: https://huggingface.co/datasets/sadraetaei/neurips26-rl-env-efla-2512.12602-traces
- Space de reproducción del paper: https://huggingface.co/spaces/sadraetaei/neurips26-efla-2512.12602
- Paper: arXiv:2512.12602
