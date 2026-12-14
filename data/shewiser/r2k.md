# shewiser/R2k

## Resumen

R2k (Rome 2 Kolkata) es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario shewiser y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en planificación de viajes y búsqueda de lugares ("place hunting") en la ciudad de Kolkata y su área metropolitana (Greater Kolkata), con especial énfasis en presupuesto en rupias indias (INR), adaptación a condiciones meteorológicas y conocimiento del transporte local.

Se distribuye únicamente como archivo GGUF cuantizado en Q4_K_M (aproximadamente 940 MB), lo que lo hace ejecutable en hardware muy modesto, incluso en CPU o GPUs de consumo. El repositorio incluye además un `Modelfile` para su uso directo con Ollama bajo el nombre `r2k-kolkata-2b`. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer denso de 1.543.714.304 parámetros), heredando su ventana de contexto y capacidades conversacionales.

Su relevancia es limitada pero específica: demuestra cómo un modelo de 1.5B parámetros puede especializarse mediante fine-tuning en un dominio geográfico y de tarea muy acotado (viajes low-cost en Kolkata), con un despliegue extremadamente ligero. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (~940 MB); repositorio de 1.0 GB con `Modelfile` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.543.714.304 parámetros con atención estándar y capacidades conversacionales instruct. Sobre esta base, shewiser ha realizado un fine-tune orientado a tareas de viaje en Kolkata: puntuación de candidatos a lugares (`rank_weight` y justificaciones concisas en `whyRecommended`), filtrado presupuestario en INR, adaptación a meteorología (lluvia monzónica, calor estival) y conocimiento de transporte local (Metro de Kolkata, Toto, taxi amarillo, autobuses WBTC, ghats de ferry, tranvías).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas propias; el modelo hereda las características de la base Qwen2.5-1.5B-Instruct (generación de texto, tool calling básico y modo conversacional).

## Capacidades

- Generación de texto conversacional en inglés, enfocada a recomendaciones de viaje.
- Puntuación de candidatos a lugares mediante `rank_weight` y justificaciones breves (`whyRecommended`).
- Filtrado presupuestario en INR: comida callejera, paradas patrimoniales, ghats y lugares poco conocidos.
- Adaptación a condiciones meteorológicas y de afluencia: llovizna monzónica, lluvia intensa, calor estival, lugares tranquilos frente a concurridos.
- Conocimiento de transporte local de Kolkata: Metro, Toto, taxi amarillo, autobuses WBTC, ferry en ghats y tranvías.
- Capacidades conversacionales multi-turno heredadas de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no documentado explícitamente en la ficha; heredado en su caso de la base.
- Capacidades de agentes y razonamiento multi-paso: no documentadas específicamente.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Planificación de itinerarios presupuestados en Kolkata: el modelo genera planes diarios con lugares filtrados por presupuesto en INR, priorizando comida callejera, paradas patrimoniales y ghats, y justificando cada recomendación con `whyRecommended`.
- Asistente de viaje en Ollama para uso local: gracias al `Modelfile` incluido y al GGUF Q4_K_M de ~940 MB, se puede desplegar con `ollama create r2k-kolkata-2b -f Modelfile` y ejecutar en portátiles sin GPU dedicada.
- Recomendación adaptada al clima: el modelo ajusta las sugerencias según lluvia monzónica, lluvia intensa o calor estival, evitando o priorizando lugares según la meteorología.
- Selección de lugares según afluencia: permite filtrar entre spots tranquilos y concurridos, útil para planificar visitas en horas punta o fuera de temporada.
- Guía de transporte local: responde consultas sobre cómo desplazarse usando Metro de Kolkata, Toto, taxi amarillo, autobuses WBTC, tranvías o ferry en los ghats.
- Ranking de candidatos en aplicaciones de descubrimiento: el campo `rank_weight` permite integrar el modelo en un pipeline que ordene una lista de lugares candidatos y devuelva una puntuación y una justificación breve.
- Prototipado rápido de asistentes turísticos hiperlocales: sirve como base para demostrar fine-tuning de dominio sobre un modelo de 1.5B con coste de inferencia mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para el GGUF Q4_K_M (~940 MB) más overhead de contexto; cómodo en 2-4 GB de VRAM o incluso en CPU con RAM suficiente.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en GPUs integradas o en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM; también en Apple Silicon y en CPU.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp, y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, etc.). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles; para un modelo de 1.5B en Q4_K_M se espera inferencia en tiempo real en GPU de consumo y varios tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R2k (shewiser) | 1.5B | No disponible | Viajes en Kolkata | Apache 2.0 | GGUF en HF, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (según documentación de Qwen) | Generalista conversacional | Apache 2.0 | Ampliamente disponible |
| Llama 3.2 1B Instruct | 1.2B | 128K | Generalista conversacional | Llama 3.2 Community License | Ampliamente disponible |
| Gemma 2 2B Instruct | 2.6B | 8K | Generalista conversacional | Gemma Terms of Use | Ampliamente disponible |

R2k se diferencia de los generalistas por su especialización hiperlocal en Kolkata y su formato GGUF listo para Ollama, pero carece de benchmarks publicados que permitan comparar su rendimiento real frente a la base Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tune sobre Qwen2.5-1.5B-Instruct, hereda los sesgos de la base y los del dataset de ajuste (no publicado).
- Riesgo de alucinación: elevado en un modelo de 1.5B especializado en lugares concretos; puede inventar nombres de restaurantes, direcciones o rutas de transporte.
- Limitaciones de contexto o idioma: solo inglés según los metadatos; no se especifica la ventana de contexto efectiva tras el fine-tune.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: 0 descargas y 0 likes, sin benchmarks ni documentación del proceso de entrenamiento; no se recomienda su uso en producción sin evaluación previa. La información sobre lugares y transporte puede quedar desactualizada con el tiempo.
- El modelo está limitado a Kolkata y Greater Kolkata; fuera de ese dominio su utilidad es la de la base Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/shewiser/R2k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
