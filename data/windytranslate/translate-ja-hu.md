# WindyTranslate/translate-ja-hu

## Resumen

`translate-ja-hu` es un modelo de traducción automática neuronal (NMT) para el par de idiomas japonés (`ja`) a húngaro (`hu`), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-ja-hu`. Se trata de un fine-tune por LoRA fusionado sobre el modelo base `Helsinki-NLP/opus-mt-ja-hu` de la familia OPUS-MT, de arquitectura Marian (transformer encoder-decoder de tipo seq2seq), con 77.381.922 parámetros totales y un tamaño de repositorio de 0,3 GB en formato safetensors.

El modelo resuelve una dirección de traducción muy concreta y de recursos limitados: japonés a húngaro, un par con escasa disponibilidad de corpus paralelos de calidad. Su relevancia es acotada pero práctica: ofrece un artefacto ligero, cargable directamente con `transformers` (`AutoModelForSeq2SeqLM`), con licencia Apache 2.0 y trazabilidad explícita del proceso de fine-tuning (36 de 254 tensores modificados, delta máximo absoluto de 6,706e-05).

Ahora bien, la evaluación publicada por el propio autor es una puntuación de cribado sobre 48 frases de FLORES-200 dev, con chrF++ de 25,68 y BLEU de 8,75, lo que sitúa el modelo en la banda "Limited" de su propia escala. Las expectativas de calidad deben ajustarse a ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.381.922 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (la model card indica que los builds CTranslate2 INT8 no se incluyen) |
| Idiomas soportados | Japonés (origen) y húngaro (destino); dirección única `ja` → `hu` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build único de `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian del base `Helsinki-NLP/opus-mt-ja-hu`: un transformer encoder-decoder con tokenizador SentencePiece de vocabulario compartido, diseñado específicamente para traducción automática. Los 77,4 millones de parámetros lo sitúan en la gama ligera de la familia OPUS-MT, pensada para despliegue en CPU o GPU de gama baja.

Sobre el base se aplicó un fine-tune con LoRA entrenado con datos de corpus paralelo y posteriormente fusionado en los pesos originales, mediante un método denominado `windy-hallmark`. La model card documenta que se modificaron 36 de los 254 tensores y que el delta máximo absoluto de peso fue de 6,706e-05, verificado tensor a tensor contra el original el 2026-07-26. Conviene subrayar que esa verificación es una afirmación de procedencia (que los pesos difieren del upstream), no una garantía de mejora de calidad. No se detallan el número de tokens de entrenamiento, la composición del corpus paralelo, ni si hubo etapas de RLHF o DPO; ninguno de esos datos está disponible.

## Capacidades

- Traducción automática de japonés a húngaro, en dirección única.
- Generación de texto condicionada a la entrada (`text2text-generation`) mediante `generate()` de `transformers`.
- Procesamiento por lotes con padding (`tok([...], return_tensors="pt", padding=True)`), apto para traducción de múltiples segmentos en una sola pasada.
- Compatible con los endpoints de inferencia del Hub (`endpoints_compatible`).
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, visión ni audio.
- No hay soporte multilingüe más allá del par `ja` → `hu`.

## Casos de uso

- Traducción de documentación técnica japonesa a húngaro: el modelo puede integrarse en un pipeline de preprocesado que segmente documentos en frases y las pase por lotes al modelo; su tamaño de 77 millones de parámetros permite ejecutarlo en CPU para volúmenes moderados.
- Localización de fichas de producto o catálogos de comercio electrónico: para tiendas que operan en Japón y Hungría, el modelo sirve como primera pasada de traducción de descripciones cortas, con revisión humana posterior dado el nivel de calidad "Limited".
- Subtitulado y traducción de contenido audiovisual: al ser un modelo seq2seq ligero, encaja en pipelines que traducen segmentos cortos de subtítulos (una o dos frases por segmento), donde la ventana de contexto reducida no es un cuello de botella.
- Traducción de correos y comunicaciones de soporte: integrado detrás de un servicio HTTP con `transformers` o CTranslate2 (fuera de este repo), puede traducir mensajes entrantes de clientes japoneses para agentes húngaros.
- Generación de corpus paralelos sintéticos para entrenar modelos mayores: el modelo puede usarse para etiquetar datos `ja` → `hu` a gran escala, aceptando el ruido de una calidad limitada a cambio de cobertura.
- Investigación en pares de bajos recursos: como punto de partida reproducible y con licencia permisiva para experimentos de fine-tuning adicional, comparación de técnicas de adaptación (LoRA, adapters) o evaluación de métricas en un par poco estudiado.
- Evaluación comparativa de builds: útil como referencia para medir el efecto de cuantizaciones (INT8 con CTranslate2, aunque no se distribuyan en este repositorio) sobre chrF++ y BLEU en un par de bajos recursos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (japonés → húngaro) | 25,68 | 8,75 | Limited |

Datos medidos el 2026-08-04 por el autor. La propia model card advierte de que es una puntuación de cribado, no un resultado publicable. La escala de bandas del autor es: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos (77,4 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en cualquier GPU moderna.
- En fp16/bf16: alrededor de 0,15 GB de pesos, holgadamente por debajo de 1 GB.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- GPU de centro de datos (A100, H100) innecesarias para este tamaño; el modelo no aprovecharía su capacidad.
- Opciones de despliegue: `transformers` (build incluido en el repositorio), y potencialmente CTranslate2, ONNX Runtime o servidores tipo TGI/vLLM si se generan los builds correspondientes, aunque la model card indica que los builds CTranslate2 INT8 no se incluyen.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (77 M de parámetros), se espera inferencia en decenas de milisegundos por frase en GPU consumer y en el orden de cientos de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ja-hu | 77,4 M | No disponible | chrF++ 25,68 / BLEU 8,75 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-ja-hu | No disponible en esta ficha | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos OPUS-MT para pares con japonés | No disponible | No disponible | No disponible | Apache 2.0 (según modelo) | Hugging Face |

La comparación más directa es con el propio modelo base `Helsinki-NLP/opus-mt-ja-hu`, del que este repositorio deriva. La model card no publica métricas del base en el mismo conjunto de evaluación, por lo que no es posible cuantificar la mejora atribuible al fine-tune LoRA. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de japonés a húngaro; no soporta la dirección inversa ni otros pares.
- Calidad limitada: chrF++ de 25,68 y BLEU de 8,75 en FLORES-200 dev (48 frases), dentro de la banda "Limited" de la escala del autor. No es apta para publicación sin revisión humana.
- Evaluación de cribado: 48 frases es una muestra muy pequeña; los números tienen alta varianza y no deben tratarse como resultados de referencia.
- La verificación de pesos documentada (36 de 254 tensores modificados, delta máximo 6,706e-05) acredita procedencia, no calidad; deltas tan pequeños pueden tener efecto marginal o nulo en la salida.
- Sin datos de sesgos, composición del corpus de entrenamiento ni cobertura dialectal; el riesgo de alucinación en traducción se manifiesta como omisiones, repeticiones o traducciones literales incorrectas, especialmente en frases largas o con terminología especializada.
- Longitud de contexto no documentada: no se especifica el límite de tokens de entrada, lo que dificulta dimensionar el pipeline para documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución a Helsinki-NLP que la licencia requiere. Debe conservarse esa atribución en redistribuciones.
- Los builds CTranslate2 INT8 no están incluidos en el repositorio; quien necesite cuantización deberá generarlos por su cuenta.
- El modelo se publica con 33 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ja-hu
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-hu
- Catálogo del autor: https://windytranslate.com/models/translate-ja-hu
- Aplicación web del autor: https://windytraveler.com
