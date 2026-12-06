# pandakingpunc/megazeka-sayi-byt5-tr-itn

## Resumen

Megazeka-Sayı es un adaptador LoRA sobre el modelo ByT5-base de Google, desarrollado por el usuario pandakingpunc, especializado en normalización inversa de texto (inverse text normalization, ITN) para turco. Su función concreta es convertir los números escritos con letras que producen los sistemas de reconocimiento automático del habla (ASR) a su representación numérica según las reglas ortográficas de la TDK (Türk Dil Kurumu), preservando intacto el resto del texto. Por ejemplo, transforma "toplam bin iki yüz elli lira elli kuruş" en "toplam 1.250,50 TL".

El problema que aborda es no trivial: en turco muchos numerales coinciden con palabras de uso común ("yedi" es tanto "siete" como "comió"; "altı" es "seis" y también la raíz de "altında", "debajo"; "ona" es "a diez" y "a él/ella"). Un sistema basado en reglas que convierta todo token numérico sin atender al contexto produce errores como "yemeğini 7" en lugar de "yemeğini yedi". El modelo resuelve esto aprendiendo a discriminar por contexto cuándo un token debe convertirse y cuándo no.

Técnicamente es un adaptador PEFT (LoRA con r=32) sobre google/byt5-base, un modelo encoder-decoder byte-level de aproximadamente 300 millones de parámetros. El repositorio pesa 0,2 GB y funciona en local sin conexión una vez descargados los pesos. Está pensado como postprocesador de pipelines ASR en turco, no como modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-base (encoder-decoder byte-level) con adaptador LoRA (r=32) |
| Parametros totales | No disponible (modelo base ByT5-base, ~300 M; el adaptador LoRA anade una fraccion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; cuantizacion del base no especificada) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar google/byt5-base por separado |

## Arquitectura y entrenamiento

El modelo se construye sobre ByT5-base, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite manejar cualquier texto sin vocabulario fijo y resulta adecuado para tareas de normalización a nivel de carácter. Sobre esta base se entrena un adaptador LoRA con rango 32 mediante la librería PEFT, manteniendo congelados los pesos del modelo original.

El entrenamiento se realizó con el dataset propio pandakingpunc/megazeka-sayi-tr-itn-pairs, generado a partir de plantillas y complementado con ejemplos de texto real extraídos de Common Voice Turco (CC0) y con conjuntos escritos manualmente. La model card documenta un proceso iterativo por versiones (v1.0, v2.0, v2.5 y v3.0) en el que los errores de cada versión guiaron la creación de nuevos datos. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; el pipeline declarado es text-generation y el entrenamiento se orienta a una tarea de seq2seq supervisada.

## Capacidades

- Normalización inversa de texto (ITN): convierte numerales escritos con letras a dígitos según las reglas ortográficas turcas.
- Manejo de formatos numéricos turcos: separador de miles con punto, decimales con coma, símbolos de porcentaje (%), moneda (TL), unidades (kg, L) y horas.
- Desambiguación contextual: distingue numerales de palabras homógrafas ("yedi" verbo frente a "siete", "altı" frente a "altında", "ona" frente a "a diez").
- Preservación del texto no numérico: deja intacto el resto de la frase, incluidas fechas y expresiones que no deben convertirse.
- Postprocesamiento de ASR: diseñado para limpiar la salida de sistemas de reconocimiento del habla en turco.
- Funcionamiento offline: una vez descargados los pesos, la inferencia es local.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Postprocesamiento de transcripciones ASR: insertar el modelo al final de un pipeline de reconocimiento del habla en turco para convertir "saat on dört otuzda" en "saat 14.30'da", mejorando la legibilidad de las transcripciones sin alterar el resto del contenido.
- Normalización de actas y notas de reuniones: limpiar automáticamente las cifras dictadas o transcritas en documentos de reuniones, donde aparecen importes, fechas y porcentajes mezclados con lenguaje natural.
- Procesamiento de comandos de voz: convertir la salida de asistentes de voz en turco a texto con cifras correctas antes de pasarlo a un sistema de extracción de entidades.
- Enriquecimiento de datasets: normalizar grandes volúmenes de transcripciones turcas para tareas de NLP posteriores (NER, extracción de importes, análisis financiero) donde los números deben estar en formato canónico.
- Subtitulado y accesibilidad: generar subtítulos con cifras correctas a partir de audio transcrito, respetando las convenciones ortográficas turcas en horas, fechas y cantidades.
- Atención al cliente con transcripción: en sistemas de soporte que registran llamadas, normalizar los importes y referencias numéricas mencionadas por el cliente para su posterior consulta en bases de datos.
- Preprocesamiento en pipelines de voz a texto para dominios financieros o logísticos: convertir cantidades dictadas ("iki buçuk kilogram domates" → "2,5 kg domates") antes de la validación o el registro.

