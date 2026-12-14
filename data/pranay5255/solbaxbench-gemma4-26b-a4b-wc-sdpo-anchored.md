# pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored

## Resumen

SolBaxBench Gemma 4 26B-A4B Anchored es un ajuste fino completo (full fine-tune) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, especializado en auditoría y corrección de contratos inteligentes en Solidity con enfasis en seguridad. Lo desarrolla el equipo liderado por `@pranay5255` en el marco de la competicion Halo (`ft-gemma`) y se presenta como la submission primaria del ciclo final de SolBaxBench. El problema que aborda es concreto: mejorar la tasa de aprobacion de propiedades de seguridad (`sec_pass@1`) en tareas de reparacion de contratos sobre familias de exploits reales de mainnet, un escenario donde el modelo base apenas alcanza el 13,19%.

Tecnicamente parte de una arquitectura Gemma 4 con 25.805.936.206 parametros totales y diseno de mezcla de expertos (la nomenclatura A4B indica parametros activos reducidos, aunque la cifra exacta de parametros activos no se detalla en la informacion disponible). El entrenamiento combina tres rondas de GRPO offline iterativo con una epoca de destilacion de politica auto-supervisada (SDPO) anclada a una referencia congelada, lo que segun la model card preserva la generalizacion fuera de distribucion sobre familias de exploits no vistas.

Su relevancia actual radica en que demuestra una mejora medible y reproducible de +15,28 puntos porcentuales sobre el modelo base en un conjunto held-out de incidentes reales, con la variante anclada superando a la no anclada en +5,55 pp. El modelo mantiene la modalidad image-text-to-text heredada del base y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con mezcla de expertos, nomenclatura A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 12288 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) |
| Descargas | 34 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 del base, un transformer multimodal con capacidad image-text-to-text y diseno de mezcla de expertos segun la denominacion A4B. El ajuste es un full fine-tune (no LoRA ni adaptadores), lo que explica el tamano del repositorio de 51,6 GB en safetensors. No se detalla en la informacion disponible el numero de tokens de preentrenamiento del modelo original ni la composicion exacta del corpus de Google.

El post-entrenamiento se estructura en dos fases. La primera (FT6.1) consiste en tres rondas de GRPO offline sobre 184 prompts limpios de entrenamiento que cubren 33 familias disjuntas y las 12 clases de vulnerabilidad, con `loss_type=grpo`, `best_completion_emphasis=2.0`, `kl_beta=0.08` y una tasa de aprendizaje que decae de 2,0e-6 a 1,5e-6, una epoca por ronda sobre 4 GPU H200. La recompensa es hibrida y con puerta TI-2: combina la ejecucion offline de `Functional.t.sol` en Foundry con un scorer de seguridad, calidad y repeticion de 17 politicas denominado White Circle. La segunda fase (FT6.2) aplica una epoca de SDPO (destilacion de politica auto-supervisada) sobre 660 filas de feedback auditadas por tokens, con `sft_loss_weight=0.0`, `sdpg_teacher_source='reference'`, `sdpg_loss='jensen_shannon'`, `sdpg_jsd_beta=0.5` y, como innovacion clave, `reference_kl_coef=0.05`, que ancla la actualizacion de destilacion a la referencia congelada de la ronda 3. El entrenamiento reutiliza los rollouts on-policy de la ronda 3 sin coste adicional de generacion. Se aplica un firewall de seguridad estricto: ni el conjunto held-out, ni `SecurityProperties.t.sol`, ni `ReferenceSecure.sol` entran en prompts, rollouts ni pistas del profesor.

## Capacidades

