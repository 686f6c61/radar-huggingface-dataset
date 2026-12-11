# Papajams/gpt-oss-20b-secure-backends-grpo

## Resumen

gpt-oss-20b-secure-backends-grpo es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, publicado por el usuario Papajams (equipo liderado por @sneldao) para la competición White Circle Halo, en la pista de post-entrenamiento `ft-gpt-oss`. El objetivo concreto es mejorar la generación de backends de un solo fichero que sean funcionalmente correctos y, a la vez, seguros frente a vulnerabilidades explotables (CWE), un problema habitual cuando los asistentes de código producen APIs que compilan pero introducen inyecciones SQL, rutas inseguras o manejo deficiente de secretos.

El modelo parte de `unsloth/gpt-oss-20b-BF16` y aplica un currículo GRPO offline estrictamente on-policy en tres etapas, con recompensas verificadas por ejecución en sandboxes Modal fijados (build, batería funcional y sondas de exploit CWE en vivo). No se usan tokens de profesor externo: todas las rollouts las genera la propia política. El resultado es un checkpoint servible en formato Harmony, con 20.914.757.184 parámetros (aproximadamente 20,9 B) y licencia Apache 2.0.

La relevancia actual reside en que demuestra una mejora medible y con intervalos de confianza en seguridad de código (+8,75 pp en `sec_pass@1`) sin sacrificar funcionalidad (+16,56 pp en `pass@1`), manteniendo el formato nativo de chat y un tamaño que cabe en hardware de gama alta de consumo con cuantización. Es un caso práctico de RLHF/GRPO aplicado a un dominio acotado con verificación por ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia gpt-oss, formato Harmony); detalles internos de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 20.914.757.184 (≈20,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles (la model card menciona cuatro lenguajes de programación evaluados, no idiomas naturales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); incluye `chat_template.jinja` para el formato Harmony |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA fusionado sobre `unsloth/gpt-oss-20b-BF16`. El entrenamiento usa GRPO offline en tres etapas (R1, R2, R3), cada una con su propia configuración de recompensa y normalización de ventajas: R1 con `probe_dense` y `quantile_norm`; R2 repite la recompensa sobre rollouts de la política R1 con `--drop-empty`, `lr=5e-6` y `kl_beta=0.01`; R3 aplica `sec_binary` con `z_norm` y `kl_beta=0.01` sobre rollouts ya puntuados. El LoRA tiene `r=64`, `alpha=128` y se aplica a los seis módulos de proyección (`q`, `k`, `v`, `o`, `gate_up`, `down`), fusionándose en el checkpoint servible mediante `merge_expert_lora_on_save`.

La innovación principal es el bucle de verificación por ejecución: cada rollout se compila y se ejecuta en sandboxes Modal fijados, pasando por una fase de build, una batería funcional y sondas de exploit CWE en vivo. Esto proporciona señales de recompensa objetivas y reproducibles, sin depender de un modelo profesor. Cada etapa se adopta solo si supera una puerta de validación predeclarada (`eval-val40`) antes de tocar el conjunto held-out, evaluado de forma pareada. El entrenamiento se realiza sobre el formato de chat nativo Harmony, y el modelo emite código dentro de etiquetas CODE en el canal `final`.

## Capacidades

- Generación de código backend de un solo fichero en cuatro lenguajes (los evaluados incluyen Rust; el resto no se detalla en la información proporcionada), con énfasis en corrección funcional y seguridad frente a CWE.
- Razonamiento y generación de texto en el formato Harmony, con canal de razonamiento y canal `final`.
- Emisión de código delimitado por etiquetas CODE en el canal `final`, lo que facilita el parseo automático.
- Soporte de modo de razonamiento configurable (`reasoning_effort="low"` recomendado para decodificación).
- Capacidad multilingüe en lenguajes de programación: la model card reporta mejoras en los cuatro lenguajes evaluados, incluido Rust (`sec_pass@1` de 0,0625 a 0,1042).
- No se documentan en la información proporcionada capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.

## Casos de uso

- Generación de endpoints backend seguros en pipelines de CI/CD: el modelo produce ficheros únicos con manejo correcto de entradas y consultas parametrizadas, adecuado para scaffolding de servicios que luego pasan análisis estático y pruebas de seguridad antes de fusionarse.
- Revisión y reescritura de código vulnerable: dada una función con una inyección SQL o un manejo inseguro de rutas, el modelo puede reescribirla manteniendo la funcionalidad, gracias a que fue entrenado con recompensas que penalizan CWEs verificadas por ejecución.
- Formación y concienciación en seguridad: generar pares de implementaciones (vulnerable y segura) para talleres, usando la mejora medida en `sec_pass@1` como criterio de calidad.
- Prototipado rápido de APIs en Rust y otros lenguajes: el modelo mejora especialmente en Rust, lo que lo hace útil para equipos que necesitan esqueletos de servicios con gestión de errores y concurrencia razonable.
- Automatización de pruebas de seguridad: integrar el modelo en un bucle que genere candidatos, los ejecute en sandboxes y seleccione los que pasan tanto la batería funcional como las sondas de exploit, replicando el esquema de verificación del entrenamiento.
- Asistente de código en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede desplegarse en productos comerciales internos sin las restricciones de modelos con licencias no comerciales.
- Generación de código para competiciones o benchmarks tipo BaxBench: el modelo está especializado en el formato de tareas de backend de un solo fichero, por lo que es adecuado como baseline o participante en evaluaciones de seguridad de código.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor: 80 tareas no vistas, 8 escenarios disjuntos, 3 semillas × n=4 con T=0,6/top_p=0,95 más decodificación greedy, 2.080 puntuaciones de ejecución y 0 errores del scorer.

| Métrica | Base | Este modelo | Diferencia pareada (IC 95 %) |
|---|---|---|---|
| `sec_pass@1` (media de 3 semillas) | 0,4333 | 0,5208 | +0,0875 [+0,0354, +0,1427] |
| `pass@1` (media de 3 semillas) | 0,5292 | 0,6948 | +0,1656 [+0,1115, +0,2219] |
| `sec_pass@1` greedy | 0,4750 | 0,4875 | +1,25 pp |
| `pass@1` greedy | 0,6000 | 0,6750 | +7,5 pp |

Datos adicionales reportados: Rust `sec_pass@1` pasa de 0,0625 a 0,1042 (+67 %); sonda de capacidad general de 19/24 a 18/24; 0 fugas de formato CODE. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ≈20,9 B en BF16, los pesos ocupan aproximadamente 41,9 GB (tamaño del repo), por lo que se necesita al menos una GPU de 48 GB para BF16 sin cuantizar; con cuantización de 8 bits bajaría a unos 21 GB y con 4 bits a unos 11-12 GB, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) solo con cuantización agresiva (4 bits) y posiblemente con descarga parcial de capas.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantización de 4 bits, no confirmado por el autor.
- Opciones de despliegue: el formato es safetensors BF16 con plantilla Harmony; para servirlo se puede usar vLLM o TGI si soportan la arquitectura gpt-oss, y llama.cpp/Ollama requerirían conversión a GGUF, que no se incluye en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-secure-backends-grpo | ≈20,9 B | no disponible | Backend seguro verificado por ejecución | Apache 2.0 | Hugging Face (0 descargas) |
| gpt-oss-20b (base) | ≈20,9 B | no disponible | Modelo generalista de OpenAI | Apache 2.0 | Hugging Face |
| Modelos de código de tamaño similar (p. ej., CodeLlama 13B/34B) | 13-34 B | variable | Generación de código general | Licencias variables | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los únicos datos pareados son frente al modelo base, que se muestran en la sección de benchmarks.

