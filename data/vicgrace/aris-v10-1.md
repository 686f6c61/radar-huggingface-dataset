# Vicgrace/ARIS-V10.1

## Resumen

ARIS V10.1 es un ajuste fino de Qwen2.5-1.5B-Instruct orientado a un nicho muy concreto: asistencia agronómica offline para pequeños agricultores de Nigeria. Lo desarrolla el usuario Vicgrace y se distribuye con licencia CC-BY-4.0. El modelo parte de la arquitectura transformer densa de Qwen2.5, con 1.543.714.304 parámetros, y se ha especializado mediante QLoRA sobre un corpus propio de 2.448 registros agronómicos nigerianos.

La propuesta de valor es la inferencia local en hardware muy modesto: el autor publica un GGUF Q4_K_M pensado para equipos de 8 GB de RAM y 4 vCPU sin conexión a internet. Esto encaja con escenarios rurales donde no hay conectividad ni GPU, y donde un modelo pequeño cuantizado en llama.cpp puede ejecutarse en un portátil o en una placa de bajo consumo.

El modelo cubre inglés y pcm (pidgin nigeriano), lo que refuerza su enfoque local. No obstante, la información pública es escasa: no hay benchmarks, no se detalla la composición del dataset de ajuste fino ni el proceso de alineación posterior, y el número de descargas (176) y likes (1) indica una adopción muy limitada. Es una ficha de interés para quien busque un ejemplo de ajuste fino de dominio con QLoRA sobre un modelo pequeño, más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors en el repo |
| Idiomas soportados | en, pcm (pidgin nigeriano) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/Qwen2.5-1.5B-Instruct` (revisión `3d254dbee5e3beae81bb8a717ad3a03427a09d26`), por lo que hereda la arquitectura transformer densa de Qwen2.5 con 1.500 millones de parámetros. El entrenamiento se realizó con QLoRA, con rango r=64 y alpha=128, sobre 2.448 registros agronómicos nigerianos generados internamente ("in-house"), con pérdida calculada solo sobre la respuesta (response-only loss) y durante 2 épocas.

No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo una fase posterior de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA. La cuantización publicada es Q4_K_M en formato GGUF, orientada a llama.cpp y a hardware de 8 GB de RAM y 4 vCPU sin conexión.

## Capacidades

- Generación de texto conversacional en inglés y pidgin nigeriano.
- Asesoramiento agronómico de dominio: el ajuste fino se centra en consultas agrícolas para pequeños productores nigerianos.
- Inferencia offline: el GGUF Q4_K_M está pensado para ejecutarse sin conexión en llama.cpp.
- Conversación multi-turno heredada del modelo base instruct.
- Soporte de tool calling y function calling: no documentado en la model card; no se puede confirmar.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas a en y pcm según los metadatos.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistencia agronómica offline en zonas rurales: el modelo se ejecuta en llama.cpp sobre un equipo de 8 GB de RAM y 4 vCPU, sin conexión, respondiendo consultas sobre cultivos, plagas o fertilización en inglés o pidgin nigeriano.
- Despliegue en portátiles de campo o placas de bajo consumo: al publicarse en GGUF Q4_K_M, puede integrarse en dispositivos sin GPU para consultas puntuales durante visitas a explotaciones.
- Formación de extensionistas agrícolas: serviría como base para un asistente conversacional de apoyo que responda dudas frecuentes en pidgin, acercando la información a productores con baja alfabetización en inglés.
- Prototipado rápido de asistentes de dominio: el par QLoRA + GGUF sirve como plantilla reproducible para adaptar un modelo de 1,5 B a un vertical concreto con pocos recursos de entrenamiento.
- Investigación sobre ajuste fino de bajo coste: útil para estudiar cómo se comporta un modelo pequeño tras QLoRA con 2.448 ejemplos y 2 épocas en una tarea de nicho.
- Evaluación de cobertura lingüística en pidgin: permite experimentar con generación en pcm sobre un modelo que originalmente no lo prioriza, midiendo la degradación respecto al inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor indica un objetivo de 8 GB de RAM y 4 vCPU con el GGUF Q4_K_M; un modelo de 1,5 B en Q4_K_M ocupa aproximadamente 1 GB de pesos, por lo que el resto del presupuesto se destina a contexto y overhead del runtime.
- GPU recomendadas: no documentadas; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM es suficiente para el GGUF cuantizado.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU pura.
- Opciones de despliegue: llama.cpp (formato publicado); vLLM, TGI u Ollama no están confirmados en la model card, aunque Ollama puede importar GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ARIS V10.1 | 1,5 B | no disponible | CC-BY-4.0 | Agronomía Nigeria, offline | HF (safetensors + GGUF) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según su model card) | Apache-2.0 | Instrucción general | HF |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens (según su model card) | Apache-2.0 | Instrucción general, eficiente | HF |
| Gemma 2 2B Instruct | 2,6 B | 8.192 tokens (según su model card) | Términos de Gemma | Instrucción general | HF |

La comparación es aproximada: ARIS V10.1 no publica benchmarks, por lo que no puede contrastarse su rendimiento frente a estos modelos generalistas. Su ventaja es la especialización de dominio y el despliegue offline; su desventaja, la falta de datos de evaluación y una licencia más restrictiva que Apache-2.0.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en tareas agronómicas es desconocido.
- El dataset de ajuste fino es pequeño (2.448 registros) y propietario; el riesgo de sobreajuste y de respuestas poco generalizables es alto.
- Riesgo de alucinación en recomendaciones agronómicas: un modelo de 1,5 B ajustado con pocos datos puede inventar dosis, plaguicidas o prácticas de cultivo; no debe usarse como única fuente en decisiones que afecten a cosechas.
- Cobertura lingüística limitada a inglés y pidgin nigeriano; el español y otros idiomas no están soportados de forma fiable.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar también las condiciones del modelo base Qwen2.5.
- Adopción muy baja (176 descargas, 1 like): no hay comunidad ni validación externa.
- La model card no documenta el contexto máximo efectivo ni el proceso de alineación; no se recomienda para producción sin una evaluación propia.
- El pipeline no está declarado en Hugging Face, lo que complica el uso directo vía `transformers` sin configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vicgrace/ARIS-V10.1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
