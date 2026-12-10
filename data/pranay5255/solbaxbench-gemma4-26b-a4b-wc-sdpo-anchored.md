# pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored

## Resumen

SolBaxBench Gemma 4 26B-A4B (Anchored WC Multi-Set SDPO) es un ajuste fino completo del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por `pranay5255` en el marco de la competicion Halo (`ft-gemma`). El modelo esta especializado en generacion y auditoria de contratos inteligentes en Solidity, con enfasis en la deteccion de vulnerabilidades y la produccion de codigo que supere suites de propiedades de seguridad. Resuelve el problema de que los LLM genericos rara vez producen contratos que compilen y pasen pruebas funcionales y de seguridad simultaneamente.

La relevancia del modelo radica en su metodologia de entrenamiento: tres rondas de GRPO offline iterativo seguidas de una epoca de SDPO (Self-Distillation Policy Optimization) anclada a una referencia congelada (`reference_kl_coef=0.05`), que mejora la generalizacion fuera de distribucion sobre familias de exploits de mainnet no vistas durante el entrenamiento. El autor reporta un `sec_pass@1` de 28,47% ± 3,18% en un held-out de 18 familias de incidentes reales, frente al 13,19% del modelo base, lo que supone 2,16 veces la linea base.

El modelo tiene 25.805.936.206 parametros totales (arquitectura MoE con 4B activos segun el sufijo A4B), pesos en safetensors, licencia Gemma y pipeline `image-text-to-text`. El repositorio ocupa 51,6 GB. No se han publicado datos sobre longitud de contexto, idiomas soportados ni tipos de cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=12288`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (multimodal) |
| Modelo base | google/gemma-4-26B-A4B-it (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) |
| Dataset de entrenamiento | pranay5255/solbaxbench-final |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de Gemma 4 con 26B parametros totales y aproximadamente 4B activos por token, y se somete a un ajuste fino completo (FullFT, no LoRA) en dos etapas. La etapa 1 (FT6.1) consiste en tres rondas de GRPO offline sobre 184 prompts limpios de entrenamiento que cubren 33 familias disjuntas y las 12 clases de vulnerabilidad, con `loss_type=grpo`, `best_completion_emphasis=2.0`, `kl_beta=0.08`, tasas de aprendizaje de 2.0e-6, 2.0e-6 y 1.5e-6 por ronda, una epoca por ronda y 4 GPU H200. La recompensa es hibrida: pruebas Foundry `Functional.t.sol` offline mas el scorer White Circle `halo-grpo` con 17 politicas de seguridad, calidad y repeticion.

La etapa 2 (FT6.2) aplica una epoca de SDPO (Self-Distillation Policy Optimization) parcheada sobre 660 filas de feedback White Circle Multi-Set auditadas a nivel de token, con `sft_loss_weight=0.0`, `sdpg_teacher_source='reference'`, `sdpg_loss='jensen_shannon'`, `sdpg_jsd_beta=0.5` y `reference_kl_coef=0.05`, `lr=1.0e-6`, `grad_accum=8`, `max_length=12288` y 20 pasos en 4 GPU H200. El anclaje a la referencia congelada de la ronda 3 preserva la generalizacion fuera de distribucion, con una mejora reportada de +5,55 pp sobre SDPO sin anclar y +6,94 pp sobre SDPG Halo vanilla. Todo el post-entrenamiento respeta un firewall de seguridad: ni el held-out de 18 familias, ni `SecurityProperties.t.sol`, ni `ReferenceSecure.sol` entran en prompts, rollouts o pistas del profesor.

## Capacidades

- Generacion de contratos inteligentes en Solidity orientados a compilar y pasar pruebas funcionales.
- Razonamiento sobre vulnerabilidades de seguridad en contratos (12 clases de vulnerabilidad cubiertas en entrenamiento).
- Deteccion y correccion de patrones de exploit conocidos en familias de incidentes de mainnet.
- Soporte multimodal image-text-to-text heredado del modelo base Gemma 4.
- Capacidad de conversacion multi-turno (tag `conversational`).
- Integracion con tooling de Foundry (`Functional.t.sol`) para verificacion funcional.
- Evaluacion bajo el scorer White Circle `halo-grpo` con 17 politicas de seguridad, calidad y repeticion.
- Despliegue compatible con endpoints (`endpoints_compatible`) y servido con vLLM mediante plantilla `gemma4-nothink-offline.jinja`.

## Casos de uso

- Auditoria automatizada de contratos inteligentes: el modelo analiza codigo Solidity y senala posibles vulnerabilidades alineadas con las 12 clases cubiertas en entrenamiento, con un `sec_pass@1` reportado de 28,47% en familias de incidentes reales no vistas.
- Generacion de contratos con verificacion funcional: se puede integrar en un pipeline que compile con `solc 0.8.24` y ejecute `Functional.t.sol` para filtrar propuestas antes de revision humana, dado el `compile_rate` del 68,75% en held-out.
- Pre-revision en pipelines de CI/CD de seguridad: el modelo puede actuar como primer filtro sobre pull requests que toquen contratos, reduciendo el volumen que llega a auditores humanos.
- Educacion y formacion en seguridad de smart contracts: generar ejemplos de codigo vulnerable y su version segura para material didactico, apoyandose en la capacidad conversacional y multimodal.
- Investigacion en post-entrenamiento con RL: el modelo y sus artefactos (GRPO r3, SDPO sin anclar) sirven como referencia reproducible para estudiar GRPO offline y SDPO anclado en dominios de codigo con verificacion formal.
- Evaluacion comparativa de modelos de seguridad: el benchmark SolBaxBench y el script `judge_eval_solbaxbench.py` permiten medir `compile_rate`, `func_pass@1` y `sec_pass@1` de otros modelos bajo el mismo protocolo (3 semillas, `T=0.6`, `top_p=0.95`, `thinking_off`, `max_tokens=6144`).
- Asistencia a desarrolladores Web3 en entornos de desarrollo: sugerencias de parcheo de contratos con contexto largo (hasta 12288 tokens durante entrenamiento) y soporte de imagenes para diagramas de arquitectura.

## Benchmarks y rendimiento

Resultados reportados por el autor en held-out de 18 familias de incidentes reales de mainnet (48 tareas x 3 semillas = 144 muestras, `T=0.6`, `top_p=0.95`, `thinking_off`, `max_tokens=6144`, `solc 0.8.24`):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base (`google/gemma-4-26B-A4B-it`) | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| GRPO r3 | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% |
| SDPO sin anclar | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% |
| **SDPO anclado (este modelo)** | 68,75% | 36,11% | **28,47% ± 3,18%** | **+15,28 pp (2,16x)** | **78,76% (+11,35 pp)** |

Resultados en split de validacion de 10 familias (43 tareas x 3 semillas = 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| GRPO r3 | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| SDPO sin anclar | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| **SDPO anclado** | **66,67%** | **50,39%** | **46,51% ± 2,33%** | **+27,91 pp** | 92,47% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo MoE de 26B parametros totales con pesos en safetensors (51,6 GB de repositorio) requiere al menos ~52 GB en bf16 para cargar pesos completos, mas overhead de activaciones y KV cache.
- GPU recomendadas: el autor entrena y evalua en 4x NVIDIA H200; para inferencia se sugiere H100/H200 o A100 80GB para servir en bf16.
- Cabe en GPU consumer: no disponible; por tamano de pesos en bf16 no cabe en GPUs de 24 GB sin cuantizacion, y no se han publicado variantes cuantizadas.
- Opciones de despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`) con plantilla `gemma4-nothink-offline.jinja`; compatible con endpoints. No se ha confirmado soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 (held-out 18F) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (SDPO anclado)** | 25,8B (4B activos) | no disponible (entrenamiento a 12288) | 28,47% ± 3,18% | Gemma | Hugging Face (0 descargas) |
| GRPO r3 (mismo autor) | 25,8B (4B activos) | no disponible | 27,08% ± 2,08% | Gemma | Hugging Face |
| SDPO sin anclar (mismo autor) | 25,8B (4B activos) | no disponible | 22,92% ± 7,51% | Gemma | Hugging Face |
| Base `google/gemma-4-26B-A4B-it` | 25,8B (4B activos) | no disponible | 13,19% ± 3,18% | Gemma | Hugging Face |

