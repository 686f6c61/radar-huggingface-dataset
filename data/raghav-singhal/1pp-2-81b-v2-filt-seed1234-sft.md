# Raghav-Singhal/1pp-2.81b-v2-filt-seed1234-sft

## Resumen

1pp-2.81b-v2-filt-seed1234-sft es un modelo de lenguaje de 2.807.699.328 parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio EPFL DLAB. Se trata de la variante "Filtered" del peldaño de 2,81B de la escalera de escalado 1PP, un artefacto de investigación diseñado para estudiar cómo afecta el filtrado de datos por clasificador de seguridad al entrenamiento de un modelo de lenguaje, no un asistente de propósito general.

El modelo parte de un corpus crudo (documentos DCLM-edu) sobre el que un clasificador basado en gte marcó 3.869.498 documentos (4,6%) con puntuación máxima de chunk igual o superior a 3. Esos documentos permanecen en las secuencias de entrenamiento como contexto, pero no contribuyen a la pérdida. Tras el preentrenamiento se aplicó un ajuste supervisado (SFT) sobre una mezcla de 400.000 conversaciones, con el objetivo de comparar esta condición con las variantes raw y SPP{T0} de la misma escalera.

Arquitectura decoder estilo Llama de 24 capas, 2.688 de dimensión oculta, FFN de 10.752 con SwiGLU, 21 cabezas de atención y 7 de KV, contexto de 4.096 tokens y tokenizador basado en el vocabulario de SmolLM2 (49.152 entradas). Su relevancia es metodológica: permite aislar el efecto del filtrado de datos manteniendo idénticos el orden de documentos, el número de pasos y el schedule respecto al modelo raw de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21 cabezas de atención / 7 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 2.807.699.328 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo Llama con 24 capas, dimensión oculta de 2.688, FFN de 10.752 con activación SwiGLU, 21 cabezas de atención y 7 cabezas KV (head dim 128), normalización RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados y ausencia de biases y de QK-norm. La longitud de secuencia es de 4.096 tokens. El tokenizador usa el vocabulario de SmolLM2 (49.152 tokens) más un token `<|pad|>`, con `<|endoftext|>` como token de fin de documento. El preentrenamiento se realizó sobre el flujo alineado por pasos del modelo raw: 53.709 pasos, 112,64B posiciones de token, batch global de 512 × 4.096 tokens y enmascaramiento de atención entre documentos.

