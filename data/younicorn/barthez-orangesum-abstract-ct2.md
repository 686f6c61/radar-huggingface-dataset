# Younicorn/barthez-orangesum-abstract-CT2

## Resumen

barthez-orangesum-abstract-CT2 es una conversión a CTranslate2 del modelo moussaKam/barthez-orangesum-abstract, un modelo de resumen abstractivo en francés basado en la arquitectura BART/mBART. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo original en un formato cuantizado y optimizado para inferencia con CTranslate2, reduciendo el tamaño de descarga y la memoria en tiempo de ejecución.

El repositorio contiene dos carpetas con pesos almacenados en distintas precisiones (float16 e int8_float16), de modo que el tipo de cómputo final se elige al cargar el modelo. El modelo base está especializado en resumen de textos en francés, en particular en el dominio del corpus OrangeSum.

Es relevante ahora porque permite desplegar un modelo de resumen en francés con requisitos de memoria reducidos (441-601 MB en carga ligera según la precisión) y buen rendimiento en GPU de consumo, lo que facilita su integración en pipelines de procesamiento de texto en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BART/mBART (según tags del repositorio; detalles arquitectónicos del modelo base no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16, int8_float16; al cargar admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este último para CPU Intel) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (dos carpetas: float16 y int8_float16) |

## Arquitectura y entrenamiento

El modelo deriva de moussaKam/barthez-orangesum-abstract, un modelo de la familia BART/mBART ajustado para resumen abstractivo en francés. La conversión a CTranslate2 mantiene la arquitectura del modelo base, pero reorganiza los pesos para permitir la selección del tipo de cómputo en el momento de la carga. El repositorio ofrece dos variantes: `float16/` (283 MB) e `int8_float16/` (147 MB, aproximadamente la mitad de descarga).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base. Tampoco se detalla si la conversión emplea decodificación especulativa u otras optimizaciones de CTranslate2.

## Capacidades

- Generación de resúmenes abstractivos en francés.
- Procesamiento de artículos de noticias y textos del dominio OrangeSum.
- Inferencia en GPU CUDA y en CPU.
- Selección de precisión de cómputo en tiempo de carga (float16, int8, etc.).
- Cuantización int8 para reducir huella de memoria y tamaño de descarga.
- Soporte de batching (el consumo de memoria crece con el tamaño del lote).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Resumen de artículos de noticias en francés: el modelo está ajustado sobre OrangeSum y genera resúmenes abstractivos de noticias, integrándose en un pipeline de agregación de contenidos.
- Sistema de síntesis de boletines diarios: con 4,8 artículos/s en GPU (float16) o 3,6 artículos/s (int8_float16), permite procesar lotes de cientos de noticias en minutos.
- Resumen de documentos internos en francés: por su bajo consumo de memoria (441-601 MB en carga ligera), cabe en servidores modestos o en la misma GPU que otros servicios.
- Integración en aplicaciones de lectura rápida: resumir noticias o informes para usuarios finales antes de su lectura completa.
- Pipelines de preprocesamiento para búsqueda y recomendación: generar resúmenes como metadatos en índices documentales.
- Despliegue en CPU: la conversión permite ejecutar el modelo en CPU (con soporte para int16 en Intel), útil en entornos sin GPU.

## Benchmarks y rendimiento

| Variante | Tamaño | Calidad (ROUGE-L, resumen OrangeSum, %) | Velocidad (GPU) | Memoria (carga ligera) |
|---|---|---|---|---|
| float16/ | 283 MB | 22,16 | 4,8 artículos/s | 601 MB |
| int8_float16/ | 146 MB | 21,08 | 3,6 artículos/s | 441 MB |

Medido en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores incrementan el consumo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 601 MB para float16 e 441 MB para int8_float16 en carga ligera, en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GB de VRAM libre (por ejemplo, RTX 4070 Ti como referencia); la ejecución en CPU también está soportada.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más; el modelo completo (float16, 283 MB) es pequeño.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio), con soporte de CUDA y CPU; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta conversión.
- Latencia y throughput: 4,8 artículos/s en float16 y 3,6 artículos/s en int8_float16 sobre RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad ROUGE-L (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barthez-orangesum-abstract-CT2 (float16) | no disponible | no disponible | 22,16 | Apache 2.0 | CTranslate2, 283 MB |
| barthez-orangesum-abstract-CT2 (int8_float16) | no disponible | no disponible | 21,08 | Apache 2.0 | CTranslate2, 146 MB |
| moussaKam/barthez-orangesum-abstract (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos de resumen en francés comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta francés; no se ha validado su uso en otros idiomas.
- Especializado en resumen abstractivo; su calidad fuera del dominio OrangeSum (noticias) no está documentada.
- Riesgo de alucinación inherente a los modelos generativos de resumen: los resúmenes pueden omitir información o inventar detalles.
- La cuantización int8 reduce la calidad (ROUGE-L baja de 22,16 a 21,08) y la velocidad (3,6 frente a 4,8 artículos/s) respecto a float16.
- El consumo de memoria crece con el tamaño del lote; los valores indicados son para carga ligera.
- No se documentan sesgos específicos del modelo base.
- Para uso comercial, la licencia Apache 2.0 permite su uso, pero conviene revisar las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-CT2
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
