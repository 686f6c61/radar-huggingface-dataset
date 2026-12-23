# WindyTranslate/translate-ko-hu

## Resumen

`translate-ko-hu` es un modelo de traducción automática neuronal para el par de idiomas coreano (ko) a húngaro (hu), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-ko-hu`. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-ko-hu` de la familia OPUS-MT, que a su vez deriva de la arquitectura Marian (transformer encoder-decoder) entrenada originalmente sobre corpus paralelos OPUS.

El modelo tiene 77,48 millones de parámetros, un tamaño típico de la familia Marian base, y está orientado a una única dirección de traducción. Su relevancia es limitada pero concreta: cubre un par lingüístico poco representado (coreano-húngaro) con una licencia permisiva Apache 2.0 y un formato directamente cargable en `transformers`. El autor declara un fine-tune completo sobre datos de OPUS-100, con 253 de 254 tensores modificados respecto al original.

La evaluación publicada es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicación, lo que debe tenerse en cuenta al valorar su calidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 (~77,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el autor menciona builds CTranslate2 INT8 externos no incluidos |
| Idiomas soportados | coreano (origen) y húngaro (destino); direccion unica ko→hu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build unico de transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-ko-hu`. El fine-tune realizado por Windstorm Labs se describe como `deep-finetune` sobre datos del corpus paralelo OPUS-100, con 253 de los 254 tensores modificados y una delta máxima absoluta de pesos de 1,729e-02. La verificación se hizo tensor a tensor contra el original upstream el 2026-07-26.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal. El autor indica explícitamente que no entrenó el modelo original y que la atribución a Helsinki-NLP es obligatoria por la licencia.

## Capacidades

- Traducción automática de texto de coreano a húngaro, en una única dirección.
- Generación de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` de `transformers`.
- Procesamiento por lotes (batch) con padding, tal como muestra el ejemplo de la model card.
- Compatible con el pipeline `translation` de Hugging Face y con endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: limitadas al par ko→hu; no se declaran otros idiomas.

## Casos de uso

- Traducción de documentación técnica coreana a húngaro: el modelo puede procesar lotes de párrafos mediante `generate` con padding y decodificación por lotes, adecuado para pipelines de localización internos donde el par ko-hu no está cubierto por modelos generalistas.
- Subtitulado y localización de contenido audiovisual: traducción de guiones o subtítulos coreanos a húngaro en flujos de postproducción, aprovechando el tamaño reducido del modelo para inferencia en CPU o GPU modesta.
- Atención al cliente multilingüe en húngaro: traducción de consultas o respuestas en coreano a húngaro dentro de un sistema de soporte que ya opere en húngaro, como capa de traducción previa a un clasificador o motor de respuestas.
- Traducción de correos y comunicaciones comerciales: integración en clientes de correo o CRM para traducir mensajes coreanos a húngaro de forma automática, con el modelo cargado en memoria en un servicio ligero.
- Investigación en traducción automática de pares de baja recursos: el modelo sirve como punto de partida o línea base para experimentos sobre ko-hu, dado su tamaño manejable y su licencia permisiva.
- Generación de corpus paralelos sintéticos: uso del modelo para producir traducciones preliminares ko→hu que luego se revisan o se filtran por calidad, aprovechando su bajo coste computacional.
- Despliegue en entornos con recursos limitados: al tener 77,5 M de parámetros, puede ejecutarse en CPU o en GPU consumer para tareas de traducción por lotes sin requisitos de infraestructura elevados.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (coreano → húngaro) | 36,02 | 9,30 | Usable |

Los datos proceden de una evaluación de cribado medida el 2026-08-04, no de un resultado de publicación. Las bandas declaradas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,5 GB en precisión completa (float32) para 77,5 M de parámetros, más overhead de activaciones y tokenizador; en cuantización INT8 (CTranslate2, no incluida en el repo) bajaría a menos de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para cargas por lotes moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (formato safetensors incluido), pipeline `translation` de Hugging Face, endpoints compatibles; el autor menciona builds CTranslate2 INT8 externos no incluidos en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ko→hu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ko-hu | 77,5 M | no disponible | chrF++ 36,02 / BLEU 9,30 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-ko-hu | ~77 M (modelo base) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT ko-* | ~77 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base declarado y a la familia OPUS-MT, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada. El modelo aquí descrito es un fine-tune del base, por lo que su rendimiento debería compararse contra `Helsinki-NLP/opus-mt-ko-hu` con la misma metodología de evaluación, dato que no está disponible.

## Limitaciones y advertencias

- Dirección única: solo traduce de coreano a húngaro; no soporta la dirección inversa ni otros pares.
- La evaluación es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicación; la fiabilidad estadística es limitada.
- El autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Riesgo de alucinación y errores de traducción en dominios especializados no cubiertos por OPUS-100 (términos técnicos, jurídicos, médicos).
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige atribución a Helsinki-NLP/opus-mt-ko-hu y a Windstorm Labs; el autor incluye un aviso de atribución explícito.
- Los pesos están modificados respecto al original; la verificación de procedencia es tensor a tensor, no de hash de fichero.
- No se incluyen builds cuantizados en el repositorio; quien necesite INT8 o CTranslate2 debe generarlos por su cuenta.
- No se declaran idiomas soportados en los metadatos del Hub; la información de idiomas proviene únicamente de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ko-hu
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-hu
- Catálogo de modelos del autor: https://windytranslate.com/models/translate-ko-hu
- Aplicación web del autor: https://windytraveler.com
