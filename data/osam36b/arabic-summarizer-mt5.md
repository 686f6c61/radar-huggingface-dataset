# osam36b/arabic-summarizer-mt5

## Resumen

`arabic-summarizer-mt5` es un modelo de generación de texto especializado en resumen automático de documentos en árabe, desarrollado por el usuario de Hugging Face `osam36b`. Se trata de un fine-tuning de `google/mt5-small` (arquitectura encoder-decoder tipo T5 multilingüe, 300 millones de parámetros) entrenado sobre el corpus AGS-Corpus, un conjunto de 141.467 pares texto/resumen en árabe.

El modelo resuelve la tarea de summarization en árabe mediante la formulación text-to-text característica de mT5, requiriendo la prefijo `summarize: ` en la entrada. Su relevancia es limitada pero clara: ofrece una alternativa ligera y de licencia MIT para pipelines de resumen en árabe que puedan ejecutarse en hardware modesto, aunque con métricas ROUGE bajas (ROUGE-1 de 0,2053) que reflejan un entrenamiento parcial (solo 28.500 textos de entrenamiento, 2 épocas, embeddings y `lm_head` congelados).

El modelo está pensado como punto de partida o baseline reproducible más que como solución de producción, tal y como reconoce el propio autor al indicar que el entrenamiento completo sobre los 141K textos queda como trabajo futuro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5-small) |
| Parámetros totales | 300.176.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó `max_length=96` para la entrada y `max_length=32` para la salida |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente fp32 según el entrenamiento) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5-small de Google: un transformer encoder-decoder con mecanismo de atención completo, vocabulario SentencePiece multilingüe y 300 millones de parámetros totales. El fine-tuning se realizó sobre el corpus AGS-Corpus (141.467 pares texto/resumen en árabe), utilizando 28.500 textos de entrenamiento y 1.500 de evaluación aislados.

Los detalles de entrenamiento publicados indican 2 épocas (7.126 pasos), precisión fp32, optimizador AdamW con `lr=3e-4`, batch efectivo de 8, y congelación de las capas de embedding y `lm_head`. Solo se actualizaron 44,1 millones de parámetros de los 300 millones totales. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa. La formulación de la tarea sigue el esquema text-to-text de T5/mT5 con el prefijo `summarize: ` obligatorio en la entrada.

## Capacidades

- Generación de resúmenes de texto en árabe (tarea principal).
- Formulación text-to-text mediante prefijo `summarize: `.
- Procesamiento de entradas de hasta 96 tokens (longitud usada en entrenamiento) y generación de salidas de hasta 32 tokens.
- Decodificación con búsqueda por haz (`num_beams=2` en el ejemplo de uso).
- Capacidad multilingüe heredada del tokenizador mT5, aunque el fine-tuning está orientado exclusivamente al árabe.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen de titulares y noticias en árabe: el modelo está entrenado sobre AGS-Corpus, de naturaleza periodística, por lo que puede resumir artículos breves en un pipeline de agregación de noticias.
- Preprocesado para sistemas de búsqueda o indexación: generar resúmenes cortos de documentos árabes para alimentar índices o metadatos.
- Clasificación y etiquetado asistido: usar el resumen como entrada condensada para un clasificador posterior en flujos de moderación o categorización.
- Generación de descripciones breves en aplicaciones de accesibilidad: producir resúmenes de 32 tokens para lectores de pantalla o vistas previas.
- Baseline de investigación en NLP árabe: servir como punto de comparación reproducible para experimentos de summarization con modelos más grandes.
- Prototipado en hardware limitado: al ser un modelo de 300M con licencia MIT, puede desplegarse en CPU o GPU de gama baja para validar ideas antes de escalar a modelos mayores.
- Fine-tuning adicional: punto de partida para ajustes sobre dominios específicos (legal, médico) en árabe con presupuesto computacional reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.500 textos no vistos de AGS-Corpus (no verificados):

| Métrica | Valor |
|---|---|
| ROUGE-1 | 0,2053 |
| ROUGE-2 | 0,1016 |
| ROUGE-L | 0,1706 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los pesos (300M × 4 bytes), más overhead de activaciones; en fp16 rondaría 600 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs consumer como GTX 1650, RTX 3050, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y también en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: `transformers` (librería nativa), `text-generation-inference` (compatible con endpoints), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE en árabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `osam36b/arabic-summarizer-mt5` | 300M | ~96 tokens (entrenamiento) | ROUGE-1 0,2053 | MIT | Hugging Face |
| `google/mt5-small` (base sin fine-tuning) | 300M | 512 tokens (configuración mT5) | No disponible | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 580M | 512 tokens | No disponible | Apache 2.0 | Hugging Face |
| `UBC-NLP/AraT5-base` | ~220M | 512 tokens | No disponible | Apache 2.0 | Hugging Face |

No se dispone de métricas ROUGE comparables publicadas para los modelos alternativos en la información proporcionada. La principal ventaja del modelo evaluado es su licencia MIT (frente a Apache 2.0, igualmente permisiva) y su especialización en árabe, aunque con métricas bajas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el corpus AGS-Corpus de naturaleza periodística puede introducir sesgos temáticos y estilísticos.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el autor indica que el comportamiento es más cercano al resumen extractivo (copia de frases) que al abstractivo.
- Limitaciones de contexto e idioma: entrenado con `max_length=96` para entrada y 32 para salida; no está diseñado para documentos largos ni para idiomas distintos del árabe.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero el modelo base mT5 tiene licencia Apache 2.0, compatible.
- Caveats para producción: solo 28.500 textos de entrenamiento de los 141K disponibles, 2 épocas, embeddings y `lm_head` congelados; el propio autor reconoce que el entrenamiento completo queda como trabajo futuro. Las métricas ROUGE son bajas y no verificadas. El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osam36b/arabic-summarizer-mt5
- Modelo base: https://huggingface.co/google/mt5-small
- Dataset AGS-Corpus: https://huggingface.co/datasets/FahdSeddik/AGS-Corpus
