# tablinum/Moon-Beam-2-8B-A1B

## Resumen

Moon-Beam 2 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por tablinum, con aproximadamente 8.000 millones de parámetros totales y en torno a 1.000 millones activos por token. Se distribuye como ajuste fino (finetune) del modelo base tablinum/Moon-Beam-8B-A1B, con pesos completos en BF16, licencia MIT y una ventana de contexto declarada de 3.145.728 tokens (3M). Su arquitectura propia se identifica en los metadatos como `bailing_hybrid`, e incorpora un bucle de pasos adicionales (mecanismo "looped") y extensión de contexto mediante YaRN.

El punto diferencial del modelo no es tanto su rendimiento aislado como su interacción con un componente externo denominado session ledger, implementado en la herramienta terrabeam. Según la model card, el modelo por sí solo resuelve 8 de 100 tareas del conjunto Staircase en conversaciones de hasta 3M de tokens, frente a 77 de 100 cuando se le dota del ledger; además, cuando se le entrega directamente el pasaje relevante, acierta 99 de 100, lo que sugiere que el cuello de botella está en la recuperación de información dentro de contextos masivos y no en la lectura.

Es relevante ahora porque propone un enfoque poco habitual para contexto extremo: combinar atención lineal/híbrida, extensión YaRN y un bucle de refinamiento con un gestor de memoria externo, todo con pesos abiertos y licencia MIT, lo que permite estudiarlo, ajustarlo y reproducirlo sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos y bucle de pasos (`bailing_hybrid`, "looped", MoE), con extensión de contexto YaRN |
| Parametros totales | 8B (aprox. 8.000 millones) |
| Parametros activos | 1B (aprox. 1.000 millones por token) |
| Longitud de contexto | 3.145.728 tokens (3M) |
| Tipos de cuantizacion | BF16 (pesos completos en este repo); GGUF con variantes que incluyen `Lite-Beam v3` de 1 bit en el build GGUF (mencionado en la model card del modelo 1.5) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal) y GGUF (repo separado) |

Datos adicionales: tamaño del repositorio 15,8 GB, pipeline `text-generation`, requisito de `custom_code` (carga con `trust_remote_code=True`) y código de bucle propio (`loopmb.py`, `ling_patches.py`, `loop_infer.py`). La model card advierte que el recuento de parámetros no está verificado, por lo que las cifras de parámetros y de VRAM derivadas de él no deben tomarse como medidas oficiales.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con capas de mezcla de expertos: de los aproximadamente 8B de parámetros totales, solo unos 1B se activan por token, lo que reduce el coste computacional por paso de decodificación. La etiqueta `bailing_hybrid` apunta a una combinación de atención completa y mecanismos de atención lineal o de estado eficiente, y el tag `yarn` confirma el uso de YaRN para extrapolar la ventana de contexto hasta 3M de tokens. Sobre esa base se añade un bucle de inferencia: el modelo puede ejecutar más de una pasada sobre la representación antes de emitir el token final (`passes=2` en el ejemplo de la model card, con `passes=1` para desactivarlo), lo que el autor enmarca dentro de la familia de modelos "looped".

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación. La model card solo indica que `loop_infer.py` carga los pesos con la precisión usada en entrenamiento, es decir, que el bucle forma parte del régimen de entrenamiento y no es un añadido exclusivamente de inferencia. Existe un modelo base previo (`tablinum/Moon-Beam-8B-A1B`) sobre el que este se presenta como ajuste fino, y en la propia card se referencia un Moon-Beam 1.5 con mejoras de razonamiento en una sola pasada, mecanismo de "enjambre" y autocomprobación (`RalphLoop`), con un 31 % menos de tokens de pensamiento.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional (`apply_chat_template`).
- Razonamiento matemático de varios pasos, con resultados evaluados en GSM8K, GSM8K-Platinum, MATH-500, AIME, HMMT e IMO-AnswerBench.
- Razonamiento científico y de nivel avanzado evaluado en GPQA Diamond y Humanity's Last Exam.
- Bucle de refinamiento interno configurable (1 o más pasadas) que permite mejorar la respuesta a costa de cómputo extra.
- Manejo de contextos extremos: hasta 3.145.728 tokens declarados, con recuperación de pasajes a lo largo de toda la ventana cuando el modelo recibe el fragmento relevante.
- Integración con el session ledger de terrabeam para memoria persistente entre turnos y recuperación de información en conversaciones largas.
- Generación de código y de tareas de oficina evaluada de forma indirecta a través de WorkBench (432 tareas de oficina en conversaciones de 8K a 256K tokens).
- Capacidad multimodal, audio, visión y tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos y documentación corporativa extensa: con 3M de tokens de ventana, el modelo puede cargar un codebase o un corpus normativo completo en un único contexto; el session ledger resulta imprescindible para localizar el pasaje relevante en esos volúmenes.
- Agentes de larga duración con memoria entre sesiones: el session ledger mantiene un registro consultable de la conversación, lo que permite reanudar tareas multi-turno sin depender solo de la ventana de atención.
- Automatización de tareas de oficina sobre documentos: en WorkBench el modelo pasa de 27,3 % a 89,6 % de acierto con el ledger en conversaciones de hasta 256K tokens, lo que lo hace apto para flujos de extracción, comparación y resumen sobre expedientes.
- Razonamiento matemático asistido en entornos educativos o de investigación: los resultados en GSM8K (94,84 %) y GSM8K-Platinum (98,01 %) lo sitúan como una alternativa de bajo coste por token activo para problemas de aritmética y álgebra de nivel escolar y competitivo.
- Estudio e investigación de arquitecturas híbridas y bucles de inferencia: el repositorio publica el código del bucle en Python (`loop_infer.py`, `loopmb.py`, `ling_patches.py`), lo que facilita reproducir el mecanismo, medir el efecto de `passes=1` frente a `passes=2` y experimentar con variantes.
- Base para ajuste fino propio: al estar bajo MIT y distribuir pesos completos en BF16, se puede reentrenar o adaptar con LoRA y publicar derivados sin restricciones de uso comercial.
- Despliegue en hardware limitado mediante cuantización: al activar solo ~1B de parámetros por token, el modelo en GGUF cuantizado (incluidas variantes de 1 bit) puede ejecutarse en equipos de consumo con un buen equilibrio entre calidad y memoria.

