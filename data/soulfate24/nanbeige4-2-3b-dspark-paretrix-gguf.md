# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo Nanbeige4.2-3B, publicada por el usuario Soulfate24 bajo la suite de cuantizacion Paretrix. El modelo base, Nanbeige4.2-3B, es un LLM de 4.169.800.704 parametros reales (segun los safetensors del repositorio) desarrollado por Nanbeige, orientado a generacion de texto conversacional en ingles y chino. La variante DSpark anade un modulo de decodificacion especulativa (draft model) que acelera la inferencia.

El interes de esta publicacion no reside en el modelo en si, sino en el metodo de cuantizacion. Paretrix es una suite empirica de cuantizacion activacion-aware que, en lugar de aplicar una familia de bitwidth uniforme a toda la red, mide la respuesta de cada clase de tensor a cada tipo de cuantizacion contra los logits BF16 de referencia y planifica cada nivel mediante un problema de knapsack exacto. El resultado son una docena de niveles de cuantizacion con tamanos entre 1769 MiB y 4229 MiB, cada uno posicionado como no dominado en la frontera de Pareto entre tamano y perplejidad.

La relevancia actual es practica: ofrece alternativas a las cuantizaciones estandar de llama.cpp (Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M) con metricas de fidelidad publicadas (PPL, KLD, RMS delta p, top-p agreement) y un formato directamente desplegable en llama.cpp y ecosistemas compatibles. El repositorio ocupa 69,8 GB e incluye todos los niveles, lo que permite elegir el compromiso tamano/calidad adecuado para cada presupuesto de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.2-3B); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 4.169.800.704 (4,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el regimen de evaluacion de Paretrix usa contexto 4096 x 8 |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria declarada: transformers; motor: llama.cpp / gguf-py) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.2-3B (numero de capas, dimension oculta, tipo de atencion, composicion del dataset de entrenamiento ni si hubo RLHF o DPO). Lo que si se documenta es el proceso del modulo DSpark: se trata de un modelo draft para decodificacion especulativa, empaquetado junto con los pesos cuantizados del modelo principal. La decodificacion especulativa permite que un modelo pequeno proponga varios tokens que el modelo grande verifica en paralelo, reduciendo la latencia por token generado sin alterar la distribucion de salida.

