# WindyTranslate/translate-kab-en

## Resumen

`translate-kab-en` es un modelo de traducción automática neuronal para el par de idiomas cabileño (kab) → inglés (en), publicado por WindyTranslate (Windstorm Labs) como parte de su catálogo abierto de modelos. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-kab-en` de la familia Marian, con arquitectura transformer encoder-decoder y 56,1 millones de parámetros totales, lo que lo sitúa en la gama ligera de modelos de traducción.

El modelo se distribuye en formato safetensors y es cargable directamente con la librería `transformers` mediante `AutoModelForSeq2SeqLM`. Su relevancia es limitada: la propia model card reporta una puntuación de cribado de chrF++ de 11,53 y BLEU de 0,13 sobre FLORES-200 dev (48 frases), lo que la clasifica en la banda "Not recommended" según la escala del autor. Es, por tanto, un modelo de interés principalmente para experimentación con lenguas de bajos recursos y para trazabilidad de derivados, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 56.101.143 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el repositorio (la model card menciona builds CTranslate2 INT8 externos, no presentes) |
| Idiomas soportados | Cabileño (kab) como origen, inglés (en) como destino; metadatos de idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build único de transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-kab-en`: un transformer encoder-decoder estándar para traducción secuencia a secuencia, con 56,1 millones de parámetros. WindyTranslate aplicó un fine-tune completo denominado `deep-finetune` sobre datos del corpus paralelo OPUS-100. Según la model card, se modificaron 253 de los 254 tensores del modelo original, con una delta absoluta máxima de peso de 1,438e-02, verificada tensor a tensor contra el original el 26 de julio de 2026.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de optimización adicionales como RLHF o DPO. Tampoco se describen innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.). La model card subraya que la verificación de pesos es una afirmación sobre procedencia, no sobre calidad, y advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.

## Capacidades

- Traducción automática en una única dirección: cabileño (kab) → inglés (en).
- Generación de texto secuencia a secuencia mediante `transformers` (`AutoModelForSeq2SeqLM`).
- Procesamiento por lotes con tokenizador propio (`padding=True` en el ejemplo de la model card).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par kab-en; no se documentan otros idiomas.

## Casos de uso

- Traducción exploratoria de textos cabileños a inglés en entornos de investigación sobre lenguas de bajos recursos: el modelo permite obtener una primera aproximación traducible con muy pocos recursos de cómputo (56 M de parámetros), aunque la calidad reportada es baja y requiere revisión humana.
- Generación de datos sintéticos para aumento de corpus: pese a su baja puntuación, puede usarse para producir borradores en inglés que después se filtran o corrigen, siempre que se valide la calidad por muestra.
- Línea base (baseline) en experimentos de fine-tuning: al ser un derivado documentado de `opus-mt-kab-en` con verificación tensor a tensor, sirve como punto de comparación reproducible en estudios sobre el efecto del fine-tuning en lenguas de bajos recursos.
- Evaluación de pipelines de traducción: su tamaño reducido (repositorio de 0,2 GB) permite integrarlo en pruebas de CI para validar la carga del modelo, el tokenizador y el flujo de inferencia sin coste significativo.
- Despliegue en dispositivos con recursos muy limitados: los 56 M de parámetros permiten ejecución en CPU o GPU de gama baja, útil para demos o prototipos offline.
- Integración en aplicaciones educativas o de divulgación sobre el cabileño: puede mostrar traducciones aproximadas con la advertencia explícita de que la calidad es de cribado y no apta para publicación.
- Traducción asistida con revisión humana obligatoria: en flujos donde un traductor profesional edita la salida, el modelo puede servir como borrador inicial, aunque la banda "Not recommended" aconseja no usarlo como única fuente.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (kabileño → inglés) | 11,53 | 0,13 | Not recommended |

La puntuación se midió el 4 de agosto de 2026 y la model card la describe como una puntuación de cribado, no un resultado de publicación. La escala de bandas del autor es: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (56 M de parámetros, ~224 MB en fp32; ~112 MB en fp16). El repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~0,5 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: `transformers` (soporte nativo, según la model card); los builds CTranslate2 INT8 no están incluidos en el repositorio, aunque la model card los menciona como existentes fuera de él. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-kab-en | 56,1 M | No disponible | chrF++ 11,53 / BLEU 0,13 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, 27 descargas |
| Helsinki-NLP/opus-mt-kab-en (modelo base) | ~56 M (familia Marian) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de traducción kab-en | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han identificado en la información proporcionada otras alternativas comparables para el par kab-en.

## Limitaciones y advertencias

- Calidad muy baja reportada por el propio autor: chrF++ 11,53 y BLEU 0,13 en FLORES-200 dev, banda "Not recommended" (<15 chrF++). No apto para producción sin revisión humana intensiva.
- Evaluación de cribado de solo 48 frases, no un resultado de publicación; la varianza estadística es alta.
- Dirección única: solo kab → en. No traduce en sentido inverso ni otros pares.
- Sesgos conocidos: no documentados en la información disponible; al derivar de OPUS-100, hereda los sesgos de ese corpus.
- Riesgo de alucinación y de traducciones incorrectas: elevado dado el bajo rendimiento medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribución a `Helsinki-NLP/opus-mt-kab-en` es obligatoria según la model card.
- Caveat de procedencia: los pesos están modificados respecto al original (253 de 254 tensores); la verificación es de procedencia, no de calidad.
- La model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Idiomas y longitud de contexto no disponibles en los metadatos; no se puede asumir un límite de contexto concreto sin consultar la arquitectura Marian subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-kab-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kab-en
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-kab-en
- Aplicación web del autor: https://windytraveler.com
