# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una redistribución cuantizada en formato GGUF del decodificador de texto de Qwen3.5-2B, un modelo causal de 2B de parámetros desarrollado por el equipo Qwen (Alibaba). El problema que resuelve es doble: por un lado permite ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU sin la torre de visión ni el bloque MTP del modelo original; por otro, ofrece un conjunto amplio de cuantizaciones (de Q8_0 a IQ2_XXS) con métricas de fidelidad respecto a BF16 para elegir el equilibrio tamaño/precisión.

El modelo base se define como una "unified vision-language foundation" con fusión temprana multimodal, arquitectura híbrida de Gated Delta Networks y Mixture-of-Experts disperso, y un entrenamiento de refuerzo escalado a entornos de millones de agentes. Según la model card del base, cubre 201 idiomas y dialectos.

El interés práctico ahora es que esta ruta GGUF está pensada para prototipado local y despliegue con llama.cpp (b12343 o superior), con una ventana de contexto de 32 000 tokens en el comando de ejemplo (`-c 32768`), y porque permite usar el modelo en GPU de consumo mediante cuantizaciones de ~1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + sparse Mixture-of-Experts, con decodificador de texto y torre de visión en el modelo base; la ruta GGUF ejecuta solo el decodificador |
| Parametros totales | 1 881 825 088 (~1,88 B) según metadatos del Hub |
| Parametros activos | no disponible (el base es MoE disperso, pero no se publica el conteo de activos en la información disponible) |
| Longitud de contexto | no especificada en la información; el ejemplo de lanzamiento usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base (lista explícita no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales del modelo base: dimensión oculta 2048, 24 capas, embeddings de tokens 248 320 (con padding) y layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Atención lineal con 16 cabezas para V y 16 para QK.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un decodificador causal con torre de visión entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La arquitectura combina bloques Gated DeltaNet —un mecanismo de atención lineal— con bloques de Gated Attention clásica y capas FFN, organizados en seis grupos de tres bloques DeltaNet y uno de atención gated. Sobre esa base se añade un Mixture-of-Experts disperso. La model card del base menciona entrenamiento con fusión temprana de tokens multimodales, paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y un proceso de RL escalado a millones de agentes con distribuciones de tareas progresivamente más complejas. También se describe una infraestructura de entrenamiento multimodal con "casi 100 % de eficiencia" frente a texto solo y marcos asíncronos de RL.

El repo GGUF de Xylolabs es una cuantización del decodificador: elimina la torre de visión y el bloque MTP, y aplica cuantización con imatrix y, según el changelog, reconstrucción con OBS/GPTQ en varias variantes (IQ3_M, IQ3_S, Q2_K, Q4_0, Q4_K_S y Q5_K_M, actualización de 2026-12-08). La ficha de precisión mide KL y top-1 frente a BF16 sobre WikiText-2, datos de chat y texto reservado.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`; el ejemplo usa `--jinja`).
- Razonamiento, código, matemáticas y tareas de agente según las afirmaciones de la model card del base.
- Comprensión visual en el modelo base; en esta ruta GGUF la torre de visión no está incluida, aunque la card indica usar `llama-mtmd-cli` con el mismo selector `-hf` para entrada multimodal.
- Soporte de tool calling / function calling: no confirmado de forma explícita en la información disponible para esta ruta GGUF.
- Capacidades multilingües amplias (201 idiomas y dialectos según el base).
- Bloques de atención lineal (Gated DeltaNet) que reducen coste por token en contextos largos.
- Decodificación con MTP (multi-token prediction) en el base; excluida en esta cuantización GGUF.

## Casos de uso

- Asistente conversacional local: con cuantizaciones Q4_K_M (1,340 GB) o Q5_K_M (1,435 GB) cabe en cualquier GPU de consumo y se sirve con `llama-server`, lo que permite un chatbot privado sin tráfico a la nube.
- Prototipado de agentes en infraestructura pequeña: la model card del base declara RL orientado a agentes y `llama-server` con `--jinja` facilita plantillas de chat para prototipar flujos multi-paso antes de escalar a modelos mayores.
- Clasificación y resumen de documentos en español u otros idiomas: el soporte de 201 idiomas y la ventana de 32 768 tokens del ejemplo permiten procesar documentos medianos en una sola pasada.
- Ejecución en portátiles sin GPU: las variantes IQ3_S (1,055 GB), Q3_K_S (1,034 GB) e IQ2_XXS (0,772 GB) permiten inferencia en CPU con llama.cpp, útiles para entornos sin acelerador.
- Evaluación de impacto de cuantización: la tabla de KL sobre WikiText-2, chat y texto reservado permite al equipo de ingeniería elegir la variante mínima que cumple un umbral de calidad (por ejemplo, Q4_K_M con KL 0,0103 en chat frente a Q5_K_M con 0,0054).
- Servicio de generación de código en pipelines de CI/CD para tareas auxiliares (comentarios, informes de fallos, resúmenes de diff): al ser Apache 2.0 no hay restricción comercial y el modelo esde 2B, por lo que el coste por consulta es bajo.
- Demostraciones en dispositivos edge o embebidos: el tamaño reducido y la licencia permisiva facilitan distribuir el archivo GGUF junto a una aplicación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada por el autor es la fidelidad de cuantización frente a BF16:

| Cuant | Tamaño | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 0,001141 | 0,001221 |
| Q6_K | 1,575 GB | 0,003011 | 0,003318 | 0,003675 |
| Q5_K_M | 1,435 GB | 0,004360 | 0,005393 | 0,005634 |
| Q5_K_S | 1,388 GB | 0,004772 | 0,006337 | 0,006703 |
| Q4_K_M | 1,340 GB | 0,008638 | 0,010258 | 0,010763 |
| Q4_K_S | 1,224 GB | 0,015275 | 0,021465 | 0,020324 |
| Q4_0 | 1,218 GB | 0,016046 | 0,022093 | 0,021395 |
| IQ4_NL | 1,217 GB | 0,016605 | 0,023336 | 0,022375 |
| IQ4_XS | 1,173 GB | 0,030864 | 0,037144 | 0,037749 |
| Q3_K_L | 1,152 GB | 0,037412 | 0,051320 | 0,045021 |
| Q3_K_M | 1,111 GB | 0,040729 | 0,058417 | 0,057588 |
| IQ3_M | 1,064 GB | 0,056207 | 0,070682 | 0,069500 |
| IQ3_S | 1,055 GB | 0,058617 | 0,073439 | 0,072874 |
| Q3_K_S | 1,034 GB | 0,065940 | 0,086921 | 0,089472 |
| IQ3_XS | 1,031 GB | 0,075598 | 0,098208 | 0,099789 |
| Q2_K | 1,005 GB | 0,083120 | 0,113319 | 0,108705 |
| IQ3_XXS | 0,934 GB | 0,089848 | 0,119437 | 0,121834 |
| IQ2_M | 0,863 GB | 0,154919 | 0,198754 | 0,213733 |
| IQ2_S | 0,836 GB | 0,303472 | 0,385462 | 0,435679 |
| IQ2_XS | 0,829 GB | 0,339047 | 0,419821 | 0,475441 |
| IQ2_XXS | 0,772 GB | 0,344426 | 0,491696 | 0,497966 |

La reputación de la ficha (acuerdo top-1 de todos los archivos y rivales) está en el archivo `BENCHMARKS.md` del repo, no en la información suministrada.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del archivo GGUF más la caché KV y buffers de llama.cpp; con Q4_K_M (1,340 GB) y contexto de 32 768 tokens conviene reservar 2-4 GB de VRAM, aunque no hay medición oficial en la información disponible.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA (por ejemplo RTX 3060 o superiores), Apple Silicon con Metal, o CPU; no se especifican modelos concretos de A100 o H100 en la información.
- Cabe en GPU de consumo: sí, todas las cuantizaciones de hasta 2 GB caben en GPU de consumo de 6-8 GB (por ejemplo RTX 2060, RTX 3060, RTX 4060, RX 6600); las variantes sub-1,5 GB caben incluso en tarjetas de 4 GB.
- Despliegue: llama.cpp `b12343` o superior (`llama-server -hf Xylolabs/Qwen3.5-2B-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`); entrada multimodal con `llama-mtmd-cli`. vLLM, Ollama y TGI no se mencionan para esta ruta GGUF, aunque vLLM/SGLang/KTransformers sí se citan como compatibles con los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | ~1,88 B | 32 768 (ejemplo) | Apache 2.0 | Hugging Face, 66 228 descargas | Cuantización GGUF del decodificador, sin torre de visión ni MTP |
| Qwen/Qwen3.5-2B | 2 B | no disponible | Apache 2.0 | Hugging Face | Modelo base multimodal completo, safetensors, compatible con Transformers, vLLM, SGLang, KTransformers |
| Qwen3 y Qwen3-VL (familia citada) | no disponible | no disponible | no disponible | Hugging Face | La model card del base afirma paridad o superioridad de Qwen3.5 frente a estos modelos en benchmarks, sin cifras detalladas disponibles |

No se han encontrado otras alternativas concretas con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; conviene evaluar sesgos de género, culturales e idioma antes de uso en producción.
- Riesgo de alucinación: al ser un modelo de 2B, la model card del base advierte que sus usos previstos son prototipado, fine-tuning por tarea e investigación; no es un modelo de alta precisión para tareas críticas.
- El modelo GGUF excluye la torre de visión y el bloque MTP; las capacidades de visión solo están activas si se accede por la ruta multimodal indicada y con el tokenizer/chat templating adecuado.
- Las cuantizaciones por debajo de Q4_K_M muestran incrementos notables de KL (Q3_K_S: 0,0869 en chat; IQ2_XXS: 0,4917), con riesgo de degradación apreciable en generación libre.
- Lista explícita de idiomas no disponible; aunque el base declara 201 idiomas y dialectos, el rendimiento por idioma puede variar.
- Licencia Apache 2.0 permite uso comercial sin regalías, pero los archivos `LICENSE` y `NOTICE` del repo deben respetarse (atribuciones y avisos).
- El archivo de precisión declara KL y acuerdo top-1 pero no evalúa tareas completas; las comparativas con rivales están en `BENCHMARKS.md` del repo, no verificadas aquí.
- Requiere llama.cpp b12343 o posterior; versiones anteriores pueden fallar al cargar el conjunto completo de archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- llama.cpp (versión de referencia b12343): https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Run guide del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-2b-gguf/
- Repositorio Tensix BFP GPTQ de Xylolabs (usado en el pipeline de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Precisión top-1 (archivo del repo): https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