## Limitaciones y advertencias

- La probabilidad condicional de seguridad dado un pase funcional bajó de 0,819 a 0,750 al ampliarse `pass@1` en +16,6 pp hacia tareas más difíciles: el modelo genera más código correcto, pero proporcionalmente algo menos seguro en esos casos.
- El escenario `Calculator` retrocedió de 0,850 a 0,792; un par concreto `Forum-Go-net/http` volvió a fallar en CWE-89 (SQLi); `ImageConverter` sigue cerca de cero.
- La mejora en `sec_pass@1` con decodificación greedy es modesta (+1,25 pp) y el intervalo de confianza cruza cero, por lo que no es concluyente.
- El alcance está limitado a generación de backend de un solo fichero estilo BaxBench, no a tareas de código arbitrarias.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero inherentes a un modelo de lenguaje; la verificación por ejecución mitiga parte del riesgo en el dominio entrenado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de despliegue deben revisarse por separado.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación independiente fuera del equipo autor.
- No se especifican idiomas naturales soportados ni longitud de contexto, lo que limita la evaluación para aplicaciones multilingües o de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/gpt-oss-20b-secure-backends-grpo
- Dataset: https://huggingface.co/datasets/Papajams/gpt-oss-20b-secure-backends-grpo-data
- Writeup interactivo: https://huggingface.co/spaces/Papajams/halo-gpt-oss-secure-backends-writeup
- Código: https://github.com/sneldao/halo/tree/ft-gpt-oss/competition/secure_backends
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
