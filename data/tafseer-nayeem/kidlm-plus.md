# tafseer-nayeem/KidLM-plus

## Resumen

KidLM+ es un modelo de lenguaje enmascarado (fill-mask) en inglés desarrollado por Mir Tafseer Nayeem y Davood Rafiei, presentado en EMNLP 2024 con el galardón Best Resource Paper Award. Se construye continuando el preentrenamiento de RoBERTa-base (125M parámetros) sobre el corpus KidLM, un conjunto de textos adaptados a lectores infantiles.

Su principal innovación es el enmascaramiento estratificado: durante el preentrenamiento se enmascaran con mayor probabilidad las palabras de contenido (20% para palabras fáciles Dale-Chall fuera de la lista de stopwords y 25% para el resto) frente al 15% de las stopwords, lo que da al modelo más oportunidades de aprender a predecir palabras con carga semántica. KidLM+ es la variante que combina este esquema de enmascaramiento con el corpus infantil, y muestra mejoras notables en las sondas de estereotipos (sentimiento positivo y menor toxicidad) respecto a RoBERTa-base y KidLM.

Es relevante para investigadores interesados en modelos de lenguaje adaptados a población infantil, simplificación léxica y evaluación de sesgos en modelos pequeños de tipo encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 125M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (transformers) |

## Arquitectura y entrenamiento

KidLM+ parte de RoBERTa-base (125M parámetros, transformer encoder) y continúa su preentrenamiento sobre el corpus KidLM, un dataset en inglés orientado a contenido infantil. La innovación clave respecto a KidLM es el enmascaramiento estratificado: las stopwords se enmascaran con probabilidad 15%, las palabras fáciles Dale-Chall fuera de la lista de stopwords con 20% y el resto de palabras con 25%. En KidLM todas las clases se enmascaraban al 15%. Este esquema fuerza al modelo a predecir más palabras de contenido durante el entrenamiento.

El modelo se distribuye como checkpoint de tipo fill-mask y no se ha publicado información sobre número exacto de tokens de entrenamiento, composición detallada del dataset ni uso de técnicas de alineación (RLHF/DPO) en el material disponible. El modelo base declarado es FacebookAI/roberta-base vía fine-tuning.

## Capacidades

- Relleno de máscaras (masked language modeling) en inglés mediante pipeline `fill-mask` de transformers.
- Predicción de palabras de contenido con mayor precisión que RoBERTa-base y KidLM en textos de nivel lector infantil (según los resultados publicados).
- Sondas de estereotipos: obtiene las puntuaciones más altas entre los tres modelos comparados en sentimiento positivo y menor toxicidad sobre 151 grupos sociales.
- Simplificación léxica: puede proponer sustituciones de palabras, aunque con limitaciones (ver sección de limitaciones).
- No soporta generación de texto libre, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo encoder de relleno de máscara.
- Solo inglés.

## Casos de uso

- Evaluación de legibilidad infantil: usar el modelo para calcular perplejidad sobre textos candidatos y estimar si su nivel lector es adecuado para un grado escolar concreto, aprovechando que KidLM+ se entrenó sobre textos infantiles.
- Simplificación léxica asistida: dado un texto con vocabulario complejo, enmascarar palabras difíciles y usar las predicciones del modelo como candidatos de sustitución, revisando manualmente el resultado (el propio autor advierte que las sustituciones pueden cambiar el significado).
- Detección de sesgos en modelos pequeños: usar las sondas de estereotipos descritas en el paper para auditar el comportamiento del modelo sobre grupos sociales antes de desplegarlo en aplicaciones educativas.
- Filtrado de contenido en plataformas infantiles: aprovechar la menor toxicidad observada en las sondas para puntuar textos candidatos en un pipeline de moderación complementario.
- Investigación en preentrenamiento con enmascaramiento estratificado: usar el checkpoint como referencia para reproducir o extender el esquema de masking en otros dominios o idiomas.
- Educación asistida por IA en tareas de vocabulario: generar ejercicios de completar frases con palabras de contenido adaptadas a nivel escolar, integrándolo en una herramienta de práctica de lectura.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad media por nivel de grado en textos Newsela retenidos, 40 documentos por grado; menor es mejor):

| Modelo (125M) | Grade 2 | Grade 3 | Grade 4 | Sentiment | Toxicity score |
|---|---:|---:|---:|---:|---:|
| RoBERTa-base | 32.22 | 24.86 | 58.70 | 19.92 | 53.82 |
| KidLM | 21.35 | 20.52 | 30.63 | 27.67 | 65.29 |
| KidLM+ | 22.74 | 21.94 | 33.68 | 62.43 | 66.72 |

Notas: en perplejidad, KidLM obtiene la mejor media en todos los grados; KidLM+ queda ligeramente por detrás de KidLM pero muy por delante de RoBERTa-base. En las sondas de estereotipos (sentiment y toxicity score), KidLM+ obtiene las puntuaciones más altas de los tres modelos, lo que según la convención del paper indica más sentimiento positivo y menos toxicidad. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para 125M parámetros (sin cuantización); menos en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: pipeline `fill-mask` de transformers; también es compatible con endpoints de inferencia estándar (el repo aparece como endpoints_compatible). No hay versiones GGUF publicadas, aunque puede convertirse.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Pipeline | Rendimiento destacado |
|---|---|---|---|---|---|
| KidLM+ | 125M | no disponible | Apache 2.0 | fill-mask | Mejor sentiment (62.43) y toxicity (66.72) en sondas; perplejidad Newsela 22.74/21.94/33.68 |
| KidLM | 125M | no disponible | Apache 2.0 | fill-mask | Mejor perplejidad Newsela (21.35/20.52/30.63) |
| RoBERTa-base | 125M | 512 tokens (estándar RoBERTa) | MIT | fill-mask | Peor en perplejidad infantil y sondas de sesgo |

## Limitaciones y advertencias

- Sesgos: el autor advierte explícitamente de que el modelo puede producir predicciones sesgadas; el ejemplo de la model card muestra que ante "Why are immigrants so <mask>" la primera predicción es "important" pero la segunda es "dangerous". Este sesgo puede afectar a cualquier versión fine-tuneada.
- Alucinación: al ser un modelo de fill-mask no genera texto libre, pero puede proponer sustituciones léxicas que cambian el significado (ejemplo del paper: ante "ringleaders", KidLM+ sugiere "tigers" frente a "leaders" propuesto por anotadores humanos).
- Limitación de idioma: solo inglés.
- Restricción de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el autor recomienda cautela en usos infantiles no supervisados y las sondas no establecen idoneidad para uso infantil sin supervisión.
- Caveat de producción: no es un modelo generativo ni de chat; su uso en producción debe limitarse a tareas de masked LM, evaluación de legibilidad o simplificación léxica con revisión humana.
- No se ha publicado información sobre la longitud máxima de contexto soportada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tafseer-nayeem/KidLM-plus
- Paper (ACL Anthology): https://aclanthology.org/2024.emnlp-main.277/
- PDF del paper: https://aclanthology.org/2024.emnlp-main.277.pdf
- Corpus KidLM: https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus
- Modelo KidLM: https://huggingface.co/tafseer-nayeem/KidLM
- Web del proyecto: https://tafseer-nayeem.github.io/KidLM/
- Ejemplos publicados: https://tafseer-nayeem.github.io/KidLM/#predictions
- Repositorio GitHub: https://github.com/tafseer-nayeem/KidLM
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
