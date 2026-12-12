# ridloabelian/nusaedu-qwen3-8b-lora

## Resumen

NusaEdu-8B v1.0 es un adaptador LoRA sobre Qwen/Qwen3-8B, desarrollado por el usuario ridloabelian, orientado al razonamiento educativo en indonesio. Cubre dominios como UTBK-SNBT, CPNS/PPPK (TIU/TWK/TKP), Kurikulum Merdeka STEM y fiscalidad para pymes, olimpiadas OSN y pedagogía de abstención. El modelo no es un modelo base nuevo, sino un ajuste fino de bajo rango (r=32) que se aplica sobre los pesos de Qwen3-8B.

El objetivo declarado es doble: por un lado, mejorar la precisión en respuestas verificables de problemas educativos y STEM; por otro, forzar que todo el razonamiento intermedio se produzca en indonesio puro, con etiquetas think y un formato estandarizado de respuesta final. Según la model card, el ajuste incrementa la precisión exacta verificable del 42,78 % al 69,72 % sobre un conjunto de test no visto de 360 problemas, y eleva la pureza del razonamiento en indonesio del 0 % al 99,44 %.

Es relevante ahora porque demuestra cómo un adaptador pequeño (el repositorio pesa 0,4 GB) puede especializar un modelo generalista de 8B en un dominio educativo y lingüístico concreto, con un coste de entrenamiento reducido (dos épocas en una GPU NVIDIA L4 de 22 GB) y una licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M con lora-f16 disponible en el repositorio hermano nusaedu-qwen3-8b-gguf; otros no disponibles |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en el repositorio standalone |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. No se introduce ninguna modificación arquitectónica propia: la innovación está en el ajuste fino y en el formato de salida, que fuerza un flujo de razonamiento con etiquetas think en indonesio y una línea final con el formato "Jawaban Akhir: ...".

El entrenamiento se realizó en una NVIDIA L4 con 22,0 GB de VRAM en configuración native_bf16_lora, durante dos épocas (226 pasos de optimizador, tamaño de lote efectivo 16, learning rate 0,00015), alcanzando una val_loss de 1,3. El conjunto de datos asociado, ridloabelian/nusaedu-bench, contiene 2.340 problemas verificados con SymPy o Python exacto y, según el autor, sin fugas entre particiones. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de texto y razonamiento paso a paso en indonesio, con etiquetas think y respuesta final estandarizada.
- Resolución de problemas educativos verificables: matemáticas, STEM y ejercicios tipo UTBK-SNBT.
- Preparación de oposiciones CPNS/PPPK en las áreas TIU, TWK y TKP.
- Contenido curricular de Kurikulum Merdeka, incluyendo STEM y fiscalidad para pymes.
- Problemas de olimpiada (OSN).
- Pedagogía de abstención: el modelo está entrenado para no responder cuando no dispone de información suficiente, con una precisión de abstención declarada del 76,67 % sobre 60 casos.
- Formato de salida controlado con la etiqueta "Jawaban Akhir:" para facilitar la verificación automática de respuestas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión o audio.

## Casos de uso

- Preparación de exámenes UTBK-SNBT: el modelo puede generar explicaciones paso a paso de ejercicios de matemáticas y ciencias, manteniendo el razonamiento en indonesio y una respuesta final verificable que un corrector automático puede comparar con la solución exacta.
- Tutoría de oposiciones CPNS/PPPK: resulta adecuado para resolver y explicar preguntas de TIU, TWK y TKP, con la ventaja de que el formato de respuesta final facilita la integración en plataformas de autoavaluación.
- Generación de material docente bajo Kurikulum Merdeka: permite producir ejercicios resueltos de STEM y fiscalidad para pymes con un estilo consistente y en el idioma del currículo.
- Entrenamiento para olimpiadas científicas (OSN): sirve como asistente de resolución de problemas de mayor dificultad, con razonamiento explícito que el estudiante puede revisar.
- Evaluación automática de respuestas abiertas: la combinación de razonamiento en indonesio y respuesta final etiquetada permite construir pipelines de corrección que extraigan la respuesta y la comparen con una referencia verificada.
- Sistemas de abstención controlada: en entornos donde una respuesta incorrecta es costosa, el modelo puede configurarse para declinar responder cuando la confianza es baja, aprovechando su entrenamiento específico de abstención.
- Despliegue en local con Ollama: gracias a la versión GGUF Q4_K_M con lora-f16, puede ejecutarse en equipos con recursos moderados para prototipos educativos sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaEdu-Bench Unseen Test (360 problemas, 6 dominios), comparando el modelo base sin ajustar con el adaptador LoRA:

| Metrica (n = 360) | Qwen3-8B sin ajustar | NusaEdu-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Verifiable Answer Accuracy | 42,78 % | 69,72 % | +26,94 pp |
| Bahasa Indonesia Reasoning Purity | 0,00 % | 99,44 % | +99,44 pp |
| Non-Indonesian Drift Rate (menor es mejor) | 56,94 % | 0,28 % | -56,66 pp |
| Rubric Step Completeness | 36,69 % | 82,85 % | +46,16 pp |
| Abstention Accuracy (n = 60) | 58,33 % | 76,67 % | +18,34 pp |

Estos resultados no están verificados de forma independiente (verified: false en el model-index). No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3-8B completo para la inferencia.
- En precisión bf16, el modelo base necesita aproximadamente 16 GB de VRAM, más el espacio para el adaptador y la caché KV.
- En cuantización GGUF Q4_K_M (repositorio nusaedu-qwen3-8b-gguf), la huella se reduce a unos 5-6 GB, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas para servicio en producción: A100, H100 o L4 para bf16; RTX 4090 para prototipos.
- El entrenamiento documentado se realizó en una NVIDIA L4 de 22 GB, lo que da una referencia del mínimo práctico para ajuste.
- Opciones de despliegue: llama.cpp u Ollama mediante la versión GGUF; para el adaptador PEFT en bf16, vLLM o TGI con soporte de LoRA.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 (este) | 8B + LoRA r=32 | No disponible | Razonamiento educativo en indonesio | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Adaptadores educativos en indonesio de otros autores | No disponible | No disponible | Especializacion educativa | No disponible | No disponible |

La comparación más directa es con el propio Qwen3-8B sin ajustar, sobre el que el adaptador mejora 26,94 puntos porcentuales en precisión verificable y 99,44 puntos en pureza de razonamiento en indonesio. No se dispone de información sobre otros adaptadores comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en indonesio; su uso en castellano u otros idiomas no está soportado y probablemente degrade su rendimiento.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La precisión exacta verificable es del 69,72 %, lo que implica que aproximadamente tres de cada diez problemas del conjunto de test no se resuelven correctamente; no es adecuado como corrector automático sin supervisión humana.
- La abstención alcanza el 76,67 %, por lo que en cerca de una cuarta parte de los casos en que debería abstenerse podría responder de forma incorrecta.
- El entrenamiento se limita a dos épocas y 226 pasos; el riesgo de sobreajuste a los dominios del benchmark no puede descartarse con la información disponible.
- No se documentan sesgos específicos, pero al derivar de Qwen3-8B hereda los sesgos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-8B.
- El formato de salida con etiquetas think y "Jawaban Akhir:" es parte del comportamiento entrenado; desviarse de él puede reducir la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Versión GGUF + Ollama: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset NusaEdu-Bench: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaedu
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
