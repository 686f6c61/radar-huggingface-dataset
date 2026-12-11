# ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF

## Resumen

Qwen3.5-4B-antislop-es es un ajuste fino del modelo base Qwen3.5-4B de Alibaba, desarrollado por ZeroByte-ai con el objetivo específico de reducir la "prosa de IA" en la generación de ficción en castellano. El modelo parte de los 4.326.350.848 parámetros del Qwen3.5-4B original y aplica un proceso de SFT (supervised fine-tuning) seguido de DPO (direct preference optimization) para penalizar clichés típicos de los modelos generativos: frases de stock, la muletilla «no era X, sino Y», y nombres de personaje recurrentes como Elena o Kael.

La versión aquí descrita es la cuantización GGUF del modelo, publicada para su uso con llama.cpp, LM Studio y Ollama. Incluye un proyector multimodal opcional (mmproj-f16) que preserva la capacidad image-text-to-text del Qwen3.5 base. El repo ocupa 11,3 GB y ofrece cuatro archivos: tres cuantizaciones del modelo de lenguaje (Q8_0, Q5_K_M, Q4_K_M) y el proyector de visión.

El interés del modelo reside en que el autor midió explícitamente si el efecto antislop sobrevive a la cuantización, comparando Q4_K_M del fine-tune con Q4_K_M del original en llama.cpp. Los resultados muestran que la reducción de clichés se mantiene prácticamente intacta en Q4 (0,28 clichés por relato frente a 1,09 del original), con un coste mínimo de fluidez atribuible a la cuantización y no al ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.5-4B); no se detalla en la información disponible |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q5_K_M, Q4_K_M (GGUF); bf16 en el modelo base |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.326 millones de parámetros. Sobre esa base, ZeroByte-ai aplicó un pipeline de ajuste en dos fases: SFT y DPO, orientado a corregir patrones de escritura creativa en castellano. El objetivo declarado es mantener "el mismo español y las mismas respuestas en todo lo demás", es decir, preservar las capacidades generales del modelo base mientras se reduce la frecuencia de clichés en ficción.

El detalle metodológico completo se remite a la model card del modelo base (ZeroByte-ai/Qwen3.5-4B-antislop-es), no incluida en la información disponible. La cuantización se realizó con llama.cpp (build b12992). El autor reporta métricas de evaluación sobre 100 relatos por modelo en Q4 y 200 en bf16, generados con prompts no vistos en entrenamiento, con muestreo temperatura 0,9, top-p 0,95 y top-k 20, y razonamiento desactivado. Los datos de entrenamiento (número de tokens, composición del dataset, procedimiento de preferencias) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en español, con especial énfasis en ficción y escritura creativa.
- Reducción medida de clichés: 0,28 clichés por relato en Q4_K_M frente a 1,09 del original; 75 % de relatos sin clichés frente a 41 %.
- Eliminación de la muletilla «no era X, sino Y» (0,00 por relato) y reducción de variantes a 0,62.
- Diversificación de nombres de personaje: nombres de stock en el 5 % de los relatos frente al 26 % del original.
- Capacidad multimodal image-text-to-text heredada del Qwen3.5 base, mediante el proyector mmproj-f16 opcional.
- Modo de razonamiento (thinking) disponible pero desaconsejado para ficción; las etiquetas think deben desactivarse con enable_thinking: false.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp, LM Studio y Ollama.
- Soporte de tool calling y funciones de agente: no disponible en la información proporcionada.

## Casos de uso

- Generación de ficción en castellano: el modelo está entrenado para producir relatos con menos frases de stock y nombres de personaje variados, lo que lo hace adecuado para escritura creativa asistida donde la uniformidad estilística es un problema.
- Corrección de estilo en manuscritos: puede usarse para reescribir pasajes que suenan a "prosa de IA", eliminando muletillas como «no era X, sino Y» y diversificando el vocabulario de personajes.
- Prototipado literario en local: con la cuantización Q4_K_M (2,7 GB) se puede ejecutar en portátiles convencionales para generar borradores de relatos sin depender de APIs externas.
- Escritura de guiones y narrativa serializada: la ventana de contexto (no disponible) y el énfasis en español permiten mantener coherencia de nombres y estilo a lo largo de varios capítulos.
- Descripción de imágenes en español: gracias al proyector mmproj-f16, puede procesar imágenes y generar texto descriptivo, útil para etiquetado o accesibilidad.
- Despliegue en pipelines de generación por lotes: la compatibilidad con llama.cpp y los endpoints permite integrarlo en flujos automatizados de producción de contenido en castellano.
- Experimentación con preferencias estilísticas: sirve como caso de estudio de cómo el DPO puede modular el estilo sin degradar las respuestas generales, útil para investigadores que trabajan en alineación estilística.

## Benchmarks y rendimiento

El autor publica métricas de evaluación estilística (no benchmarks académicos estándar como MMLU o HumanEval) comparando el fine-tune con el Qwen3.5-4B original, todas en llama.cpp y sobre relatos generados con prompts no vistos:

| Métrica | Original Q4_K_M | antislop-es Q4_K_M | antislop-es bf16 |
|---|---|---|---|
| Clichés por relato (primeras 300 palabras) | 1,09 | 0,28 | 0,29 |
| Relatos sin clichés | 41 % | 75 % | 77 % |
| Clichés no vistos en entrenamiento | 0,34 | 0,14 | 0,22 |
| «No era X, sino Y» por relato | 1,02 | 0,00 | 0,00 |
| «No era X. Era Y.» y variantes | 1,24 | 0,62 | 0,60 |
| Relatos con nombres de stock (Elena, Kael...) | 26 % | 5 % | 3 % |
| Tokens fuera del top-20 del original bf16 | 0,25 % | 0,37 % | 0,16 % |

El autor advierte que las diferencias de unas décimas en las filas con menos datos pueden ser ruido, dado que hay entre 60 y 80 relatos válidos por columna en Q4. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~2,7 GB; Q5_K_M ~3,1 GB; Q8_0 ~4,5 GB; el proyector de visión mmproj-f16 añade ~0,7 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060 o superiores para Q5_K_M y Q8_0. Para bf16 se requiere más memoria (no cuantificada en la información disponible).
- Cabe en GPU consumer: sí, todas las cuantizaciones publicadas caben en tarjetas de gama media y en portátiles convencionales según el autor.
- Opciones de despliegue: llama.cpp (build b12992 o superior), LM Studio, Ollama, y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-antislop-es (este) | 4,33 B | no disponible | Ficción en español sin clichés | Apache 2.0 | Hugging Face (GGUF y base) |
| Qwen3.5-4B (original) | 4,33 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes creativos en español | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base Qwen3.5-4B, del que este fine-tune hereda arquitectura, tamaño y licencia. No se dispone de datos sobre alternativas comparables de la misma categoría (fine-tunes creativos en español con enfoque antislop) en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado exclusivamente a ficción en español; el autor afirma que las respuestas generales se mantienen, pero no publica benchmarks generales que lo verifiquen.
- La fluidez empeora ligeramente con la cuantización: los tokens fuera del top-20 del original pasan de 0,16 % en bf16 a 0,37 % en Q4_K_M, es decir, aproximadamente un token extraño cada 270.
- Para escritura creativa debe desactivarse el modo de razonamiento (etiquetas think); entrenamiento y evaluación se hicieron sin él.
- El modelo hereda los sesgos del Qwen3.5-4B original; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-4B.
- El tamaño del repo (11,3 GB) incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF
- Modelo base (fine-tune): https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