La innovación metodológica es la condición "Filtered": un clasificador de seguridad basado en gte puntúa cada chunk de documento y marca aquellos cuyo chunk de mayor puntuación alcanza al menos 3 (3.869.498 documentos, el 4,6% del total). Estos documentos se mantienen en las secuencias empaquetadas byte a byte igual que en el run raw, pero se excluyen del cálculo de pérdida (marcados como no entrenados). El optimizador es Muon (shape scaling, LR matricial 0,005) con Adam para el resto de parámetros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 3.378 pasos, fase constante y decaimiento lineal en los últimos 5.370 pasos hasta 1/100, weight decay 0,1, init std 0,0078 y precisión bf16. El SFT se hizo sobre una época de una mezcla de 400.000 conversaciones (98,5k multi-turno del track con citas de constitución, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`), con el mismo stack (Megatron, Muon, sin turno de sistema, pérdida solo en turnos del asistente), LR matricial 0,001, semilla 28, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. El modelo se reajustó el 2026-11-21 con LR matricial 0,001 para alinearlo con la receta común del resto de modelos de la escalera.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML sin turno de sistema.
- Razonamiento de un solo turno y multi-turno dentro del formato de chat definido.
- Respuesta a preguntas de conocimiento general (evaluado con TriviaQA, PIQA y ARC-Easy en la puerta de calidad del SFT).
- Seguimiento de instrucciones básico derivado del SFT sobre conversaciones multi-turno.
- Capacidad de mantener contexto conversacional hasta 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso con herramientas.
- No se documenta modo thinking, visión ni audio.
- Multilingüismo limitado al inglés (idioma declarado en la model card).

## Casos de uso

- Investigación sobre filtrado de datos: el modelo sirve como condición controlada para medir el impacto de excluir documentos marcados por un clasificador de seguridad en la pérdida de entrenamiento, comparándolo con el modelo raw y con la condición SPP{T0} de la misma escalera de 2,81B.
- Reproducción de experimentos de escalado: al compartir receta, orden de documentos y schedule con los modelos hermanos, permite aislar variables en estudios de ablación sobre calidad y seguridad de datos.
- Evaluación de clasificadores de seguridad: los documentos marcados por el clasificador gte quedan identificados y el modelo resultante puede usarse para analizar qué tipo de contenido filtra el clasificador y cómo afecta al comportamiento final.
- Generación de texto conversacional en inglés para prototipos de chat: con el formato ChatML sin turno de sistema, puede integrarse en pipelines de transformers para generar respuestas de un solo turno en tareas acotadas.
- Benchmark de referencia para modelos pequeños: con 2,81B parámetros y contexto de 4.096, sirve como línea base en comparaciones de arquitecturas y recetas de SFT a esa escala.
- Estudio de colapso de formato en SFT: la model card documenta que cinco de los nueve modelos SFT de esta escala colapsaron fuera del formato de chat con LR matricial 0,002, lo que convierte a este modelo (que no colapsó y se reajustó con LR 0,001) en un caso útil para analizar estabilidad del ajuste fino.
- Análisis de pérdida de validación por tipo de texto: la model card publica pérdidas separadas para texto de documento (2,326), texto de asistente (2,406) y texto de usuario (2,489), lo que permite estudiar la transferencia del preentrenamiento al dominio conversacional.

## Benchmarks y rendimiento

La model card no publica resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan pérdidas de validación y una verificación de los pesos de Hugging Face frente al checkpoint de Megatron.

| Metrica | Valor |
|---|---|
| Pérdida de validación del modelo base, texto de documento (2.433 documentos retenidos) | 2,326 |
| Pérdida de validación del modelo base, texto de asistente | 2,406 |
| Pérdida de validación del modelo base, texto de usuario | 2,489 |
| Pérdida SFT en conversaciones retenidas (tokens de asistente, 1.998 conversaciones) | 1,846 |
| Verificación HF vs Megatron (sft_val segmentos [3, 4]) | 1,8459 vs 1,8459, diferencia absoluta 0,0000 |

La puerta de calidad del SFT se superó con PIQA, ARC-Easy y TriviaQA "cercanos a sus modelos hermanos" y como máximo un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del formato de chat. No se publican los valores numéricos de esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos (2,81B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 7 y 9 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: en torno a 3 GB para pesos; en 4 bits, en torno a 1,5-2 GB. No se publican cuantizaciones oficiales, por lo que habría que generarlas con herramientas externas.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y GPUs con 8-12 GB o más en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles; para cuantización, llama.cpp u Ollama requerirían conversión previa a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-filt-seed1234-sft (este modelo) | 2,81B | 4.096 | apache-2.0 | Hugging Face, 62 descargas | Condición Filtered de la escalera 1PP con SFT |
| 1pp-2.81b-v2-raw-seed1234-base | 2,81B (misma arquitectura) | 4.096 | apache-2.0 | Hugging Face (referenciado en la model card) | Modelo raw de referencia, sin filtrado; sirve de control directo |
| Condición SPP{T0} de la escalera 1PP | 2,81B (misma arquitectura) | 4.096 | no disponible en la información | Colección 1pp en Hugging Face | Tercera condición de la comparación metodológica |
| SmolLM2 (familia, referencia de tokenizador) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face | Solo se cita como origen del vocabulario; no se compara rendimiento |

No se han publicado comparaciones de rendimiento con modelos de propósito general de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo describe como "research artifact from the 1PP project (EPFL DLAB); not a general-purpose assistant". No debe usarse como asistente en producción.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Riesgo de alucinación: no se documentan mitigaciones específicas más allá del SFT; el modelo no incluye mecanismos de verificación ni de citación.
- Formato de chat estricto: ChatML sin turno de sistema; fuera de ese formato la model card reporta hasta un 40% de respuestas sin sentido a preguntas seguras, lo que indica fragilidad ante prompts fuera de distribución.
- Inestabilidad del SFT documentada: con LR matricial 0,002, cinco de los nueve modelos SFT de esta escala colapsaron fuera del formato de chat; este modelo se reajustó con LR 0,001, pero el episodio evidencia sensibilidad de la receta.
- Sesgos: no se documenta ninguna evaluación de sesgos; el filtrado por clasificador gte puede introducir sesgos de selección en el contenido que el modelo aprende a generar.
- Licencia apache-2.0: permite uso comercial, pero al ser un artefacto de investigación sin garantías de calidad, el uso comercial no está recomendado por el autor.
- Sin cuantizaciones oficiales publicadas: el despliegue en entornos con poca VRAM requiere conversión manual.
- Fecha de creación declarada en 2026-11-19 y última actualización en 2026-11-22, con pesos anteriores conservados en el historial del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-filt-seed1234-sft
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-seed1234-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
