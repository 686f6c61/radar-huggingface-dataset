# sunny114514/Inkling-2-Mini-Compact-CUDA

## Resumen

Inkling-2-Mini-Compact-CUDA es un checkpoint de texto cuantificado en precisión mixta derivado de la familia Inkling-2-Mini, un modelo MoE (mixture of experts) creado originalmente por Thinking Machines Lab. Lo publica el usuario sunny114514 como un "merge" de los dos checkpoints LookAtMyQuant de Shin Megami Boson: toma las proyecciones del padre compacto (5,38 GB) para 450 de los 3.072 pares de expertos y el resto de componentes del padre mayor (8,87 GB). El resultado es un modelo de 26.068 millones de parámetros de texto que ocupa 8,35 GB en disco, con una media efectiva de 2,55 bits por parámetro.

La relevancia de este checkpoint es de ingeniería de despliegue: demuestra que un MoE de 26.000 millones de parámetros puede ejecutarse íntegramente en una GeForce RTX 3060 de 12 GB mediante cuantización de pesos en 1, 2, 3 y 4 bits para los expertos enrutados, con decodificación en FP16 para K/V. El 90,18% de los pesos matriciales de los expertos usan 2 o 3 bits. Se conservan las 24 capas físicas y los 128 identificadores de experto por capa.

El modelo mantiene la licencia Apache 2.0 sobre los pesos derivados y el código original del proyecto acompañante, e incluye el aviso MIT de la implementación de referencia original. Está pensado para text-generation y conversación, y requiere un runner CUDA propio (no es compatible directamente con presets GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 24 capas fisicas, 128 expertos por capa |
| Parametros totales | 26.068.156.416 (modelo de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la CLI de chat usa 4.096 tokens por defecto) |
| Tipos de cuantizacion | Precisión mixta: 1, 2, 3, 4 bits en expertos enrutados; 2, 3, 4, 6, 8 bits en proyecciones densas, embeddings y cabeza de salida; media efectiva 2,55 BPW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos derivados y codigo original); aviso MIT de la implementacion de referencia |
| Formato de pesos | inkling2-packed-v1-sqyfr (formato propio empaquetado); no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE: 24 capas físicas y 128 identificadores de experto por capa, con 3.072 pares de expertos en total. Este checkpoint concreto no se entrena desde cero: es un merge de dos cuantizaciones previas. Para 450 de los 3.072 pares de expertos se usan las proyecciones del padre compacto (5,38 GB) y para el resto se emplean los expertos, la atención, los routers, los embeddings y la cabeza de salida del padre mayor (8,87 GB). Se conservan todas las capas y todos los expertos del modelo original.

La cuantización es de precisión mixta por grupo de matrices. Los expertos enrutados (proyecciones gate/up y down) usan anchos de 1, 2, 3 y 4 bits con una media ponderada de 2,42 bits por peso; las proyecciones lineales densas empaquetadas usan 2, 3, 4, 6 y 8 bits (media 5,46); los embeddings de tokens usan 2, 3, 4, 6 y 8 bits (media 2,58); y la cabeza de salida de vocabulario usa 2, 3, 4, 6 y 8 bits (media 3,39). La media efectiva de 2,55 BPW incluye escalas, codebooks, indexación, sobrecarga del contenedor y tensores BF16/FP32 retenidos. Los 28 archivos de pesos ocupan 8.323.455.552 bytes; el total de runtime con tokenizer y configuración es de 8.349.693.242 bytes en 61 archivos.

No se documentan en la model card los datos de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal: la model card indica explícitamente que la aceptación y aceleración de DSpark no se han medido para este checkpoint.

## Capacidades

- Generación de texto y conversación multi-turno (la CLI de chat admite multi-turno).
- Razonamiento matemático: la model card reporta 192/200 en GSM8K con decodificación greedy y `reasoning_effort="none"`.
- Generación de código: 147/164 en HumanEval con pass@1 ejecutable.
- Modo de razonamiento configurable mediante `reasoning_effort` (el valor "none" desactiva el esfuerzo de razonamiento).
- Inferencia local en GPU de consumo mediante runner CUDA propio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): la visión no se ha medido para este checkpoint según la model card.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint cabe en una RTX 3060 de 12 GB y permite ejecutar un MoE de 26.000 millones de parámetros en hardware de gama media, útil para prototipado y demos sin acceso a clústeres.
- Asistente de razonamiento matemático offline: con 192/200 en GSM8K, puede usarse para resolver problemas aritméticos y de varios pasos en entornos sin conexión, ajustando `reasoning_effort` según la latencia deseada.
- Generación y revisión de código en local: 147/164 en HumanEval ejecutable lo hace adecuado para autocompletado, generación de funciones y revisión de parches en estaciones de trabajo con una sola GPU.
- Chat multi-turno embebido: la CLI de chat con plantilla de chat y ventana por defecto de 4.096 tokens permite integrarlo en aplicaciones de conversación de escritorio.
- Experimentación con cuantización extrema: sirve como banco de pruebas para investigar el impacto de 1-4 bits en expertos MoE sobre calidad (comparando con el padre de 8,87 GB).
- Despliegue en Windows x64 con CUDA: el DLL precompilado y el runner permiten montar un servicio de generación de texto en Windows sin recompilar, útil para integraciones empresariales en ese sistema operativo.
- Evaluación comparativa de merges de cuantización: útil para estudiar técnicas de mezcla de checkpoints cuantizados y su efecto en benchmarks como GSM8K y HumanEval.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3060 de 12 GB, misma plantilla de chat, decodificación greedy, `reasoning_effort="none"`, batch size 2, K/V en FP16 y presupuesto de salida de 1.536 tokens:

