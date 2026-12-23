# SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por SharkQuant. Se trata de una conversión directa de los pesos BF16 originales sin entrenamiento adicional, sin fusión de adaptadores y sin ediciones direccionales de pesos: únicamente cuantización. El resultado son cinco shards safetensors que suman 20,89 GB (19,46 GiB), con `lm_head` y el codificador de visión cuantizados a 6 bits y los embeddings `embed_tokens` sin cuantizar en BF16.

El modelo es relevante porque reduce un modelo multimodal de clase 30B a un tamaño manejable en GPUs de gama alta de consumo y profesional, manteniendo tanto el componente de lenguaje como el de visión. Además, su arquitectura de atención híbrida (13 capas de atención global completa y 39 capas de ventana deslizante de 2.048 tokens) produce un crecimiento de caché KV muy contenido: 13 KiB por token en FP16, con un coste fijo de aproximadamente 0,08 GB para las capas de ventana deslizante. Esto permite escalar el contexto hasta 1M de tokens con 13,96 GB de KV en FP16 o 6,98 GB en Q8.

La ficha corresponde a una cuantización de terceros, no al modelo base oficial. Los metadatos del Hub declaran 10.446.330.240 parámetros de pesos, aunque el nombre comercial del checkpoint lo etiqueta como 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión ViT-G/14), atención híbrida: 13 capas de atención global completa y 39 capas de ventana deslizante (2.048 tokens) |
| Parametros totales | 10.446.330.240 (según metadatos del Hub); etiquetado comercialmente como 30B |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), según la tabla de escalado de KV cache de la model card |
| Tipos de cuantizacion | EXL3 5,0 bpw (`mul1`) en pesos de lenguaje (52 capas); 6 bits en `lm_head`; 6 bits en codificador de visión (50 capas ViT-G/14 + adaptador y proyección); embeddings en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 20,89 GB / 19,46 GiB), librería `exllamav3` |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer multimodal con codificador de visión ViT-G/14 de 50 capas y un backbone de lenguaje de 52 capas. La innovación estructural clave es la atención híbrida: solo 13 de las 52 capas emplean atención global completa (2 cabezas KV, `head_dim=128`), mientras que las 39 restantes usan ventana deslizante de 2.048 tokens. Esto reduce drásticamente el coste de memoria de la caché KV frente a modelos de tamaño comparable.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización se realizó con ExLlamaV3 1.7.4 (commit `01194eba`) sobre el checkpoint BF16 verificado por SHA-256, con calibración de 128 secuencias de 2.048 tokens, escalas y codebook en modo `mul1`/`auto`, y ejecutada en una NVIDIA RTX PRO 6000 Blackwell Server Edition.

El ecosistema incluye un asistente de decodificación especulativa DFlash-2 en un repositorio separado (`Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw`, 1,88 GB). El autor recomienda empezar con `k=7` tokens de borrador, indicando que es más rápido que `k=15` en prompts de texto corto sobre RTX PRO 6000.

## Capacidades

