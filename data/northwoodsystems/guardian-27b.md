# northwoodsystems/guardian-27b

## Resumen

Guardian 27B es un adaptador LoRA de tipo PEFT, publicado por Northwood Systems, especializado en remediación de vulnerabilidades y reparación de CVEs sobre código real. Se construye sobre Qwen/Qwen3.8-27B, al que se le aplica previamente el adaptador harness-hub/Qwen3.8-27B-super-adapter, y se post-entrena con GRPO híbrido on-policy de dos rondas y RFT (rejection fine-tuning) sobre entornos Docker reales, más weight-space souping con alpha=0.90. El resultado es un modelo de 27B parámetros orientado a diagnosticar fallos de seguridad en contenedores aislados, escribir parches multi-fichero quirúrgicos y verificar que los PoC de explotación quedan bloqueados sin romper las suites de tests upstream.

El modelo es relevante porque ataca una tarea de ingeniería de seguridad poco cubierta por modelos generalistas: la reparación verificable de CVEs reales. Según la model card, mejora a Qwen/Qwen3.8-27B crudo en Pass@1 emparejado válido para ambos sobre 49 CVEs reales (42,9 % frente a 16,3 %, +26,5 pp, McNemar exacto bilateral p=0,00235) y gana de forma independiente en LiveCVEBench, PatchEval y SEC-bench. Se distribuye bajo licencia Apache-2.0 y está pensado para despliegue air-gapped en una sola GPU con contexto de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.8-27B) con adaptador LoRA PEFT (r=32, lora_alpha=64) |
| Parametros totales | 27B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (distribucion oficial); no se documentan otras en la informacion disponible |
| Idiomas soportados | Ingles (en) segun la model card; no se documentan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA); requiere merge en dos pasos antes de servir con vLLM |
| Tamano del repo | 37,8 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.8-27B + harness-hub/Qwen3.8-27B-super-adapter |
| Dataset de entrenamiento | northwood-systems/guardian-cve-rl-v2 |
| Pipeline | text-generation |
| Hash del adaptador | adapter_model.safetensors SHA-256 ffa8ea69a3ef32215bd689f9aadc13d0d16aabb71f0eeebde5eec05fa0879389 |

## Arquitectura y entrenamiento

Guardian 27B no es un modelo entrenado desde cero, sino un adaptador LoRA (r=32, lora_alpha=64) montado sobre una fusión exacta FP32→BF16 de Qwen/Qwen3.8-27B con el adaptador harness-hub/Qwen3.8-27B-super-adapter. El post-entrenamiento se realizó en 1× H200 con Halo 1.3.0 mediante dos rondas de GRPO híbrido on-policy sobre entornos Docker reales, combinadas con RFT y un weight-space souping de seis alfas (alpha=0.90 seleccionado, full_vocab_kl=0.0147). El anclaje KL se hace directamente contra base_super mediante PEFT disable_adapter(), lo que según la model card evita el colapso de profundidad de razonamiento y preserva la fidelidad al harness.

El dataset asociado, northwood-systems/guardian-cve-rl-v2, contiene tareas de reparación de CVEs reales con verificación determinista en contenedores aislados. La model card indica 0 % de solapamiento con los conjuntos de evaluación y 0 tareas sintéticas en el benchmark principal. El adaptador se distribuye como guardian-27b-r2-soup y debe fusionarse en dos pasos con merge_lora_fp32.py o merge_and_serve.sh antes de servirlo con vLLM.

## Capacidades

- Generación de texto y razonamiento técnico orientado a seguridad.
- Diagnóstico de vulnerabilidades en contenedores Docker aislados.
- Escritura de parches multi-fichero sobre bases de código reales.
- Verificación de parches: comprueba que los PoC de explotación quedan bloqueados y que las suites de tests upstream siguen en verde.
- Soporte de tool calling mediante XML en el harness opencode@1.18.35 (6/6 de validez nativa reportada).
- Capacidades de agente y razonamiento multi-paso (hasta max_turns=36 en la suite de evaluación).
- Modo de razonamiento con etiquetas think, preservado en 6/6 según la model card.
- Capacidades multilingües: no disponible; la model card declara únicamente inglés.
- Capacidades de visión y audio: no disponible.

## Casos de uso

- Triaje y reparación automática de CVEs en pipelines de seguridad: el modelo recibe un contenedor con una vulnerabilidad conocida, localiza el fallo en el código fuente, genera un parche multi-fichero y lo valida contra PoC y tests. Es adecuado porque fue entrenado específicamente con GRPO sobre entornos Docker reales y verificación determinista.
- Auditoría de dependencias en CI/CD: integrado como paso previo al merge, puede analizar hallazgos de escáneres (CVE) y proponer parches verificables antes de que lleguen a producción, reduciendo el tiempo de remediación.
- Generación de parches para proyectos open source mantenidos por voluntarios: el modelo puede redactar parches quirúrgicos y ejecutar la suite de tests del proyecto para confirmar que no introduce regresiones, gracias a su ventana de 131.072 tokens que permite cargar ficheros y contexto de repositorio amplios.
- Análisis de seguridad de sistemas en entornos air-gapped: al ser Apache-2.0 y ejecutarse en una sola GPU con FP8, puede desplegarse dentro de una VPC sin exfiltración de código a terceros, algo crítico en banca, defensa o infraestructura crítica.
- Evaluación de agentes de seguridad en Terminal-Bench 2.1 Security: el modelo obtiene 40,9 % (9/22) frente al 36,4 % (8/22) del Qwen base, por lo que es útil como agente de resolución de tareas de sistemas y seguridad en harnesses tipo opencode.
- Formación y benchmarking de pipelines de RL para seguridad: al publicar el adaptador, el dataset y el código de entrenamiento/evaluación, sirve como referencia reproducible para investigar GRPO híbrido y RFT en tareas de reparación de vulnerabilidades.
- Asistente de revisión de código con foco en seguridad: puede revisar pull requests y señalar patrones de vulnerabilidad (por ejemplo, comparaciones de PCR vacías en atestación de AWS Nitro Enclaves, como el caso CVE-2025-64186 documentado), proponiendo el parche correspondiente.

## Benchmarks y rendimiento

| Benchmark | Guardian 27B | Qwen/Qwen3.8-27B (base) | Diferencia | Notas |
|---|---|---|---|---|
| Pass@1 emparejado válido para ambos (49 CVEs reales) | 42,9 % | 16,3 % | +26,5 pp (+15 / -2) | McNemar exacto bilateral p=0,00235 |
| Reward estricto ≥ 1.0 (49 CVEs) | 42,9 % | 14,3 % | +28,6 pp | p=0,00052 |
| Pass rate global válido (93 tareas) | 40,9 % (38/93) | no disponible | no disponible | — |
| LiveCVEBench | 41,7 % | 20,8 % | +20,8 pp | — |
| PatchEval | 46,2 % | 0,0 % | +46,2 pp | — |
| SEC-bench | 41,7 % | 25,0 % | +16,7 pp | — |
| vs. Qwen3.8-27B-super-adapter (n=82) | 40,2 % | 28,0 % | +12,2 pp (+14 / -4) | McNemar p=0,03088 |
| vs. Prior Hybrid RL Baseline R0 (n=93) | 40,9 % | 28,0 % | +12,9 pp (+14 / -2) | McNemar p=0,00418; mejora 7 de 8 lenguajes sin regresiones |
| Terminal-Bench 2.1 Security (22 tareas) | 40,9 % (9/22) | 36,4 % (8/22) | +4,5 pp | 0 % solapamiento con entrenamiento |
| Terminal-Bench 2.1 Security (20 tareas completadas antes del límite de 45 min) | 45,0 % (9/20) | 35,0 % (7/20) | +10,0 pp | Resuelve 4 tareas que Vanilla no resolvió |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se distribuye y evalúa en FP8 con 27B parámetros, lo que sitúa el peso en torno a 27 GB; con contexto de 131.072 tokens y KV cache se recomienda una GPU con al menos 80 GB (H200/H100) para la configuración de referencia. No se publican estimaciones para otras cuantizaciones.
- GPU recomendadas: H200 (entorno de entrenamiento y evaluación de referencia), Blackwell/Hopper según la model card. No se documenta soporte en GPUs consumer.
- ¿Cabe en GPU consumer?: no disponible en la información proporcionada; el despliegue de referencia es single-GPU H200/Blackwell/Hopper.
- Opciones de despliegue: vLLM tras fusionar el adaptador en dos pasos con merge_lora_fp32.py o merge_and_serve.sh. No se documentan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card menciona un límite de 45 minutos por tarea en H200 para Terminal-Bench, pero no reporta latencias ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CVEs reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guardian 27B | 27B (adaptador LoRA r=32 sobre Qwen3.8-27B) | 131.072 tokens | 42,9 % Pass@1 emparejado (49 CVEs); 40,9 % global (93 tareas) | Apache-2.0 | Hugging Face (northwoodsystems/guardian-27b) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible en la información proporcionada | 16,3 % Pass@1 emparejado; 14,3 % reward estricto | no disponible en la información proporcionada | Hugging Face (Qwen/Qwen3.8-27B) |
| Qwen3.8-27B-super-adapter | 27B + adaptador | no disponible | 28,0 % (n=82) | no disponible | Hugging Face (harness-hub/Qwen3.8-27B-super-adapter) |
| Prior Hybrid RL Baseline R0 | 27B + adaptador | no disponible | 28,0 % (n=93) | no disponible | no disponible |

