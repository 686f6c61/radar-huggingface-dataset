# nightmedia/Qwen3.8-27B-USS-Collective-qx64-hi-mlx

## Resumen

Qwen3.8-27B-USS-Collective-qx64-hi-mlx es un modelo de lenguaje de 27.356 millones de parámetros publicado por nightmedia, un laboratorio independiente con sede en Montana (EE. UU.) que opera con un MacBook Pro de 128 GB. Se trata de un merge de dos modelos previos del mismo autor —Qwen3.8-27B-MindMeld y Qwen3.8-27B-Wichtel-Fable-Heretic— construido con mergekit y distribuido en formato MLX con cuantización de 6 bits (qx64-hi), lo que lo orienta a inferencia local en hardware Apple Silicon.

El modelo se presenta como una variante experimental de la familia Qwen3.5/Qwen3.6 con ajuste fino por instrucciones, destilación de estilo Claude 4.6 y capacidades declaradas de razonamiento con cadena de pensamiento larga, generación de código, matemáticas, escritura creativa y rol. La model card menciona ventanas de contexto de 256k y hasta 1M de tokens, aunque no se documenta la configuración exacta de atención que las habilita.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de merges comunitarios sobre pesos Qwen en hardware de consumo, con evaluación propia mediante un conjunto de tareas de conocimiento (ARC, BoolQ, HellaSwag, OpenBookQA, PIQA, WinoGrande) que el autor denomina "brainwaves". La licencia Apache 2.0 facilita su reutilización, aunque la naturaleza agregada del merge y la ausencia de documentación sobre datos de entrenamiento exigen cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.6, tag `qwen3_5`/`qwen3_6`); detalles de atención no disponibles |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 256k y 1M tokens declarados en tags; configuración exacta no disponible |
| Tipos de cuantizacion | qx64-hi (6 bits, formato MLX); el autor reporta variantes mxfp8, mxfp4 y qx86-hi en los modelos componentes |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers), variante MLX; repo de 21,0 GB |
| Pipeline | image-text-to-text (declarado; no se detalla el encoder visual) |
| Modelo base | schneewolflabs/B1-27B, nightmedia/Qwen3.6-27B-Seven, nightmedia/Qwen3.8-27B-Brainwaves, nightmedia/Qwen3.8-27B-Wichtel-Fable-Heretic |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Según la model card, Qwen3.8-27B-USS-Collective combina nightmedia/Qwen3.8-27B-MindMeld con nightmedia/Qwen3.8-27B-Wichtel-Fable-Heretic; a su vez, MindMeld es un merge de schneewolflabs/B1-27B, nightmedia/Qwen3.6-27B-Seven y nightmedia/Qwen3.8-27B-Brainwaves. La herramienta empleada es mergekit, y el pipeline declarado es image-text-to-text sobre la arquitectura Qwen3.5/Qwen3.6, con 27,36 B de parámetros en precisión bf16 como referencia.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en las etapas previas. Los tags mencionan SFT, LoRA, destilación de Claude 4.6 y "long-cot", lo que sugiere que alguno de los componentes incorpora ajuste supervisado y datos de razonamiento extenso, pero el autor no detalla qué componente aporta cada capacidad. Tampoco se especifica la innovación técnica del merge (tipo de interpolación, TIES, DARE u otra), ni la configuración de atención que permite las ventanas de 256k y 1M tokens.

## Capacidades

- Generación de texto conversacional multi-turno con ajuste por instrucciones.
- Razonamiento con cadena de pensamiento larga (long-cot) y etiquetas think, según los tags del modelo.
- Generación de código y tareas de programación, con tag explícito `coding`.
- Matemáticas y STEM, incluidas en los tags del modelo.
- Escritura creativa: ficción, generación de trama y subtramas, continuación de escenas, ciencia ficción y "vivid prosing".
- Roleplaying y conversación de personaje.
- Capacidades multilingües en inglés, chino, japonés y español.
- Procesamiento image-text-to-text declarado en el pipeline (sin detalles del encoder visual).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente más allá del long-cot.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en un flujo de autocompletado y revisión de código sobre un Mac con 128 GB de memoria unificada, aprovechando el formato MLX y la cuantización de 6 bits para mantener el modelo residente en memoria.
- Escritura de ficción asistida: adecuado para generar tramas, subtramas y continuaciones de escena gracias a los tags específicos de narrativa y a la ventana de contexto larga, que permite mantener consistencia sobre capítulos extensos.
- Roleplaying y prototipado de personajes conversacionales: la combinación de ajuste por instrucciones y tags de rol permite construir demos de chatbots de personaje con contexto multi-turno amplio.
- Análisis de documentos largos: con contexto declarado de 256k tokens, puede resumir o extraer información de informes, transcripciones o bases de código completas en una sola pasada, siempre que se valide el comportamiento real en esa longitud.
- Experimentación en investigación sobre merges: sirve como caso de estudio reproducible de mergekit sobre la familia Qwen, útil para investigadores que analicen cómo se combinan capacidades de modelos ajustados.
- Generación de contenido multilingüe: cubre inglés, chino, japonés y español, lo que permite localización de textos y atención al cliente en esos cuatro idiomas, con revisión humana por la falta de benchmarks multilingües publicados.
- Prototipado de asistentes con entrada de imagen: el pipeline image-text-to-text declarado permite experimentar con descripción de imágenes y preguntas sobre capturas, aunque la ausencia de documentación del componente visual obliga a validarlo empíricamente.