| Checkpoint | Runtime (GB) | GSM8K (primeras 200 preguntas) | HumanEval (pass@1 ejecutable) |
|---|---:|---:|---:|
| Compact CUDA expert mix | 8,35 | 192/200 | 147/164 |
| LookAtMyQuant parent | 8,87 | 195/200 | 145/164 |

En ejecuciones separadas de 1.024 tokens, las asignaciones máximas de PyTorch fueron de 8,329 GiB en GSM8K y 8,380 GiB en HumanEval. No se han medido para este checkpoint: throughput de prefill/decode en un solo usuario, contexto máximo, KL nativa frente al teacher ni comparaciones de razonamiento de bajo esfuerzo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,35 GB de pesos en disco; las asignaciones máximas medidas en PyTorch fueron de 8,329 GiB (GSM8K) y 8,380 GiB (HumanEval) con K/V en FP16 y 1.024 tokens.
- GPU recomendadas: GeForce RTX 3060 de 12 GB (probada, SM 8.6). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 3060 12 GB; no se confirma en GPUs con menos de 10-12 GB.
- Opciones de despliegue: runner CUDA propio del proyecto `inkling-mini-cuda` con DLL precompilado para Windows x64; no compatible con presets GGUF (Q2_K, Q4_K_M) porque usan otro formato de almacenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido métricas de velocidad para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-Compact-CUDA | 26.068 M (MoE) | no disponible | 192/200 | 147/164 | Apache 2.0 | inkling2-packed-v1-sqyfr |
| Inkling-2-Mini-LookAtMyQuant-8.9GB (padre) | 26.068 M (MoE) | no disponible | 195/200 | 145/164 | Apache 2.0 | packed |
| Inkling-2-Mini-LookAtMyQuant-5.4GB (padre) | 26.068 M (MoE) | no disponible | no disponible | no disponible | Apache 2.0 | packed |
| Inkling-2-Mini (original, Thinking Machines Lab) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | safetensors (referencia) |

No se dispone de datos de benchmarks de los padres de 5,4 GB ni del modelo original en la información proporcionada.

## Limitaciones y advertencias

- Requiere el runner CUDA acompañante; no funciona con presets GGUF estándar como Q2_K o Q4_K_M.
- El DLL precompilado solo se ha probado en Windows x64 con una RTX 3060 (SM 8.6); otros sistemas y GPUs no están verificados.
- No se han medido visión, aceptación/aceleración de DSpark, throughput de prefill/decode en un solo usuario, contexto máximo, KL nativa frente al teacher ni razonamiento de bajo esfuerzo.
- La ventana de contexto real no está documentada; la CLI de chat usa 4.096 tokens por defecto, lo que limita conversaciones o documentos largos.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; los benchmarks de 192/200 en GSM8K y 147/164 en HumanEval son resultados de un autor independiente, no validados por terceros.
- Al ser un merge de cuantizaciones, puede heredar sesgos y errores de los padres; no se documentan sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso MIT de la implementación de referencia y respetar la política de uso aceptable de Thinking Machines Lab.
- El modelo base original no documenta datos de entrenamiento en la información disponible, lo que dificulta evaluar procedencia y sesgos del dataset.

## Enlaces

- [Hugging Face: sunny114514/Inkling-2-Mini-Compact-CUDA](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA)
- [Pesos v0.1.0](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/tree/v0.1.0)
- [Desglose de cuantización verificado](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/blob/main/evaluation/quantization.json)
- [Resultados emparejados a 1.536 tokens](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/blob/v0.1.0/evaluation/budget-1536/paired/summary.json)
- [Scorecard a 1.024 tokens](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/blob/v0.1.0/evaluation/scorecard.json)
- [Recipe de la mezcla](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/blob/v0.1.0/recipe.json)
- [Licencia](https://huggingface.co/sunny114514/Inkling-2-Mini-Compact-CUDA/blob/v0.1.0/LICENSE)
- [Repositorio GitHub inkling-mini-cuda](https://github.com/sunnyspot114514/inkling-mini-cuda)
- [Guía de instalación en Windows](https://github.com/sunnyspot114514/inkling-mini-cuda/blob/v0.1.0/README.md#quick-start-on-windows)
- [DLL CUDA precompilado v0.1.0](https://github.com/sunnyspot114514/inkling-mini-cuda/releases/download/v0.1.0/inkling_packed.dll)
- [Aviso MIT de LookAtMyQuant](https://github.com/sunnyspot114514/inkling-mini-cuda/blob/v0.1.0/licenses/LookAtMyQuant-MIT.txt)
- [Modelo original Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Padre de 5,38 GB](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)
- [Padre de 8,87 GB](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB)
- [Política de uso aceptable de Thinking Machines](https://thinkingmachines.ai/model-acceptable-use-policy/)
