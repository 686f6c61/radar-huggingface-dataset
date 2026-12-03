# NoemaAI-labs/Qwen3.5-2B-Base-QuantReady

## Resumen

Qwen3.5-2B-Base-QuantReady es una versión preparada del modelo base Qwen/Qwen3.5-2B-Base, publicada por NoemaAI-labs. No es un fine-tuning de comportamiento ni un modelo nuevo: es el mismo checkpoint de 2.213.241.664 parámetros con una transformación de pesos que preserva exactamente la función computada en aritmética exacta, pero que mejora la fidelidad del modelo cuando se cuantiza a precisiones reducidas. El modelo base pertenece a la familia Qwen3.5 de Alibaba y es un modelo multimodal (image-text-to-text) de aproximadamente 2B parámetros.

La innovación no está en el modelo sino en el método de preparación, denominado QuantReady (o zero-drift format-randomized distillation, ZD-FRD, en el informe técnico). QuantReady aprende rescalados por canal que se cancelan exactamente dentro de cada bloque transformer y los pliega en los pesos. El efecto práctico es que los pesos llenan de forma más uniforme cada bloque de cuantización, de modo que cuantizadores como llama.cpp, bitsandbytes, HQQ o MLX redondean con menos error. Según la model card, la divergencia KL respecto al modelo original en precisión completa es 1,15 veces menor en media geométrica a través de 30 exportadores, con mejoras de hasta 1,20 veces en Q3_K_M.

Es relevante para desarrolladores que despliegan modelos abiertos en producción con cuantización: permite obtener un modelo cuantizado más fiel al original sin cambiar código de carga, tokenizer, plantilla de chat ni arquitectura. La licencia Apache 2.0 y la compatibilidad con endpoints lo hacen apto para uso comercial. El contexto, los idiomas soportados y los detalles de entrenamiento del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (llama.cpp: Q8_0, Q5_K_M, Q4_K_M, Q3_K_M y formatos con importance matrix), bitsandbytes NF4/FP4 con y sin doble cuantización, HQQ 4-bit, MLX 4-bit y 3-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,4 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-2B-Base, un transformer multimodal de aproximadamente 2,2B parámetros que procesa entradas de imagen y texto y genera texto. La model card no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición del dataset de entrenamiento original; esos datos corresponden a la model card del modelo base y no están incluidos en la información disponible. Tampoco se especifica si hubo RLHF, DPO u otras fases de alineamiento.

La contribución técnica de esta release es el método QuantReady. Aprende rescalados por canal que se cancelan exactamente dentro de cada bloque transformer: entre las dos mitades de cada MLP con gating y entre cada capa de normalización y las proyecciones que la leen. Estos factores se pliegan en los pesos, de modo que en aritmética exacta la función no cambia; tras el plegado en bf16, la deriva medida respecto al original es de 0,00005 nats por token. El encoder de visión queda sin modificar. La cabeza de predicción multi-token (MTP) del checkpoint original, que los cargadores estándar omiten, no se incluye en esta release. La evaluación se realizó con 30 exportadores (12 formatos llama.cpp planos y 10 con importance matrix, bitsandbytes NF4 y FP4, HQQ y MLX a 4 y 3 bits), midiendo divergencia KL respecto al modelo original en precisión completa sobre 100 ventanas de WikiText-2 de 512 tokens para llama.cpp y sobre FineWeb-Edu reservado para las librerías, con llama.cpp en el commit `19ff817f`.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-2B-Base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales y genera texto.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Cuantización fiel: el modelo está optimizado para producir cuantizaciones más cercanas al original en llama.cpp, bitsandbytes, HQQ y MLX.
- Carga con el mismo código que el modelo original, cambiando únicamente el identificador del modelo; misma arquitectura, tokenizer y plantilla de chat.
- Capacidades específicas de razonamiento, código, matemáticas, tool calling o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en producción con cuantización: usar esta release en lugar del checkpoint original al generar GGUF Q4_K_M o Q5_K_M con llama.cpp, obteniendo una divergencia KL un 17-18 % menor respecto al modelo en precisión completa sin cambiar el pipeline de inferencia.
- Inferencia en hardware de consumo: generar pesos GGUF Q4_K_M o Q3_K_M para ejecutar el modelo de 2,2B parámetros en GPU consumer o CPU mediante llama.cpp u Ollama, con menor degradación que cuantizando el original directamente.
- Servicios multimodales ligeros: desplegar el modelo con vLLM o TGI para tareas image-text-to-text donde el presupuesto de VRAM es ajustado y se necesita una fidelidad alta respecto al modelo completo.
- Aplicaciones en Apple Silicon: exportar a MLX 4-bit para ejecución local en Mac, aprovechando la mejora de 1,13 veces en divergencia KL frente a cuantizar el original.
- Investigación sobre cuantización: usar esta release como referencia para comparar exportadores (llama.cpp, bitsandbytes, HQQ, MLX) y medir el impacto de la preparación QuantReady en cada formato.
- Evaluación de pipelines de CI/CD de modelos: integrar el repositorio de evaluación de NoemaAI para verificar que los pesos reconstruidos coinciden con los evaluados antes de publicar una release cuantizada.
- Fine-tuning posterior: partir de estos pesos como base para ajuste supervisado o DPO, ya que la función en precisión completa es idéntica al original y la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

