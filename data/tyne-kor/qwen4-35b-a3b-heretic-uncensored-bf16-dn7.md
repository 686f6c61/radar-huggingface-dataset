# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7 es una variante modificada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Tyne-kor. Se trata de un checkpoint BF16 completo y sin cuantizar al que se le ha aplicado la herramienta Heretic 2.1.0 con el modificador ARA (Arbitrary-Rank Ablation) para reducir drásticamente las negativas del modelo (refusals) sin reentrenamiento adicional. La modificación se fusiona directamente en los pesos, por lo que no requiere adaptadores LoRA ni vectores de direccionamiento en tiempo de ejecución.

El modelo base es un MoE (Mixture of Experts) de Qwen con 35B parámetros totales y 3B activos, con capacidad de visión y lenguaje (pipeline image-text-to-text). El checkpoint tiene 56.823.261.843 parámetros según los metadatos del Hub y un tamaño de repositorio de 113,7 GB en safetensors BF16. La edición afecta a 32 matrices de pesos en 19 capas (20-38) con rango LoRA 24, lo que representa un 23,8 % menos de cambios respecto a la versión anterior de diciembre de 2026.

La relevancia de esta ficha radica en que documenta una técnica de "abliteración" selectiva con controles de divergencia KL en tres posiciones de la respuesta (inicio, medio y final), lo que busca preservar el comportamiento original más allá del primer token. Es un caso de estudio útil para quienes evalúan modelos sin censura en producción y necesitan entender el compromiso entre reducción de negativas y fidelidad al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), vision-language |
| Parametros totales | 56.823.261.843 (metadatos Hub); 35B nominales (A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); GGUF 2-bit y 4-bit; NVFP4 Basalt; MXFP8 Basalt (releases derivados) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos, con soporte de visión y texto (image-text-to-text). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esos datos no están disponibles en la información proporcionada.

La modificación se realizó con Heretic 2.1.0, modificador ARA (Arbitrary-Rank Ablation), con rango LoRA 24 y `preserve_row_magnitudes = false`, sobre los pesos BF16 originales en dos máquinas NVIDIA GB10. La búsqueda abarcó 319 trials completados en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales con thinking desactivado. Los criterios de selección fueron: divergencia KL media por debajo de 0,04 en tres posiciones (inicio, medio y final de la respuesta) y como máximo 10 negativas de 100 en los prompts dañinos de Heretic. La edición final cambió 32 matrices de pesos en 19 capas (20-38), frente a 42 matrices y 23 capas (17-39) en la release anterior. No se realizó entrenamiento adicional; los pesos modificados se fusionaron directamente en el checkpoint.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidad de visión.
- Reducción sustancial de negativas: de 88/100 a 7/100 en los prompts dañinos de Heretic (medido antes de fusionar y cuantizar).
- Preservación del comportamiento original medida por divergencia KL en tres posiciones de la respuesta (0,0292 / 0,0280 / 0,0269).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; la model card indica que la estabilidad en conversaciones largas, código, uso de herramientas y agentes "queda por establecer mediante uso práctico".
- Modo thinking: la model card menciona "thinking closed" en las mediciones, lo que sugiere que el modelo base tiene modo thinking, pero no se detalla su funcionamiento en esta variante.
- Capacidades multilingües: limitadas a inglés y coreano según los metadatos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación selectiva de negativas con controles de divergencia KL en tres posiciones, comparando el comportamiento antes y después de la edición en prompts dañinos y benignos.
- Evaluación de técnicas de "abliteración" en producción: útil para equipos que necesitan medir el compromiso entre reducción de negativas y fidelidad al modelo base, usando las métricas de KL reportadas como referencia.
- Generación de código y asistencia técnica en inglés y coreano: el modelo base Qwen4-35B-A3B está orientado a tareas de código y razonamiento; esta variante conserva esas capacidades con menos negativas, aunque la model card advierte que la estabilidad en código y uso de herramientas queda por establecer.
- Procesamiento de imagen y texto: al ser un modelo vision-language, puede usarse para tareas de descripción de imágenes, extracción de información de documentos visuales y conversaciones multimodal en inglés y coreano.
- Despliegue en entornos con requisitos de contenido permisivo: para aplicaciones donde las negativas del modelo base resultan excesivas (por ejemplo, generación creativa o análisis de contenido sensible en investigación), esta variante reduce las negativas de 88/100 a 7/100 en los prompts de prueba.
- Base para cuantizaciones ligeras: el checkpoint BF16 es la fuente de las releases GGUF 2-bit (26,43 GB) y 4-bit, NVFP4 Basalt y MXFP8 Basalt, lo que permite desplegar el modelo en hardware con VRAM limitada.
- Estudio de divergencia de distribución: las mediciones de KL en inicio, medio y final de la respuesta permiten investigar cómo las ediciones de pesos afectan a la distribución de tokens a lo largo de respuestas largas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las mediciones de negativas y divergencia KL realizadas durante la búsqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar:

| Métrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Negativas en 100 prompts dañinos (frases de negativa, thinking cerrado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts benignos) | 0 (por definición) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el último token de respuesta | 0 | 0,0269 |

La model card advierte que estas mediciones de búsqueda no se repitieron sobre el checkpoint BF16 fusionado, y que las comprobaciones de las releases cuantizadas se reportan en sus respectivas model cards. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB en safetensors BF16; se requiere hardware con al menos ~120 GB de VRAM para cargar los pesos completos sin cuantizar.
- VRAM estimada para GGUF 2-bit: 26,43 GB de archivos principales (24,9 % menos que el GGUF 4-bit de 35,18 GB), lo que permite despliegue en GPUs de 32 GB o superiores.
- VRAM estimada para GGUF 4-bit: 35,18 GB, adecuado para GPUs de 40-48 GB.
- GPUs recomendadas: para BF16, A100 80GB en configuración multi-GPU o H100 80GB; para cuantizaciones 2-bit/4-bit, RTX 4090 (24 GB) puede ser insuficiente para el 2-bit completo, pero GPUs de 32 GB (RTX 5090 o similar) o A6000 48GB son adecuadas.
- Cabe en consumer GPU: el GGUF 2-bit (26,43 GB) no cabe en RTX 4090 de 24 GB sin offloading; requiere GPU de 32 GB o superior.
- Opciones de despliegue: llama.cpp y Ollama para GGUF 2-bit y 4-bit; vLLM y TGI para safetensors BF16; el conversor oficial Basalt v0.7.2 con verificación de integridad de archivos para NVFP4 y MXFP8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Modelo original sin modificar; 88/100 negativas en prompts dañinos de Heretic |
| Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7 (este) | 56.823.261.843 (metadatos Hub) / 35B nominales | no disponible | apache-2.0 | Hugging Face (Tyne-kor) | 7/100 negativas; KL 0,0292/0,0280/0,0269; 32 matrices editadas en 19 capas |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (release anterior) | no disponible | no disponible | apache-2.0 | Hugging Face (Tyne-kor) | 5/100 negativas; KL 0,0619 en primer token; 42 matrices en 23 capas; GGUF 4-bit de 35,18 GB |
| Qwen4-35B-A3B-Heretic-GGUF (release anterior) | no disponible | no disponible | apache-2.0 | Hugging Face (Tyne-kor) | Versión GGUF de la release de diciembre de 2026 |

No se dispone de comparativas con modelos de otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Las mediciones de negativas y KL se realizaron durante la búsqueda sobre el modelo BF16 editado y no se repitieron sobre el checkpoint fusionado; los valores de las releases cuantizadas se reportan en sus respectivas model cards.
- La model card advierte explícitamente que las mejoras en conversaciones largas, código, uso de herramientas y estabilidad de agentes "quedan por establecer mediante uso práctico".
- El modelo está modificado para reducir negativas; esto puede implicar un mayor riesgo de generar contenido dañino o inapropiado en producción, y la responsabilidad de filtrado recae en el despliegue.
- Idiomas soportados limitados a inglés y coreano; no hay soporte declarado de español.
- La licencia apache-2.0 permite uso comercial, pero la modificación de pesos y la reducción de negativas pueden tener implicaciones de responsabilidad que deben evaluarse antes de desplegar en producción.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El checkpoint BF16 ocupa 113,7 GB, lo que limita su despliegue a infraestructura con VRAM elevada; las alternativas cuantizadas reducen el tamaño pero pueden degradar la calidad.
- Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.
- La model card menciona que el modelo base tiene modo thinking, pero no detalla cómo se comporta en esta variante editada.
- El autor de la herramienta Heretic, Philipp Emanuel Weidmann (p-e-w), falleció en noviembre de 2026 según la model card; el mantenimiento futuro de la herramienta no está garantizado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Release anterior NVFP4 Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt sobre compatibilidad con prompts largos: https://github.com/jesdga95/basalt/issues/1540
