# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B (revision `10fbf86f`), publicada por Xylolabs. Se trata de una arquitectura MoE (Mixture of Experts) del tipo `qwen3_5_moe`, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura del propio identificador. El objetivo de esta version es permitir la inferencia local del modelo base en Apple Silicon con memoria unificada limitada, reduciendo el peso en disco a 21,393 GB (por debajo de 4,5 bits por peso).

El modelo esta pensado para el ecosistema `ml-explore/mlx-lm`, la libreria de inferencia de Apple para sus chips M-series. Xylolabs publica esta variante junto a otras cuantizaciones (3, 6 y 8 bits) y ofrece metricas de degradacion frente a la referencia BF16 medida en divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y prosa reservada. La licencia es MIT, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia actual radica en que hace viable ejecutar un MoE de 35B en un MacBook Pro de 36 GB de memoria unificada con una ventana de contexto de 32K, algo imposible con el modelo sin cuantizar, a cambio de una degradacion medida y documentada (KL de 0,0457 en WikiText-2 y 90,73 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tipo `qwen3_5_moe`) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura `A3B`) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); el autor publica tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 21,393 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B de parametros totales y unos 3B activos por token, identificado en los metadatos como `qwen3_5_moe`. Esta variante concreta es una cuantizacion MLX de 4 bits (por debajo de 4,5 bits por peso) generada por Xylolabs a partir de la revision `10fbf86f` del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, ya que la model card de esta cuantizacion no los detalla y no se ha proporcionado la del modelo base.

La innovacion tecnica documentada es la propia cuantizacion: el autor reporta metricas de fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y prosa reservada). Para 4 bits, la divergencia KL es de 0,045724 en WikiText-2 (90,73 % de acuerdo top-1), 0,035178 en chat (93,41 %) y 0,043632 en prosa reservada (91,73 %), con una comprobacion de respuestas de 7/7 en un conjunto de 7 prompts. El autor advierte que tanto la variante de 4 bits como la de 3 bits estan por debajo de 4,5 bpw y estan orientadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags `text-generation` y `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente `text-generation`.

## Casos de uso

- Inferencia local en MacBook Pro con 36 GB de memoria unificada: el modelo cabe con 32K de contexto segun la tabla del autor, lo que permite ejecutar un MoE de 35B en un portatil sin GPU dedicada usando `mlx_lm.generate`.
- Prototipado de asistentes conversacionales en desarrollo: la cuantizacion de 4 bits mantiene un 93,41 % de acuerdo top-1 en datos de chat frente a BF16, suficiente para iterar en prompts y flujos conversacionales antes de desplegar en hardware mayor.
- Evaluacion de modelos MoE en Apple Silicon: util para investigadores que quieran medir latencia, consumo de memoria y calidad de un MoE de 35B en chips M-series sin depender de servidores CUDA.
- Generacion de codigo en entornos de escritorio: al heredar las capacidades del modelo base y caber en 21,4 GB de pesos, puede usarse como asistente de codigo local en Mac Studio o MacBook Pro de 48 GB o mas.
- Procesamiento de documentos con contexto medio (hasta 32K tokens): adecuado para resumenes, extraccion de informacion y analisis de contratos o informes que quepan en esa ventana, ejecutandose integramente en local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con licencia MIT, permite procesar datos sensibles sin enviarlos a APIs externas, siempre que el caso de uso no exija la maxima fidelidad del modelo BF16.
- Comparativa de cuantizaciones en pipelines de investigacion: el autor publica variantes de 3, 6 y 8 bits con metricas KL, lo que facilita elegir el punto de equilibrio entre memoria y calidad para cada tarea.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 21,393 | 0,045724 | 90,73 % | 0,035178 | 93,41 % | 0,043632 | 91,73 % | 7/7 |
| MLX 6-bit | 28,169 | 0,026272 | 92,89 % | 0,018060 | 95,30 % | 0,020137 | 93,98 % | 7/7 |
| MLX 8-bit | 36,828 | 0,022047 | 93,62 % | 0,013537 | 95,94 % | 0,016231 | 94,55 % | 7/7 |
| MLX 3-bit | 16,696 | 0,108708 | 86,13 % | 0,082174 | 89,66 % | 0,114123 | 86,49 % | 38/40 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 21,393 GB de pesos en disco para la cuantizacion de 4 bits; el autor indica que cabe en 36 GB de memoria unificada con 32K de contexto.
- Hardware recomendado por el autor: MacBook Pro (36 GB), MacBook Pro / Mac mini (48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con 32K de contexto.
- GPU compatibles: exclusivamente Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta cuantizacion.
- Cabe en consumer hardware: si, en equipos Apple con 36 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit --prompt "Hello"`); no se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit (esta) | 35B totales / ~3B activos | 32K | MLX safetensors, 21,4 GB | MIT | Cuantizacion 4-bit, KL 0,0457 en WikiText-2 |
| Ornith-1.5-35B-A3B-MLX-8bit | 35B totales / ~3B activos | 32K | MLX safetensors, 36,8 GB | MIT | Mayor fidelidad (KL 0,0220), requiere mas memoria |
| Ornith-1.5-35B-A3B-MLX-6bit | 35B totales / ~3B activos | 32K | MLX safetensors, 28,2 GB | MIT | Punto intermedio (KL 0,0263) |
| Ornith-1.5-35B-A3B-MLX-3bit | 35B totales / ~3B activos | 32K | MLX safetensors, 16,7 GB | MIT | Menor memoria, mayor degradacion (KL 0,1087) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors BF16 | no disponible | Referencia de calidad; no cabe en 36 GB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 90,73 % de acuerdo top-1 en WikiText-2 y 93,41 % en chat frente a BF16; tareas que requieran maxima fidelidad deberian usar 6 u 8 bits.
- El autor clasifica esta variante (junto a la de 3 bits) como "for memory-limited setups" por estar por debajo de 4,5 bpw.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion agresiva, puede aumentar respecto al modelo base.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingue concreto.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; no obstante, el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.
- Compatibilidad limitada a Apple Silicon y a la libreria MLX; no hay pesos GGUF ni soporte documentado para CUDA.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM.
- El contexto maximo documentado en la tabla de hardware es de 32K; no se confirma si el modelo base soporta ventanas mayores.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