La innovacion tecnica destacable esta en la cuantizacion Paretrix. El proceso parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada una, mueve cada clase de tensor individualmente a cada tipo de cuantizacion y mide la desviacion frente a los logits BF16. Con esas celdas de medida, un knapsack exacto planifica cada nivel de cuantizacion, y un duelo en el regimen de veredicto (contexto 4096 x 8, build 12420 de llama.cpp) decide si el plan sustituye al campeon. El autor reporta 25 dominaciones estrictas de Pareto, es decir, niveles que baten a la cuantizacion estandar correspondiente en al menos una metrica sin empeorar otra.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los tags del repositorio (`conversational`, `text-generation`).
- Razonamiento y generacion de codigo: capacidad esperable de un LLM de 4,17 B, aunque no se publican benchmarks especificos en la informacion disponible.
- Decodificacion especulativa mediante el modulo draft DSpark, que acelera la generacion en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo a traves de APIs compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en hardware de gama baja: los niveles Femto-21pc (1769 MiB) y Pico-24pc (2004 MiB) permiten ejecutar el modelo en GPUs consumer con 2-4 GB de VRAM libre, util para prototipos y demos locales.
- Inferencia en CPU con llama.cpp: los niveles Compact-33pc (2685 MiB) y Mini-30pc (2456 MiB) caben en RAM de portatiles convencionales y ofrecen un equilibrio razonable entre calidad y velocidad para asistentes de texto.
- Servicio conversacional en ingles y chino: el modelo base esta entrenado para ambos idiomas, por lo que sirve para chatbots bilingues en atencion al cliente o soporte interno.
- Aceleracion con decodificacion especulativa: el modulo DSpark reduce la latencia por token en despliegues con llama.cpp, adecuado para interfaces interactivas donde el tiempo hasta el primer token y la velocidad de generacion importan.
- Evaluacion de metodos de cuantizacion: los niveles Paretrix con metricas publicadas (PPL, KLD, RMS delta p, top-p) permiten a investigadores comparar estrategias de cuantizacion no uniforme frente a las estandar de llama.cpp.
- Generacion de texto por lotes en entornos con VRAM limitada: el nivel Quality-36pc (2911 MiB) mantiene una PPL de 31,6094, inferior a la del Q8_0 stock (31,6031 en la practica equivalente) con un 31 % menos de tamano, lo que permite mayor paralelismo por GPU.
- Fine-tuning ligero o destilacion sobre el modelo cuantizado: no recomendado directamente sobre GGUF, pero el modelo base en safetensors (4,17 B) es manejable en una sola GPU de 24 GB para adaptaciones con LoRA.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor (PPL medida contra el modelo de referencia; KLD y RMS delta p frente a logits BF16; top-p como acuerdo de distribucion):

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4229 | 31,6031 | +1,6930 | 0,0154 | 3,13 % | 95,5 % |
| Fidelity-48pc | 3822 | 31,6890 | +1,7788 | 0,0206 | 3,36 % | 94,6 % |
| Precision-42pc | 3364 | 31,7653 | +1,8552 | 0,0360 | 4,57 % | 92,3 % |
| Q6_K-imx (stock) | 3266 | 31,9481 | +2,0380 | 0,0451 | 4,86 % | 92,1 % |
| Quality-36pc | 2911 | 31,6094 | +1,6992 | 0,0579 | 5,56 % | 89,8 % |
| Q5_K_M-imx (stock) | 2849 | 32,1203 | +2,2101 | 0,0719 | 5,98 % | 89,3 % |
| Compact-33pc | 2685 | 32,0544 | +2,1443 | 0,0796 | 6,44 % | 88,3 % |
| Mini-30pc | 2456 | 32,1541 | +2,2440 | 0,1209 | 7,81 % | 85,7 % |
| IQ4_XS-imx (stock) | 2268 | 32,6725 | +2,7624 | 0,1971 | 9,76 % | 82,2 % |
| Nano-27pc | 2231 | 33,0817 | +3,1716 | 0,1746 | 9,42 % | 82,7 % |
| Pico-24pc | 2004 | 34,8452 | +4,9350 | 0,2915 | 11,87 % | 76,4 % |
| IQ3_M-imx (stock) | 1985 | 33,2823 | +3,3722 | 0,4923 | 15,06 % | 71,5 % |
| Femto-21pc | 1769 | 33,8955 | +3,9854 | 0,5085 | 15,42 % | 68,6 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,8 GB (Femto-21pc, 1769 MiB) y 4,2 GB (Q8_0, 4229 MiB) solo para los pesos; anadir margen para contexto KV cache (el regimen de evaluacion usa 4096 tokens x 8).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para los niveles superiores (RTX 3060, RTX 4060, RTX 4070); para los niveles inferiores basta con 2-3 GB (GTX 1650, portatiles integrados con VRAM dedicada).
- Cabe en GPU consumer: si, en todos los niveles; el nivel Q8_0 requiere ~4,5 GB con overhead, el Femto-21pc ~2 GB.
- Opciones de despliegue: llama.cpp (motor de referencia, build 12420), Ollama, y servidores compatibles con endpoints; el repositorio declara `endpoints_compatible`. vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa con DSpark deberia reducir la latencia por token frente a la generacion sin draft, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.2-3B-DSpark-Paretrix (este) | 4,17 B | no disponible | 13 niveles GGUF (1769-4229 MiB) | Apache 2.0 | Hugging Face, 4114 descargas |
| Nanbeige4.2-3B (base) | 4,17 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones estandar llama.cpp (Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M) | 4,17 B | no disponible | uniforme por familia de bitwidth | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa con modelos de la misma categoria (Qwen2.5-3B, Llama-3.2-3B, Phi-3.5-mini) no esta disponible en la informacion proporcionada; no se publican datos de rendimiento que permitan una comparacion justa.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks de capacidad (razonamiento, codigo, matematicas), por lo que la calidad real del modelo base es desconocida a partir de esta ficha.
- Riesgo de alucinacion inherente a un LLM de 4,17 B; los niveles de cuantizacion agresivos (Femto-21pc, Pico-24pc) degradan la fidelidad de distribucion (KLD 0,29-0,51, top-p 68-76 %) y pueden aumentar la incoherencia.
- El nivel Q8_0 stock tiene una PPL ligeramente inferior a la de varios niveles Paretrix; la eleccion debe basarse en el compromiso tamano/calidad y no solo en la PPL.
- Licencia Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantias sobre el modelo base ni sobre el modulo DSpark.
- El repositorio ocupa 69,8 GB; descargar solo el nivel deseado requiere usar herramientas de descarga selectiva.
- La model card no documenta la longitud de contexto nativa del modelo base; asumir 4096 tokens puede ser conservador o insuficiente segun el caso.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni procesos de alineacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modulo draft DSpark: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-DSpark
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp (motor): https://github.com/ggml-org/llama.cpp
