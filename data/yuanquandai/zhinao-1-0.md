# yuanquandai/zhinao-1.0

## Resumen

Zhinao 1.0 (智脑) es un adaptador LoRA para el modelo base Qwen/Qwen3-8B, desarrollado por el autor yuanquandai (firmado como wdd) y publicado en Hugging Face con licencia Apache-2.0. Se trata de un ajuste fino orientado a tareas de "segunda mente" en chino, entrenado sobre 20.956 instrucciones de dominio general en chino con una configuración LoRA de rango 16 (r=16, alpha=16, lr=3e-5, 1 época, secuencia de 1024 tokens, 1310 pasos) sobre una GPU A100 de 40 GB en la plataforma gratuita OpenI.

El modelo no modifica los pesos del base: se distribuye exclusivamente como adaptador LoRA (etiqueta `lora`, `adapter`), lo que permite cargarlo sobre Qwen3-8B con `transformers` + `peft` y mantener la huella de memoria del base. Su relevancia es limitada y muy específica: es un experimento comunitario de bajo coste que reporta mejoras modestas sobre el base en tareas de redacción, lógica y corrección en chino, pero con un retroceso explícito en atención al cliente (10/20 frente a 15/20 del base) y sin resultados de benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen/Qwen3-8B) |
| Parametros totales | No disponible (el adaptador LoRA pesa ~159 MB; el base Qwen3-8B tiene ~8.000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó secuencia de 1024 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones de Qwen3-8B) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA (PEFT), distribuido como `zhinao-v3-adapter-final.zip` (~159 MB, sha256 `4c12e868bd226cb806178d9ba19863bf72391b334d001cab70bb5612b2c2db65`) |

## Arquitectura y entrenamiento

Zhinao 1.0 es un adaptador LoRA de rango 16 (alpha=16) montado sobre el transformer decoder-only Qwen/Qwen3-8B. El entrenamiento se realizó con tasa de aprendizaje 3e-5, una sola época, longitud de secuencia 1024 y 1310 pasos sobre un conjunto de 20.956 instrucciones en chino de dominio general ("全行业", todos los sectores). Se ejecutó en una A100 de 40 GB a través de OpenI, sin coste ni vinculación de tarjeta.

El autor indica explícitamente que no conserva los logs originales de `train_loss` y que no los verifica ni los usa como reclamo. No se documentan técnicas de RLHF, DPO ni decodificación especulativa. La evaluación reportada se realizó con el mismo protocolo que el base en una A100 el 2026-12-18, con recálculo local coincidente.

## Capacidades

- Generación de texto en chino orientada a tareas de "segunda mente" (asistente de conocimiento general).
- Redacción y copywriting en chino (28/30 frente a 21/30 del base en la evaluación del autor).
- Razonamiento lógico (20/20) y corrección de textos (30/30).
- Escritura de ficción/novela (25/25).
- Tareas de "monetización" o generación de contenido comercial (13/15 frente a 12/15 del base).
- Atención al cliente: capacidad degradada respecto al base (10/20 frente a 15/20).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma `zh`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Redacción de contenido en chino: el adaptador mejora la calidad de copywriting frente al base (28/30 frente a 21/30 en la evaluación del autor), por lo que es adecuado para generar textos de marketing, artículos y publicaciones en chino cuando se dispone de una A100 o GPU equivalente.
- Corrección y pulido de textos: con 30/30 en la tarea de corrección, puede usarse en pipelines de revisión ortográfica y de estilo en chino antes de publicación.
- Generación de ficción y narrativa: la puntuación de 25/25 en la tarea de novela sugiere un uso viable para asistencia en escritura creativa en chino.
- Asistente de conocimiento general en chino: el modelo se presenta como "segunda mente" para consultas de dominio amplio; puede desplegarse como servicio HTTP ligero con los endpoints `GET /health` y `POST /chat {"message":"你好"}` descritos en la model card.
- Razonamiento lógico estructurado: con 20/20 en lógica, puede emplearse en tareas de resolución de problemas y preguntas de razonamiento en chino.
- Prototipado de bajo coste: al ser un adaptador LoRA de ~159 MB sobre un base Apache-2.0, permite experimentar con ajuste fino en chino sin reentrenar el modelo completo; útil para investigación académica o pruebas de concepto con presupuesto reducido.
- Evaluación comparativa de adaptadores: sirve como referencia metodológica para medir el efecto de LoRA sobre Qwen3-8B con un protocolo de evaluación propio.