La comparativa se limita a los modelos base y baselines de RL citados en la model card; no se dispone de datos de otros modelos de la misma categoría (remediación de CVEs) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. El entrenamiento se centra en CVEs reales y código de seguridad, por lo que el comportamiento fuera de ese dominio no está caracterizado en la model card.
- Riesgo de alucinación: no se reportan tasas de alucinación. En tareas de reparación de código, cualquier parche propuesto debe verificarse con PoC y suites de tests antes de aplicarse en producción; la propia metodología del modelo asume verificación determinista.
- Limitaciones de contexto o idioma: la model card declara únicamente inglés; no se documenta rendimiento en castellano ni en otros idiomas. El contexto máximo es de 131.072 tokens y las tareas de agente están acotadas a max_turns=36 en la evaluación.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin exfiltración de código a terceros, según la model card. Debe verificarse la licencia del modelo base Qwen/Qwen3.8-27B y del adaptador super-adapter, no detalladas en la información disponible.
- Caveats para producción: el adaptador requiere fusión en dos pasos (base + super-adapter + LoRA de Guardian) con merge_lora_fp32.py antes de servir con vLLM; una fusión incorrecta invalida los resultados reportados. El despliegue de referencia es single-GPU H200/Blackwell/Hopper en FP8, lo que excluye GPUs consumer sin cuantización adicional no documentada.
- El modelo está especializado en seguridad y reparación de vulnerabilidades; su rendimiento en tareas generalistas de conversación, matemáticas o generación creativa no está evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northwoodsystems/guardian-27b
- Informe técnico: https://huggingface.co/northwood-systems/guardian-27b/blob/main/Guardian_27B_Technical_Report.pdf
- Writeup interactivo: https://guardian-benchmark-atlas.lovable.app
- Web de Northwood Systems: https://northwoodsystems.ai
- Dataset Guardian-CVE-RL v2: https://huggingface.co/datasets/northwood-systems/guardian-cve-rl-v2
- Código de entrenamiento y evaluación: https://github.com/andrewliu96/halo/tree/guardian-27b
- Resultados de evaluación (eval receipts): https://huggingface.co/northwood-systems/guardian-27b/tree/main/eval_results
- Modelo hermano Judge 4B: https://huggingface.co/northwood-systems/judge
- Licencia Apache-2.0: https://huggingface.co/northwood-systems/guardian-27b/blob/main/LICENSE
- Competición White Circle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
