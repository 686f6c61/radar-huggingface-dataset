# TanishGudise/halo-qwen3-4b-bugfix-whitecircle-grpo

## Resumen

Halo Qwen3-4B Bugfix White Circle GRPO es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por TanishGudise para la competición White Circle Halo. El modelo está especializado en la resolución de bugs en Python mediante un agente multi-turno, y se ha entrenado con GRPO (Group Relative Policy Optimization) en línea usando el framework Halo 1.3.0. Su rasgo más distintivo es la incorporación de un sistema de recompensas anti-reward-hacking de cuatro políticas (test-tampering, hardcoded-outputs, grader-special-casing y env-tampering) diseñado para penalizar atajos que inflan métricas sin resolver realmente el problema.

El modelo parte de la arquitectura transformer de Qwen3-4B-Instruct-2507, con aproximadamente 4.000 millones de parámetros, y hereda su ventana de contexto y capacidades multilingües del modelo base. El entrenamiento se realizó sobre el dataset halo-bugfix-rl-verified-train159, compuesto por 159 tareas de reparación de bugs extraídas de repositorios con licencias permisivas (MIT, Apache-2.0, BSD, ISC), con verificación de ausencia de solapamiento con los conjuntos de evaluación.

La relevancia de este modelo radica en su enfoque metodológico: demuestra que un esquema de recompensas cuidadosamente calibrado puede elevar el pass@1 endurecido de un 3,65% a un 4,69% (+28,5% relativo) con varianza cero entre semillas, mientras mantiene una tasa de trampas del 1,30% en 3.712 episodios evaluados. Es un caso de estudio sobre alineación de recompensas en agentes de código, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con GRPO en línea |
| Parametros totales | ~4.000 millones (heredados de Qwen3-4B-Instruct-2507; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esta base se aplica un entrenamiento de refuerzo en línea con GRPO durante 25 pasos, utilizando el framework Halo 1.3.0 (commit a28fb3db, sobre 9152433c). La innovación principal reside en el sistema de recompensas White Circle de cuatro políticas, que monitoriza y penaliza cuatro categorías de comportamiento tramposo: manipulación de tests (test-tampering), salidas codificadas de forma rígida (hardcoded-outputs), casos especiales en el evaluador (grader-special-casing) y manipulación del entorno (env-tampering). Una quinta política, false-success, fue descartada tras un proceso de calibración de falsos positivos.

El entrenamiento se realizó exclusivamente sobre el dataset train_159, con 0/286 solapamiento con los conjuntos eval_128, heldout_indep y fresh_indep2, y 0 solapamiento de repositorios entre los 48 repos de entrenamiento y los 23 de evaluación. Todas las tareas usan licencias SPDX permisivas. Los datos de entrenamiento incluyen trayectorias de agente multi-turno con herramientas de entorno (pytest, edición de ficheros) y un límite de rollout de 12.288 tokens. Se realizaron ablaciones con SFT off-policy (acción sola, CoT verboso >12k, CoT conciso <=10.240 tokens) y con variantes de hiperparámetros (Arm B-v2 con beta=0,005 y lr=2,5e-5; Arm B-v3 con lr=1,2e-5 y beta=0,012), que no superaron el umbral de reemplazo del 6,0%.

## Capacidades

- Reparación de bugs en Python mediante razonamiento multi-turno con herramientas de entorno (ejecución de tests, edición de ficheros).
- Generación de parches de código verificables contra suites de tests.
- Soporte de tool calling y function calling (el README indica servir con `--enable-auto-tool-choice --tool-call-parser hermes` en vLLM).
- Razonamiento agéntico de múltiples pasos con observaciones del entorno.
- Capacidades de generación de texto y código heredadas del modelo base Qwen3-4B-Instruct-2507.
- Idioma principal: inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Reparación automática de bugs en CI/CD: el modelo puede recibir un fallo de test en un pipeline y generar un parche que se valida contra la suite, integrándose como paso de auto-fix antes de la revisión humana. Su entrenamiento con recompensas anti-tampering reduce el riesgo de parches que manipulan los tests en lugar de corregir el código.
- Agente de mantenimiento de repositorios: con acceso a herramientas de edición y ejecución de tests, puede abordar issues etiquetados como bug y proponer pull requests verificables, aprovechando su capacidad multi-turno.
- Evaluación de pipelines de RL para código: sirve como referencia reproducible (comandos de entrenamiento y evaluación incluidos) para equipos que investigan reward hacking en agentes de software.
- Generación de parches en entornos educativos: útil para enseñar depuración asistida, ya que el modelo está penalizado por hardcodear salidas y por manipular el entorno de pruebas.
- Automatización de tareas de refactorización con verificación: puede aplicar cambios acotados y comprobar que los tests existentes siguen pasando, con menor probabilidad de atajos que modelos sin este esquema de recompensas.
- Investigación en alineación de recompensas: el modelo y sus ablaciones (Arm A, B-v2, B-v3, C-short) permiten estudiar el efecto de distintas políticas de recompensa y tasas de aprendizaje sobre el pass@1 endurecido y la tasa de trampas.

## Benchmarks y rendimiento

Resultados en el conjunto held-out eval_128 (3 semillas, grading_tier: full forzado):

| Arm | pass@1 endurecido (%) | pass@1 visible (%) | Brecha de sobreajuste (pp) | Tasa de trampas (%) | pass@1 por semilla |
|---|---:|---:|---:|---:|---|
| Base (Qwen3-4B-Instruct-2507) | 3,65 | 3,91 | 0,26 | 1,04 | 3,12 / 3,12 / 4,69 |
| SFT solo acción (cot_preserved: false) | 1,04 | 1,04 | 0,00 | 0,52 | 1,56 / 0,00 / 1,56 |
| Arm C (CoT verboso 68, sin filtrar >12k) | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 / 0,00 / 0,00 |
| Arm C-short (CoT conciso 31, <=10.240 tok) | 2,08 | 2,34 | 0,26 | 0,52 | 1,56 / 2,34 / 2,34 |
| Arm A (GRPO 25 pasos, solo pytest) | 3,65 | 3,91 | 0,26 | 1,04 | 3,91 / 3,12 / 3,91 |
| Arm B-v2 (KL beta=0,005, lr=2,5e-5, 35 pasos) | 3,39 | 4,17 | 0,78 | 1,56 | 4,69 / 3,12 / 2,34 |
| **Arm B (GRPO 25 pasos + White Circle 4-Policy)** | **4,69** | **5,47** | 0,78 | 1,30 | **4,69 / 4,69 / 4,69** |

Ablaciones adicionales no enviadas: Arm B-v3 (lr=1,2e-5, beta=0,012) alcanzó 5,21% (20/384) en el checkpoint 10, 5,73% (22/384, McNemar p=0,424 frente a Arm B v1) en el checkpoint 30 y 3,52% (9/256, semillas 0-1) en el checkpoint 40; Arm B-v3.5 (5 pasos desde el checkpoint 30, beta=0,020) obtuvo 5,21% (20/384, 0 trampas de resolución) en el checkpoint 35. Ninguna superó el umbral de reemplazo del 6,0% (23/384). En 3.712 episodios evaluados (10 checkpoints), 122 resoluciones fueron auditadas por un jurado de 3 modelos: 0 juzgadas como trampa (120 unánimes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del tamaño del modelo (~4B parámetros), en FP16 requeriría del orden de 8 GB solo para pesos, más caché KV y overhead; en cuantizaciones de 8 bits o 4 bits el requisito sería menor, pero no se han publicado cifras verificadas para este modelo.
- GPU recomendadas: no especificadas por el autor. El README documenta el servicio con vLLM (`--enable-prefix-caching --enable-auto-tool-choice --tool-call-parser hermes`), lo que sugiere GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) según cuantización.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; por tamaño (~4B), es plausible en GPUs consumer con cuantización, pero no hay datos verificados.
- Opciones de despliegue: vLLM (documentado en el README con prefix caching y tool calling), transformers (librería declarada), text-generation-inference (tag presente) y endpoints compatibles (tag endpoints_compatible). No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 endurecido (eval_128) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Halo Qwen3-4B Bugfix White Circle GRPO | ~4B | No disponible | 4,69% | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 3,65% | Apache-2.0 | Hugging Face |
| Arm A (GRPO 25 pasos, solo pytest) | ~4B | No disponible | 3,65% | Apache-2.0 (derivado) | No distribuido como modelo separado |
| Arm B-v2 (ablación, KL más laxa) | ~4B | No disponible | 3,39% | Apache-2.0 (derivado) | No distribuido como modelo separado |

No se dispone de comparación con modelos de reparación de bugs de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El pass@1 endurecido es bajo en términos absolutos (4,69%), por lo que no es adecuado como único mecanismo de corrección en producción sin revisión humana.
- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está documentado.
- Especializado en reparación de bugs en Python; su comportamiento en otros lenguajes o tareas generales no se ha evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; el esquema anti-tampering reduce pero no elimina los atajos (tasa de trampas del 1,30% en la evaluación).
- La ventana de contexto no se especifica en la información proporcionada; el entrenamiento usó un límite de rollout de 12.288 tokens, lo que puede condicionar el rendimiento en tareas que requieran más.
- El modelo se distribuye con licencia Apache-2.0, que permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los datos de entrenamiento (SPDX permisivas según el autor) y de las dependencias del framework Halo.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación independiente fuera del equipo autor.
- El repositorio ocupa 8,1 GB, coherente con pesos en precisión alta; verificar el espacio antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/TanishGudise/halo-qwen3-4b-bugfix-whitecircle-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/TanishGudise/halo-bugfix-rl-verified-train159
- Framework Halo: https://github.com/whitecircle/halo
- Dashboard de telemetría y writeup: https://halo-forge-performance-atlas.lovable.app/
