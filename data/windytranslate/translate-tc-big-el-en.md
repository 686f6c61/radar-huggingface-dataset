# WindyTranslate/translate-tc-big-el-en

## Resumen

`translate-tc-big-el-en` es un modelo de traducción automática neuronal publicado por WindyTranslate (Windstorm Labs) que traduce de griego (`el`) a inglés (`en`). Se trata de un fine-tune completo del modelo Marian `Helsinki-NLP/opus-mt-tc-big-el-en`, entrenado sobre datos del corpus paralelo OPUS-100. Con 236.657.101 parámetros y un repositorio de 1,9 GB en formato safetensors, está pensado para integrarse en pipelines de traducción mediante la librería `transformers`.

El modelo es relevante por su licencia permisiva CC-BY 4.0, que facilita el uso comercial con atribución, y por su formato estándar seq2seq directamente cargable con `AutoModelForSeq2SeqLM`. No obstante, el repositorio tiene un historial delicado: el 25 de diciembre de 2026 se corrigió una tabla de palabras compartida que estaba dañada y producía salidas inutilizables, por lo que las copias anteriores deben descargarse de nuevo.

La evaluación publicada por el autor es una puntuación de cribado sobre 48 frases de FLORES-200 dev (chrF++ 62,68; BLEU 37,18), no un resultado de publicación. El modelo solo cubre la dirección griego a inglés y no incluye builds alternativos como CTranslate2 INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 236.657.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el autor menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | griego (`el`) a ingles (`en`), direccion unica |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder de traducción automática neuronal con atención completa. Los metadatos del Hub confirman 236.657.101 parámetros de pesos completos y un pipeline de `text2text-generation` con etiqueta `translation`.

El entrenamiento consistió en un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100, partiendo de `Helsinki-NLP/opus-mt-tc-big-el-en`. Según la model card, se modificaron 36 de 254 tensores, con una delta máxima absoluta de pesos de 5,051e-05, verificado tensor a tensor contra el original el 25 de diciembre de 2026. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; tampoco se describe ninguna innovación técnica adicional. El autor advierte explícitamente que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.

## Capacidades

- Traducción automática de griego a inglés, dirección única.
- Generación de texto condicionada mediante encoder-decoder seq2seq.
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` de `transformers`, con soporte de batching y padding.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- No se documentan capacidades multilingües más allá del par griego-inglés.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales o guías en griego a inglés dentro de un pipeline de `transformers`, cargando el modelo una vez y procesando lotes con `padding=True`.
- Localización de contenidos web: integrado en un backend que reciba texto en griego y devuelva inglés, aprovechando la licencia CC-BY 4.0 para uso comercial con atribución.
- Procesamiento de corpus académicos: traducción por lotes de artículos o resúmenes en griego para análisis posteriores en inglés, con la advertencia de que la evaluación disponible es de cribado y conviene validar calidad en el dominio concreto.
- Preprocesado para búsqueda y recuperación: normalizar consultas o documentos griegos a inglés antes de indexarlos en un sistema de búsqueda que opere en inglés.
- Atención al cliente multilingüe: traducción de mensajes entrantes en griego a inglés para que un agente o un sistema posterior los procese, siempre que se acepte la dirección única y se revise la calidad.
- Traducción de subtítulos o transcripciones: conversión de transcripciones griegas a inglés en un pipeline de postproducción, con revisión humana dado el carácter de cribado de la evaluación.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (griego → inglés) | 62,68 | 37,18 | Excellent |

La medición se realizó el 25 de diciembre de 2026, tras la reparación de la tabla de palabras. El autor indica que es una puntuación de cribado y no un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 236,6 millones de parámetros en fp32 el modelo ronda 0,95 GB de pesos, más overhead de activaciones y tokenizador.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar el modelo en fp32 o fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o RTX 4090, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: `transformers` (safetensors); el autor menciona que existen builds CTranslate2 INT8 fuera de este repositorio, pero no están incluidas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-tc-big-el-en | 236.657.101 | no disponible | chrF++ 62,68 / BLEU 37,18 (FLORES-200 dev, 48 frases) | cc-by-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-el-en | no disponible en la informacion | no disponible | no disponible | cc-by-4.0 (segun la model card del fine-tune) | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `Helsinki-NLP/opus-mt-tc-big-el-en` es la referencia directa; el fine-tune modifica 36 de 254 tensores con una delta máxima de 5,051e-05, por lo que las diferencias de rendimiento frente al original no están cuantificadas en la información disponible.

## Limitaciones y advertencias

- Dirección única: solo traduce de griego a inglés; no soporta la dirección inversa.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; no debe extrapolarse sin validación en el dominio de uso.
- El repositorio estuvo dañado hasta el 25 de diciembre de 2026 (tabla de palabras compartida corrupta); las copias anteriores producen salidas inutilizables y deben descargarse de nuevo.
- Solo se modifica un subconjunto pequeño de tensores (36 de 254) con deltas mínimas; las mejoras frente al modelo base no están demostradas cuantitativamente.
- El autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning.
- No se documentan sesgos conocidos, riesgos de alucinación ni límites de longitud de contexto en la información disponible.
- Licencia CC-BY 4.0: permite uso comercial con atribución obligatoria a Helsinki-NLP y a WindyTranslate.
- No incluye builds CTranslate2 INT8 en el repositorio; quien necesite ese formato debe buscarlo fuera.
- Uso de etiquetas think: no aplica; la model card no las menciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-el-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Ficha del catálogo Windstorm Labs: https://windytranslate.com/models/translate-tc-big-el-en
- Herramienta sin código Windy Traveler: https://windytraveler.com