- Generación de texto conversacional y razonamiento, con pipeline `image-text-to-text` y etiqueta `conversational`.
- Comprensión de imágenes mediante el codificador ViT-G/14 cuantizado a 6 bits, con adaptador y proyección preservados.
- Contexto extensible hasta 1M de tokens con un perfil de KV cache reducido (13 KiB/token en FP16).
- Decodificación especulativa mediante el asistente DFlash-2 opcional, con recomendación de `k=7` tokens de borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar conversaciones multi-turno con imágenes adjuntas (capturas, documentos, productos) gracias al pipeline `image-text-to-text` y a un contexto escalable hasta 1M de tokens con solo 13,96 GB de KV en FP16.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos de cientos de miles de tokens donde se intercalan figuras y tablas, aprovechando la ventana de 1M y el bajo crecimiento de KV.
- Generación asistida de código y texto en producción con decodificación especulativa: desplegando el asistente DFlash-2 en una carpeta separada con `k=7`, se acelera la generación en prompts cortos sobre GPUs RTX PRO 6000.
- Inferencia local en estaciones de trabajo con GPU profesional: el checkpoint de 20,89 GB cabe en una única GPU de 48 GB o 96 GB, permitiendo despliegue en un solo nodo sin paralelismo tensorial.
- Evaluación de modelos multimodales en investigación: al ser una cuantización fiel de los pesos BF16 sin ediciones direccionales, sirve para comparar el impacto de EXL3 5,0 bpw frente al modelo original en tareas de visión y lenguaje.
- Prototipado de asistentes con contexto largo y memoria limitada: la arquitectura híbrida de atención (39 capas de ventana deslizante) reduce el coste por token a 13 KiB FP16, frente a los 20 KiB/token de Qwen4-35B-A3B o los 64 KiB/token de Qwen3.8-27B citados en la model card.
- Servicio de chat con imágenes en entornos con presupuesto de VRAM ajustado: con KV en Q8 el contexto de 256K consume 1,74 GB, lo que permite mantener sesiones largas en GPUs de 48 GB junto con los 20,89 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta datos de memoria y de comparación de KV cache: 13 KiB/token en FP16 (un 35 % menor que Qwen4-35B-A3B a 20 KiB/token y 4,9 veces menor que Qwen3.8-27B a 64 KiB/token), y una recomendación de `k=7` tokens de borrador para el asistente DFlash-2 por ser más rápido que `k=15` en prompts de texto corto sobre RTX PRO 6000. No se incluyen cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,89 GB (19,46 GiB) de pesos en EXL3 5,0 bpw, más caché KV, activaciones y sobrecarga del runtime. Con contexto de 128K en FP16 se añaden 1,74 GB de KV global; a 256K, 3,49 GB; a 512K, 6,98 GB; a 1M, 13,96 GB. En Q8 esas cifras se reducen a la mitad (0,87 GB a 128K, 3,49 GB a 512K, 6,98 GB a 1M).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition es la GPU usada por el autor para la conversión y las pruebas de decodificación especulativa. Cualquier GPU con al menos 24 GB de VRAM puede cargar los pesos, pero el contexto práctico quedará limitado; para contextos de 128K o superiores se recomienda una GPU de 48 GB o 96 GB.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (por ejemplo, RTX 4090 o RTX 5090) con contexto moderado y KV cuantizada; en GPUs de 16 GB no cabe el checkpoint completo.
- Opciones de despliegue: ExLlamaV3 1.7.4 con soporte de Muse Glimmer (requiere PyTorch con CUDA). La model card solo documenta el flujo con ExLlamaV3; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput estimados: no disponibles. Solo se indica cualitativamente que `k=7` tokens de borrador con el asistente DFlash-2 es más rápido que `k=15` en prompts de texto corto sobre RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw (este) | 10.446.330.240 (metadatos Hub) | Hasta 1M | EXL3 5,0 bpw, safetensors, 20,89 GB | Apache 2.0 | Cuantización directa de Meta BF16, multimodal, KV 13 KiB/token FP16 |
| Muse-Glimmer-1.5-30B (base, Meta) | No disponible en la información | Hasta 1M (según la model card de la cuantización) | BF16, 12 shards | Apache 2.0 | Modelo original sin cuantizar; referencia de fidelidad |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw | No disponible | No disponible | EXL3 5,0 bpw, 20,89 GB | Apache 2.0 | Misma receta EXL3 con edición direccional de rechazo de OpenUncensored |
| Qwen4-35B-A3B (citado en la model card) | No disponible | No disponible | No disponible | No disponible | Referencia de KV cache: 20 KiB/token FP16 frente a 13 KiB/token de este modelo |
| Qwen3.8-27B (citado en la model card) | No disponible | No disponible | No disponible | No disponible | Referencia de KV cache: 64 KiB/token FP16, 4,9 veces mayor que este modelo |

## Limitaciones y advertencias

- Es una cuantización de terceros: no es el checkpoint oficial de Meta y no ha pasado por entrenamiento adicional ni por validación de calidad publicada. La fidelidad frente al BF16 original no está cuantificada con benchmarks.
- La cuantización EXL3 5,0 bpw introduce pérdida de precisión en pesos de lenguaje, `lm_head` (6 bits) y codificador de visión (6 bits); los embeddings permanecen en BF16.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación del modelo base ni de esta cuantización.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Meta y de los componentes de visión.
- Dependencia de ExLlamaV3 1.7.4 o superior con soporte de Muse Glimmer; no se documentan alternativas de runtime para este formato.
- El asistente de decodificación especulativa DFlash-2 es un repositorio separado de 1,88 GB y debe mantenerse en su propia carpeta; la ganancia depende del hardware y de la longitud del prompt.
- La memoria total en ejecución supera los 20,89 GB de pesos: hay que reservar espacio para KV cache, activaciones y sobrecarga del runtime, especialmente con contextos largos.
- El número de parámetros declarado en los metadatos del Hub (10.446.330.240) no coincide con la etiqueta comercial de 30B; conviene tenerlo en cuenta al planificar el despliegue.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Variante Abliterated: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- Variante Fusion Abliterated: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw
- ExLlamaV3 (commit usado para la conversión): https://github.com/turboderp-org/exllamav3/tree/01194eba7a506a160ec9e05c8e172f2361a0b519
