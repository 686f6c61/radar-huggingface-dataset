# Sirgijoe/Hooah-Qwen3.5-9B

## Resumen

Hooah-Qwen3.5-9B es un ajuste fino del modelo base Qwen3.5-9B, desarrollado por el usuario Sirgijoe, orientado a la generación de programas en Hooah, un lenguaje de programación diseñado específicamente para que modelos de IA de pequeño tamaño puedan escribir código correcto y legible por humanos. El modelo se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M) y está pensado para ejecutarse en entornos de consumo mediante Ollama.

El modelo se encuentra en fase beta y su autor advierte explícitamente de que sigue en entrenamiento, por lo que los resultados cambiarán con el tiempo manteniendo el mismo nombre de repositorio. Su funcionamiento depende de forma crítica de que se incluya el manual de campo (field manual, `docs/FM.md`) en el system prompt; sin él, el modelo mezcla sintaxis de otros lenguajes y no produce código Hooah válido.

Con 9.197.093.888 parámetros totales y un tamaño de repositorio de 5,8 GB, se posiciona como una opción ligera para tareas de generación de código en un dominio muy específico. Su relevancia actual es limitada y experimental: no hay descargas ni interacciones registradas, y su utilidad práctica está acotada al ecosistema Hooah.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.200 millones de parámetros, y se ha ajustado mediante fine-tuning supervisado sobre tareas de programación en Hooah. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo sigue en entrenamiento (fase beta) y que los archivos se reemplazarán manteniendo el nombre del repositorio.

La innovación principal no reside en la arquitectura, sino en el dominio: Hooah es un lenguaje concebido para que modelos pequeños generen código correcto y legible. El ajuste fino enseña al modelo la sintaxis de Hooah v3 exclusivamente tal como aparece en el manual de campo, que debe inyectarse en el system prompt en cada petición. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de programas en Hooah v3, condicionada a la presencia del manual de campo en el system prompt.
- Generación de código en un dominio restringido: no se documentan capacidades generales de razonamiento, matemáticas o visión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el flujo descrito es de un intento más una ronda de reparación.
- Capacidades multilingües: no disponibles; el modelo está especializado en Hooah y, sin el manual, mezcla sintaxis de otros lenguajes.
- Capacidad especial: reparación de código tras fallo de tests (una ronda de repair documentada en el benchmark).

## Casos de uso

- Generación de programas Hooah en pipelines experimentales: el modelo escribe código en Hooah v3 cuando se le proporciona el manual de campo en el system prompt, lo que permite prototipar programas en este lenguaje sin escribir la sintaxis a mano.
- Reparación automática de código: el flujo documentado incluye una ronda de reparación tras el fallo de tests, útil para integrar el modelo en un bucle de test-repair sobre el compilador `hua test`.
- Evaluación de lenguajes orientados a IA: sirve como banco de pruebas para investigar si un lenguaje diseñado para modelos pequeños mejora la tasa de acierto frente a lenguajes convencionales.
- Despliegue local en hardware de consumo: al distribuirse como GGUF Q4_K_M de 5,8 GB, puede ejecutarse con Ollama en equipos con GPU de gama media o incluso en CPU, lo que facilita experimentación sin infraestructura dedicada.
- Generación de código asistida en entornos educativos: el manual de campo actúa como especificación explícita, lo que permite estudiar cómo un modelo sigue una sintaxis documentada paso a paso.
- Selección best-of-several-tries: dado que el modelo suele producir código casi correcto, generar varias muestras y filtrar con `hua test` es un patrón práctico para obtener programas válidos.

## Benchmarks y rendimiento

Resultados del benchmark Val-104 publicado por el autor (104 tareas Hooah retenidas, 100 con tests, un intento más una ronda de reparación, temperatura 0,6, compilador actual; margen de error aproximado de ±10 puntos):

| Metrica | Aciertos (de 100) |
|---|---|
| Primer intento | 43 |
| Tras una ronda de reparación | 44 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor señala que el modelo suele escribir código casi correcto que falla algún test, por lo que best-of-several-tries y la reparación mejoran notablemente el resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con la cuantización Q4_K_M distribuida (5,8 GB de pesos más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también cabe en A100/H100 para despliegues mayores.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: Ollama (comando documentado `ollama run hf.co/Sirgijoe/Hooah-Qwen3.5-9B`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requerirían pesos en safetensors no publicados en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooah-Qwen3.5-9B | 9,2 B | no disponible | Generación de código Hooah (beta) | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | Propósito general | Apache-2.0 | safetensors y derivados |
| Otros fine-tunes de código sobre Qwen3.5-9B | no disponible | no disponible | Generación de código general | según autor | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. La comparación directa con el modelo base en tareas Hooah no está publicada.

## Limitaciones y advertencias

- Fase beta: el modelo sigue en entrenamiento y los archivos se reemplazarán sin cambiar el nombre del repositorio; los resultados variarán.
- Dependencia crítica del manual de campo: sin `docs/FM.md` en el system prompt, el modelo mezcla sintaxis de otros lenguajes y no genera Hooah válido.
- Solo conoce la sintaxis de Hooah v3 tal como aparece en el manual; cambios en el lenguaje pueden invalidar su comportamiento.
- Tasa de acierto baja: 43-44 sobre 100 en Val-104, con margen de error de ±10 puntos; no es apto para producción sin verificación con `hua test`.
- Riesgo de alucinación en código: el autor advierte que produce código casi correcto que falla tests, lo que exige validación automática.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la calidad beta y la dependencia del manual desaconsejan su uso en producción.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sirgijoe/Hooah-Qwen3.5-9B
- Repositorio del lenguaje Hooah (código fuente, compilador y manual): https://github.com/sirgijoe/hooah
- Manual de campo: https://github.com/sirgijoe/hooah/blob/main/docs/FM.md
- Registro de benchmarks: `docs/BENCHMARK-LEDGER.md` en el repositorio de Hooah
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
