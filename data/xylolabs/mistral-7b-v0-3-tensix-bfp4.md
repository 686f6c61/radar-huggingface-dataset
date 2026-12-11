# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una versión cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only de Mistral-7B-v0.3, con 7.248.023.552 parámetros, pero sustituye los pesos de las capas de atención y MLP por formatos de coma flotante por bloques (block floating point) bfloat4_b, manteniendo el resto de tensores en bf16.

La motivación del modelo es permitir ejecutar Mistral-7B sobre hardware Tensix con un consumo de memoria muy reducido: el repositorio empaquetado en BFP4 ocupa 4,463 GB, frente a los aproximadamente 14,5 GB del modelo en bf16. La cuantización se realiza mediante la herramienta tensix-bfp-gptq, que adapta la técnica GPTQ al formato de bloque bfloat4_b propio de Tenstorrent, y se ofrece también una variante BFP8 (7,953 GB) con mayor fidelidad numérica.

El modelo es relevante para quienes despliegan LLM en aceleradores Tenstorrent, ya que proporciona pesos listos para cargar con las librerías ttnn y tt-metal, además de scripts de empaquetado y verificación. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial. Al tratarse del modelo preentrenado sin ajuste de instrucciones, no incluye plantilla de chat y está pensado para continuación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), pesos cuantizados en block floating point |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only denso de 7.248 millones de parámetros. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento basada en GPTQ adaptada a los formatos de bloque de Tensix. En concreto, las matrices de atención y de las capas MLP se almacenan en bfloat4_b (BFP4) o bfloat8_b (BFP8), mientras que el resto de tensores permanecen en bf16. El formato block floating point comparte un exponente por bloque de valores, lo que reduce el almacenamiento manteniendo una precisión relativa aceptable.

La fidelidad de la cuantización se mide con la divergencia KL respecto al modelo en BF16 sobre 8.184 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano). El resultado es una KL media de 0,01882 para BFP4 y 0,00040 para BFP8, con un límite de referencia de 1,5 veces la KL de Q4_K_M. Las carpetas `-packed` contienen los mismos valores almacenados como tiles de Tensix y requieren tensix-runner 1cd8d64 o posterior; verificadas tensor a tensor, son idénticas a las carpetas grid salvo el signo del cero (-0.0 se carga como +0.0). No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata de una cuantización del modelo preentrenado.

## Capacidades

- Generación de texto por continuación: el modelo es la versión preentrenada, sin plantilla de chat ni ajuste de instrucciones.
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3.
- Generación de código y matemáticas básicas, limitadas por el tamaño del modelo base.
- Capacidades multilingües heredadas del modelo base (no se detallan idiomas en la información disponible).
- No soporta tool calling ni function calling de forma nativa (modelo base preentrenado).
- No incluye modo de razonamiento explícito ni etiquetas think.
- Sin capacidades de visión ni audio.
- Ejecución en NPU Tensix mediante ttnn/tt-metal, con soporte de tiles en memoria DRAM.
- Compatibilidad con transformers para inferencia en GPU/CPU cargando las carpetas bfp4 o bfp8.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4-packed directamente en una NPU Wormhole o Blackhole para servir generación de texto con un consumo de memoria de unos 4,5 GB, liberando DRAM para otros procesos.
- Prototipado de pipelines de inferencia en aceleradores Tensix: usar los scripts pack_tensix.py y verify_grid.py para validar la conversión de pesos y comparar la fidelidad numérica antes de pasar a producción.
- Investigación sobre cuantización block floating point: comparar las métricas KL de BFP4 y BFP8 frente a Q4_K_M para estudiar el compromiso entre tamaño y calidad en formatos de bloque.
- Generación de texto en entornos con memoria limitada: emplear la variante BFP4 en dispositivos con poca VRAM o DRAM, donde un modelo de 7B en bf16 no cabría, aceptando una pérdida de fidelidad medida de KL 0,01882.
- Evaluación de la degradación por cuantización en tareas de continuación de texto: usar el modelo como referencia para medir cómo afecta BFP4 a la perplejidad en dominios concretos (inglés, coreano) antes de adoptarlo.
- Base para ajuste fino ligero: partir de los pesos cuantizados para experimentos de adaptación con LoRA sobre hardware Tensix, aunque requiere validar la compatibilidad del formato con el pipeline de entrenamiento.
- Benchmarking de latencia y throughput en NPU: medir el rendimiento de Mistral-7B en Tensix con distintos formatos (bfp4, bfp8, bf16) para dimensionar infraestructura de inferencia.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 4,463 | 7,953 | No disponible |
| KL media a BF16 (8.184 posiciones) | 0,01882 | 0,00040 | Limite 1,5x KL de Q4_K_M |
| KL media a BF16 (carpeta packed) | 0,01882 | 0,00040 | Identica a la version grid |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL frente al modelo en BF16.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: aproximadamente 4,5 GB con BFP4 y 8 GB con BFP8 (tamanos empaquetados del repositorio), mas overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BFP4 (RTX 3060, RTX 4060, RTX 4090) usando transformers; el modelo esta pensado para NPU Tensix.
- NPU objetivo: Tenstorrent Wormhole y Blackhole, con las librerias ttnn y tt-metal.
- Cabe en GPU de consumo: si, la variante BFP4 cabe en GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers (carga directa de las carpetas bfp4/bfp8), ttnn/tt-metal para Tensix, tensix-runner 1cd8d64 o posterior para las carpetas packed. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 (este) | 7.248 M | No disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face, orientado a Tensix |
| mistralai/Mistral-7B-v0.3 | 7.248 M | 32.768 (segun modelo base) | bf16 | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 cuantizado Q4_K_M (GGUF) | 7.248 M | 32.768 (segun modelo base) | Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp |
| Mistral-7B-Instruct-v0.3 | 7.248 M | 32.768 (segun modelo base) | bf16 / varias | Apache 2.0 | Hugging Face |

La comparativa con Q4_K_M y con el modelo base es la mas directa: el formato BFP4 de Xylolabs compite en tamano (4,46 GB) con Q4_K_M y se evalua frente a el mediante la KL media. La diferencia principal es el soporte nativo de Tensix y la ausencia de ajuste de instrucciones.

## Limitaciones y advertencias

- Modelo preentrenado sin ajuste de instrucciones ni plantilla de chat: no es adecuado para diálogo directo sin un ajuste posterior.
- La cuantización BFP4 introduce una divergencia KL media de 0,01882 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precisión numérica.
- Los idiomas soportados no se detallan; la evaluación de KL solo cubre inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente al modelo base, agravado potencialmente por la cuantización agresiva.
- Las carpetas packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargarán los tiles correctamente.
- El signo del cero se normaliza (-0.0 se carga como +0.0) en las versiones packed, lo que puede afectar a comparaciones bit a bit.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE y citar el modelo base.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio ocupa 40,1 GB en total por incluir todas las variantes; descargar solo la carpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmark completo (BENCHMARKS.md): https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
