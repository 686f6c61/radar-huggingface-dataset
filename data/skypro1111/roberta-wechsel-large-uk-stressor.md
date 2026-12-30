# skypro1111/roberta-wechsel-large-uk-stressor

## Resumen

`roberta-wechsel-large-uk-stressor` (v22) es un modelo de clasificación de tokens especializado en la predicción del acento léxico en ucraniano. Lo desarrolla el usuario de Hugging Face `skypro1111` y parte del modelo base `benjamin/roberta-large-wechsel-ukrainian`, un RoBERTa-large adaptado al ucraniano mediante el método WECHSEL (transferencia de embeddings entre idiomas). Sobre esa base, el autor añadió una cabeza personalizada denominada `VowelStressHead` (`head_dim=384`) para marcar la sílaba tónica a nivel de carácter vocálico.

El modelo resuelve un problema clásico del procesamiento del ucraniano: la desambiguación del acento en homógrafos (por ejemplo, palabras que cambian de significado según la sílaba acentuada) y la acentuación automática de texto plano, algo crítico para síntesis de voz (TTS), para sistemas de lectura asistida y para herramientas de aprendizaje de idiomas. Con 356,7 millones de parámetros, se entrenó sobre un corpus limpio de 1.347.914 frases con 14.031 formas únicas de homógrafos y 42.014 pares entre frases.

Su relevancia actual radica en que actúa como "modelo maestro" (teacher) en un pipeline de destilación: junto a `modern-liberta-large-uk-stressor` forma un ensamble que genera etiquetas suaves para destilar modelos compactos orientados a CPU (`lilstressor-uk` y `lilstressor-uk-discdepth`). Es, por tanto, una pieza de infraestructura para quien necesite acentuación ucraniana de alta precisión en producción sin depender de modelos grandes en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-large (transformer encoder) con cabeza personalizada `VowelStressHead` (`head_dim=384`) |
| Parametros totales | 356.682.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `benjamin/roberta-large-wechsel-ukrainian`, un RoBERTa-large (12 capas, 356,7 M de parámetros) adaptado al ucraniano mediante WECHSEL, una técnica que transfiere los embeddings de un modelo inglés al idioma destino para acelerar el preentrenamiento. Sobre el encoder se añade una cabeza de clasificación a nivel de carácter orientada a las posiciones vocálicas (`VowelStressHead`), de modo que la tarea es de etiquetado de tokens (token classification) para decidir qué vocal lleva el acento.

El entrenamiento se realizó sobre el dataset `skypro1111/uk-stress-dataset`, en su versión limpia `v22_clean`: 1.347.914 frases, 14.031 formas únicas de homógrafos y 42.014 pares entre frases (contexto discursivo). El autor declara ausencia de fugas de datos ("0 витоку") y una proporción de texto en mayúsculas del 6 % (`ALL-CAPS p=0.06`). No se documentan en la información disponible detalles sobre el uso de RLHF, DPO ni sobre la composición exacta del corpus más allá de estas cifras.

## Capacidades

