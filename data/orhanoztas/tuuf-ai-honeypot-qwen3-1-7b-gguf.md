# OrhanOztas/tuuf-ai-honeypot-qwen3-1.7b-GGUF

## Resumen

tuuf-ai-honeypot-qwen3-1.7b-GGUF es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario OrhanOztas, orientado a su uso como señuelo (honeypot) en entornos de ciberseguridad. El modelo está entrenado para interactuar con atacantes o con tráfico automatizado malicioso, simulando respuestas plausibles de un sistema vulnerable, con el objetivo de recopilar información sobre intentos de prompt injection, reconocimiento y explotación. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y derivados.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.720 millones de parámetros, y ha sido ajustado mediante QLoRA usando la librería Unsloth, según los metadatos del repositorio. El resultado se publica bajo licencia Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en la creciente necesidad de herramientas defensivas que estudien tácticas de prompt injection y manipulación de asistentes conversacionales. Al tratarse de un modelo pequeño y cuantizado, puede desplegarse en hardware modesto, lo que facilita montar señuelos de bajo coste en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; niveles concretos no disponibles) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, un modelo base de la familia Qwen3 con atención estándar y aproximadamente 1.720 millones de parámetros. Sobre esta base se aplicó un ajuste fino mediante QLoRA, según los tags del repositorio, utilizando la librería Unsloth para el entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

El propósito declarado del ajuste es convertir el modelo en un señuelo conversacional: se espera que genere respuestas que simulen sistemas vulnerables o servicios ficticios, de modo que los intentos de manipulación (prompt injection, jailbreaks, extracción de información) puedan registrarse y analizarse. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el valor diferencial está en el dominio de especialización, no en la arquitectura.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Simulación de respuestas de sistemas vulnerables o señuelos para entornos de ciberseguridad.
- Exposición controlada a intentos de prompt injection y jailbreak para su registro y análisis.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no confirmado en la información proporcionada.

## Casos de uso

- Señuelo de prompt injection: desplegar el modelo como endpoint conversacional falso para capturar y clasificar intentos de manipulación de LLM, registrando las técnicas empleadas por atacantes.
- Detección de reconocimiento automatizado: usar el modelo para responder a escaneos y sondeos de bots, manteniendo la interacción el tiempo suficiente para recopilar indicadores de compromiso.
- Investigación en seguridad de IA: analizar cómo evolucionan los ataques de jailbreak en un entorno controlado y de bajo riesgo, sin exponer sistemas reales.
- Formación y concienciación: crear escenarios de simulación donde equipos de seguridad practiquen la identificación de intentos de manipulación conversacional.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.7B en GGUF, puede ejecutarse en una sola GPU de consumo o incluso en CPU, adecuado para señuelos distribuidos de bajo coste.
- Análisis de tráfico malicioso en turco e inglés: aprovechar el soporte bilingüe para cubrir campañas dirigidas a ambas comunidades lingüísticas.
- Pruebas de pipelines de moderación: utilizar las respuestas del señuelo como corpus para entrenar o validar clasificadores de contenido malicioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 1.7B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1-2 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no especificadas; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo y el formato GGUF, aunque no se detalla en la información disponible.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio); otros motores como vLLM o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tuuf-ai-honeypot-qwen3-1.7b-GGUF | 1.72B | no disponible | Apache 2.0 | GGUF | Especializado en honeypot y seguridad |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista sin ajuste de dominio |
| Otros honeypots LLM | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

## Limitaciones y advertencias

- El modelo está diseñado para simular sistemas vulnerables; no debe usarse como asistente general en producción sin una evaluación previa de su comportamiento.
- Riesgo de alucinación inherente a modelos de 1.7B, especialmente en dominios fuera de su especialización.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del ajuste; se recomienda auditar las respuestas antes de exponerlo a usuarios reales.
- La longitud de contexto no está confirmada en la información disponible; podría diferir de la del modelo base.
- El uso como honeypot implica tratar con contenido malicioso; deben implementarse salvaguardas para evitar que el modelo genere instrucciones peligrosas fuera del contexto de simulación.

## Enlaces

- Hugging Face: https://huggingface.co/OrhanOztas/tuuf-ai-honeypot-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
