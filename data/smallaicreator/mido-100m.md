# SmallAICreator/MiDo-100M

## Resumen

MiDo-100M es un modelo de lenguaje de 97,5 millones de parámetros (72,4M sin contar los embeddings) entrenado desde cero por SmallAICreator bajo el sello UltraLabs. Se trata de un decoder transformer de estilo Qwen3 con 24 capas, tamaño oculto 512, FFN de 1536 y atención con 8 cabezas de consulta y 2 de clave/valor, diseñado específicamente para ejecución en dispositivo y entornos con recursos muy limitados.

Su rasgo diferencial es el método de entrenamiento: en lugar de aprender únicamente de etiquetas de siguiente token, se entrenó mediante destilación de conocimiento a partir de las distribuciones completas de salida de SmolLM2-360M. Además, el modelo se construyó "haciendo crecer" el MiDo-70M v4 previamente entrenado: se insertaron capas con una técnica que preserva la función (el modelo crecido produce exactamente las mismas salidas al inicio) y se continuó el preentrenamiento con 4,34B tokens destilados adicionales, hasta un total de aproximadamente 20,5B tokens.

El resultado es un modelo conversacional que alcanza una media de 43,70 en seis tareas de evaluación tras SFT y DPO, aproximadamente un punto por encima de su predecesor de 70M. Es relevante para quienes necesitan un modelo de chat extremadamente pequeño, con licencia Apache-2.0, que quepa en cualquier hardware y pueda ejecutarse sin GPU dedicada, a costa de una capacidad de razonamiento y conocimiento factual muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Qwen3 (24 capas, hidden size 512, FFN 1536, 8 cabezas Q / 2 KV, head dim 64, RoPE, embeddings atados) |
| Parámetros totales | 97.545.728 (72,4M sin embeddings) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors, apto para cuantización estándar a 8/4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (con matices en datos de entrenamiento, ver limitaciones) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso de estilo Qwen3 con 24 capas, dimensión oculta 512 y FFN de 1536, usando 8 cabezas de consulta y 2 de clave/valor con dimensión de cabeza 64 (GQA), RoPE y embeddings atados. El modelo se obtuvo por crecimiento del MiDo-70M v4 (15 capas) mediante inserción de capas que preserva la función, de modo que el modelo expandido arranca con salidas idénticas al original y luego se continúa el preentrenamiento.

El entrenamiento combina preentrenamiento con destilación de logits desde SmolLM2-360M (no solo etiquetas duras) sobre una mezcla de datos que incluye NVIDIA Nemotron-ClimbMix, TxT360 QA, UltraX (FineWeb-ProX), FineWeb-Edu, Wikipedia, ficción de Gutenberg, historias de Cosmopedia, guías prácticas, libros de texto, algo de matemáticas, código y un banco de hechos. Se aplicaron document masking y un decaimiento de learning rate de tipo 1-sqrt sobre el último 50% del entrenamiento, con promediado de checkpoints validado sobre texto reservado. El ajuste conversacional consistió en SFT (420 pasos) seguido de DPO (1.193 pasos) sobre hh-rlhf y PKU-SafeRLHF. Todo el cómputo se realizó en una única sesión de Kaggle TPU v5e-8 durante 7,7 horas.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Razonamiento básico de sentido común y respuesta a preguntas sencillas (nivel de modelo de ~100M).
- Aritmética muy limitada: ArithMark-3 con acc_norm de 36,10 sobre 1.000 ítems.
- Generación de código muy básica y propensa a errores.
- Comprensión lectora elemental y completado de texto.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- No dispone de modo thinking, visión ni audio.
- Ignora en gran medida los system prompts personalizados.

## Casos de uso

- Prototipado educativo y experimentación: sirve para estudiar el pipeline completo de destilación, SFT y DPO en un modelo que entrena en horas sobre una TPU o GPU modesta, sin necesidad de infraestructura cara.
- Clasificación y etiquetado ligero de texto en inglés: con 2.048 tokens de contexto puede procesar reseñas o tickets cortos para tareas de categorización simple, siempre con validación humana.
- Generación de texto de relleno y plantillas: útil para producir borradores, descripciones cortas o respuestas predefinidas en aplicaciones donde la calidad no es crítica y prima el coste cero de inferencia.
- Asistente conversacional embebido en dispositivos: al ocupar menos de 1 GB en safetensors y ser un modelo denso de 97,5M, cabe en móviles, Raspberry Pi o navegadores mediante cuantización, ofreciendo chat offline sin conexión.
- Completado de texto y autocompletado en editores: puede sugerir continuaciones de frases cortas en inglés, integrable en herramientas de escritura con latencia muy baja.
- Filtrado y preprocesado en pipelines de datos: como primer paso para deduplicar, reformatear o generar preguntas-respuestas sintéticas de baja exigencia antes de pasar a un modelo mayor.
- Base para fine-tuning específico: al ser Apache-2.0 y entrenado desde cero, es un punto de partida barato para adaptar a dominios concretos con pocos datos y recursos.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness 0.4.13, zero-shot, fp32, longitud máxima 2048, batch size 8, conjuntos de test completos.

