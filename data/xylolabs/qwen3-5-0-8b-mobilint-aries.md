# Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES

## Resumen

Qwen3.5-0.8B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-0.8B, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint MLA100 (plataforma ARIES). El modelo base es un transformer causal de 0,8B parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuerta y FFN, desarrollado por Qwen (Alibaba) con soporte nativo de 262.144 tokens de contexto.

La relevancia de este artefacto es de despliegue: no es un modelo nuevo, sino un bundle de inferencia optimizado para hardware NPU, generado con el compilador abierto `aries-open-compiler` y consumido por `aries-open-runtime`/`aries-open-driver`. La cuantización W8A16 (Global8) reduce el tamaño a 1,30 GB y la huella en DRAM de la NPU a 735 MiB, con una pérdida de calidad mínima medida frente a FP32 (KL de 0,0017 en WikiText-2 y 96,88 % de top-1).

Está pensado para prototipado y desarrollo en dispositivos con MLA100, no para servidores GPU convencionales. Su licencia Apache-2.0 permite uso comercial, y el proyecto es una iniciativa comunitaria independiente no afiliada a Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention + FFN; layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W8A16 (Global8); empaquetado propietario `.mxqpack` |
| Idiomas soportados | en, zh, ko, multilingual (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle NPU Mobilint ARIES); el modelo base está en safetensors para Transformers |

Datos adicionales del modelo base: dimensión oculta 1024, 24 capas, embedding de tokens 248.320 (con padding), dimensión intermedia del FFN 3584, Gated DeltaNet con 16 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 8 cabezas Q y 2 KV (dimensión 256, RoPE 64), salida LM atada al embedding y MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Gated Attention clásica, intercalados con FFN. Este diseño busca alto rendimiento de inferencia con latencia y coste reducidos, y es coherente con el contexto nativo de 262.144 tokens. El modelo base se presenta como un modelo causal con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento) con fusión temprana de tokens multimodales y RL escalado en entornos multiagente; no se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

El artefacto de Xylolabs no reentrena el modelo: aplica cuantización W8A16 con el esquema Global8 y lo compila para la NPU MLA100 mediante `aries-open-compiler`. Las métricas declaradas se midieron en una MLA100 por PCIe 4.0 x8 (firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS), con decodificación greedy y prefill por lotes de 8 núcleos (`M=64`), evaluando sobre WikiText-2 de 256 tokens y prompts de chat en inglés y coreano frente a FP32 de Hugging Face.

## Capacidades

- Generación de texto y razonamiento en el modelo base, con modo de pensamiento (etiquetas think) heredado de la familia Qwen3.5.
- Capacidad multimodal del modelo base (lenguaje y visión) según la model card de Qwen3.5-0.8B; el bundle `.mxqpack` se distribuye con pipeline `text-generation`, por lo que la ruta de visión no está confirmada en este artefacto.
- Contexto largo nativo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Soporte multilingüe declarado (en, zh, ko y multilingual; el base declara 201 idiomas y dialectos).
- Ejecución en NPU Mobilint MLA100 mediante `aries-rt` (comando `pack-llm` con modo `--chat`).
- Multi-token prediction (MTP) entrenado en el modelo base, orientado a decodificación especulativa.
- No se documenta en la información disponible soporte explícito de tool calling o function calling para este bundle.

## Casos de uso

- Asistente conversacional en dispositivo con NPU MLA100: el bundle permite ejecutar chat multi-turno con 52,31 tok/s y TTFT de 275 ms a 128 tokens, adecuado para interfaces locales con presupuesto energético de 17,60 W.
- Procesamiento de documentos largos en el borde: el contexto nativo de 262.144 tokens permite resumir o consultar contratos, informes o logs sin troceado agresivo, siempre que la memoria de la NPU lo permita.
- Prototipado de aplicaciones multilingües: cobertura declarada de inglés, chino, coreano y multilingüe para pruebas de internacionalización antes de escalar a modelos mayores.
- Evaluación de hardware NPU: el paquete sirve como referencia reproducible (KL 0,0017 en WikiText-2, 96,88 % top-1) para validar el rendimiento de la MLA100 en cargas de decodificación LLM.
- Generación de texto en entornos con restricciones de memoria: 735 MiB de DRAM en NPU y 1,30 GB en disco lo hacen viable en equipos compactos.
- Fine-tuning y experimentación sobre el modelo base: la model card de Qwen indica que el tamaño de 0,8B está orientado a prototipado, ajuste específico de tareas e investigación; el bundle cuantizado sirve para validar el comportamiento antes de entrenar.
- Integración en pipelines de CI para regresión de calidad de cuantización: las métricas de KL y top-1 permiten comparar versiones del compilador o del esquema de cuantización.

## Benchmarks y rendimiento

Métricas del bundle en MLA100 (medidas por el autor, decodificación greedy, prefill Global8 con `M=64`):

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del archivo | 1,30 GB |
| DRAM en NPU | 735 MiB |
| WikiText-2 KL (256 tokens) | 0,0017 (96,88 % top-1) |
| Chat EN+KO KL | 0,0024 (96,88 % top-1) |
| Throughput | 52,31 tok/s |
| TTFT a 128 tokens | 275 ms |
| Consumo | 17,60 W |
| Eficiencia | 0,337 J/tok |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este bundle ni para el modelo base en la model card citada.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 (plataforma ARIES), accesible en `/dev/aries0` mediante `aries-open-driver` y `aries-rt`.
- Memoria: 735 MiB de DRAM en la NPU para el bundle W8A16; 1,30 GB de almacenamiento en disco.
- Entorno de referencia medido: PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: el artefacto es un `.mxqpack` específico de NPU y no un checkpoint safetensors/GGUF.
- Despliegue: `aries-rt pack-llm` tras descargar el bundle con `hf download`; el modelo base, en cambio, es compatible con Transformers, vLLM, SGLang y KTransformers.
- Rendimiento medido: 52,31 tok/s, TTFT de 275 ms a 128 tokens, 17,60 W y 0,337 J/tok en MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Mobilint-ARIES | 0,8B | 262.144 | `.mxqpack` / NPU MLA100 | Apache-2.0 | Cuantizado W8A16, 52,31 tok/s en MLA100 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | 262.144 | safetensors / GPU, CPU | Apache-2.0 | Modelo original sin cuantizar; compatible con vLLM, SGLang, Transformers |
| Otros bundles MLA100 | no disponible | no disponible | `.mxqpack` / NPU MLA100 | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El artefacto solo es ejecutable en NPU Mobilint MLA100 con el runtime y driver de ARIES; no sirve para GPU ni para llama.cpp/Ollama.
- La cuantización W8A16 introduce una degradación pequeña pero medible (KL 0,0017–0,0024, 96,88 % top-1); en tareas sensibles conviene validar con el modelo FP32.
- El modelo base de 0,8B está orientado por Qwen a prototipado, ajuste de tareas e investigación, no a despliegues de máxima exigencia.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado tasas de alucinación en la información disponible.
- La cobertura multilingüe del bundle se limita a los idiomas declarados (en, zh, ko, multilingual); el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el proyecto es comunitario e independiente, sin afiliación ni respaldo de Mobilint; "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- No se documenta soporte de tool calling ni de visión en este bundle concreto; asumir solo generación de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
