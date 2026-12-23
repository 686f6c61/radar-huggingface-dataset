# WindyTranslate/translate-kg-sv

## Resumen

`translate-kg-sv` es un modelo de traducción automática neuronal del par kongoleño (kg) a sueco (sv), publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Está construido sobre la arquitectura Marian de Helsinki-NLP, concretamente derivado de `Helsinki-NLP/opus-mt-kg-sv`, y se distribuye en formato transformers con pesos safetensors.

Técnicamente es un modelo seq2seq de 69,3 millones de parámetros (repo de 0,3 GB) que ha recibido un ajuste fino mediante LoRA fusionado en los pesos base: 36 de los 254 tensores fueron modificados, con una delta máxima absoluta de 6,768e-05. El modelo resuelve un caso de traducción de bajos recursos (kongo a sueco), un par poco cubierto por los sistemas comerciales.

Su relevancia es limitada: la evaluación publicada por el autor sobre FLORES-200 dev (48 frases) arroja chrF++ de 20,50 y BLEU de 1,73, lo que sitúa al modelo en la banda "Limited" de la propia escala del autor. Es un artefacto útil como referencia de procedencia y para experimentación, no como traductor de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 69.311.406 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; el autor indica que CTranslate2 INT8 no está incluido) |
| Idiomas soportados | kongo (kg) como origen, sueco (sv) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder para traducción automática, heredado de `Helsinki-NLP/opus-mt-kg-sv`. Sobre esos pesos base, Windstorm Labs aplicó un ajuste fino LoRA con datos de corpus paralelo, fusionado posteriormente en los pesos originales mediante el método que denominan `windy-hallmark`. La verificación tensor a tensor frente al original upstream (fecha 2026-07-26) confirma que 36 de 254 tensores difieren, con una delta máxima absoluta de 6,768e-05.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus paralelo utilizado en el ajuste ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio pipeline de fusión LoRA.

## Capacidades

- Traducción de texto de kongo (kg) a sueco (sv) en una única dirección.
- Generación seq2seq estándar mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes con padding mediante el tokenizador de transformers.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multimodales (visión, audio) ni multilingües más allá del par kg-sv.

## Casos de uso

- Traducción de documentación humanitaria y administrativa: el par kongo-sueco aparece en contextos de migración y servicios públicos en Suecia; el modelo puede servir como primera pasada para textos breves, siempre con revisión humana dada la calidad limitada.
- Prototipado de pipelines de traducción de bajos recursos: útil para validar infraestructura (tokenización, batching, despliegue en transformers) antes de sustituir por un modelo de mayor calidad.
- Investigación sobre ajuste fino LoRA en modelos Marian: el repositorio documenta de forma verificable la delta de pesos, lo que lo convierte en un caso de estudio reproducible de fusión de adaptadores.
- Evaluación comparativa de procedencia de pesos: el método de verificación tensor a tensor frente al upstream es replicable para auditar otros modelos derivados.
- Traducción de contenido de bajo riesgo (etiquetas, títulos, metadatos) donde un chrF++ de 20,50 es aceptable y no se requiere precisión fina.
- Generación de corpus sintéticos preliminares para entrenar o evaluar modelos mayores en el par kg-sv, filtrando después por calidad.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (kongo → sueco) | 20,50 | 1,73 | Limited |

Medición del 2026-08-04. El autor advierte que es una puntuación de cribado, no un resultado de publicación. Escala de bandas del autor (chrF++): Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo es ejecutable en CPU con latencias aceptables para textos cortos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: transformers (soporte nativo documentado); el autor indica que las builds CTranslate2 INT8 no están incluidas en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-kg-sv | 69,3 M | no disponible | chrF++ 20,50 / BLEU 1,73 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-kg-sv | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos Marian opus-mt para pares de bajos recursos | rango típico de decenas de millones | no disponible | no disponible | apache-2.0 en su mayoría | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la única referencia cuantitativa es la del modelo evaluado.

## Limitaciones y advertencias

- Una sola dirección de traducción: kg → sv. No traduce sv → kg ni otros pares.
- Calidad limitada: chrF++ de 20,50 y BLEU de 1,73 sobre 48 frases de FLORES-200 dev, en banda "Limited" según la propia escala del autor.
- La evaluación es una puntuación de cribado de 48 frases, no un resultado de publicación; no debe extrapolarse a dominios concretos.
- La verificación de pesos demuestra procedencia (diferencia frente al original), no calidad.
- El autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.
- Riesgo de alucinación y de traducciones incorrectas en textos largos o de dominio especializado; se recomienda revisión humana en cualquier uso con consecuencias.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un corpus paralelo de bajos recursos, es esperable un sesgo hacia el dominio del corpus de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución; el autor incluye el aviso de atribución a Helsinki-NLP/opus-mt-kg-sv.
- No se incluyen builds cuantizadas (CTranslate2 INT8) en el repositorio, lo que obliga a cuantizar por cuenta propia si se necesita.
- El repositorio tiene 23 descargas y 0 likes en el momento de la consulta, lo que indica adopción mínima y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-kg-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kg-sv
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-kg-sv
- Aplicación web del autor: https://windytraveler.com
