# pbomaster/Qwen4-35B-A3B-KO-Gate

## Resumen

Qwen4-35B-A3B-KO-Gate es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario pbomaster. No se trata de un reentrenamiento completo, sino de una corrección quirúrgica de la matriz de salida (output head) del modelo base orientada a reducir la aparición de texto en idiomas extranjeros no deseados en respuestas en coreano. El autor describe la intervención como una recalibración de los logits de ciertos tokens mediante un vector de 2.048 dimensiones que distingue entre discurso en coreano, traducción y contexto de código.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, con 56.823.261.843 parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token; la discrepancia entre la cifra del repositorio y el nombre no está explicada en la información disponible. Se distribuye en precisión original BF16 (safetensors) y existe una variante cuantizada Q8_0 publicada en un repositorio separado.

La relevancia de esta ficha es acotada: es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado exclusivamente al idioma coreano y con una evaluación limitada a tres benchmarks de comprensión lectora y conocimiento en coreano. Resulta útil como ejemplo de técnica de edición de pesos para control de idioma, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | aproximadamente 3B según la nomenclatura A3B (no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 original en safetensors; variante Q8_0 publicada aparte |
| Idiomas soportados | coreano (ko) declarado; el modelo base es multilingüe pero la ficha solo declara ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards), con tokenizer y processor incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La intervención de pbomaster no reentrena el modelo: modifica únicamente la matriz de salida. Según la model card, se corrigieron 235.264 filas de tokens en la matriz de salida BF16 original y se redondearon de nuevo a BF16. El resto de los 32 shards conserva el mismo SHA-256 que el modelo original, y en el shard modificado se verificó que los bytes fuera de la matriz de salida coinciden con el original. La revisión base es `849378c8db0d4537b7c6731738147378729d8920`.

La técnica consiste en aplicar un vector de 2.048 dimensiones que separa contextos de discurso en coreano, traducción y código, ajustando las puntuaciones de salida de determinados tokens. El autor advierte que esta corrección puede afectar también a nombres propios en inglés, código o traducciones que sean contextualmente necesarios. No se documentan datos de entrenamiento, número de tokens, ni fases de RLHF o DPO; la información disponible no permite confirmar si el modelo base los empleó.

## Capacidades

- Generación de texto en coreano con reducción de contaminación por otros idiomas, objetivo principal del ajuste.
- Comprensión lectora en coreano (evaluada con Belebele).
- Conocimiento y respuesta a preguntas tipo examen en coreano (evaluada con KMMLU).
- Extracción de respuestas extractivas sobre pasajes (evaluada con KorQuAD 1.0).
- Capacidades heredadas del modelo base Qwen4-35B-A3B: no detalladas en la información disponible.
- Soporte de tool calling, agentes, visión o audio: no disponible en la documentación proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano: el ajuste reduce la aparición de palabras en otros idiomas dentro de respuestas coreanas, lo que mejora la coherencia lingüística en productos orientados a usuarios coreanohablantes.
- Traducción asistida con control de idioma de salida: útil cuando se necesita que la respuesta permanezca en coreano salvo términos técnicos o nombres propios, aunque el autor advierte que la corrección puede afectar a traducciones legítimas.
- Atención al cliente automatizada en coreano: el modelo puede gestionar respuestas en un solo idioma, reduciendo el ruido de mezcla lingüística en conversaciones multi-turno, siempre que el contexto lo soporte (longitud no documentada).
- Extracción de respuestas sobre documentación: los resultados en KorQuAD (42,00 % de coincidencia exacta y 68,04 de F1 sobre 500 preguntas) lo sitúan como candidato para tareas extractivas, aunque con margen de mejora.
- Evaluación de calidad lingüística: sirve como referencia para estudiar técnicas de edición de la matriz de salida y su efecto en benchmarks de comprensión.
- Investigación sobre control de idioma en modelos multilingües: el repositorio incluye predicciones por ítem y configuración de evaluación, lo que facilita reproducir el experimento.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron sobre la variante Q8_0 (original frente a corregida) en una RTX 5090 de 32 GB, con el motor Basalt y 7.380 expertos en GPU. Los pesos safetensors de este repositorio no fueron evaluados por separado.

| Benchmark | Métrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele (coreano, 900 ítems) | Exactitud | 802/900 (89,11 %) | 802/900 (89,11 %) |
| KMMLU (900 ítems, 20 por materia) | Exactitud | 478/900 (53,11 %) | 478/900 (53,11 %) |
| KorQuAD 1.0 (500 ítems) | Coincidencia exacta | 199/500 (39,80 %) | 210/500 (42,00 %) |
| KorQuAD 1.0 (500 ítems) | F1 por carácter | 66,80 | 68,04 |

En KorQuAD, el modelo corregido acertó 32 ítems que el original falló y el original acertó 21 que el corregido falló, con una ganancia neta de 11 aciertos. Los dos benchmarks de opción múltiple no muestran diferencias. No se midió la frecuencia de mezcla de idiomas en conversación libre.

## Requisitos de hardware

- VRAM estimada para BF16: los 56.823 millones de parámetros en BF16 requieren aproximadamente 113 GB de pesos, más overhead de activaciones y caché KV; no cabe en una GPU consumer.
- VRAM para Q8_0: alrededor de 57 GB solo en pesos, lo que excede una RTX 5090 de 32 GB; el autor indica que ejecutó la evaluación en una RTX 5090 de 32 GB con el motor Basalt, lo que implica descarga de expertos a memoria del sistema o un esquema de offload no detallado.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB; para Q8_0, al menos dos GPU de 48 GB o una H100 80 GB.
- Cabe en GPU consumer solo con cuantizaciones más agresivas que Q8_0 y offload de expertos, con penalización de latencia.
- Opciones de despliegue: se requiere un runtime que soporte Qwen4 (no especificado); el autor cita el motor Basalt para la variante Q8_0. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B/A3B (según nombre) | no disponible | Apache 2.0 | Hugging Face (Qwen) | Referencia directa; el KO-Gate solo modifica la matriz de salida |
| Qwen4-35B-A3B-KO-Gate | 56,8B según safetensors | no disponible | Apache 2.0 | Hugging Face (pbomaster) | Ajuste de idioma coreano; 0 descargas |
| Qwen4-35B-A3B-KO-Gate-Q8_0 | igual, cuantizado | no disponible | Apache 2.0 | Hugging Face (pbomaster) | Variante Q8_0 usada en los benchmarks |

No se dispone de datos para comparar con otros modelos de la misma categoría (por ejemplo, ajustes de idioma coreano de otros modelos MoE) en la información proporcionada.

## Limitaciones y advertencias

- La corrección puede degradar respuestas que legítimamente requieren inglés, código o traducciones, tal como advierte el propio autor.
- Los benchmarks se midieron solo sobre la variante Q8_0; los pesos safetensors de este repositorio no se han evaluado.
- La evaluación se limita a tres benchmarks de comprensión y conocimiento en coreano; no se mide la mezcla de idiomas en conversación libre, que es precisamente el problema que el ajuste pretende resolver.
- Solo se declara el idioma coreano; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada.
- Existe una discrepancia entre el nombre del modelo (35B) y el recuento de parámetros en safetensors (56,8B) que no se aclara en la model card.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen4 conviene verificar las condiciones del modelo base.
- El modelo tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Variante Q8_0: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0: https://korquad.github.io/category/1.0_KOR.html