- Generacion y reparacion de contratos inteligentes en Solidity, con foco en correccion funcional y propiedades de seguridad.
- Razonamiento sobre vulnerabilidades: las 12 clases de vulnerabilidad cubiertas en entrenamiento incluyen los patrones habituales de exploits de mainnet.
- Capacidad multimodal image-text-to-text heredada del modelo base Gemma 4.
- Generacion de codigo y diagnosticos a partir de la salida de Foundry (`Functional.t.sol`).
- Modo de razonamiento desactivable: la evaluacion se realiza con `thinking_off` mediante la plantilla `gemma4-nothink-offline.jinja`, lo que sugiere soporte de etiquetas think en el base.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Auditoria automatizada de contratos: dado un contrato Solidity con un defecto, el modelo genera una version corregida que debe compilar y superar las propiedades de seguridad; su tasa de `sec_pass@1` del 28,47% en familias de exploits reales lo hace util como primera pasada en revisiones.
- Reparacion de vulnerabilidades en pipelines de CI/CD: integrado via vLLM con la plantilla no-think, puede procesar contratos en cada pull request y proponer parches que se validan automaticamente con Foundry.
- Triaje de hallazgos de auditores: el modelo puede clasificar y priorizar candidatos a vulnerabilidad generados por herramientas estaticas, reduciendo el volumen que llega a revision manual.
- Generacion de pruebas funcionales: a partir de un contrato, produce tests en el estilo de `Functional.t.sol` que verifican el comportamiento esperado.
- Formacion y evaluacion de auditores: sirve como referencia de soluciones correctas y como banco de pruebas con el dataset SolBaxBench y sus suites de verificacion.
- Investigacion en RL para codigo: los rollouts y configuraciones de GRPO y SDPO publicados en `solbaxbench-rl-training` permiten reproducir y extender el pipeline de recompensa hibrida.
- Analisis de contratos con diagramas o capturas: gracias a la modalidad image-text-to-text del base, puede recibir imagenes junto al texto, aunque no se documenta un uso especifico de esta capacidad en el entrenamiento.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out de incidentes reales de mainnet (18 familias, 48 tareas, 3 semillas, `T=0.6`, `top_p=0.95`, `thinking_off`, `max_tokens=6144`, `solc 0.8.24`):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-it base | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| grpo-r3 | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% |
| wc-sdpo-unanchored | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% |
| **wc-sdpo-anchored (primario)** | 68,75% | 36,11% | **28,47% ± 3,18%** | **+15,28 pp** | **78,76%** |

Resultados sobre el split de validacion de 10 familias (43 tareas, 3 semillas):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-it base | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| grpo-r3 | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| wc-sdpo-unanchored | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| **wc-sdpo-anchored** | **66,67%** | **50,39%** | **46,51% ± 2,33%** | **+27,91 pp** | 92,47% |

No se han publicado resultados en benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB por GPU.
- GPU recomendadas: H200 o A100 80 GB para servicio en bf16; el entrenamiento se realizo sobre 4 GPU H200.
- En GPU consumer: no cabe en precision completa; con cuantizacion a 4 bits cabria teoricamente en una RTX 4090 de 24 GB, pero no se documentan cuantizaciones publicadas para este modelo.
- Despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` y la plantilla `gemma4-nothink-offline.jinja`; el pipeline de evaluacion se ejecuta con `solbaxbench/scripts/judge_eval_solbaxbench.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| wc-sdpo-anchored (este) | 25,8 B totales | no disponible | 28,47% | gemma | Hugging Face |
| grpo-r3 (mismo equipo) | 25,8 B totales | no disponible | 27,08% | gemma | Hugging Face |
| wc-sdpo-unanchored (mismo equipo) | 25,8 B totales | no disponible | 22,92% | gemma | Hugging Face |
| Gemma-4-26B-A4B-it base | 25,8 B totales | no disponible | 13,19% | gemma | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de seguridad de contratos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento absoluto sigue siendo bajo: `sec_pass@1` del 28,47% en held-out implica que mas de dos tercios de los intentos no superan las propiedades de seguridad; no debe usarse como unica barrera de seguridad en produccion.
- `compile_rate` del 68,75% en held-out: cerca de un tercio de las salidas no compilan, lo que exige validacion automatica obligatoria.
- El modelo esta entrenado especificamente sobre Solidity y Foundry; su rendimiento en otros lenguajes o frameworks no esta documentado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 4 hereda los sesgos del base.
- Riesgo de alucinacion en la generacion de parches: puede producir correcciones que compilan pero no resuelven la vulnerabilidad real (`sec | func` del 78,76% indica que aun hay margen).
- La varianza entre semillas es notable en algunas variantes (hasta ±7,51% en la no anclada), lo que subraya la necesidad de evaluar con multiples semillas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones de uso aceptable y obligaciones de atribucion.
- Los datos de benchmarks proceden exclusivamente de la model card del autor; no se dispone de validacion independiente.
- No se documentan idiomas soportados ni capacidades de tool calling, lo que limita su integracion en pipelines agenticos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de benchmark y evaluacion: https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de rollouts de entrenamiento RL: https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
- Hito GRPO de 3 rondas: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Ablacion SDPO sin anclaje: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
