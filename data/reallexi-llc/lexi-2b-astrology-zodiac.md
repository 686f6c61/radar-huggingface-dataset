# Reallexi-llc/Lexi-2B-Astrology-Zodiac

## Resumen

Lexi-2B-Astrology-Zodiac es un modelo de lenguaje pequeno (SLM) de 2,25 mil millones de parametros publicado por Reallexi LLC, desarrollador del ecosistema Reallexi AI Model Builder (plataforma de entrenamiento local-first). Se trata de un ajuste fino (fine-tune) del modelo base `Reallexi-llc/lexi-2-249b-base`, al que se le ha aplicado un adaptador LoRA fusionado en los pesos finales, de modo que no requiere PEFT en tiempo de ejecucion. La especializacion del modelo es el dominio astrologico: sus ejemplos de entrenamiento se centran en cartas natales, periodos dasha y calculos de signos zodiacales, con el identificador de dominio `Astrology_Training_Datasets`.

La relevancia del modelo radica en su enfoque: un modelo estatico y compacto, disponible en formato transformers con pesos safetensors, para producir respuestas estructurales (JSON con longitudes planetarias, ascendentes, nakshatras y padas). El propietario lo publica como ejemplo de lo que su plataforma de constructor de modelos puede entrenar con conjuntos de datos propios. Su limite principal es una ventana de contexto de solo 1.024 tokens y una licencia "other" que hereda los terminos del modelo base y del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen2) |
| Parametros totales | 2.245.681.664 (aprox. 2,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | FP16 / BF16 (4,20 GB), 8-bit Q8_0 (2,10 GB), 4-bit Q4_K_M (1,15 GB) |
| Idiomas soportados | no disponible |
| Licencia | other ("inherits-base-model-and-dataset-terms"; hereda terminos del modelo base y del dataset) |
| Formato de pesos | safetensors (tamano del repo en el Hub: 4,5 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia qwen2 (segun los tags del repo) y hereda del checkpoint base `Reallexi-llc/lexi-2-249b-base`, un modelo de 2,249 B declarado por el autor. El ajuste fino se realizo mediante un adaptador LoRA con rango 16 y alpha 32, aplicado con la estrategia "slm" y etiquetado como "Auto LoRA". El adaptador se fusiona con los pesos base antes de publicar, por lo que la inferencia solo necesita cargar un checkpoint unico.

El entrenamiento utilizo el dataset `Astrology_Training_Datasets` (subido a la plataforma del autor), con 188.750 muestras procesadas, 3.300 pasos y 2 epocas. Segun la model card, el entrenamiento se detuvo en la fase 67 de 628, lo que indica que el ajuste no cubrio el ciclo completo definido en la plataforma. No se indican datos sobre numero total de tokens, composicion del dataset, ni sobre procesos de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto en el dominio astrologico: cartas natales, ascendentes, nakshatras, padas y periodos dasha.
- Produccion de salidas estructuradas del tipo JSON con campos astronomicos (longitud en grados, rashi, nakshatra, planeta).
- Conversacion de un turno o multi-turno de alcance corto (contexto maximo de 1.024 tokens).
- Ajuste fino orientado a sintesis y analisis astrologico, segun los ejemplos "before / after" de la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues no disponibles.

## Casos de uso

- Generacion de informes astrologicos estructurados: el modelo puede emitir JSON con la longitud del ascendente, rashi y nakshatra a partir de datos de nacimiento, util para sistemas de inventario o creacion de contenido en plataformas de astrologia.
- Calculo de periodos dasha en flujos de procesamiento batch: se pueden alimentar datos de nacimiento y obtener las fases dasha en formatos reutilizables para paneles o APIs.
- Asistente de contenido para aplicaciones de astrologia: respuestas en texto con lenguaje especializado en zodiaco, utiles para chatbots tematicos con sesiones cortas.
- Demo publica o prueba de concepto de un pipeline de generacion de texto especializado en 2B, mostrando como Reallexi AI Model Builder produce un modelo estatico fusionado sin PEFT.
- Evaluacion de modelos pequenos en dominios estrechos: sirve como referencia de lo que un modelo 2,25 B puede memorizar del dataset astrologico, para comparar frente a modelos generalistas.
- Prototipado offline: dado su tamano reducido (1,15 GB en Q4_K_M), puede ejecutarse en equipos modestos para experimentar con prompts astrologicos antes de integrar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye ejemplos de "before / after" con prompts sinteticos del dataset (`syn_0006758_dasha_period`, `syn_0006871_dasha_period`, `syn_0006986_dasha_period`), pero el propio autor aclara que esos ejemplos no constituyen un benchmark. No se aportan metricas de MMLU, HumanEval, GSM8K ni de evaluaciones especificas del dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,2 GB en FP16/BF16; ~2,1 GB en Q8_0; ~1,15 GB en Q4_K_M (solo pesos, sin contar contexto ni overhead).
- GPU recomendadas: con 8 GB de VRAM se puede ejecutar en FP16; tarjetas como RTX 3060 8 GB, RTX 3070, RTX 4060 Ti o superiores son suficientes. En cuantizacion Q4_K_M cabe en GPUs con 2-4 GB, como GTX 1650 o laptop GPUs.
- Cabe en consumer GPU: si, en tarjetas de gama media y soluciones integradas en cuantizacion 4-bit.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con OpenAI (tag `endpoints_compatible`). El repo incluye `compare_models.py`, un lanzador local para compara modelos OpenAI-compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lexi-2B-Astrology-Zodiac | 2,25 B | 1.024 | other (hereda del base y del dataset) | Hugging Face (repo propio) |
| Modelo base `Reallexi-llc/lexi-2-249b-base` | 2,249 B | no disponible | terminos propagados al fine-tune | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32 B | Apache 2.0 | Hugging Face /多家 |

No se dispone de comparaciones de rendimiento con modelos similares en la informacion proporcionada. Las alternativas generalistas (por ejemplo, Qwen2.5-1.5B-Instruct) no estan evaluadas contra este modelo en los datos disponibles.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens): no es apta para documentos largos ni conversaciones multi-turno extensas.
- El dominio esta estrechamente acotado a astrologia; fuera de ese dominio su comportamiento no esta documentado y presumiblemente es pobre.
- Sesgos conocidos: no disponibles. Al estar entrenado sobre un dataset sintetico de signos y posiciones planetarias, puede reproducir errores de los datos de entrenamiento.
- Riesgo de alucinacion: alto en el sentido de que puede generar valores numericos o interpretaciones sin base real; los resultados astrologicos y numericos deben validarse contra una fuente calculada, no confiarse al modelo.
- Idiomas soportados no especificados en los metadatos; la model card y los ejemplos estan en ingles.
- Restricciones de licencia: la licencia "other" con la condicion "inherits-base-model-and-dataset-terms" implica que el uso comercial y la redistribucion estan sujetos a los terminos del modelo base y del dataset `Astrology_Training_Datasets`, que no se detallan. Conviene revisarlos antes de desplegar en produccion.
- El entrenamiento se detuvo en la fase 67 de 628 del plan de la plataforma, por lo que el modelo puede estar subentrenado.
- No hay benchmarks publicos, por lo que cualquier decision de adopcion debe basarse en evaluaciones propias sobre el dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reallexi-llc/Lexi-2B-Astrology-Zodiac
- Modelo base: https://huggingface.co/Reallexi-llc/lexi-2-249b-base
- Plataforma del autor: https://llm.reallexi.io