| Tarea (métrica) | MiDo-70M v4 Chat | MiDo-100M Base | MiDo-100M SFT (raíz) | MiDo-100M DPO |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 44,53 | 44,11 | 48,48 | 48,86 |
| ARC-Challenge (acc_norm) | 27,13 | 26,37 | 26,45 | 27,56 |
| HellaSwag (acc_norm) | 34,41 | 35,55 | 36,48 | 36,49 |
| LAMBADA OpenAI (acc) | 34,85 | 36,13 | 33,59 | 32,74 |
| PIQA (acc_norm) | 64,09 | 60,45 | 64,96 | 65,02 |
| Winogrande (acc) | 51,70 | 52,49 | 51,78 | 51,54 |
| Media seis tareas | 42,78 | 42,52 | 43,62 | 43,70 |
| SciQ (acc) | 73,10 | 81,80 | 79,50 | 79,20 |
| BLiMP (acc) | 77,28 | 80,65 | 78,17 | 77,94 |
| LAMBADA standard (acc) | 16,92 | 24,82 | 19,66 | 19,39 |
| WikiText (bits por byte, menor es mejor) | 1,104 | 0,930 | 1,023 | 1,027 |

Datos adicionales: ArithMark-3 (script oficial, 1.000 ítems, fp32, batch 32) sobre el modelo SFT raíz da acc_norm 36,10 (acc 36,60). El Atomix Intelligence Index del modelo SFT raíz es 19,58. Como referencia, el azar promedia 29,2 en las seis tareas y SmolLM2-135M (1,4 veces más grande, ~2T tokens) promedia 49,3.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 97,5M de parámetros ocupan aproximadamente 390 MB de pesos; en fp16/bfloat16, unos 195 MB; en cuantización de 8 bits, unos 98 MB; en 4 bits, unos 49 MB. Sumando caché KV y overhead, la inferencia cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona bien en RTX 3060, RTX 4060, T4, e incluso en GPUs integradas y CPUs modernas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales e incluso en placas como Raspberry Pi 4/5 o móviles mediante cuantización.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo está marcado como endpoints_compatible), llama.cpp y Ollama mediante conversión a GGUF, vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por token en GPU moderna y decenas de tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media seis tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiDo-100M (SFT) | 97,5M | 2.048 | 43,62 | Apache-2.0 | Hugging Face |
| MiDo-100M (DPO) | 97,5M | 2.048 | 43,70 | Apache-2.0 | Hugging Face |
| MiDo-70M v4 Chat | ~70M | no disponible | 42,78 | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la ficha | 49,3 | Apache-2.0 | Hugging Face |

El modelo se sitúa ligeramente por encima de su predecesor de 70M y por debajo de SmolLM2-135M, que es un 40% más grande y se entrenó con aproximadamente 2 billones de tokens (frente a los 20,5B de MiDo-100M). La comparación con SmolLM2-360M (el profesor) no se ha publicado en la información disponible.

## Limitaciones y advertencias

- Es un modelo de 100M de parámetros: inventa hechos con frecuencia, falla en matemáticas de varios pasos y escribe código poco fiable.
- El modelo DPO (`final/`) obtiene una puntuación ligeramente superior pero puede entrar en bucles en tareas creativas; el modelo SFT (raíz del repositorio) es la mejor opción para chat.
- Ignora en gran medida los system prompts personalizados, lo que limita su uso en aplicaciones que dependen de instrucciones de sistema.
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de sesgos heredados de los datos de destilación (SmolLM2-360M) y de las fuentes de preentrenamiento, no evaluados en la ficha.
- Restricciones de licencia: el modelo es Apache-2.0, pero algunos datos de entrenamiento tienen licencias propias, como PKU-SafeRLHF (CC BY-NC 4.0); conviene revisarlas antes de un uso comercial.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez frente a prompts adversarios.
- El uso de ClimbMix, cuya mezcla de clústeres fue ajustada por NVIDIA con conjuntos de validación de benchmarks, introduce un posible sesgo de contaminación indirecta, aunque el autor indica que no se entrenó con preguntas de benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/MiDo-100M
- Modelo predecesor MiDo-70M v4: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- Modelo profesor SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