## Benchmarks y rendimiento

Evaluación propia del autor (200 puntos totales, A100, 2026-12-18, recálculo local coincidente):

| Tarea | Zhinao 1.0 | Qwen3-8B (base) |
|---|---|---|
| Total | 186/200 (avg 0,978) | 183/200 (avg 0,966) |
| Copywriting (文案) | 28/30 | 21/30 |
| Monetización (变现) | 13/15 | 12/15 |
| Novela (小说) | 25/25 | No disponible |
| Lógica (逻辑) | 20/20 | No disponible |
| Corrección (校对) | 30/30 | No disponible |
| Atención al cliente (客服) | 10/20 | 15/20 |

Notas del autor: la "puerta de evolución" exige superar estrictamente al base, condición que se cumple (186 > 183). La seguridad se reporta como 500/500 en un filtro de sistema, no como red-teaming del modelo; el autor indica que faltan registros por caso y no lo presenta como evaluación de robustez.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17 GB en BF16 según la model card (base Qwen3-8B + adaptador LoRA).
- GPU recomendadas: A100 40 GB (entorno de entrenamiento y evaluación del autor); cualquier GPU con ≥17 GB de VRAM en BF16.
- ¿Cabe en GPU de consumo? En BF16 no cabe en GPUs de 16 GB o menos; sería necesario cuantizar el base (Qwen3-8B soporta cuantizaciones GGUF/AWQ/GPTQ, aunque el adaptador se distribuye en BF16 y la compatibilidad con base cuantizado no está documentada).
- Opciones de despliegue: `transformers` + `peft` (método indicado por el autor); servicio HTTP ligero incluido en el paquete `service/` con `GET /health` y `POST /chat`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zhinao 1.0 (LoRA sobre Qwen3-8B) | ~8.000 M (base) + adaptador ~159 MB | No disponible | Apache-2.0 | Hugging Face + GitHub Release | Adaptador LoRA en chino; eval. propia 186/200 |
| Qwen/Qwen3-8B (base) | ~8.000 M | No disponible en la información | Apache-2.0 | Hugging Face | Base oficial; eval. propia 183/200 en el mismo protocolo |
| Alternativas de 8B en chino | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación con datos verificables en la información disponible es frente a su propio base Qwen3-8B, con una diferencia de 3 puntos sobre 200 en el protocolo del autor (mejora en copywriting, monetización, novela, lógica y corrección; retroceso de 5 puntos en atención al cliente).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento con 20.956 instrucciones en chino de dominio general puede heredar sesgos del base y del dataset, no auditado.
- Riesgo de alucinación: no evaluado; no hay datos de robustez factual ni de calibración.
- Limitación de idioma: etiquetado únicamente como `zh`; el rendimiento fuera del chino no está garantizado ni documentado.
- Limitación de contexto: la longitud de contexto efectiva del adaptador no está documentada; el entrenamiento usó secuencias de 1024 tokens.
- Regresión funcional: la atención al cliente empeora respecto al base (10/20 frente a 15/20); el autor la marca como objetivo de reparación en la siguiente versión. No usar en producción para ese caso sin revalidación.
- Evaluación no independiente: los benchmarks son propios del autor, con protocolo casero de 200 puntos y sin comparación con benchmarks estándar (MMLU, HumanEval, GSM8K). Los resultados no son directamente comparables con otros modelos.
- Logs de entrenamiento ausentes: el autor declara no conservar `train_loss` ni verificarlo; no hay trazabilidad completa del entrenamiento.
- Seguridad: el 500/500 reportado corresponde a un filtro de sistema, no a red-teaming del modelo; faltan registros por caso.
- Licencia: Apache-2.0 permite uso comercial, pero exige conservar la atribución (wdd) y las declaraciones de licencia, tanto del adaptador como del base Qwen3-8B.
- Madurez: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; el propio autor indica que el despliegue del servicio no se considera "en línea" hasta verificación por enlace público.
- Servicio incluido: el endpoint `/chat` degrada la respuesta si no hay clave; las claves deben ir por Secrets/entorno, nunca en código.

## Enlaces

- Hugging Face: https://huggingface.co/yuanquandai/zhinao-1.0
- Repositorio GitHub (release del adaptador): https://github.com/dyqdiandian-create/zhinao-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