## Benchmarks y rendimiento

La model card reporta resultados propios sobre conjuntos de evaluación específicos de la tarea (exactitud de conversión y tasa de conversión incorrecta). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Conjunto de evaluacion | Copiar entrada | Basado en reglas | v2.5 | v3.0 |
|---|---:|---:|---:|---:|
| Conjunto real 3 (198), nuevo | 63,1 % | 34,3 % | 92,4 % | 95,5 % |
| Conjunto real 2 (150), desarrollo | 64,7 % | 36,7 % | 93,3 % | 96,7 % |
| Conjunto real 1 (279), desarrollo | 59,9 % | 40,9 % | 95,7 % | 96,1 % |
| Conjunto oculto 3 (83) | 32,5 % | 43,4 % | 92,8 % | 97,6 % |
| Conjunto oculto 2 (50) | 42,0 % | 56,0 % | 98,0 % | 98,0 % |
| Test v1.0 (2.000) | — | 59,2 % | 99,1 % | 99,3 % |
| Test v2.5 (5.494) | — | 35,5 % | 97,6 % | 98,9 % |

En los 627 enunciados reales totales, v2.5 acertó 590 y v3.0 acertó 602. La tasa de conversión incorrecta (modificar frases que no debían cambiarse) bajó del 9,2 % al 5,0 % en el conjunto real 3. El autor advierte que algunos conjuntos son de desarrollo y sus resultados pueden estar ligeramente inflados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de ByT5-base (~300 M de parámetros) más un adaptador LoRA, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para inferencia en fp16; una RTX 3060 o superior resulta adecuada. Para procesamiento por lotes a gran escala se recomienda A100 o H100.
- GPU de consumo: sí, cabe en tarjetas consumer como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: la librería declarada es PEFT, por lo que se carga con transformers + peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (ITN para turco con ByT5 + LoRA) en la información proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Sayı (este) | ByT5-base + LoRA | No disponible | ITN turco | MIT | Hugging Face |
| google/byt5-base | ~300 M | No disponible | Seq2seq general | Apache 2.0 | Hugging Face |
| Modelos ITN alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de Common Voice y plantillas, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: el modelo puede introducir conversiones erróneas en frases que no deberían modificarse; la model card reporta tasas de conversión incorrecta de hasta el 5,0 % en el conjunto real 3 y errores concretos como convertir "bir kilo un" en "bir kg un".
- Limitación de idioma: solo soporta turco; no está validado para otros idiomas.
- Limitación de dominio: está especializado exclusivamente en normalización de numerales; no es un modelo generativo de propósito general ni un corrector ortográfico (esa es la función del proyecto hermano Megazeka).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el modelo base ByT5-base tiene licencia Apache 2.0, que debe respetarse por separado.
- Caveat de evaluación: algunos conjuntos de evaluación son de desarrollo y sus resultados pueden estar inflados; el autor advierte que el conjunto real 3 no es completamente ciego.
- En producción: conviene aplicar una capa de validación o un filtro de protección sobre la salida, ya que el modelo puede alterar texto que no debería tocarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-sayi-byt5-tr-itn
- Repositorio del proyecto: https://github.com/pandakingpunc/megazeka-sayi
- Proyecto hermano Megazeka: https://github.com/pandakingpunc/megazeka
- Dataset de pares ITN: https://huggingface.co/datasets/pandakingpunc/megazeka-sayi-tr-itn-pairs
- Informe de evaluación v3.0: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/reports/degerlendirme-v3e-base-latest.md
- Conjunto real 1: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/evaluation/gercek.jsonl
- Conjunto real 2: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/evaluation/gercek2.jsonl
- Conjunto real 3: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/evaluation/gercek3.jsonl
- Conjunto oculto 3: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/evaluation/challenge3.jsonl
- Conjunto oculto 2: https://github.com/pandakingpunc/megazeka-sayi/blob/v3.0/evaluation/challenge2.jsonl
- Modelo base: https://huggingface.co/google/byt5-base
