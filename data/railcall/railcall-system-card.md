# RailCall/RailCall-System-Card

## Resumen

RailCall es una tarjeta de sistema (system card) que describe una arquitectura compuesta y orientada a la verificacion, en lugar de un modelo de lenguaje convencional con pesos publicados. El sistema enruta peticiones entre blueprints preconstruidos verificados (100/100), "slices" de modelos especialistas y 12 divisiones deterministas de verificacion, con el objetivo declarado de reducir coste y eliminar deriva (drift) en las respuestas. Lo desarrolla RailCall y se distribuye bajo licencia "other" en Hugging Face.

Segun la propia model card, el sistema promete outputs de calidad frontera con aproximadamente un 90% menos de coste y recibos criptograficos Ed25519 que permiten auditar cada ejecucion. No se publican pesos, ficheros de modelo, arquitectura de red neuronal concreta ni numero de parametros: la ficha describe un orquestador de enrutamiento y verificacion sobre modelos existentes, no un LLM entrenado desde cero.

Es relevante ahora porque propone un enfoque de "sistema" frente a "monolito" para despliegues locales en Apple Silicon, con benchmarks propios publicados en la model card y un conjunto de Spaces interactivos que demuestran distintas capacidades (escudo anti prompt-injection, verificador de recibos de coste, auditor de contradicciones, gemelo digital de fabricacion). La ausencia de pesos y de especificaciones tecnicas detalladas limita la evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto de enrutamiento (llm-routing) sobre blueprints verificados, slices de modelos especialistas y 12 divisiones deterministas de verificacion; no se especifica la arquitectura de los modelos subyacentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se menciona "mixture-of-experts" en los tags, sin cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no se detallan los terminos) |
| Formato de pesos | no disponible (no se publican pesos; el artefacto es una system card) |

## Arquitectura y entrenamiento

La model card describe RailCall como un sistema compuesto con enrutamiento en tres niveles: blueprints preconstruidos y verificados (100/100) con latencia declarada inferior a 10 ms, slices de modelos especialistas, y 12 divisiones deterministas de verificacion. Cada ejecucion genera un recibo criptografico Ed25519, lo que sugiere un diseno orientado a trazabilidad y auditoria mas que a generacion libre de texto.

No se proporcionan datos sobre el entrenamiento de los modelos subyacentes: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se detalla si los modelos especialistas son propios o de terceros. La unica innovacion tecnica documentada es el mecanismo de enrutamiento con verificacion determinista y recibos firmados, junto con la eliminacion declarada de "drift violations" (12 eliminadas frente al monolito de referencia en sus propios benchmarks).

## Capacidades

- Enrutamiento de peticiones entre blueprints verificados y slices especialistas con latencia declarada inferior a 10 ms.
- Verificacion determinista en 12 divisiones, con recibos criptograficos Ed25519 por ejecucion.
- Escudo anti prompt-injection, ReDoS y exfiltracion de secretos (Space `ai-dome-shield`).
- Medicion de coste por slicing y verificacion de recibos de coste (Space `slicer-cost-receipt`).
- Generacion de BOM exacto y planificacion CNC a partir de CAD (Space `blueprint-factory-twin`).
- Auditoria de contradicciones en afirmaciones y de redondeo BigInt (Space `truth-engine-auditor`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de pensamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Enrutamiento de consultas en produccion: el sistema selecciona un blueprint verificado o un slice especialista segun la tarea, reduciendo latencia y coste frente a invocar un modelo grande para todo.
- Auditoria de respuestas con recibos Ed25519: en entornos regulados se puede verificar a posteriori que cada salida paso por las divisiones de verificacion y con que coste.
- Proteccion frente a prompt injection: el Space `ai-dome-shield` filtra intentos de inyeccion, ataques ReDoS y exfiltracion de secretos antes de exponer el modelo a entradas no confiables.
- Control de gasto en inferencia: el slicer con recibos de coste permite facturar o presupuestar por peticion con evidencia criptografica.
- Generacion de documentacion tecnica de fabricacion: el gemelo digital convierte un CAD en BOM y planificacion CNC, util en talleres y entornos de prototipado.
- Auditoria de afirmaciones y calculos: el Truth Engine detecta contradicciones y errores de redondeo BigInt en informes financieros o tecnicos.
- Despliegue local en Apple Silicon: la model card declara benchmarks ejecutados a coste 0,00 USD en hardware Apple, lo que encaja con prototipado sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica una comparativa propia entre un "Single-Model Monolith" y el "Unleashed RailCall System" sobre su dataset `non-drift-eval-100`:

| Metrica | Single-Model Monolith | Unleashed RailCall System | Delta |
|---|---:|---:|---:|
| Deterministic Pass Rate (6/6) | 50,0% | 100,0% | +50,0 pp |
| Average Oracle Score | 65,0 / 100 | 100,0 / 100 | +35,0 pts |
| Mean Per-Task Speedup | 1,00x | 11,62x | 11,62x mas rapido |
| Drift Violations | 12 | 0 | -12 eliminadas |
| Boilerplate Tokens | 7.875 | 2.578 | -67,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son autoinformados por el autor y no se acompanan de metodologia detallada ni de comparacion con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamano de modelo).
- GPU recomendadas: no disponible; la model card menciona ejecucion en Apple Silicon ("$0.00 Apple Silicon"), sin detallar chip ni memoria.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: Spaces de Hugging Face y aplicacion de escritorio para Mac, Windows y Linux (enlace de descarga en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de enrutamiento declarada inferior a 10 ms; speedup medio declarado de 11,62x frente al monolito de referencia en su propio benchmark.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailCall | Orquestador de enrutamiento + verificacion | no disponible | no disponible | other | System card y Spaces; sin pesos publicados |
| Modelos LLM abiertos de proposito general (p. ej. Llama, Qwen, Mistral) | LLM denso o MoE | no disponible en esta ficha | no disponible en esta ficha | licencias abiertas | Pesos descargables en Hugging Face |
| Frameworks de enrutamiento tipo LangChain / LlamaIndex | Orquestacion de LLM | no aplica | no aplica | licencias abiertas | Librerias open source |

No se conocen modelos comparables directos en la informacion disponible; RailCall es mas un sistema de orquestacion y verificacion que un modelo con pesos. La comparacion con LLM abiertos solo es posible a nivel de caso de uso, no de parametros ni contexto.

## Limitaciones y advertencias

- No se publican pesos, arquitectura de red neuronal ni numero de parametros: no es posible reproducir ni evaluar el modelo de forma independiente.
- Los benchmarks son autoinformados y se limitan a un dataset propio (`non-drift-eval-100`); no hay resultados en benchmarks estandar.
- El campo `language` indica solo ingles; el soporte de otros idiomas no esta documentado.
- La licencia es "other" sin terminos detallados: hay que revisar condiciones antes de uso comercial.
- Riesgo de alucinacion: no evaluado; el sistema depende de los modelos subyacentes, cuyas identidades no se revelan.
- Sesgos conocidos: no documentados.
- La dependencia de blueprints "verificados 100/100" sugiere cobertura limitada a tareas predefinidas; el comportamiento fuera de ese catalogo no esta descrito.
- Los Spaces y la aplicacion de escritorio son la unica via de uso publicada; no hay integracion documentada con servidores de inferencia estandar.

## Enlaces

- Hugging Face (system card): https://huggingface.co/RailCall/RailCall-System-Card
- Dataset de evaluacion: https://huggingface.co/datasets/RailCall/non-drift-eval-100
- Space principal: https://huggingface.co/spaces/RailCall/railcall
- Space AI Dome Shield: https://huggingface.co/spaces/RailCall/ai-dome-shield
- Space Slicer Cost Receipt: https://huggingface.co/spaces/RailCall/slicer-cost-receipt
- Space Blueprint Factory Twin: https://huggingface.co/spaces/RailCall/blueprint-factory-twin
- Space Truth Engine Auditor: https://huggingface.co/spaces/RailCall/truth-engine-auditor
- Workspace de produccion: https://railcall.ai?src=hf_hub
- Descargas de escritorio: https://railcall.ai/downloads/chat?src=hf_hub