## Benchmarks y rendimiento

El autor publica una evaluación propia ("brainwaves") sobre tareas de conocimiento, sin normalización estándar documentada. Resultados del modelo final frente a sus componentes y a la base Qwen3.8-27B:

| Modelo | ARC | ARC/e | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| USS-Collective qx64-hi | 0,747 | 0,897 | 0,911 | 0,842 | 0,528 | 0,834 | 0,786 |
| USS-Collective mxfp8 | 0,740 | 0,892 | 0,915 | 0,834 | 0,520 | 0,834 | 0,788 |
| USS-Collective mxfp4 | 0,738 | 0,891 | 0,918 | 0,829 | 0,528 | 0,830 | 0,796 |
| Seven-Brainwaves bf16 | 0,742 | 0,897 | 0,913 | 0,840 | 0,514 | 0,834 | 0,791 |
| Wichtel-Fable-Heretic qx64-hi | 0,735 | 0,885 | 0,916 | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B (base) mxfp8 | 0,591 | 0,782 | 0,896 | 0,746 | 0,448 | 0,801 | 0,711 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de razonamiento o código en la información disponible. Las cifras de ARC/e, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande provienen de la evaluación del propio autor y no son directamente comparables con tablas de terceros.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 21,0 GB en la variante qx64-hi de 6 bits; en bf16 el modelo de 27,36 B ocuparía aproximadamente 55 GB de pesos.
- GPU recomendadas: para bf16, A100 80 GB o H100; para la variante MLX de 6 bits, Apple Silicon con memoria unificada de 32 GB o más, siendo 64-128 GB el rango cómodo para contexto largo.
- GPU de consumo: la variante de 6 bits puede caber en una RTX 4090 (24 GB) solo con cuantizaciones adicionales a 4 bits; el formato nativo MLX no se ejecuta en GPU NVIDIA.
- Opciones de despliegue: MLX (formato nativo del repo), transformers con safetensors, llama.cpp/Ollama mediante conversión a GGUF, y vLLM o TGI si se convierte a un formato compatible; no se documentan configuraciones probadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-USS-Collective | 27,36 B | 256k / 1M declarados | Apache 2.0 | Hugging Face (MLX, safetensors) | Merge comunitario experimental |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | no disponible | Referenciado en la model card | Base del linaje; peor en brainwaves |
| nightmedia/Qwen3.8-27B-Wichtel-Fable-Heretic | 27 B aprox. | no disponible | Apache 2.0 (heredada) | Hugging Face | Componente del merge, orientado a ficción |
| nightmedia/Qwen3.6-27B-Seven | 27 B aprox. | no disponible | Apache 2.0 (heredada) | Hugging Face | Componente del merge |

No se dispone de datos suficientes para comparar con modelos de referencia de la misma categoría (por ejemplo, Qwen oficiales o Llama de 27-30 B) en benchmarks estándar.

## Limitaciones y advertencias

- Modelo experimental: es un merge de merges sin entrenamiento documentado ni validación independiente; los benchmarks proceden del propio autor.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; el ajuste hacia escritura creativa puede aumentar la generación de contenido inventado.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad; los datos de destilación de Claude 4.6 y de los modelos base no están descritos.
- Contexto: las ventanas de 256k y 1M tokens aparecen solo como tags; no hay evidencia publicada de rendimiento real a esas longitudes.
- Idiomas: solo se declaran en, zh, ja y es; no hay evaluación de calidad por idioma, y el español no está validado en los benchmarks del autor.
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones de los modelos base (schneewolflabs/B1-27B y la familia Qwen) deben verificarse antes de desplegar en producción.
- Formato: la variante principal es MLX de 6 bits, lo que limita su uso directo fuera de Apple Silicon sin conversión previa.
- Capacidades declaradas no verificadas: tool calling, agentes y entrada de imagen no están documentados ni evaluados, pese a aparecer en tags y pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.8-27B-USS-Collective-qx64-hi-mlx
- Modelo componente MindMeld: https://huggingface.co/nightmedia/Qwen3.8-27B-MindMeld
- Modelo componente Wichtel-Fable-Heretic: https://huggingface.co/nightmedia/Qwen3.8-27B-Wichtel-Fable-Heretic
- Modelo componente Seven: https://huggingface.co/nightmedia/Qwen3.6-27B-Seven
- Modelo componente Brainwaves: https://huggingface.co/nightmedia/Qwen3.8-27B-Brainwaves
- Modelo base externo: https://huggingface.co/schneewolflabs/B1-27B
- Herramienta de merge: https://github.com/arcee-ai/mergekit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paper no disponible en la información proporcionada.
