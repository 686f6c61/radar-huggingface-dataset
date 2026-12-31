# rishabhguptajs/llm350m-sft

## Resumen

llm350m-sft es la version de chat del modelo llm350m-base, un modelo de lenguaje de 349 millones de parametros entrenado desde inicializacion aleatoria por rishabhguptajs sobre 2.300 millones de tokens, con un coste de entrenamiento declarado de unos 21 dolares. Sobre esa base se aplico un ajuste supervisado (SFT) de 10 minutos con 24.400 conversaciones empaquetadas (50 millones de tokens) para dotarlo de formato conversacional.

El modelo emplea una arquitectura tipo Llama (transformer decoder-only) con tokenizador basado en rangos de tiktoken y una ventana de contexto de 1.024 tokens. Su relevancia es fundamentalmente educativa: documenta de forma reproducible (codigo y logs publicados) el ciclo completo de preentrenamiento y alineacion basica de un modelo pequeno, y resulta adecuado para experimentar con tecnicas de SFT, cuantizacion e inferencia local.

No obstante, sus resultados en benchmarks estan cerca del azar en tareas de conocimiento y razonamiento (MMLU 25,6 frente a 25 de azar; GSM8K 2,0), por lo que debe entenderse como una pieza de aprendizaje y prototipado, no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (según tags del Hub) |
| Parametros totales | 349.105.152 (349M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF (variantes publicadas en llm350m-sft-GGUF); pesos principales en fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (tokenizador con rangos de tiktoken, licencia MIT) |
| Formato de pesos | safetensors (fp32), checkpoint .pt original y GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo base se entrena desde inicializacion aleatoria sobre 2.300 millones de tokens, con una arquitectura transformer decoder-only tipo Llama y tokenizador cuyos rangos provienen de tiktoken. La version SFT mantiene esa arquitectura y anade 1.525 pasos de ajuste supervisado con 32 secuencias por paso (dos pasadas sobre 24.400 conversaciones empaquetadas, 50 millones de tokens), con la perdida calculada unicamente sobre los tokens del asistente, tasa de aprendizaje 3e-5, 30 pasos de calentamiento y decaimiento en el ultimo 90%. La perdida de validacion final fue 1,355.

La mezcla de datos de SFT es: chat general 45% (SmolTalk), instrucciones de codigo 20% (self-oss-instruct-sc2-exec-filter-50k y opc-sft-stage2), matematicas con codigo 15% (NuminaMath-TIR), seguimiento de instrucciones 8% (tulu-3-sft-personas-instruction-following), llamadas a herramientas 7% y repeticion de texto plano 5% (fineweb-edu). El formato de chat es texto plano con cabeceras de rol (`<|system|>`, `<|user|>`, `<|assistant|>`), cada turno terminado en el token `<|endoftext|>` (id 32767), que tambien detiene la generacion. No se documenta el uso de RLHF/DPO; el autor solo menciona SFT.

## Capacidades

- Generacion de texto conversacional en ingles siguiendo formato multi-turno de roles.
- Seguimiento basico de instrucciones y respuesta a preguntas simples.
- Generacion de fragmentos de codigo e instrucciones de codigo, aunque con fiabilidad muy baja (HumanEval pass@1 6,7).
- Razonamiento matematico elemental y problemas con codigo, con tasas muy bajas (GSM8K 2,0; MATH-500 3,6).
- Soportado por un subconjunto de datos de llamadas a herramientas (7% del mix), aunque no se detalla un esquema de function calling estructurado.
- Uso de plantilla de chat nativa (`apply_chat_template`) y parada en `<|endoftext|>`.
- Sin capacidades de vision, audio, agentes multi-paso ni modo thinking documentado.
- Modelo solo en ingles.

## Casos de uso

- Aprendizaje del ciclo completo de entrenamiento: sirve para reproducir el flujo preentrenamiento + SFT con codigo y logs publicos, util en cursos y talleres de IA open source.
- Experimentacion con metodologias de SFT: permite probar tecnicas de empaquetado de conversaciones, perdida sobre tokens del asistente o mezclas de datos con un coste de computo minimo.
- Prototipado de interfaces conversacionales en local: su ventana de 1.024 tokens y su formato de chat sencillo lo hacen apto para validar el diseno de un producto de chat antes de escalar a un modelo mayor.
- Pruebas de cuantizacion y despliegue en llama.cpp/Ollama: al publicarse variantes GGUF, sirve para validar pipelines de inferencia local y medir degradacion por cuantizacion en un modelo pequeno.
- Benchmarking propio: util como punto de partida de bajo coste en estudios de comparacion de arquitecturas o tokenizadores tiny a los que despues se anaden modelos mayores.
- Filtrado y depuracion de datos de instrucciones: con 349M de parametros y 1.355 de perdida de validacion, permite iterar sobre datasets y formatos de chat antes de aplicar cambios a modelos de mayor escala.
- Educacion sobre alucinacion y limites de los LLM: sus errores frecuentes en aritmetica y hechos documentados lo convierten en un caso claro para analizar por que un modelo pequeno falla.

## Benchmarks y rendimiento

Resultados reportados por el autor con EleutherAI lm-evaluation-harness 0.4.13 (tareas de opcion multiple ponderadas por verosimilitud; prompts de GSM8K y MATH-500 envueltos en formato de chat; HumanEval y MBPP como completado de codigo plano):

| Tarea | Shots | Puntuacion | Azar |
|---|---|---|---|
| MMLU | 5 | 25,6 | 25 |
| ARC-Easy (acc_norm) | 0 | 44,7 | 25 |
| ARC-Challenge (acc_norm) | 0 | 25,3 | 25 |
| HellaSwag (acc_norm) | 0 | 31,5 | 25 |
| PIQA (acc_norm) | 0 | 62,4 | 50 |
| WinoGrande | 0 | 50,9 | 50 |
| BoolQ | 0 | 62,0 | 62,2 (mayoria) |
| OpenBookQA (acc_norm) | 0 | 29,0 | 25 |
| GSM8K (flexible, chat) | 5 | 2,0 | 0 |
| MATH-500 (chat) | 4 | 3,6 | 0 |
| HumanEval pass@1 | 0 | 6,7 | 0 |
| MBPP pass@1 | 3 | 1,6 | 0 |

No se proporcionan comparaciones con modelos similares en la model card. El autor indica que los datos de entrenamiento se filtraron para evitar solapamientos de 13 palabras con GSM8K, MATH, MATH-500, HumanEval, MBPP y HellaSwag; MMLU, ARC, PIQA, WinoGrande, BoolQ y OpenBookQA no se filtraron.

## Requisitos de hardware

- VRAM estimada: con 349M de parametros, en fp32 (los pesos safetensors publicados ocupan en torno a 1,4 GB, con el repo completo en 2,8 GB) la inferencia requiere aproximadamente 1,5-2 GB de VRAM incluyendo tokenizador y activaciones para contexto de 1.024 tokens.
- En cuantizacion GGUF 8-bit/4-bit (variantes en llm350m-sft-GGUF) la huella baja previsiblemente a rangos de 350 MB-700 MB para los pesos, mas la memoria de contexto, aunque el repo no publica cifras exactas de VRAM por variante.
- GPU recomendadas: cabe en cualquier GPU de consumo, incluso GTX 1050 Ti/RTX 3050 con 4 GB o superiores; tambien en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Despliegue: transformers (formato safetensors), llama.cpp y Ollama mediante los GGUF publicados, text-generation-inference (tag `text-generation-inference`), y basta con CPU moderna para inferencia en 4-bit.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por tamano y contexto, se espera una generacion en tiempo interactivo en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark destacado | Disponibilidad |
|---|---|---|---|---|---|---|
| llm350m-sft | 349M | 1.024 | Apache 2.0 | safetensors, GGUF, .pt | MMLU 25,6 | Hugging Face, código y logs publicados |
| SmolLM-135M | 135M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | no disponible en esta ficha | Hugging Face |
| SmolLM2-360M | 360M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | no disponible en esta ficha | Hugging Face |
| Qwen2-0.5B | ~500M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | no disponible en esta ficha | Hugging Face |

La comparativa se limita a datos de parametros, contexto, licencia y formato; no se dispone de resultados comparativos de benchmarks en la informacion proporcionada para el modelo ni para los alternativos en esta ficha.

## Limitaciones y advertencias

- Rendimiento muy bajo en conocimiento y razonamiento: MMLU 25,6 (azar 25) y GSM8K 2,0, lo que implica alucinaciones frecuentes incluso en preguntas factuales o aritmeticas simples; el autor cita un caso en el que respondio 6 a "2 + 2".
- Ventana de contexto muy corta (1.024 tokens): pierde el hilo en conversaciones largas y no sirve para documentos extensos.
- Solo ingles; no hay soporte multilingue ni datos en castellano.
- Sin alineacion de seguridad especifica: el autor declara que no hay ajuste de seguridad mas alla del SFT publico, por lo que el modelo puede reproducir contenido inapropiado presente en los datos.
- No apto para produccion en escenarios con consecuencias: el propio autor recomienda usarlo para aprender y experimentar.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el tokenizador incorpora rangos de tiktoken bajo licencia MIT (ver TIKTOKEN-LICENSE.txt) y los datos de entrenamiento tienen creditos en DATA_CREDITS.md; conviene revisarlos para despliegues comerciales.
- Tareas de opcion multiple sin filtrado de contaminacion (MMLU, ARC, PIQA, WinoGrande, BoolQ, OpenBookQA) según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/rishabhguptajs/llm350m-sft
- Modelo base: https://huggingface.co/rishabhguptajs/llm350m-base
- GGUF para llama.cpp y Ollama: https://huggingface.co/rishabhguptajs/llm350m-sft-GGUF
- Codigo y logs de entrenamiento: https://github.com/rishabhguptajs/llm350m
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset opc-sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset NuminaMath-TIR: https://huggingface.co/datasets/AI-MO/NuminaMath-TIR
- Dataset tulu-3-sft-personas-instruction-following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