## Benchmarks y rendimiento

Resultados de los tests estándar publicados por el autor (porcentaje de acierto):

| Test | Moon-Beam 1 | Checkpoint 1 | Moon-Beam 2 | Preguntas |
|---|---:|---:|---:|---:|
| GSM8K-Platinum | 98,10 % | 97,77 % | 98,01 % | 1.209 |
| GSM8K | 95,53 % | 95,38 % | 94,84 % | 1.319 |
| AA-LCR | 56 % | 32 % | 35 % | 100 |
| MATH-500 | 86,00 % | 87,40 % | no disponible | 500 |
| AIME 2024 | 72,08 % | 75,42 % | no disponible | 30 × 8 intentos |
| AIME 2026 | 60,83 % | 64,17 % | no disponible | 30 × 8 intentos |
| AIME 2025 | 55,00 % | 60,00 % | no disponible | 30 × 8 intentos |
| GPQA Diamond | 54,17 % | 60,86 % | no disponible | 198 × 4 intentos |
| HMMT Feb 2025 | 52,92 % | 43,75 % | no disponible | no disponible |
| HMMT Feb 2026 | 31,82 % | 34,09 % | no disponible | no disponible |
| IMO-AnswerBench | 18,75 % | 32,00 % | no disponible | no disponible |
| Humanity's Last Exam | 5,89 % | 6,81 % | no disponible | no disponible |

Datos de contexto largo (Staircase, 10 tareas por longitud desde 8K hasta 3M tokens):

| Configuración | Tareas resueltas (de 100) |
|---|---:|
| Moon-Beam 2 sin ledger | 8 |
| Moon-Beam 2 con session ledger | 77 |
| Moon-Beam 2 con el pasaje relevante entregado directamente | 99 |

WorkBench (432 tareas de oficina, 8K a 256K tokens): 27,3 % sin ledger frente a 89,6 % con ledger.