Divergencia KL de cada modelo cuantizado respecto al modelo original en precisión completa (nats por token, menor es mejor), comparando el original cuantizado directamente frente a QuantReady cuantizado del mismo modo:

| Cuantizado con | Original | QuantReady | Mejora |
|---|---:|---:|---|
| llama.cpp Q8_0 | 0,0008 | 0,0007 | 1,15× menor |
| llama.cpp Q5_K_M | 0,0113 | 0,0097 | 1,17× menor |
| llama.cpp Q4_K_M | 0,0356 | 0,0302 | 1,18× menor |
| llama.cpp Q3_K_M | 0,1313 | 0,1090 | 1,20× menor |
| MLX 4-bit | 0,0786 | 0,0697 | 1,13× menor |
| bitsandbytes NF4 | 0,0519 | 0,0454 | 1,14× menor |
| HQQ 4-bit | 0,0555 | 0,0469 | 1,18× menor |
| Todos los 30 exportadores (media geométrica) | — | — | 1,15× menor |

La mejora es menor en los formatos con importance matrix de llama.cpp, cuya calibración ya captura parte del mismo efecto (1,05× en media geométrica). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los 2,21B parámetros ocupan aproximadamente 4,4 GB de pesos, más overhead de activaciones y KV cache; en Q8_0, alrededor de 2,4 GB; en Q4_K_M, alrededor de 1,4 GB; en Q3_K_M, alrededor de 1,1 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia con vLLM o TGI; RTX 4090, RTX 3090 o L40S para inferencia bf16 o cuantizada con buena latencia.
- GPU consumer: cabe en tarjetas con 8 GB o más en bf16; en Q4_K_M o Q3_K_M cabe en GPUs de 4-6 GB y en Apple Silicon mediante MLX.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama (a través del repo GGUF), MLX, bitsandbytes y HQQ.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NoemaAI-labs/Qwen3.5-2B-Base-QuantReady | 2,21B | No disponible | Apache 2.0 | Hugging Face, GGUF separado |
| Qwen/Qwen3.5-2B-Base (original) | 2,21B | No disponible | Apache 2.0 | Hugging Face |
| Otras releases de la familia Qwen3.5 | No disponible | No disponible | No disponible | No disponible |

La comparativa de rendimiento frente a modelos de otros autores no está disponible en la información proporcionada; la única comparación cuantitativa publicada es la divergencia KL frente al propio modelo original cuantizado.

## Limitaciones y advertencias

- La mejora de QuantReady se mide en divergencia KL frente al modelo en precisión completa; no se han publicado métricas de tareas downstream que confirmen una mejora en calidad percibida.
- La ganancia es menor en formatos con importance matrix de llama.cpp (1,05× en media geométrica), por lo que el beneficio depende del exportador elegido.
- La cabeza de predicción multi-token (MTP) del checkpoint original no se incluye; si el pipeline depende de ella, esta release no es equivalente.
- El encoder de visión no se modifica, por lo que las mejoras de cuantización aplican solo a las partes de texto del modelo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la documentación consultada.
- El contexto máximo, los idiomas soportados y el comportamiento en tool calling o agentes no están documentados en la información disponible; conviene consultar la model card del modelo base antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-2B-Base por si añade restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoemaAI-labs/Qwen3.5-2B-Base-QuantReady
- GGUF preparados: https://huggingface.co/NoemaAI-labs/Qwen3.5-2B-Base-QuantReady-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24665150
- Repositorio de evaluación y herramientas: https://github.com/noemaai-labs/quantready
