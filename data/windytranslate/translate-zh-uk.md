# WindyTranslate/translate-zh-uk

## Resumen

`WindyTranslate/translate-zh-uk` es un modelo de traducción automática neuronal para el par de idiomas chino → ucraniano, publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-zh-uk`, que a su vez deriva de la familia Marian de Helsinki-NLP, una arquitectura encoder-decoder de tipo transformer pensada específicamente para traducción secuencia a secuencia.

El modelo tiene 63.086.664 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o en GPU de gama media. La relevancia de esta ficha es limitada: el propio autor reporta una puntuación de cribado de chrF++ 10,94 y BLEU 0,95 sobre 48 frases de FLORES-200 dev, lo que lo clasifica en la banda "no recomendado" según su propia escala. Es, por tanto, un modelo de interés principalmente documental o experimental, no una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 63.086.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el autor menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | chino (zh) como origen, ucraniano (uk) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, heredada de `Helsinki-NLP/opus-mt-zh-uk`. El autor indica que se aplicó un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100, modificando 253 de los 254 tensores del modelo original, con un delta absoluto máximo de peso de 1,755e-02. La verificación se realizó tensor a tensor contra el original el 2026-07-26.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor advierte explícitamente de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado, lo que sugiere que este fine-tune no ha mejorado necesariamente el rendimiento respecto al modelo base.

## Capacidades

- Traducción de texto de chino a ucraniano en una única dirección.
- Generación de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` de transformers.
- Compatible con el pipeline `translation` de Hugging Face y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del par zh→uk.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica zh→uk en entornos internos: el modelo puede cargarse con transformers y procesar lotes de frases mediante `tok(..., padding=True)` y `model.generate`, aunque la calidad reportada (chrF++ 10,94) limita su uso a borradores que requieran revisión humana.
- Prototipado de pipelines de traducción: sirve como punto de partida para experimentar con fine-tuning adicional sobre OPUS-100 o corpus propios, dado su tamaño reducido (63M parámetros) y su licencia Apache 2.0 permisiva.
- Investigación sobre procedencia y verificación de pesos: el repositorio documenta la comparación tensor a tensor con el modelo original, lo que lo convierte en un caso de estudio sobre trazabilidad de fine-tunes.
- Despliegue en entornos con recursos muy limitados: con 0,3 GB de repositorio y 63M de parámetros, puede ejecutarse en CPU para tareas de traducción por lotes sin requisitos de GPU.
- Evaluación comparativa de modelos Marian: útil como referencia en estudios que comparen fine-tunes de la familia opus-mt sobre pares de idiomas de bajos recursos.
- Integración en aplicaciones de traducción de bajo coste con Windy Traveler: el autor enlaza una interfaz sin código para usar el modelo en el navegador, orientada a usuarios finales que necesiten traducción zh→uk ocasional.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (zh → uk) | 10,94 | 0,95 | No recomendado |

La medición se realizó el 2026-08-04 y el autor la describe como una puntuación de cribado, no como un resultado de publicación. La escala de bandas del autor es: Excelente ≥60, Buena 45–60, Usable 30–45, Limitada 15–30, No recomendado <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (63M parámetros ≈ 250 MB de pesos), y menos de 150 MB en cuantización INT8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060 o incluso en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas, y en CPU sin problemas.
- Opciones de despliegue: transformers (safetensors), y según el autor existen builds CTranslate2 INT8 fuera de este repositorio. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento zh→uk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-uk | 63,1M | no disponible | chrF++ 10,94 / BLEU 0,95 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-uk | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos Marian zh→uk | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base `Helsinki-NLP/opus-mt-zh-uk`, del que este fine-tune deriva y cuya licencia Apache 2.0 se mantiene. No se dispone de datos de rendimiento del modelo base en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Una sola dirección de traducción: zh → uk. No soporta el par inverso.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; la banda "no recomendado" (chrF++ <15) indica calidad insuficiente para producción.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Riesgo de alucinación y errores de traducción elevado dado el bajo rendimiento medido; se recomienda revisión humana en cualquier uso real.
- Sesgos conocidos: no documentados, pero heredados del corpus OPUS-100 y del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el autor incluye un aviso de atribución a Helsinki-NLP/opus-mt-zh-uk.
- Los pesos están modificados respecto al original (253 de 254 tensores); la verificación de procedencia es tensor a tensor, no por hash de fichero.
- No se incluyen builds CTranslate2 INT8 en el repositorio, aunque el autor menciona que existen fuera de él.
- Solo 17 descargas y 0 likes en el momento de la ficha, lo que indica adopción muy limitada y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-uk
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-uk
- Página del catálogo del autor: https://windytranslate.com/models/translate-zh-uk
- Interfaz sin código del autor: https://windytraveler.com
