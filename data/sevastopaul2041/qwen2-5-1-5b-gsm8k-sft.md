# sevastopaul2041/qwen2.5-1.5b-gsm8k-sft

## Resumen

`sevastopaul2041/qwen2.5-1.5b-gsm8k-sft` es un checkpoint experimental publicado en Hugging Face por el usuario sevastopaul2041, consistente en un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a resolver problemas aritméticos de tipo GSM8K. El entrenamiento cubre 225 pasos de optimizador y el autor lo califica explícitamente como "partial run: False" y "experimental checkpoint", sin ninguna afirmación de precisión.

El modelo no introduce arquitectura nueva: hereda el transformer denso de Qwen2.5 de 1,5B parámetros, con la misma cabecera y tokenizador que la versión Instruct, y añade un protocolo de respuesta específico (cálculo trabajado seguido de una única línea con el formato `#### <respuesta>`). Su relevancia es acotada: sirve como ejemplo reproducible de post-entrenamiento matemático sobre un modelo pequeño y como base para experimentos de razonamiento aritmético en hardware de consumo.

Al ser una variante derivada de Qwen2.5-1.5B-Instruct, conserva la licencia Apache 2.0 del original y el soporte multiidioma del modelo base, aunque la ficha del autor no declara idiomas ni publica métricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decodificador causal; derivado de Qwen2.5-1.5B-Instruct |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens |
| Tipos de cuantización | No disponibles en la ficha; los pesos safetensors permiten cuantización posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponibles en la ficha; hereda los del modelo base Qwen2.5 (aproximadamente 29 idiomas según su documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo: 6,2 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-1.5B-Instruct y aplica un ajuste fino supervisado de parámetros completos (full-parameter update), no LoRA ni adaptadores. Según el autor, el entrenamiento consta de 225 pasos de optimizador y se marca el estado de ejecución como completo ("Partial run: False"). No se documentan hiperparámetros (learning rate, batch size, schedule), número de tokens vistos ni hardware de entrenamiento.

El dataset declarado es `openai/gsm8k`, el corpus de problemas matemáticos de primaria, y la plantilla de conversación debe combinarse con una instrucción de usuario fija: pedir los cálculos intermedios y terminar con una única línea `#### <respuesta>` donde solo aparezca un número tras las almohadillas. No se han publicado detalles sobre mezcla del dataset, duplicados, filtrado, técnicas de RLHF/DPO (el proceso es SFT puro) ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con el tokenizador y el chat template del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K, siguiendo el formato de cálculo intermedio y respuesta final en `#### <número>`.
- Capacidad de seguir instrucciones de formato estrictas (línea final normalizada), útil para extracción automática de respuestas.
- Herencia del modelo base: generación de texto, código básico, resúmenes y diálogo multi-turno.
- Soporte multilingüe heredado del modelo base, aunque no evaluado tras el SFT.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso fuera del dominio aritmético, visión ni audio en el checkpoint.

## Casos de uso

- Tutoría aritmética de primaria: el checkpoint produce paso a paso la resolución de un problema de sumas, restas o porcentajes y cierra con `#### <número>`, formato que permite corregir automáticamente las respuestas del alumnado.
- Evaluación reproducible de SFT en GSM8K: útil como referencia para comparar el efecto de 225 pasos de ajuste completo sobre un modelo de 1,5B frente a la versión Instruct sin ajustar.
- Extracción estructurada de respuestas numéricas: en pipelines de evaluación automática se puede parsear la línea `#### <número>` con una expresión regular sin ambigüedad.
- Prototipado en portátil o GPU de consumo: al ligerísimo peso del modelo (1,5B) y su licencia Apache 2.0, sirve para montar demos locales de razonamiento matemático con llama.cpp o Ollama.
- Generación de datasets sintéticos de pasos intermedios: el modelo puede producir cadenas de cálculo para enriquecer corpus de entrenamiento de modelos mayores, revisando manualmente la salida.
- Investigación sobre sobreajuste y catástrofe del olvido: al ser un SFT completo solo sobre GSM8K, es un caso de estudio ideal para medir pérdida de capacidades generales del base Instruct.
- Despliegue en TGI/Endpoints-compatible: los tags incluyen `text-generation-inference` y `endpoints_compatible`, lo que permite servirlo con el mismo stack que Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. La model card indica explícitamente "No accuracy claim" y remite a la carpeta `results/` del repositorio de entrenamiento para las evaluaciones disponibles, pero no se detallan valores numéricos en la información accesible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 3,1 GB solo de pesos; con caché KV para 4.096 tokens, entorno a 4-5 GB en total.
- VRAM estimada en int8: aproximadamente 1,6 GB de pesos, 2,5-3 GB en ejecución.
- VRAM estimada en int4 (GGUF Q4_K_M): aproximadamente 1,0-1,2 GB de pesos, menos de 2 GB en ejecución.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir en producción con TGI o vLLM; RTX 4090 o RTX 3090 para inferencia rápida en local.
- Consumer GPU: cabe con holgura en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y GPUs integradas con 8 GB compartidos en cuantización 4 bits; también es viable en CPU con 8-16 GB de RAM.
- Opciones de despliegue: Transformers, Text Generation Inference (tag `text-generation-inference`), vLLM, llama.cpp (convirtiendo a GGUF), Ollama y compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; no se publican mediciones del checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sevastopaul2041/qwen2.5-1.5b-gsm8k-sft | 1,54 B | No disponible (base: 32.768) | SFT en GSM8K | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Instrucción general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-1.5B | 1,54 B | No disponible en la información | Entrenamiento matemático nativo | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,54 B | 32.768 tokens | Razonamiento vía destilación | MIT | Hugging Face |

El checkpoint del autor comparte arquitectura y tamaño con los tres modelos anteriores pero su especialización es más estrecha: solo 225 pasos de SFT sobre GSM8K sin métricas publicadas. Qwen2.5-Math-1.5B y DeepSeek-R1-Distill-Qwen-1.5B son referencias más robustas para tareas matemáticas, mientras que Qwen2.5-1.5B-Instruct conserva mejor el comportamiento general. Para el detalle de cada alternativa, consúltese su ficha correspondiente.

## Limitaciones y advertencias

- Checkpoint experimental sin métricas de precisión publicadas; el propio autor indica "No accuracy claim".
- SFT sobre un único dataset (GSM8K) con 225 pasos, lo que aumenta el riesgo de sobreajuste al formato y de olvido catastrófico de capacidades generales del base Instruct.
- La salida solo es correctamente parseable si se aplica la instrucción y el chat template exactos; fuera de ese protocolo el comportamiento del formato `#### <número>` no está garantizado.
- Riesgo de alucinación en cálculos intermedios: no hay verificación de pasos, solo de la línea final.
- Idiomas soportados no declarados en la ficha; el ajuste se hizo probablemente en inglés (dataset GSM8K), por lo que el rendimiento en castellano tras el SFT no está documentado.
- Licencia Apache 2.0 del modelo base: permite uso comercial con atribución y conservación del aviso de licencia; el autor no añade restricciones, pero el checkpoint no aporta garantías.
- Alojado en el Hub con 0 descargas y 0 likes: sin señales de adopción ni mantenimiento; adecuado para experimentación, no para producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-sft
- Repositorio de entrenamiento (commit referenciado en la model card): https://github.com/sevastopaul2047/math-reasoning-post-training/tree/7a8a3159794cbdb5301dd4bb1dfff0237f54d02d
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/openai/gsm8k
