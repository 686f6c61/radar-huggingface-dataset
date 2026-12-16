# XDE10/Qwen3.5-9B-Harness-Adapters-v5

## Resumen

Qwen3.5-9B-Harness-Adapters-v5 es una coleccion de adaptadores LoRA (PEFT) entrenados mediante aprendizaje por refuerzo agentico sobre el modelo base Qwen/Qwen3.5-9B, publicada por el usuario XDE10. El objetivo no es mejorar el modelo base en tareas genericas, sino especializarlo para operar dentro de arneses (harnesses) de programacion en terminal sin modificar el harness: Pi CLI 0.73.1, OpenCode 2.2.7 y, en evaluacion zero-shot, mini-swe-agent v2.

El repositorio incluye varios adaptadores con rangos r=32 y una variante lossless r=64 (Concat-2r), entrenados con GRPO y variantes (Dr.GRPO+TIS) en una sola GPU con RL agentico colocado. El adaptador recomendado, soup_v5_pi_qr_svd, eleva la media de cinco suites de evaluacion del 33,12% al 44,27% (+11,15 puntos porcentuales) sin regresiones por suite, y transfiere zero-shot a mini-swe-agent con +10,0 puntos porcentuales.

Es relevante ahora porque demuestra que adaptadores LoRA pequenos, entrenados con RL sobre trazas reales de agentes de codigo, pueden mejorar de forma medible el rendimiento en tareas tipo SWE-bench sin reentrenar el modelo base, y porque documenta de forma transparente la varianza entre semillas y el fracaso de los merges cross-harness con pesos iguales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen/Qwen3.5-9B; 248 modulos, r=32 (y variante r=64 Concat-2r) |
| Parametros totales | No disponible (el adaptador se aplica sobre el modelo base Qwen3.5-9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de 248 modulos con rango 32, mas una variante de rango 64 con concatenacion lossless (Concat-2r). Se entrenaron con RL agentico en una sola GPU en modo colocado, usando GRPO y una variante denominada Dr.GRPO+TIS, sobre el modelo base Qwen3.5-9B en modo no-thinking (enable_thinking=False). El entrenamiento se ejecuto dentro de arneses de terminal sin modificar (Pi CLI 0.73.1 y OpenCode 2.2.7), y la evaluacion OOD se hizo zero-shot sobre mini-swe-agent v2.

El repositorio incluye varias recetas: RL por semilla (v5_pi_drgrpo_tis, v5_pi_seed2), RL conjunto 50/50 entre OpenCode y Pi (v5_joint_oc_pi), RL especifico de OpenCode (v5_oc_main), warm-start con RFT seguido de 35 pasos de RL (v5_rft_plus_rl), y merges cross-harness mediante QR-SVD y concatenacion lossless. La evaluacion cubre 11.220 ensayos emparejados con 0 ensayos con error, 0,0% de fuga de etiquetas think y 0 exitos de reward hacking. El regimen de evaluacion fue temperature=0,8, max_model_calls=24 y max_output_tokens_per_trial=10240.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software en entornos de terminal.
- Integracion en arneses de agentes de codigo (Pi CLI, OpenCode, mini-swe-agent) sin modificarlos.
- Razonamiento multi-paso dentro de un bucle de agente con hasta 24 llamadas al modelo por ensayo.
- Soporte de tool calling y function calling a traves del parser qwen3_coder en vLLM.
- Capacidad multilingue: no disponible (no se documenta).
- Modo no-thinking (enable_thinking=False) como regimen de entrenamiento y evaluacion.
- Capacidad de parcheo de repositorios (git diff) verificada en auditorias post-hoc.

## Casos de uso

- Agentes de codigo en terminal: el adaptador se carga sobre Qwen3.5-9B en vLLM con --enable-lora y se usa como backend de Pi CLI u OpenCode para resolver issues de repositorios Python, aprovechando el entrenamiento especifico en esos arneses.
- Resolucion de tareas tipo SWE-bench: el adaptador soup_v5_pi_qr_svd mejora la tasa de exito en el subconjunto SWE-bench_Verified de 60 tareas de 23,33% a 42,50% en Pi, lo que lo hace adecuado para pipelines internos de evaluacion de agentes.
- Integracion en CI/CD para parcheo automatico: con tool calling habilitado y el parser qwen3_coder, el modelo puede generar parches y ejecutar pruebas dentro de un bucle de agente acotado a 24 llamadas.
- Evaluacion comparativa de arneses: los distintos adaptadores (Pi, OpenCode, joint) permiten medir el impacto del harness sobre el rendimiento del mismo modelo base en condiciones controladas.
- Despliegue con LoRA dinamico: vLLM permite servir multiples adaptadores simultaneamente (--max-lora-rank 64) y enrutar peticiones segun el harness o la tarea.
- Investigacion en RL agentico: el repositorio documenta recetas reproducibles (Dr.GRPO+TIS, RFT warm-start) y analisis de varianza entre semillas, util para estudiar estabilidad del entrenamiento por refuerzo en agentes de codigo.
- Transferencia zero-shot a arneses no vistos: el adaptador soup transfiere a mini-swe-agent con +10,0 puntos porcentuales, util cuando el harness de produccion no coincide con el de entrenamiento.

## Benchmarks y rendimiento

| Adaptador | Tipo | Rango | Media 5 suites | Pi Heldout | OC Heldout | OOD mini-swe | SWE-Verified (Pi) | SWE-Verified (OC) |
|---|---|---|---|---|---|---|---|---|
| Base Qwen3.5-9B | Base | — | 33,12% | 36,92% | 38,85% | 32,31% | 23,33% | 34,17% |
| soup_v5_pi_qr_svd | Same-Harness Soup | 32 | 44,27% | 47,69% | 48,85% | 42,31% | 42,50% | 40,00% |
| v5_pi_drgrpo_tis | Pi RL Seed 1 | 32 | 43,55% | 47,31% | 47,31% | 42,31% | 40,83% | 40,00% |
| v5_pi_seed2 | Pi RL Seed 2 | 32 | 45,22% | 56,15% | 51,15% | 44,62% | 41,67% | 32,50% |
| v5_joint_oc_pi | Joint-RL 50/50 | 32 | 42,67% | 46,92% | 43,85% | 39,23% | 38,33% | 45,00% |
| super_v5_qr_svd | Cross-Harness QR-SVD | 32 | 42,45% | 47,31% | 47,69% | 43,08% | 35,83% | 38,33% |
| super_v5_concat_2r | Cross-Harness Lossless | 64 | 42,33% | 45,00% | 47,31% | 37,69% | 43,33% | 38,33% |
| v5_oc_main | OpenCode RL | 32 | 42,06% | 45,00% | 46,15% | 40,00% | 33,33% | 45,83% |
| v5_rft_plus_rl | RFT + 35 pasos RL | 32 | — | 48,46% | 46,92% | 38,46% | 34,17% | — |

Nota sobre SWE-Verified: se trata de un subconjunto de 60 tareas de solo Python de tres repositorios (django 36, sympy 22, requests 2) verificado con base=fail / gold=pass en entornos venv compartidos, con regresiones pytest limitadas a p2p[:25]. Las puntuaciones absolutas no son comparables con los leaderboards oficiales de 500 tareas en Docker. En una auditoria post-hoc sobre 360 ensayos de Pi, el adaptador soup_v5_pi_qr_svd alcanzo 49,17% frente a 26,67% del base (p=0,0001). En la comprobacion con contenedores Docker oficiales sobre 6 tareas cross-repo (34 ensayos emparejados limpios), django y sympy mostraron 28/28 de acuerdo exacto (100%), mientras que psf__requests-5414 expuso un falso positivo de regresion p2p[:25] (31/34 = 91,2% de acuerdo global).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-9B (9B parametros) y de la precision (bfloat16 en el ejemplo de vLLM).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM con --enable-lora, --max-lora-rank 64, --enable-auto-tool-choice y --tool-call-parser qwen3_coder; el repositorio usa la libreria PEFT.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | No disponible | Media 5 suites 33,12% | No disponible | Hugging Face |
| Qwen3.5-9B-Harness-Adapters-v5 (soup) | 9B + LoRA r=32 | No disponible | Media 5 suites 44,27% | Apache-2.0 | Hugging Face |
| Qwen3.5-9B-Harness-Adapters-v5 (v5_pi_seed2) | 9B + LoRA r=32 | No disponible | Media 5 suites 45,22% | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de SWE-bench_Verified corresponden a un subconjunto de 60 tareas de solo Python y no son comparables con los leaderboards oficiales de 500 tareas en Docker.
- Se detecto un falso positivo de regresion p2p[:25] en psf__requests-5414 (3 ensayos), lo que indica que la verificacion de regresiones puede fallar en repositorios menores.
- Existe varianza significativa entre semillas de RL: v5_pi_seed2 obtiene la media mas alta (45,22%) pero regresa por debajo del base en SWE-OC (32,50% frente a 34,17%).
- Los merges cross-harness con pesos iguales (super_*) no superan al adaptador de un solo harness (Pi) ni al Same-Harness Soup, por lo que no se recomiendan como opcion por defecto.
- El regimen de evaluacion es fijo (non-thinking, temperature=0,8, max_model_calls=24, max_output_tokens_per_trial=10240); el rendimiento fuera de ese regimen no esta documentado.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico.
- No se documentan idiomas soportados ni limitaciones de contexto.
- Licencia Apache-2.0 para los adaptadores; la licencia del modelo base Qwen3.5-9B no se detalla en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/XDE10/Qwen3.5-9B-Harness-Adapters-v5
- Repositorio de codigo: https://github.com/XDE10/opencode-harness-adapter
- Informe tecnico completo (chino): docs/V5_EXPLAINER_ZH.md
- Informe tecnico completo (ingles): docs/V5_REPORT_EN.md