Advertencia: estos resultados incluyen un componente externo (el session ledger) desarrollado por el mismo autor y no son comparables de forma directa con evaluaciones estándar de otros modelos bajo contexto largo. No se han publicado resultados de benchmarks comparativos frente a terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el aviso de la ficha indica que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar. Con carácter orientativo y sujeto a esa salvedad, unos 8B en BF16 suponen aproximadamente 16 GB de pesos, más KV cache; en cuantizaciones GGUF de 1 bit a 4 bits el requisito baja de forma sustancial.
- GPU recomendadas: no disponible en la información proporcionada (no se enumeran modelos de GPU concretos).
- Viabilidad en GPU de consumo: el repo GGUF está pensado para que el modelo se ejecute con un solo comando en Linux y Apple silicon, y existe una variante de 1 bit de `Lite-Beam v3`, lo que indicaría viabilidad en hardware modesto, aunque no se publican cifras de VRAM por variante.
- Opciones de despliegue: `terrabeam` (instalador y CLI oficial, versión 0.7.5 del 25 de diciembre de 2026) sobre el build GGUF; `loop_infer.py` como implementación de referencia del bucle (lenta y con decodificación voraz); `AutoModelForCausalLM` con `trust_remote_code=True` para cargar sin bucle. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles. La model card recomienda muestreo con temperatura 1.0, top-p 0.95 y top-k 20, ya que la decodificación voraz puede provocar bucles de repetición en razonamientos largos.

## Comparativa con modelos similares

La información disponible solo permite comparar con las versiones anteriores del propio autor. No se han proporcionado datos de modelos comparables de otros desarrolladores.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B | 8B / 1B | 3.145.728 tokens | MIT | Pesos BF16 en el repo principal y GGUF en repo separado |
| Moon-Beam 1.5 · 8B-A1B (Preview) | 8B / 1B | no disponible | MIT | Pesos y GGUF publicados; razonamiento en una pasada, enjambre y `RalphLoop`, con un 31 % menos de tokens de pensamiento |
| tablinum/Moon-Beam-8B-A1B (modelo base) | 8B / 1B | no disponible | MIT | Modelo base sobre el que se ajustó Moon-Beam 2 |

Frente a los modelos comparables de la misma categoría (MoE de ~8B totales y ~1B activos con contexto extendido de terceros), no hay datos de rendimiento ni de disponibilidad en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara exclusivamente `language: en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- Brecha entre la ventana declarada y el rendimiento efectivo: en Staircase, el modelo sin ledger resuelve solo 8 de 100 tareas en conversaciones largas, frente a 99 de 100 cuando recibe el pasaje relevante. El contexto de 3M tokens no equivale a capacidad de recuperación automática.
- Dependencia de componentes externos: los resultados destacados (77/100 en Staircase, 89,6 % en WorkBench) se obtuvieron con el session ledger de terrabeam, no con el modelo aislado, y ese componente procede del mismo autor.
- Riesgo de bucles de repetición: la card advierte explícitamente de que la decodificación voraz provoca bucles en razonamientos largos y recomienda temperatura 1.0, top-p 0.95 y top-k 20.
- Recuento de parámetros no verificado: el aviso de la ficha lo indica expresamente, por lo que las cifras de tamaño de pesos y VRAM derivadas son aproximadas.
- Implementación de referencia lenta: `loop_infer.py` usada como ejemplo es lenta y de decodificación voraz; no está pensada para producción.
- Requisito de `custom_code` y `trust_remote_code=True`: ejecutar el modelo implica cargar código del repositorio, lo que añade superficie de riesgo en entornos productivos y requiere revisión previa.
- Rendimiento mixto en matemáticas competitivas: en HMMT Feb 2025 el "Checkpoint 1" baja de 52,92 % a 43,75 % respecto a Moon-Beam 1, y en IMO-AnswerBench apenas alcanza 18,75–32 %; en comparación, GSM8K se mantiene en el entorno del 95 %.
- Licencia MIT: permite uso comercial, redistribución y modificación sin restricciones relevantes, con la condición habitual de conservar el aviso de copyright y la licencia.
- Actualización del autor: la propia card recomienda consultar Moon-Beam 1.5 como versión más reciente para razonamiento en una sola pasada y GGUFs de 1 bit corregidos.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Moon-Beam 1.5 · 8B-A1B (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release 0.7.5 de terrabeam (25 de diciembre de 2026): https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
