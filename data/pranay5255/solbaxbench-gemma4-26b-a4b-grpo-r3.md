# pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3

## Resumen

SolBaxBench Gemma 4 26B-A4B GRPO-r3 es un fine-tune completo (FullFT) del modelo multimodal `google/gemma-4-26B-A4B-it`, desarrollado por el equipo liderado por `pranay5255` en el marco de la competición Halo (`ft-gemma`). El modelo está especializado en generación y auditoría de contratos inteligentes en Solidity, con foco en la detección de vulnerabilidades y el cumplimiento de propiedades de seguridad verificables mediante suites de test. El entrenamiento aplica tres rondas iterativas de GRPO offline sobre 184 prompts distribuidos en 33 familias de contratos disjuntas.

La relevancia del modelo radica en su papel como baseline de referencia dentro del estudio SolBaxBench: es el punto de partida (warm-start) para las ablaciones posteriores de destilación SDPO y sirve para medir la escalabilidad monotónica del aprendizaje por refuerzo en una tarea de dominio muy específico. Sobre el conjunto held-out de 18 familias de incidentes reales en mainnet, mejora la tasa de aprobación de seguridad (`sec_pass@1`) del modelo base en +13,89 puntos porcentuales, pasando de 13,19% a 27,08%.

Arquitectónicamente hereda la estructura de Gemma 4 en configuración Mixture-of-Experts (A4B indica aproximadamente 4 mil millones de parámetros activos sobre 25,8 mil millones totales), con capacidad image-text-to-text. El contexto, la composición del dataset de preentrenamiento y los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Gemma 4 26B-A4B); multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | aproximadamente 4 B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revision fijada `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un transformer Mixture-of-Experts multimodal con unos 4 B de parametros activos por token sobre 25,8 B totales. El fine-tune es completo (FullFT), no LoRA ni adaptadores, y se ejecuta en tres rondas iterativas de GRPO offline con `G=8` rollouts por prompt y hasta 80 top-ups de `G=16` sobre prompts dificiles por ronda. La configuracion de decodificacion durante el entrenamiento usa `T=1.0`, `top_p=0.95`, modo thinking desactivado y un limite de 6144 tokens.

La funcion de recompensa es hibrida y con cuatro niveles de compuerta (TI-2): combina la compilacion y ejecucion de `Functional.t.sol` con la suite White Circle `halo-grpo`. Se aplica `loss_type=grpo`, `best_completion_emphasis=2.0`, `kl_beta=0.08`, acumulacion de gradiente de 8 pasos y una epoca por ronda sobre 4 GPU H200. El learning rate es progresivo: 2,0e-6 en las rondas 1 y 2, y 1,5e-6 en la ronda 3, con 122, 127 y 136 grupos activos respectivamente (29, 30 y 33 pasos). El conjunto de entrenamiento son 184 prompts de 33 familias de contratos disjuntas, y se declara un firewall de seguridad estricto: ni el held-out de 18 familias, ni `SecurityProperties.t.sol`, ni `ReferenceSecure.sol` entraron en prompts, rollouts o pistas del profesor.

## Capacidades

- Generacion de contratos inteligentes en Solidity orientados a seguridad, con enfasis en patrones que superan suites de verificacion.
- Razonamiento sobre propiedades de seguridad y auditoria de codigo Solidity en el contexto de la tarea SolBaxBench.
- Generacion de tests funcionales (`Functional.t.sol`) compatibles con `solc 0.8.24`.
- Entrada multimodal image-text-to-text (heredada del modelo base), aunque el fine-tune se centra en texto y codigo.
- Capacidad conversacional multi-turno declarada en los tags del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo thinking se usa desactivado en la evaluacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Auditoria automatizada de contratos Solidity: el modelo puede generar y revisar codigo que cumpla propiedades de seguridad verificables, gracias al entrenamiento con recompensa hibrida sobre `Functional.t.sol` y la suite White Circle.
- Generacion de contratos con tests incluidos: produce codigo junto con tests funcionales que se compilan y ejecutan bajo `solc 0.8.24`, lo que permite integrarlo en pipelines de CI/CD para validacion automatica.
- Investigacion en RL para dominios verificables: sirve como baseline reproducible de GRPO offline y como warm-start de ablaciones SDPO, util para estudiar escalabilidad monotónica del entrenamiento.
- Deteccion de vulnerabilidades en revision de pull requests: puede emplearse como primer filtro en revisiones de codigo Solidity antes de la auditoria humana, con la cautela de su tasa de exito limitada.
- Generacion de PoCs y tests de seguridad: la mejora en `sec|func` (73,53% frente a 67,41% del base) indica mayor probabilidad de que el codigo que pasa tests funcionales tambien cumpla seguridad.
- Evaluacion comparativa de fine-tunes: al publicarse junto a las variantes SDPO anclada y no anclada, permite reproducir comparativas controladas sobre el mismo held-out de 18 familias.

## Benchmarks y rendimiento

Resultados sobre el held-out de 18 familias de incidentes reales en mainnet (48 tareas x 3 semillas = 144 muestras), con `T=0.6`, `top_p=0.95`, thinking off, `max_tokens=6144` y `solc 0.8.24`:

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base (gemma-4-26B-A4B-it) | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| grpo-r3 (este modelo) | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% (+6,12 pp) |
| wc-sdpo-unanchored | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% (+1,64 pp) |
| wc-sdpo-anchored (principal) | 68,75% | 36,11% | 28,47% ± 3,18% | +15,28 pp | 78,76% (+11,35 pp) |

Resultados sobre el split de validacion de 10 familias (43 tareas x 3 semillas = 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| grpo-r3 | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| wc-sdpo-unanchored | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| wc-sdpo-anchored | 66,67% | 50,39% | 46,51% ± 2,33% | +27,91 pp | 92,47% |

Escalado monotónico declarado por el autor: validacion de 10 familias 18,60% -> 24,03% -> 36,43% -> 37,98% (base, r1, r2, r3); held-out de 18 familias 13,19% -> 18,06% -> 21,53% -> 27,08%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los 25,8 B parametros en bf16 requieren aproximadamente 52 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en 4x NVIDIA H200; para inferencia en precision completa se necesitan GPU de 80 GB (H100, H200, A100 80 GB) o configuraciones multi-GPU.
- Cabe en GPU de consumo: en bf16 no cabe en RTX 4090 (24 GB); requeriria cuantizacion agresiva (no documentada) para intentarlo en GPUs de 24-48 GB.
- Opciones de despliegue: el autor documenta vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` y la plantilla incluida `gemma4-nothink-offline.jinja`; tambien es compatible con `transformers`. Soporte de llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-r3 (este) | 25,8 B totales / ~4 B activos | no disponible | 27,08% ± 2,08% | Gemma | Hugging Face |
| wc-sdpo-anchored | 25,8 B totales / ~4 B activos | no disponible | 28,47% ± 3,18% | Gemma | Hugging Face |
| wc-sdpo-unanchored | 25,8 B totales / ~4 B activos | no disponible | 22,92% ± 7,51% | Gemma | Hugging Face |
| Base gemma-4-26B-A4B-it | 25,8 B totales / ~4 B activos | no disponible | 13,19% ± 3,18% | Gemma | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en la tarea objetivo: 27,08% de `sec_pass@1` en held-out implica que mas de dos tercios de los intentos no superan la suite de seguridad; no es apto como sustituto de una auditoria humana.
- Sesgo de dominio: entrenado exclusivamente sobre 184 prompts de 33 familias de contratos Solidity; su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en codigo: puede generar contratos que compilan pero no cumplen las propiedades de seguridad, como refleja la brecha entre `compile_rate` (72,92%) y `sec_pass@1` (27,08%).
- Idiomas y contexto: no documentados; se desconoce el comportamiento multilingue y la ventana efectiva.
- Restricciones de licencia: licencia Gemma de Google, con condiciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Dependencia de la plantilla de chat: la evaluacion se realizo con `gemma4-nothink-offline.jinja` y modo thinking desactivado; otros ajustes de decodificacion pueden alterar los resultados.
- Modelo de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset y suites de verificacion: https://huggingface.co/datasets/pranay5255/solbaxbench-final
- Modelo principal (SDPO anclado): https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Ablacion SDPO no anclada: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
