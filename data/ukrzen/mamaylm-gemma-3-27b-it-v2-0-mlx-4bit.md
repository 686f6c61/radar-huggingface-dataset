# ukrzen/MamayLM-Gemma-3-27B-IT-v2.0-mlx-4bit

## Resumen

MamayLM-Gemma-3-27B-IT-v2.0-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0, un ajuste fino en ucraniano del Gemma 3 de Google desarrollado por el INSAIT Institute. El repositorio lo publica el usuario ukrzen y su único propósito es ofrecer una versión optimizada para Apple Silicon, de modo que el modelo pueda ejecutarse en Macs con memoria unificada sin necesidad de GPUs dedicadas.

El modelo original parte de la arquitectura transformer de Gemma 3, con 27.009.346.304 parámetros totales (unos 27.000 millones) y una ventana de contexto de 128.000 tokens en su versión base. Esta conversión conserva los pesos del ajuste fino en ucraniano, pero elimina el codificador de visión del modelo original, por lo que es estrictamente de texto. La cuantización es afín de 4 bits con tamaño de grupo 64 (aproximadamente 4,5 bits por peso), realizada con mlx-lm 0.32.2 a partir de los pesos originales de INSAIT.

Su relevancia es práctica: permite ejecutar un modelo de 27.000 millones de parámetros especializado en ucraniano en un Apple M5 Pro con 64 GB de memoria, con un rendimiento medido de unos 16 tokens por segundo en solitario y de 29 a 38 tokens por segundo con decodificación especulativa usando el modelo de 4B como draft. Es una pieza útil para desarrolladores que trabajan con contenido en ucraniano y quieren inferencia local en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), conversión MLX |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (Gemma 3 base soporta 128.000 tokens) |
| Tipos de cuantizacion | 4 bits afín, tamaño de grupo 64 (≈4,5 bits por peso) |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3, un transformer denso de aproximadamente 27.000 millones de parámetros. El modelo original fue ajustado por INSAIT para el idioma ucraniano a partir de Gemma 3, con el objetivo de mejorar la calidad de generación, traducción y corrección lingüística en ese idioma. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste de INSAIT.

Esta conversión concreta no introduce cambios de arquitectura ni reentrenamiento: solo aplica cuantización de 4 bits y transforma los pesos al formato MLX mediante mlx-lm 0.32.2, partiendo de la revisión `ad1bdfe` de los pesos originales. El codificador de visión del Gemma 3 original no se incluye, de modo que el modelo resultante es solo texto. La innovación técnica destacable es la compatibilidad con decodificación especulativa en MLX, usando el modelo MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit como draft con 4 tokens de borrador.

## Capacidades

- Generación de texto conversacional en ucraniano e inglés.
- Traducción entre inglés y ucraniano (verificada en pruebas puntuales del autor).
- Corrección de rusismos y calcos lingüísticos en ucraniano.
- Redacción de textos formales, como cartas.
- Resumen de documentos y explicación de conceptos.
- Reescritura de tono de un texto.
- Decodificación especulativa mediante modelo draft para acelerar la inferencia.
- Sin capacidades de visión (el codificador visual no está incluido).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Traducción EN↔UK en pipelines de localización: el modelo está ajustado específicamente para este par de idiomas y puede integrarse en flujos de traducción de documentación o interfaces, con inferencia local en Apple Silicon.
- Corrección de rusismos y calcos en textos ucranianos: útil para editores y herramientas de control de calidad lingüística que necesitan detectar y reescribir interferencias del ruso en contenido ucraniano.
- Redacción de correspondencia formal en ucraniano: el modelo puede generar cartas y comunicaciones administrativas con registro adecuado, ejecutándose en un portátil con M5 Pro sin conexión a la nube.
- Resumen de documentos largos: con la ventana de contexto heredada de Gemma 3, puede resumir informes o artículos, aunque la longitud exacta de contexto de esta conversión no está documentada.
- Asistente conversacional local para usuarios ucranianos: despliegue con `mlx_lm.server` para conversaciones multi-turno con privacidad total, sin enviar datos a servicios externos.
- Aceleración de prototipos con decodificación especulativa: usar el modelo de 4B como draft permite alcanzar de 29 a 38 tokens por segundo, adecuado para demos interactivas y pruebas de concepto en Mac.
- Reescritura de tono para marketing o comunicación: adaptar el registro de un texto manteniendo el contenido, con verificación lingüística en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las comprobaciones realizadas son pruebas puntuales sobre siete tareas en ucraniano (traducción EN↔UK, corrección de rusismos, carta formal, resumen, explicación y reescritura de tono) y que no constituyen un benchmark. Para evaluaciones del modelo original, se remite a las páginas de MamayLM de INSAIT.

| Metrica | Valor medido por el autor |
|---|---|
| Throughput en solitario (M5 Pro, 64 GB) | ≈16 tok/s |
| Throughput con draft de 4B (4 tokens de borrador) | ≈29–38 tok/s (≈33 de media) |
| Memoria en ejecución | ≈16 GB solo; ≈19 GB con el draft de 4B |
| Tamaño en disco | ≈14 GB |

## Requisitos de hardware

- Memoria en ejecución: aproximadamente 16 GB para el modelo solo y unos 19 GB con el modelo draft de 4B.
- Tamaño en disco: aproximadamente 14 GB (el repositorio ocupa 15,2 GB).
- Hardware recomendado: Apple Silicon con memoria unificada, medido en un Apple M5 Pro de 64 GB. Se requiere un Mac con al menos 24-32 GB de memoria unificada para margen suficiente.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX está pensado para Apple Silicon; para GPUs NVIDIA habría que usar otras conversiones del modelo original.
- Despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.server`). No compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: ≈16 tok/s en solitario y ≈29–38 tok/s con decodificación especulativa en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-27B-IT-v2.0-mlx-4bit | 27.000 M | no disponible | uk, en | Gemma | MLX 4-bit |
| INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0 | 27.000 M | no disponible | uk, en | Gemma | safetensors (original) |
| Gemma 3 27B IT (Google) | 27.000 M | 128.000 tokens | multilingüe | Gemma | safetensors, GGUF, MLX |

La comparación con el modelo original de INSAIT es directa: esta conversión reduce el peso a unos 14 GB y permite ejecución local en Apple Silicon, a costa de eliminar la visión y de una posible pérdida de calidad por la cuantización a 4 bits. Frente al Gemma 3 27B IT de Google, el ajuste de INSAIT está especializado en ucraniano, mientras que el modelo base tiene cobertura multilingüe más amplia. No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto a los pesos originales en tareas sensibles.
- El codificador de visión no está incluido: el modelo es solo texto.
- Solo soporta ucraniano e inglés de forma declarada; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; las pruebas del autor son puntuales y no constituyen una evaluación exhaustiva.
- Sesgos: no se documentan sesgos específicos en la información proporcionada, pero hereda los del modelo base Gemma 3 y del corpus de ajuste de INSAIT.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos y a la Gemma Prohibited Use Policy; es necesario revisarlos antes de desplegar en producción.
- La longitud de contexto efectiva de esta conversión no está documentada; no se debe asumir la ventana completa de Gemma 3 sin verificación.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukrzen/MamayLM-Gemma-3-27B-IT-v2.0-mlx-4bit
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0
- Páginas de MamayLM (INSAIT): https://models.mamay.ai/
- INSAIT: https://insait.ai
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo draft recomendado: https://huggingface.co/ukrzen/MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit
