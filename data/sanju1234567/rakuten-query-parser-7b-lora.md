# Sanju1234567/rakuten-query-parser-7b-lora

## Resumen

`rakuten-query-parser-7b-lora` es un adaptador LoRA (PEFT) de 7B parámetros sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el usuario Sanju1234567. Su función es convertir peticiones de compra en lenguaje natural en un objeto JSON estructurado con los campos `keyword_ja`, `keyword_en`, `min_price`, `max_price` y `sort`, pensado para construir consultas de búsqueda en Rakuten Ichiba. El adaptador se entrenó con QLoRA (r=16, sobre todas las proyecciones de atención y MLP) con 3889 peticiones sintéticas en inglés, mezclas telugu/hindi-inglés, 145 marcas y empresas, y ocho idiomas traducidos con NLLB-200.

El modelo resuelve un problema acotado de extracción estructurada y normalización de consultas multilingües para un motor de búsqueda de comercio electrónico. Su relevancia es limitada: se trata de un adaptador experimental con 40 descargas y 0 likes, sin benchmarks publicados más allá del exact match en un conjunto de test sintético. El repo ocupa 0,3 GB y requiere cargar el modelo base Qwen2.5-7B-Instruct en 4 bits (nf4) para aplicar el adaptador con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) con adaptador LoRA (r=16) |
| Parametros totales | 7B (modelo base); adaptador LoRA de rango 16 sobre proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | 4-bit nf4 (recomendada por el autor para cargar el base) |
| Idiomas soportados | en, ja, hi, te, ta, kn, ml, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parámetros. El LoRA se aplica con rango r=16 sobre todas las proyecciones de atención y MLP del modelo base, y se carga mediante PEFT sobre el base cuantizado en 4 bits (nf4).

El entrenamiento se realizó con QLoRA durante una única época, con una duración de 14,2 minutos y una pérdida final de entrenamiento de 0,0704. El conjunto de datos consta de 3889 peticiones sintéticas: solicitudes en inglés, mezclas telugu/hindi-inglés, peticiones que mencionan 145 marcas y empresas, y ocho idiomas obtenidos mediante traducción con NLLB-200 (solo se conservaron las traducciones en las que los números sobrevivían). No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generación de un objeto JSON único con los campos `keyword_ja`, `keyword_en`, `min_price`, `max_price` y `sort` a partir de una consulta de compra en lenguaje natural.
- Extracción de palabras clave en japonés e inglés y normalización de rangos de precio.
- Procesamiento de consultas en inglés, japonés, hindi, telugu, tamil, kannada, malayo, chino y coreano.
- Reconocimiento de 145 marcas y empresas en las peticiones.
- Soporte de mezclas de idiomas (telugu/hindi-inglés).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda en Rakuten Ichiba: el modelo transforma una consulta como "zapatillas de running baratas" en un JSON con `keyword_ja`, `keyword_en`, `min_price`, `max_price` y `sort`, listo para consumir por la API de búsqueda del marketplace.
- Normalización de consultas multilingües en comercio electrónico: permite aceptar peticiones en hindi, chino o coreano y traducirlas a palabras clave en japonés e inglés para el catálogo japonés.
- Filtrado por precio en interfaces de búsqueda: extrae `min_price` y `max_price` de la petición del usuario para construir filtros de rango sin formularios adicionales.
- Detección de marcas en consultas: con 145 marcas en el conjunto de entrenamiento y un 91,7% de exact match en el test de marcas, puede usarse para enrutar consultas de marca a páginas de fabricante o filtros específicos.
- Ordenación de resultados: el campo `sort` permite inferir el criterio de ordenación solicitado por el usuario (precio, relevancia, etc.) a partir de la consulta.
- Prototipado de asistentes de compra conversacionales: como adaptador ligero sobre Qwen2.5-7B, se puede integrar en un pipeline PEFT para experimentar con parsing de consultas antes de invertir en un modelo dedicado.
- Evaluación de extracción estructurada multilingüe: sirve como caso de estudio de QLoRA sobre un modelo base de 7B para una tarea de salida JSON restringida.

## Benchmarks y rendimiento

El autor publica exact match sobre peticiones sintéticas held-out:

| Test set | Exact match |
|---|---|
| ja | 33,3% |
| hi | 83,3% |
| te | 0,0% |
| ta | 16,7% |
| kn | 25,0% |
| ml | 41,7% |
| zh | 75,0% |
| ko | 75,0% |
| en | 100,0% |
| brands | 91,7% |

El propio autor advierte que las peticiones de test en idiomas distintos del inglés son traducciones automáticas de peticiones sintéticas, por lo que la precisión en el mundo real será inferior. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor recomienda cargar el base Qwen2.5-7B-Instruct en 4 bits (nf4) y aplicar el adaptador con PEFT; el repo del adaptador ocupa 0,3 GB. La VRAM concreta no está disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible; depende de la cuantización del modelo base de 7B.
- Opciones de despliegue: PEFT sobre el modelo base cuantizado en 4 bits (nf4). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento duró 14,2 minutos en una época, pero no se especifica el hardware utilizado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en `Qwen/Qwen2.5-7B-Instruct` (7B, licencia Apache 2.0, multilingüe), pero no se han publicado comparativas frente a otros parsers de consultas o adaptadores LoRA equivalentes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rakuten-query-parser-7b-lora | 7B (base) + LoRA r=16 | no disponible | exact match 0-100% según idioma (test sintético) | apache-2.0 | Hugging Face (40 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El exact match en telugu es 0,0% y en tamil 16,7%, lo que indica un rendimiento muy bajo en esos idiomas.
- Las peticiones de test no inglesas son traducciones automáticas de peticiones sintéticas; la precisión en producción será inferior a la reportada.
- El conjunto de entrenamiento es sintético (3889 peticiones, una época), por lo que el modelo puede sobreajustar al formato y vocabulario de esas peticiones.
- No se documentan sesgos conocidos, pero al entrenarse sobre marcas y consultas sintéticas puede presentar sesgos de dominio hacia Rakuten Ichiba y las 145 marcas incluidas.
- Riesgo de alucinación en los campos JSON: el modelo puede generar valores de `keyword_ja`, `keyword_en`, `min_price`, `max_price` o `sort` no presentes en la consulta original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe verificarse.
- El adaptador requiere cargar el modelo base en 4 bits (nf4) y aplicar PEFT; no es un modelo autónomo.
- No hay pipeline declarado en Hugging Face ni benchmarks estándar publicados.
- El repo tiene 40 descargas y 0 likes, lo que sugiere un nivel de validación comunitario muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/Sanju1234567/rakuten-query-parser-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