No se dispone de comparacion con modelos de seguridad de smart contracts de otros autores (por ejemplo, especializaciones sobre CodeLlama o Qwen-Coder) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto modesto: `sec_pass@1` de 28,47% en held-out implica que mas del 70% de las generaciones no superan las pruebas de seguridad; no es apto como unico mecanismo de auditoria.
- `compile_rate` del 68,75%: aproximadamente un tercio de las generaciones no compilan, lo que exige un paso de validacion con `solc 0.8.24` en produccion.
- Especializacion estrecha: el ajuste esta orientado a Solidity y seguridad de contratos; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sesgos y alucinaciones: no se han publicado analisis especificos de sesgos; como todo LLM, puede generar explicaciones de vulnerabilidades plausibles pero incorrectas.
- Cobertura limitada a 12 clases de vulnerabilidad y 33 familias de entrenamiento; vulnerabilidades novedosas fuera de esa distribucion pueden no detectarse.
- Restricciones de licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone obligaciones de atribucion y restricciones de uso aceptable.
- Sin datos publicados sobre longitud de contexto efectiva, idiomas soportados ni cuantizaciones; la evaluacion se realizo con `thinking_off`, por lo que el modo de razonamiento explicito no esta caracterizado.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados por el autor y no han sido replicados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset y suites de verificacion: https://huggingface.co/datasets/pranay5255/solbaxbench-final
- Hito GRPO r3: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Ablacion SDPO sin anclar: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
