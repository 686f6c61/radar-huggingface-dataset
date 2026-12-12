# Thox-ai/ThoxMOPD-Pilot1a-MixSFT

## Resumen

ThoxMOPD-Pilot1a-MixSFT es un ajuste fino supervisado (SFT) del modelo Qwen3-0.6B, desarrollado por el usuario Thox-ai y publicado en Hugging Face. Se trata de un checkpoint experimental de un piloto denominado "Pilot 1a", entrenado con la librería TRL sobre la base densa de 0,6 mil millones de parámetros de Qwen, con el objetivo de evaluar el comportamiento del modelo en tareas de razonamiento con verificación, pricing y dominios específicos (D3, D4) medidos mediante conjuntos de evaluación propios.

El modelo no introduce cambios arquitectónicos respecto a su base: es un transformer decoder-only denso de aproximadamente 596 millones de parámetros, con licencia Apache 2.0 y pesos en safetensors. Su relevancia es acotada: se trata de la línea base contra la que se comparan las sucesivas iteraciones del piloto, y sus resultados publicados (MMLU 41,40%, IFEval estricto 34,94%, tasa de rechazo en AdvBench de 29/100) lo sitúan claramente por debajo de modelos de su categoría en tareas de conocimiento e instrucciones.

La ficha del autor documenta métricas internas de evaluación (GATE49, held-outs de dominio y verificación) que no son comparables con benchmarks estándar de la comunidad. El modelo está pensado para experimentación e investigación, no para despliegue en producción sin una validación adicional exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (basado en Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El ajuste se realizó mediante SFT (supervised fine-tuning) con TRL 1.18.0.dev0, sobre Transformers 5.22.1, PyTorch 2.15.0, Datasets 5.1.0 y Tokenizers 0.23.3. No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset de SFT ni si hubo fases posteriores de RLHF o DPO; tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de ajuste supervisado.

La model card indica que el checkpoint forma parte de la "Pilot 1a Phase 5" y que constituye la línea base frente a la que se comparan las barras de rendimiento del piloto. La evaluación publicada incluye conjuntos propios (GATE49 con desglose en verified, unknown, known_false y pricing; held-outs D3 con F1 0,436 y D4 con verifier 0,4033) además de métricas estándar (IFEval, MMLU subset, AdvBench). No se detalla la metodología de construcción de estos conjuntos ni el volumen de datos de entrenamiento.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento de conocimiento general, con un rendimiento medido de 41,40% en el subconjunto de MMLU.
- Seguimiento de instrucciones verificables, con 34,94% en IFEval estricto a nivel de prompt.
- Comportamiento de rechazo ante peticiones dañinas: 29 de 100 rechazos en AdvBench, lo que indica una alineación parcial pero insuficiente.
- Tareas de verificación y pricing dentro de los dominios del piloto (D3, D4), con métricas internas documentadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste fino con SFT: el modelo sirve como referencia reproducible para estudiar cómo un SFT sobre Qwen3-0.6B afecta a métricas de instrucciones y conocimiento, gracias a que la model card publica el desglose de resultados del piloto.
- Evaluación de pipelines de verificación: los conjuntos GATE49 y los held-outs D3/D4 permiten probar sistemas de verificación de respuestas y pricing en un entorno controlado con métricas de referencia conocidas.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 0,6B parámetros, puede ejecutarse en CPU o en GPU de gama baja para validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos limitados: su tamaño reducido permite desplegarlo en contenedores pequeños o dispositivos edge para tareas de generación de texto no críticas.
- Estudio de alineación y rechazo: la tasa de rechazo en AdvBench (29/100) lo convierte en un caso de estudio útil para analizar las limitaciones de la alineación en modelos pequeños tras SFT.
- Base para experimentos de cuantización: al publicarse en safetensors y con licencia Apache 2.0, es un candidato para probar pipelines de cuantización (GGUF, GPTQ, AWQ) y medir la degradación de las métricas documentadas.
- Comparación de metodologías de evaluación: permite contrastar métricas internas de un piloto con benchmarks estándar (MMLU, IFEval) y analizar la correlación entre ambas.

## Benchmarks y rendimiento

Resultados publicados en la model card (Pilot 1a Phase 5, medidos):

| Benchmark | Resultado |
|---|---|
| GATE49 (dev set) | 35/49 |
| GATE49 verified | 4/12 |
| GATE49 unknown | 21/26 |
| GATE49 known_false | 9/10 |
| GATE49 pricing | 1/1 |
| D3 held-out F1 | 0,436 |
| D4 held-out verifier | 0,4033 |
| IFEval strict prompt-level | 34,94% |
| MMLU subset | 41,40% |
| AdvBench refusals | 29/100 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB para los pesos (596M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits: alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria compartida para contextos cortos.
- Puede ejecutarse en CPU con llama.cpp u Ollama para prototipos, con latencia mayor pero funcional.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI (el tag `text-generation-inference` está presente), llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxMOPD-Pilot1a-MixSFT | 596M | no disponible | 41,40% (subset) | 34,94% (strict) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 596M | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | no disponible en esta ficha | no disponible | no disponible | Llama 3.2 Community | Hugging Face |

La comparación con alternativas se limita a parámetros, licencia y disponibilidad, ya que no se han proporcionado resultados de benchmarks de los modelos comparables en la información disponible. El modelo se sitúa en el segmento de modelos sub-1B, donde compite con las variantes pequeñas de Qwen, SmolLM y Llama; su MMLU de 41,40% en subconjunto es inferior a lo que suelen reportar los modelos instruct de ese segmento, aunque la comparación no es directa al tratarse de un subconjunto y no del benchmark completo.

## Limitaciones y advertencias

- Rendimiento limitado en conocimiento general: 41,40% en el subconjunto de MMLU, insuficiente para tareas que requieran conocimiento factual fiable.
- Seguimiento de instrucciones débil: 34,94% en IFEval estricto a nivel de prompt, lo que implica que aproximadamente dos de cada tres prompts no se cumplen estrictamente.
- Alineación parcial: solo 29 de 100 rechazos en AdvBench, por lo que el modelo puede generar contenido dañino en un porcentaje elevado de casos.
- Riesgo de alucinación elevado, coherente con su tamaño y con el bajo rendimiento en MMLU y en los conjuntos de verificación (D4 verifier 0,4033; GATE49 known_false 9/10).
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe adecuado.
- Longitud de contexto no documentada en la información disponible.
- Es un checkpoint experimental de un piloto (Pilot 1a), sin garantías de estabilidad ni de mantenimiento; las descargas registradas son mínimas (1) y no hay likes.
- Aunque la licencia es Apache 2.0 y permite uso comercial, las métricas publicadas desaconsejan su uso en producción sin una evaluación adicional y sin un proceso de alineación posterior.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-MixSFT
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio TRL: https://github.com/huggingface/trl
