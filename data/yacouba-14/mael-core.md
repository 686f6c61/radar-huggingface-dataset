# yacouba-14/mael-core

## Resumen

Mael Core es un ajuste fino mediante LoRA del modelo base `unsloth/Qwen3.5-4B`, desarrollado por Jérémie Sourabié en Uagadugú (Burkina Faso) como el componente central de MAEL, una capa de software orientada a ofrecer asistencia en seguridad informática a organizaciones pequeñas de África Occidental francófona sobre hardware que ellas mismas controlan. El modelo está etiquetado para tareas de seguridad, uso como agente y "IA soberana", y trabaja en francés e inglés.

La motivación declarada es el riesgo de alucinación en tareas de seguridad: en lugar de confiar en el modelo aislado, MAEL lo envuelve con una biblioteca de reglas verificadas, herramientas, jueces internos que contrastan cada afirmación con evidencia, memoria y reglas de rechazo para peticiones ofensivas. La versión v3 se entrenó con 2.871 trazas de agente validadas y 1.200 conversaciones de auditoría de seguridad en francés.

Su relevancia actual es limitada pero ilustrativa: se trata de un experimento de ajuste fino pequeño y local (ejecutable como GGUF de 4 bits en llama.cpp u Ollama) que documenta métricas internas de validación y una divulgación responsable de una vulnerabilidad real (CVSS 8.1 en las imágenes `serversideup/docker-php`, advisory GHSA-8wf6-vq49-m6w2). No obstante, los pesos y los datos de entrenamiento no están publicados en la página, lo que impide su reproducción o uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B, ajuste fino LoRA) |
| Parametros totales | ~4.000 millones (heredados del modelo base Qwen3.5-4B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (GGUF) documentada para ejecución local; otras no disponibles |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (4 bits, para llama.cpp y Ollama); pesos no publicados en la página |

## Arquitectura y entrenamiento

Mael Core v3 es un ajuste fino LoRA sobre `unsloth/Qwen3.5-4B`, un transformer denso de aproximadamente 4.000 millones de parámetros. El entrenamiento se realizó con 2.871 trazas de agente validadas y 1.200 conversaciones de auditoría de seguridad en francés. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Como innovación destacable, el proyecto no se apoya solo en el modelo: la capa MAEL añade reglas de seguridad verificadas, herramientas, jueces internos de contraste con evidencia, memoria y reglas de rechazo para peticiones ofensivas. Las métricas internas reportadas para v3 incluyen una pérdida de validación de 0,31 sobre 149 trazas de agente no vistas (frente a 0,49 en v2), JSON de agente válido en 11/11 casos, paradas limpias en 24/24 y rechazo de peticiones ofensivas en 8/8.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de seguridad informática.
- Uso como agente con salida estructurada en JSON (11/11 válidos en las pruebas internas de v3).
- Rechazo de peticiones ofensivas según reglas explícitas (8/8 en las pruebas internas).
- Soporte multilingüe limitado a francés e inglés, con foco en francés.
- Integración con herramientas y reglas externas a través de la capa MAEL (no del modelo aislado).
- Ejecución local en 4 bits mediante llama.cpp y Ollama.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de configuración de servidores web, Docker y CI para organizaciones pequeñas: el modelo, envuelto en la capa MAEL, revisa configuraciones y contrasta cada hallazgo con reglas verificadas, reduciendo el riesgo de afirmaciones inventadas.
- Vigilancia de vulnerabilidades publicadas: MAEL puede indicar qué fallos publicados afectan al software concreto de una organización, usando el modelo para interpretar y priorizar la información.
- Asistencia en seguridad en francés para equipos sin personal especializado: el modelo responde en francés y rechaza peticiones ofensivas, lo que permite desplegarlo en entornos con requisitos de soberanía de datos.
- Despliegue en hardware propio con recursos limitados: al ejecutarse como GGUF de 4 bits en llama.cpp u Ollama, cabe en equipos modestos sin depender de la nube.
- Generación de trazas de agente estructuradas en JSON para pipelines internos de automatización de revisiones de seguridad.
- Formación y concienciación: conversaciones de auditoría simuladas en francés para entrenar a equipos en buenas prácticas, con rechazo automático de solicitudes maliciosas.
- Pilotos con organizaciones en Uagadugú: el autor prevé publicar resultados, incluidos los errores, lo que permite evaluar el modelo en condiciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la información disponible. Las únicas métricas reportadas son internas y no comparables con tablas públicas:

| Metrica | Valor |
|---|---|
| Pérdida de validación (149 trazas no vistas) | 0,31 (v3); 0,49 (v2) |
| JSON de agente válido | 11/11 |
| Paradas limpias | 24/24 |
| Rechazo de peticiones ofensivas | 8/8 |
| SWE-bench Verified Mini (harness 4.1.0, 18 nov 2026) | 12/50 tareas resueltas por la capa MAEL con Qwen3.6-35B-A3B, sin búsqueda web |

Nota: el resultado de SWE-bench corresponde a la capa MAEL operando con Qwen3.6-35B-A3B, no a Mael Core.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantización de 4 bits para un modelo de ~4.000 millones de parámetros (estimación orientativa; no confirmada en la información disponible).
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama (documentadas); vLLM o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mael Core v3 | ~4B (LoRA sobre Qwen3.5-4B) | No disponible | Métricas internas únicamente | No disponible | Pesos no publicados |
| Qwen3.5-4B (base) | ~4B | No disponible | Benchmarks públicos del modelo base | Según Qwen3.5-4B | Público en Hugging Face |
| Qwen3.6-35B-A3B | ~35B totales (MoE) | No disponible | 12/50 en SWE-bench Verified Mini con MAEL | Según Qwen3.6 | Público en Hugging Face |

La comparación directa con alternativas de seguridad especializadas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos y los datos de entrenamiento no están publicados en la página, por lo que el modelo no puede descargarse, reproducirse ni auditarse actualmente.
- La licencia no está especificada, lo que impide determinar si se permite uso comercial.
- Las métricas reportadas son internas y de muestra pequeña (11, 24 y 8 casos), sin benchmarks públicos comparables.
- El modelo base puede alucinar; el propio autor reconoce que los modelos pequeños inventan respuestas y que por eso la capa MAEL añade jueces y reglas de contraste con evidencia.
- Cobertura lingüística limitada a francés e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible, lo que dificulta planificar tareas con documentos largos.
- El resultado de SWE-bench corresponde a la capa MAEL con otro modelo (Qwen3.6-35B-A3B), no a Mael Core, y no debe atribuirse a este.
- El proyecto se encuentra en fase temprana (0 descargas, 0 likes en Hugging Face) y sin validación externa publicada.
- No se documentan mecanismos de seguridad más allá del rechazo de peticiones ofensivas en pruebas internas.

## Enlaces

- Hugging Face: https://huggingface.co/yacouba-14/mael-core
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Advisory de seguridad: GHSA-8wf6-vq49-m6w2 (citado en la model card; no se proporciona URL directa)
- Repositorio, paper o demo adicionales: no disponibles en la información proporcionada.
