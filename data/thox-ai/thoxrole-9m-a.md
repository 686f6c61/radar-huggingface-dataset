# Thox-ai/ThoxRole-9M-A

## Resumen

ThoxRole-9M-A es un modelo de lenguaje de 9 millones de parámetros desarrollado por THOX.ai, concebido como el modelo de rol de dispositivo para ThoxKey, un dispositivo de hardware orientado a inferencia local. Se trata de un ajuste fino de ThoxMicro-1bit-9M, un modelo entrenado desde cero sin base externa, y emplea la arquitectura BitNet b1.58 con pesos ternarios en {-1, 0, +1} y activaciones int8. Su función es muy acotada: gestionar comandos locales del dispositivo, responder a preguntas de identidad y delegar el resto de consultas en lugar de inventar respuestas.

El modelo es relevante por su enfoque radicalmente distinto al de los LLM convencionales: en lugar de maximizar capacidades generales, prioriza la ejecución totalmente offline en hardware de muy baja potencia y la contención de la fabricación de datos. La model card reporta cero fabricaciones en prompts de retención sobre hechos de empresa en conjuntos de evaluación reservados, precisamente porque el corpus de entrenamiento no contiene hechos de empresa que repetir.

Con 8.917.248 parámetros y un peso de apenas 3,80 MB, se distribuye en safetensors, GGUF (Q8_0, TQ1_0, TQ2_0) y un artefacto propietario TERN1 para el runtime de firmware. La licencia es Apache 2.0 y el idioma principal es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 (transformer con pesos ternarios en {-1, 0, +1} y activaciones int8) |
| Parametros totales | 8.917.248 (9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, TQ1_0 (ternaria), TQ2_0 (ternaria); artefacto TERN1 |
| Idiomas soportados | en (inglés); calidad inferior en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0, TQ1_0, TQ2_0), TERN1 |

## Arquitectura y entrenamiento

ThoxRole-9M-A es un ajuste fino (fine-tune) de ThoxMicro-1bit-9M, un modelo THOX entrenado desde cero sin base externa. La arquitectura sigue el paradigma BitNet b1.58, en el que los pesos se cuantizan a valores ternarios {-1, 0, +1} y las activaciones se mantienen en int8, lo que reduce drásticamente el tamaño del modelo y el coste computacional en inferencia. El repositorio incluye pesos completos y tokenizador.

El procedimiento de entrenamiento se describe en la model card como un fine-tune THOX sobre el modelo base, sin que se detallen el número de tokens, la composición exacta del corpus ni si hubo etapas de RLHF o DPO. La card menciona que el entrenamiento incluyó TinyStories, distribuido bajo licencia CDLA-Sharing-1.0, que gobierna el dataset en sí. No se declara ningún entrenamiento adicional más allá de lo descrito en la propia card.

## Capacidades

- Generación de texto en inglés orientada a comandos locales del dispositivo ThoxKey.
- Respuesta a preguntas de identidad: el modelo se nombra a sí mismo cuando se le pregunta.
- Delegación controlada: ante consultas fuera de su rol, deriva en lugar de inventar respuestas.
- Ejecución totalmente offline en el dispositivo, sin dependencia de red.
- Compatibilidad con llama.cpp y Ollama para validación en host (archivo Q8_0).
- Soporte de runtime de firmware mediante el artefacto TERN1.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Comandos locales en ThoxKey: el modelo interpreta y ejecuta instrucciones de dispositivo en el propio hardware, sin conexión, gracias a su peso de 3,80 MB y a la cuantización ternaria.
- Respuestas de identidad del dispositivo: cuando el usuario pregunta quién es o qué modelo lleva el dispositivo, ThoxRole-9M-A responde con su propia identidad, una función que requiere un modelo embebido y no una API remota.
- Contención de alucinaciones en asistentes de dispositivo: al no contener hechos de empresa en su corpus, el modelo deriva las consultas fuera de alcance, lo que lo hace adecuado como capa de enrutamiento en flujos local-first.
- Validación en host con llama.cpp: el archivo Q8_0 permite probar el comportamiento del modelo en un ordenador antes de flashearlo en el firmware, integrable en pipelines de CI para regresión de comportamiento.
- Despliegue en dispositivos de gama baja: encaja en los presupuestos de memoria de ThoxAir (2 GB), ThoxMini y ThoxClip (7 GB) y ThoxUltra (10 GB) según los cálculos de la card, lo que habilita asistentes locales en hardware restringido.
- Pruebas de concepto de modelos ternarios: sirve como caso de estudio reproducible de BitNet b1.58 para investigadores que quieran evaluar el paradigma ternario en un modelo pequeño y de licencia permisiva.
- Integración vía Ollama: la card indica `ollama run Thox-ai/thoxrole-9m-a`, lo que facilita prototipado rápido en entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún resultado THOX GATE49 para este modelo. El único dato de evaluación registrado es cero fabricaciones en prompts de retención sobre hechos de empresa, por diseño. Tampoco se declara ninguna cifra de throughput ni latencia, y la card señala que el modelo no ha sido medido en el hardware objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,01 GB para todos los formatos publicados (Q8_0: 9.771.104 B; TQ2_0: 6.252.640 B; TQ1_0: 5.933.152 B; TERN1: 4.420.028 B).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y en hardware de dispositivo, no para GPU de datacenter.
- Cabe en cualquier GPU consumer e incluso en dispositivos integrados; la card calcula compatibilidad con ThoxAir (presupuesto de 2 GB), ThoxMini y ThoxClip (7 GB) y ThoxUltra (10 GB) tras ThoxOS y margen de cabeza.
- Opciones de despliegue: llama.cpp (Q8_0 y ternarios TQ1_0/TQ2_0 con una build reciente), Ollama (solo Q8_0; Ollama no carga GGUF ternarios), runtime TERN1 para firmware, y ejecución en host con 4 GB o más de RAM para ThoxKey.
- Latencia y throughput: no disponibles; la card declara que no se ha medido en el hardware objetivo y no reclama ninguna cifra.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (modelos ternarios de menos de 10M de parámetros para dispositivo). El modelo base ThoxMicro-1bit-9M es el único pariente directo documentado, y la card no ofrece una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo muy pequeño (3,80 MB de pesos) para un rol estrecho: deriva en lugar de responder cualquier consulta fuera de los comandos locales.
- No medido en el hardware objetivo: no se reclama ninguna cifra de rendimiento ni de latencia.
- Sesgos y comportamiento reflejan los datos de entrenamiento, mayoritariamente en inglés; la calidad en otros idiomas es inferior.
- Riesgo de alucinación mitigado por diseño en el dominio de hechos de empresa, pero no evaluado de forma general con benchmarks públicos.
- Fuera de alcance: decisiones médicas, legales, financieras, de seguridad crítica u otras de alto riesgo sin revisión humana, y control no supervisado de dispositivos físicos sin paso de confirmación.
- Ollama no puede cargar los GGUF ternarios (TQ1_0/TQ2_0); para ejecución en host debe usarse el archivo Q8_0.
- Licencia Apache 2.0 permisiva para uso comercial, pero el dataset TinyStories incluido en el entrenamiento está bajo CDLA-Sharing-1.0, que gobierna el dataset en sí.
- Estado declarado como modelo de investigación (RESEARCH MODEL), no como producto validado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxRole-9M-A
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Sitio de THOX.ai: https://www.thox.ai
