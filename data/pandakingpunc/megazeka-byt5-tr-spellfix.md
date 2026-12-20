# pandakingpunc/megazeka-byt5-tr-spellfix

## Resumen

megazeka-byt5-tr-spellfix es un adaptador LoRA sobre el modelo base google/byt5-base (581,65 M de parámetros) desarrollado por pandakingpunc para la corrección ortográfica y gramatical de texto en turco. Resuelve errores tipográficos, faltas fonéticas, problemas de puntuación, mayúsculas, espaciado, errores de teclado y formas coloquiales de chat (por ejemplo, "gidicem" → "gideceğim", "bilmiyom" → "bilmiyorum", "burda" → "burada"). La versión actual es la v5, que mantiene el modelo base ByT5-base e incrementa la capacidad del adaptador (rango 64, 43,06 M de parámetros entrenables, el 6,89 % del total) junto con un conjunto de datos ampliado a 226.789 pares de entrenamiento.

El modelo emplea la arquitectura ByT5, un transformer encoder-decoder que opera a nivel de bytes en lugar de tokens subword, lo que lo hace especialmente adecuado para corregir errores ortográficos y variaciones de escritura sin depender de un vocabulario fijo. El adaptador LoRA se aplica sobre todas las capas lineales del modelo base. La relevancia actual radica en que ofrece una solución ligera y desplegable (también en formato GGUF para llama.cpp) para normalización de texto turco en pipelines de procesamiento de lenguaje natural, aunque el propio autor la describe como un experimento educativo y no como un corrector de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (transformer encoder-decoder a nivel de bytes) con adaptador LoRA |
| Parametros totales | 624.710.400 (581,65 M del modelo base + 43.057.152 del adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_K_M (exportaciones verificadas en el repo GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (exportaciones en repo separado) |

## Arquitectura y entrenamiento

El modelo se basa en google/byt5-base, un transformer encoder-decoder que procesa texto a nivel de bytes (vocabulario de 256 símbolos), lo que elimina la tokenización subword y permite manejar errores ortográficos, caracteres inusuales y variaciones de escritura sin pérdida de información. Sobre este base se aplica un adaptador LoRA con rango 64, alpha 128 y configuración all-linear, que entrena 43.057.152 parámetros (6,89 % del total). El entrenamiento se realizó en una NVIDIA L4 con precisión bf16, batch efectivo de 32, programación de tasa de aprendizaje coseno (4e-4 → 4e-5) con 531 pasos de calentamiento, durante 2,5 épocas (17.718 pasos, 566.976 ejemplos) en 151 minutos. El mejor checkpoint fue el paso 17.000, con pérdida de validación de 0,01084 (frente a 0,02179 en v4).

El conjunto de datos de entrenamiento (pandakingpunc/megazeka-tr-spellfix-pairs) contiene 226.789 pares de entrenamiento (45.262 objetivos distintos) y 4.403 pares de validación, con una ratio de protección de identidad limpia del 24,0 %. Incluye 15.220 frases de Common Voice TR (CC0-1.0), un generador de ruido fonético turco (epéntesis vocálica, caída de vocales estrechas, deriva vocálica, mb↔nb, geminadas, caída de h/ğ mudas, metátesis), 3.272 frases modernas de protección de marcas y títulos con clíticos, 602 pares modernos explícitos y 6.000 fragmentos multi-oración. Se verificó ausencia de fuga de datos contra el conjunto de test congelado (1.128 pares) y seis conjuntos de desafío. El autor menciona además un componente de reordenación de candidatos basado en diccionario (diacríticos turcos, cercanía fonética y frecuencias de corpus) y un guardián de fragmentos (guard()) que calcula la ratio de edición sobre texto en minúsculas turcas.

## Capacidades

- Corrección ortográfica y tipográfica en turco: errores de teclado, faltas fonéticas, puntuación, mayúsculas y espaciado.
- Corrección de formas coloquiales de chat a turco estándar (por ejemplo, "gidicem" → "gideceğim", "bilmiyom" → "bilmiyorum").
- Corrección de errores gramaticales y de escritura fonética (epéntesis, caída de vocales, metátesis).
- Protección de identidad: capacidad de dejar intactas frases ya correctas (ratio de protección del 24,0 % en entrenamiento).
- Procesamiento a nivel de bytes (ByT5), lo que permite manejar caracteres turcos (ç, ğ, ı, ö, ş, ü) sin tokenización subword.
- Soporte de reordenación de candidatos mediante diccionario y léxico (implementado en el repositorio GitHub, no en el adaptador en sí).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.
- Capacidad multilingüe limitada al turco (etiqueta de idioma: tr).

## Casos de uso

- Normalización de texto en pipelines de NLP: el modelo puede preprocesar reseñas, comentarios o formularios de usuario para corregir errores ortográficos antes de alimentar un clasificador o un sistema de análisis de sentimiento, gracias a su entrenamiento específico en turco y a su capacidad de proteger frases ya correctas.
- Limpieza de corpus para entrenamiento de modelos: se puede aplicar a grandes volúmenes de texto turco (por ejemplo, extraído de redes sociales o foros) para reducir el ruido ortográfico y mejorar la calidad de los datos de entrenamiento de otros modelos.
- Corrección de entradas de usuario en aplicaciones de mensajería: el modelo convierte formas coloquiales de chat ("gidicem", "bilmiyom", "burda") a turco estándar, lo que resulta útil en asistentes conversacionales o sistemas de atención al cliente que necesitan interpretar texto informal.
- Preprocesamiento para motores de búsqueda: al corregir errores tipográficos y fonéticos en consultas de búsqueda en turco, el modelo puede mejorar la recuperación de documentos relevantes en sistemas de búsqueda interna o catálogos.
- Corrección de subtítulos y transcripciones: las transcripciones automáticas de audio en turco suelen contener errores fonéticos; el modelo puede corregirlos antes de publicar subtítulos o actas, aprovechando su generador de ruido fonético entrenado con datos de Common Voice.
- Normalización de datos en procesos de OCR: los textos extraídos de imágenes o documentos escaneados en turco presentan errores de reconocimiento; el modelo puede corregir esas imperfecciones antes de almacenar o analizar los datos.
- Herramienta educativa para aprendizaje de turco: el modelo puede señalar y corregir errores ortográficos comunes en textos de estudiantes, aunque el autor advierte de que no es un corrector de producción.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados de forma independiente) son los siguientes:

| Conjunto de evaluación | v3.2 | v4 | v4 + dict | v5 | v5 + dict |
|---|---:|---:|---:|---:|---:|
| Exact match en test congelado (1.128) | 78,1 % | 79,3 % | 81,6 % | 87,6 % | 88,2 % |
| F1 de edición en test congelado | 0,909 | 0,907 | 0,913 | 0,946 | 0,948 |
| WER en test congelado (↓) | 5,87 % | 5,67 % | — | 3,21 % | 2,98 % |
| Frases limpias dañadas (de 282) | 3 | 6 | 8 | 8 (2,8 %) | 9 (3,2 %) |
| challenge (81) | 72 | 77 | 77 | 77 | 77 |
| challenge2 (66) | 60 | 63 | 63 | 63 | 63 |
| challenge3 (84) | 59 | 73 | 74 | 79 | 79 |
| challenge4 (90) | 30 | 62 | 75 | 70 | 82 (91,1 %) |
| challenge4 fuera de lista (25) | 1 | 4 | 16 | 11 | 20 |
| challenge5 — ciego (70) | — | 44 | 59 | 59 (84,3 %) | 64 (91,4 %) |
| challenge5 palabras no vistas (26) | — | 7 | 20 | 21 | 25 (96,2 %) |
| challenge6 — nuevo ciego (80) | — | 53 | 61 | 76 (95,0 %) | 78 (97,5 %) |

Métricas oficiales del model-index para la versión v5 en el conjunto de test megazeka-tr-spellfix-pairs (split test):

| Métrica | Valor |
|---|---:|
| CER (salida protegida) | 0,0069 |
| WER (salida protegida) | 0,0321 |
| Exact match | 0,8759 |

El autor reporta valores p de McNemar para la comparación v4 → v5: test congelado p = 5,5e-15 (117 corregidos, 26 rotos); test congelado + dict p = 1,0e-10 (102 corregidos, 29 rotos); challenge5 ciego p = 0,0026 (19 corregidos, 4 rotos); challenge6 nuevo ciego p = 1,9e-6 (20 corregidos, 0 rotos).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0,3 GB en el repositorio) requiere cargar el modelo base google/byt5-base (581,65 M de parámetros). En precisión bf16, el modelo base ocupa aproximadamente 1,16 GB de VRAM; con cuantización GGUF Q8_0, unos 618 MB; con Q4_K_M, unos 384 MB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 (bf16). Para inferencia, cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en bf16; las cuantizaciones GGUF permiten ejecutarlo en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con al menos 2 GB de VRAM (en bf16) o menos de 1 GB con cuantización Q4_K_M.
- Opciones de despliegue: PEFT (biblioteca peft para cargar el adaptador sobre el modelo base), llama.cpp (mediante las exportaciones GGUF F16, Q8_0 y Q4_K_M del repositorio pandakingpunc/megazeka-byt5-tr-spellfix-GGUF), y el código de inferencia del repositorio GitHub (src/megazeka/inference.py). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Los modelos de corrección ortográfica en turco basados en ByT5 o en adaptadores LoRA sobre modelos multilingües no tienen resultados publicados en esta ficha. Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| megazeka-byt5-tr-spellfix (v5) | 624,7 M (581,65 M base + 43,06 M LoRA) | No disponible | CC BY-NC-SA 4.0 | Hugging Face (adaptador y GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor describe el modelo como un experimento educativo abierto y no como un corrector ortográfico de nivel de producción; no debe usarse en aplicaciones críticas sin validación adicional.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero al entrenarse con datos de Common Voice TR y corpus turcos, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: el modelo puede modificar frases ya correctas (en el test congelado, 8 de 282 frases limpias resultaron dañadas en v5, un 2,8 %; con el diccionario, 9 de 282, un 3,2 %). En los conjuntos de desafío, challenge4 con diccionario alcanzó 82/90 (91,1 %) y challenge5 ciego con diccionario 64/70 (91,4 %), lo que indica que aún hay errores en casos difíciles.
- Limitaciones de contexto o idioma: el modelo solo soporta turco (etiqueta tr). La longitud de contexto no está disponible. No se recomienda su uso en otros idiomas.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir igual y atribución. El código del repositorio GitHub es MIT, pero los pesos y el conjunto de datos están bajo CC BY-NC-SA 4.0.
- Caveats para producción: el modelo requiere cargar el modelo base google/byt5-base además del adaptador LoRA; las exportaciones GGUF están disponibles en un repositorio separado. El componente de diccionario y el guardián de fragmentos están implementados en el código de inferencia del repositorio GitHub, no en el adaptador en sí, por lo que los resultados reportados con "+ dict" requieren usar ese código. La versión v5 y v4 necesitan google/byt5-base; las revisiones v3.2 y anteriores usan google/byt5-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-byt5-tr-spellfix
- Repositorio GGUF: https://huggingface.co/pandakingpunc/megazeka-byt5-tr-spellfix-GGUF
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/pandakingpunc/megazeka-tr-spellfix-pairs
- Código, aplicación de escritorio y informes: https://github.com/pandakingpunc/megazeka (MIT)
- Modelo base: https://huggingface.co/google/byt5-base
