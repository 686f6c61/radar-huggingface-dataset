# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.8-27B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de pesos a formatos de coma flotante por bloques (block floating point) BFP4 y BFP8, empaquetados como tiles Tensix para su carga directa mediante la herramienta tensix-runner. El objetivo es permitir la inferencia del modelo base de 27.781 millones de parámetros sobre hardware de aceleración no-GPU con un coste de memoria reducido.

El modelo base, Qwen3.8-27B, forma parte de la familia Qwen3 y está diseñado para tareas de imagen-texto-a-texto, con arquitectura que combina atención y capas DeltaNet según la model card. Esta cuantización concreta almacena atención, DeltaNet y MLP en bfloat4_b (BFP4) o bfloat8_b (BFP8), manteniendo la LM head en bfloat8_b en el caso BFP4 y el resto de componentes en bf16. El repositorio incluye únicamente las carpetas empaquetadas `bfp4-packed/` y `bfp8-packed/` desde diciembre de 2026.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa para un modelo de ~28B parámetros fuera del ecosistema CUDA, con métricas de degradación medibles (KL respecto a BF16) y licencia Apache 2.0 heredada del modelo base. Es un artefacto de interés para quienes trabajan con hardware Tenstorrent o investigan técnicas de cuantización BFP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según model card del modelo base); cuantización block floating point para Tensix |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la versión alojada en Qwen Cloud se anuncia con 1M por defecto, pero no se confirma para estos pesos) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP; LM head bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (las evaluaciones KL usan inglés y coreano, pero no se declara lista oficial de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); posibilidad de desempaquetar a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer que, según la model card upstream, combina mecanismos de atención con capas DeltaNet. Esta cuantización no modifica la arquitectura: aplica compresión block floating point sobre los pesos de atención, DeltaNet y MLP, dejando la LM head en bfloat8_b (en BFP4) y el resto de tensores en bf16. Los pesos se almacenan como bytes de tile TT-NN, lo que exige el uso de tensix-runner (versión e4361257 o posterior) o el desempaquetado mediante `tensix_bfp.packed` del repositorio tensix-bfp-gptq.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card cita el Qwen3 Technical Report (arXiv:2505.09388) como referencia de la familia. La innovación técnica destacable de esta publicación es el propio pipeline de cuantización BFP para Tensix, con métricas de divergencia KL frente a BF16 y frente a una referencia Q4_K_M, lo que permite evaluar la pérdida de calidad de forma cuantitativa.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.8-27B.
- Procesamiento imagen-texto-a-texto (pipeline declarado `image-text-to-text`), lo que implica capacidad multimodal de entrada de imagen.
- Generación de código y matemáticas: capacidades propias de la familia Qwen3, aunque no se detallan métricas específicas en la información disponible.
- Soporte multilingüe: las evaluaciones de KL incluyen inglés y coreano, lo que sugiere cobertura al menos de esos idiomas; no se declara lista oficial.
- Compatibilidad con tool calling y agentes: no confirmado explícitamente para esta cuantización; el modelo base Qwen3.8 se anuncia con herramientas integradas en su versión alojada, pero no se especifica para estos pesos.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada para esta variante.
- Inferencia sobre NPU Tensix (Wormhole, Blackhole) mediante tensix-runner, con posibilidad de desempaquetar a bf16 para su uso en Transformers.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: equipos que ya operan hardware Wormhole o Blackhole pueden servir Qwen3.8-27B sin GPUs NVIDIA, usando la carpeta `bfp4-packed/` (19,4 GB) para maximizar densidad por tarjeta y `bfp8-packed/` (32,8 GB) cuando se prioriza fidelidad numérica.
- Investigación en cuantización block floating point: el repositorio publica métricas KL frente a BF16 y Q4_K_M, lo que permite reproducir y comparar técnicas BFP4/BFP8 en un modelo de ~28B parámetros con licencia Apache 2.0.
- Evaluación de pipelines multimodales en hardware no-CUDA: al declararse `image-text-to-text`, sirve para probar flujos de descripción de imágenes o VQA sobre aceleradores Tensix, verificando latencia y calidad frente a la referencia bf16.
- Generación de documentación técnica multilingüe: con soporte observado en inglés y coreano, puede emplearse para redactar y traducir contenido técnico, validando la degradación con las métricas KL publicadas antes de producción.
- Prototipado de asistentes conversacionales de contexto medio: el tamaño de 27,8B parámetros y la reducción a 19,4 GB en BFP4 permiten alojar el modelo en un único acelerador Tensix de gama adecuada, facilitando pruebas de atención al cliente en entornos de laboratorio.
- Benchmarking comparativo de formatos: las dos carpetas permiten medir el compromiso entre tamaño (19,4 GB vs 32,8 GB) y divergencia (KL 0,02894 vs 0,00074) para decidir qué formato usar en cada carga de trabajo.
- Integración en pipelines de CI para validación de modelos: el desempaquetado a bf16 con `tensix_bfp.packed` permite convertir los pesos a un checkpoint Transformers estándar y ejecutar tests de regresión con herramientas convencionales.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 19,414 | 32,770 |
| KL media frente a BF16 | 0,02894 | 0,00074 |
| Posiciones evaluadas | 16.240 (cuatro textos, cuatro secuencias de hasta 1.024 tokens; Wikipedia en inglés y coreano, y respuesta propia del modelo) | 4.094 (WikiText-2 test y Wikipedia en coreano, texto plano) |
| Referencia Q4_K_M | 1,39 veces Q4_K_M (limite 1,5 veces) | limite 1,5 veces Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de divergencia KL respecto a BF16 y a la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/espacio de acelerador: 19,4 GB para `bfp4-packed/` y 32,8 GB para `bfp8-packed/`, según los tamaños de carpeta publicados.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No está pensado para GPUs convencionales en su formato empaquetado.
- GPU de consumo: no aplica en formato Tensix; para usar en GPU sería necesario desempaquetar a bf16 (aproximadamente 55,6 GB en bf16 para 27,8B parámetros), lo que excede la mayoría de GPUs de consumo.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para ejecución directa; desempaquetado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para usar con Transformers, vLLM, SGLang u otras herramientas compatibles con el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4 (esta ficha) | 27,78B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 193 descargas |
| Qwen/Qwen3.8-27B (modelo base) | 27,78B | no disponible | safetensors bf16, GPU | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M del mismo base | 27,78B | no disponible | GGUF, CPU/GPU | Apache 2.0 (heredada) | Comunidad |

La comparación directa con otras cuantizaciones del mismo modelo base es posible gracias a la referencia Q4_K_M incluida en las métricas KL, pero no se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento funcional.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,02894 frente a BF16 (1,39 veces la de Q4_K_M), lo que puede degradar tareas sensibles a precisión numérica como matemáticas o código.
- Los pesos están empaquetados como tiles Tensix; no son cargables directamente por Transformers, vLLM o llama.cpp sin desempaquetado previo a bf16.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no son compatibles.
- Solo se han publicado evaluaciones KL en inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se declara lista oficial de idiomas soportados ni longitud de contexto para estos pesos.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual para esta cuantización.
- Sesgos: no se documentan sesgos específicos en la información disponible; se heredan los del modelo base Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE del repositorio lista los cambios realizados; conviene revisarlo antes de redistribuir.
- Al ser una conversión de la comunidad (Xylolabs), no cuenta con el respaldo oficial del equipo Qwen; para producción crítica se recomienda validar contra el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Qwen3 Technical Report (arXiv): https://arxiv.org/abs/2505.09388
- Qwen Cloud (servicio alojado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
