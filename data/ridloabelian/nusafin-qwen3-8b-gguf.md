# ridloabelian/nusafin-qwen3-8b-gguf

## Resumen

NusaFin-8B v1.0 (GGUF) es la versión cuantizada en formato GGUF del modelo NusaFin-8B v1.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a generación de SQL (text-to-sql) en indonesio y al dominio financiero bajo el marco SAK-EMKM. Lo publica el autor ridloabelian como parte de la suite NusaStack v2.4 y del conjunto de benchmarks NusaBench 1.0, descritos en el informe técnico arXiv:2612.31735.

El modelo resuelve el problema de traducir consultas en lenguaje natural a SQL ejecutable en bases de datos SQLite, con especial atención a la pureza del razonamiento en indonesio (etiquetas think). Su relevancia radica en que ofrece una mejora sustancial frente al modelo base en las métricas reportadas por el autor: la precisión exacta verificable pasa del 13,89% al 63,06% en un conjunto no visto de 360 casos, y la precisión de ejecución en SQLite pasa del 0% al 66,67% en 60 casos.

La arquitectura subyacente es la de Qwen3-8B (transformer denso de 8.000 millones de parámetros), cuantizado a Q4_K_M para despliegue local. Se distribuye bajo licencia Apache 2.0 y se integra directamente con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (standalone merged) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (según tags y evaluación); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros, sobre el que se aplica un adaptador LoRA (ridloabelian/nusafin-qwen3-8b-lora) especializado en text-to-sql y dominio financiero indonesio (SAK-EMKM). La versión publicada aquí es la conversión a GGUF del modelo fusionado, realizada con llama.cpp release b13097, junto con el adaptador LoRA en formato F16 (166,5 MB) y un Modelfile para Ollama.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el ajuste busca mejorar la pureza del razonamiento en indonesio (etiquetas think) y la exactitud de ejecución SQL en SQLite, métricas que se evalúan en NusaBench 1.0.

## Capacidades

- Generación de texto y razonamiento en indonesio, con pureza del bloque de razonamiento (etiquetas think) reportada al 100% tras el ajuste.
- Generación de SQL (text-to-sql) ejecutable en SQLite, con precisión de ejecución del 66,67% en el conjunto evaluado.
- Razonamiento multi-paso orientado a consultas de bases de datos.
- Soporte de despliegue vía Ollama (comando de un clic) y llama.cpp.
- Capacidades multilingües: no disponibles más allá del indonesio según la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de consultas SQL para aplicaciones financieras en indonesio: el modelo traduce preguntas en lenguaje natural a SQL ejecutable en SQLite, adecuado para informes contables bajo SAK-EMKM.
- Asistentes de análisis de datos locales: al ejecutarse con Ollama en hardware de consumo, permite consultar bases de datos SQLite sin enviar datos a la nube.
- Automatización de informes contables: integración en pipelines que convierten solicitudes de usuarios en consultas SQL sobre tablas de transacciones.
- Prototipado de chatbots de dominio financiero en indonesio: el modelo mantiene el razonamiento en indonesio (etiquetas think puras al 100%), lo que facilita la depuración y la coherencia lingüística.
- Evaluación comparativa de text-to-sql: útil como referencia en NusaBench 1.0 para medir mejoras frente al modelo base Qwen3-8B.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (4,68 GB) permite ejecutar el modelo en GPUs de consumo o CPU con llama.cpp.
- Educación y formación en SQL: el modelo puede explicar y generar consultas paso a paso en indonesio para estudiantes.

## Benchmarks y rendimiento

| Metrica | Base (Qwen3-8B) | NusaFin-8B v1.0 | Conjunto |
|---|---|---|---|
| Overall Exact Verifiable Acc | 13,89% | 63,06% | n = 360 (unseen) |
| SQLite Execution Acc | 0,00% | 66,67% | n = 60 |
| Bahasa Indonesia think Purity | 0,00% | 100,00% | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (archivo de 4,68 GB), más overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusafin-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 (GGUF) | 8B | No disponible | Text-to-SQL indonesio / financiero | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas text-to-sql de 7-8B | No disponible | No disponible | Text-to-SQL genérico | No disponible | No disponible |

La comparativa directa con el modelo base Qwen3-8B muestra la mejora reportada por el autor en las métricas de NusaBench 1.0 (de 13,89% a 63,06% en exactitud verificable). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar ajustado sobre datos financieros indonesios, puede presentar sesgos de dominio.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto; la precisión de ejecución reportada es del 66,67%, no del 100%.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe más allá del indonesio no está confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del adaptador LoRA.
- Caveats para producción: el modelo está orientado a SQLite y dominio SAK-EMKM; no se recomienda su uso fuera de ese ámbito sin evaluación adicional. La cuantización Q4_K_M introduce pérdida de precisión frente al modelo en F16.
- El recuento de parámetros no está verificado en la información de Hugging Face; el tamaño de 8B se infiere del modelo base Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