- Predicción del acento léxico en ucraniano a nivel de token, con etiquetado por posición vocálica.
- Desambiguación de homógrafos dependiente del contexto, incluyendo homógrafos frecuentes ("head") y raros ("longtail").
- Resolución de casos que requieren contexto entre frases (pares discursivos), con una precisión declarada del 92,73 % en la métrica `Discourse Cross-Sentence Strict Pair`.
- Manejo de palabras fuera de vocabulario y nombres propios (`OOV & Names Accuracy` del 98,86 %).
- Robustez frente a ruido en el texto de entrada (100 % declarado en el conjunto `robustness_noise`, 237/237).
- Uso como modelo maestro para destilación de modelos más pequeños.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo marca la sílaba tónica de cada palabra antes de pasar el texto a un sintetizador, lo que mejora la prosodia y evita errores de pronunciación en homógrafos.
- Lectura asistida y accesibilidad: inserción automática de marcas de acento en textos para personas con dificultades de lectura o para materiales didácticos de ucraniano como lengua extranjera.
- Desambiguación de homógrafos en motores de búsqueda y recuperación: al conocer el acento correcto según el contexto, se pueden desambiguar consultas y mejorar el ranking en casos como palabras con significado distinto según la sílaba tónica.
- Generación de etiquetas para destilación: el modelo actúa como maestro (peso 0,35 en el ensamble con `modern-liberta-large-uk-stressor`) para producir etiquetas suaves que entrenan modelos compactos de CPU como `lilstressor-uk`.
- Diccionarios y correctores ortográficos: acentuación automática de entradas léxicas y verificación de acentos en corpus anotados.
- Evaluación de calidad de TTS y ASR: comparar la acentuación predicha con la pronunciación real para detectar errores en pipelines de voz.
- Análisis lingüístico y corpus: anotación masiva de acentos en corpus ucranianos para estudios fonológicos o para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el model-index de la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score | 98,44 |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 99,65 |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 99,58 |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 99,38 |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair | 92,73 |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,94 |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 98,86 |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 100,00 |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 82,71 |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 94,00 |
| UNLP 2025 Ukrainian Word Stress | Unambiguous Word Accuracy | 99,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 356,7 M de parámetros, en `bf16` rondaría 0,7 GB de pesos más activaciones, y en `fp32` unos 1,4 GB. El autor indica GPU (`bf16`) como entorno de referencia para este modelo y para el maestro 1.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente en `bf16`.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: el modelo es compatible con `transformers` (librería declarada) y con endpoints de Hugging Face (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor solo publica latencias para los modelos destilados (`lilstressor-uk`: 24,5/12,4 ms en CPU Xeon 1T/4T), no para este maestro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite UKSB | Longtail mF1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `roberta-wechsel-large-uk-stressor` (este) | 356,7 M | no disponible | 98,44 % | 99,58 % | MIT | Hugging Face |
| `modern-liberta-large-uk-stressor` | 410,1 M | no disponible | 98,88 % | 99,27 % | no disponible en la informacion | Hugging Face |
| Ensamble de maestros v22 (0,65 + 0,35) | 766,8 M | no disponible | 99,00 % | 99,27 % | no disponible en la informacion | Hugging Face |
| `lilstressor-uk` | 22,61 M | no disponible | 96,37 % | 97,29 % | no disponible en la informacion | Hugging Face |

El modelo destaca en homógrafos raros (`Longtail`, 99,58 %) y en robustez frente a ruido (100 %), mientras que `modern-liberta-large-uk-stressor` obtiene mejor Composite global y mejor resultado en homógrafos frecuentes y frases cortas. Los modelos destilados sacrifican unos 2 puntos de Composite a cambio de reducir el tamaño en más de un orden de magnitud y ejecutarse en CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al estar entrenado sobre un corpus concreto de ucraniano, puede heredar sesgos de ese dataset.
- Riesgo de alucinación: al ser un modelo de etiquetado (no generativo), el riesgo se traduce en acentos incorrectos, especialmente en homógrafos poco frecuentes o en contextos discursivos largos, donde la métrica `Discourse Cross-Sentence Strict Pair` baja al 92,73 %.
- Limitaciones de idioma: solo ucraniano (`uk`); no se ha evaluado en otros idiomas.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; conviene verificar en la configuración del modelo antes de usarlo con textos largos.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, el modelo base `benjamin/roberta-large-wechsel-ukrainian` tiene su propia licencia que conviene revisar.
- Caveats para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente. El autor recomienda para producción el modelo destilado `lilstressor-uk` en lugar de este maestro, por velocidad y despliegue en CPU.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia alternativos a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Modelo base: https://huggingface.co/benjamin/roberta-large-wechsel-ukrainian
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Maestro 1 (ensamble): https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Modelo destilado principal: https://huggingface.co/skypro1111/lilstressor-uk
- Modelo destilado de investigación: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Repositorio GitHub de `lilstressor-uk`: https://github.com/skypro1111/lilstressor-uk
- Repositorio GitHub de `lilstressor-uk-discdepth`: https://github.com/skypro1111/lilstressor-uk-discdepth
- Demo en Hugging Face Space: https://huggingface.co/spaces/skypro1111/lilstressor-uk
