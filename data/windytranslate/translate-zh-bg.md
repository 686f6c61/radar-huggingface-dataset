# WindyTranslate/translate-zh-bg

## Resumen

WindyTranslate/translate-zh-bg es un modelo de traducción automática neuronal para la dirección chino a búlgaro, publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un fine-tune completo del modelo Helsinki-NLP/opus-mt-zh-bg, basado en la arquitectura Marian de tipo encoder-decoder para seq2seq, con 77,48 millones de parámetros y un tamaño de repositorio de 0,3 GB.

El modelo resuelve la tarea concreta de traducir texto en chino (`zh`) a búlgaro (`bg`), un par lingüístico de bajos recursos dentro de las traducciones europeas. Su relevancia radica en que ofrece una alternativa con licencia Apache 2.0, pesos en formato safetensors y compatibilidad directa con la librería `transformers`, lo que facilita su despliegue en pipelines de traducción sin necesidad de entrenamiento propio.

Al ser un fine-tune del modelo original de Helsinki-NLP, hereda la arquitectura y el vocabulario del modelo base, pero incorpora pesos modificados mediante un ajuste fino completo sobre datos del corpus paralelo OPUS-100. No es un modelo multilingüe generalista: está especializado en una única dirección de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | 77.484.009 (aproximadamente 77,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio; se menciona CTranslate2 INT8 como build no incluido) |
| Idiomas soportados | chino (`zh`) como origen y bulgaro (`bg`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal, con 77,48 millones de parámetros en total. Es la misma arquitectura del modelo base Helsinki-NLP/opus-mt-zh-bg, del que deriva.

El entrenamiento consistió en un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100. Según la model card, se modificaron 253 de los 254 tensores del modelo, con un delta absoluto máximo de peso de 1,464e-02, verificado tensor a tensor contra el original el 26 de julio de 2026. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Traducción automática de texto de chino a búlgaro, en una única dirección.
- Generación de texto seq2seq mediante la clase `AutoModelForSeq2SeqLM` de `transformers`.
- Procesamiento por lotes (`batch`) con tokenización y padding, según el ejemplo de la model card.
- Compatible con el pipeline `translation` de Hugging Face y con endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del par chino-búlgaro.

## Casos de uso

- Traducción de documentación técnica de proveedores chinos al búlgaro: el modelo puede procesar lotes de párrafos en un pipeline de preprocesado y traducción, aprovechando su formato safetensors y carga directa con `transformers` para integrarse en un flujo automatizado.
- Localización de contenidos web o de comercio electrónico para el mercado búlgaro: se usaría como paso de traducción en un pipeline de publicación, traduciendo fichas de producto o descripciones generadas en chino antes de su revisión humana.
- Traducción de comunicaciones de atención al cliente: el modelo puede traducir mensajes entrantes en chino a búlgaro para que un agente búlgaro los entienda, aunque requiere revisión por la calidad limitada del par.
- Procesamiento de corpus paralelos para investigación en lingüística computacional: útil para generar traducciones preliminares sobre las que medir o comparar métricas (chrF++, BLEU) en experimentos de evaluación de sistemas de MT.
- Traducción de subtítulos o transcripciones breves: al ser un modelo pequeño (77,5 M de parámetros), puede desplegarse en entornos con recursos limitados para traducir fragmentos cortos en tiempo casi real.
- Integración en aplicaciones de escritorio o móviles con inferencia local: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja, sirviendo como motor de traducción offline para usuarios que necesiten convertir texto chino a búlgaro sin conexión.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (chino → búlgaro) | 34,42 | 10,74 | Usable |

La evaluación se midió el 4 de agosto de 2026 y, según la model card, es una puntuación de cribado (screening), no un resultado de publicación. La banda "Usable" corresponde a un chrF++ entre 30 y 45 según la escala declarada por el autor (Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 77,5 M de parámetros en precisión FP32, los pesos ocupan aproximadamente 310 MB; en FP16 unos 155 MB. Con overhead de activaciones y tokenización, el consumo real es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer como GTX 1050, RTX 2060 o superiores, y también en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna y en muchas integradas.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForSeq2SeqLM`), pipeline `translation` de Hugging Face, endpoints compatibles; la model card menciona que existen builds en CTranslate2 INT8 para este par, aunque no están incluidos en el repositorio. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-bg | 77,5 M | no disponible | 34,42 | Apache 2.0 | Hugging Face (26 descargas) |
| Helsinki-NLP/opus-mt-zh-bg (modelo base) | 77,5 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT zh-bg | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es un fine-tune del modelo base Helsinki-NLP/opus-mt-zh-bg, por lo que comparte arquitectura, tamaño y licencia con él; la diferencia está en los pesos ajustados. No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar directamente. No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Una única dirección de traducción: solo chino a búlgaro; no soporta la dirección inversa ni otros pares.
- La evaluación es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicación; la calidad real en producción puede diferir.
- chrF++ de 34,42 y BLEU de 10,74 se sitúan en la banda "Usable", lo que implica calidad moderada y necesidad de revisión humana en usos sensibles.
- La model card advierte de que la calidad no es monotónica con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente, pero es un riesgo inherente a los modelos de traducción neuronal en pares de bajos recursos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige atribución al modelo original Helsinki-NLP/opus-mt-zh-bg, según indica la model card.
- Los builds en CTranslate2 INT8 no están incluidos en el repositorio; quien necesite cuantización deberá generarlos por su cuenta.
- El modelo tiene un número muy bajo de descargas (26) y ningún like, lo que sugiere poca validación por parte de la comunidad.
- No se especifican la longitud de contexto ni los límites de tokens de entrada/salida, lo que dificulta planificar el truncado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-bg
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-bg
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-zh-bg
- Aplicación web del autor: https://windytraveler.com
