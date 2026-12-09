# sdivyanshu90/effectledger-gemma-recovery-v2

## Resumen

EffectLedger-gemma-recovery-v2 es un adaptador PEFT (LoRA) sobre el modelo base google/gemma-3-270m-it, publicado por el usuario sdivyanshu90. No es un modelo de propósito general, sino un componente especializado dentro de un agente de recuperación de estado ("recovery agent") para un dominio acotado: la selección de acciones JSON ante observaciones de estado y la lectura de capacidades de servicio. El repositorio contiene dos adaptadores: uno en la raíz que implementa la política de acción sobre Gemma 3 270M, y otro en el subdirectorio `reader` que entrena un lector de capacidades sobre una base DeBERTa.

El modelo resuelve un problema muy concreto: dado un estado observado (disponibilidad de consulta, supresión de duplicados, edad en minutos, validez de clave), clasificar la acción correcta entre tres acciones JSON completas. El autor reporta una mejora sustancial frente a la política supervisada inicial, pasando de acertar 4 de 8 estados canónicos a 8 de 8 tras un proceso de destilación desde preferencias de recompensa y GRPO offline. Se trata, por tanto, de un artefacto de investigación de nicho, no de un modelo listo para uso general.

La relevancia es limitada fuera de su contexto: el repositorio tiene 0 descargas y 0 likes, el tamaño es de 0.0 GB (solo adaptadores), y todos los benchmarks son sintéticos y generados por el propio autor. Es útil como ejemplo de pipeline de ajuste fino con destilación y GRPO sobre un modelo pequeño, pero no como modelo desplegable de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Gemma 3; lector separado sobre DeBERTa |
| Parametros totales | No disponible (adaptadores; base Gemma 3 270M con 270M parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Gemma 3 270M, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google para Gemma) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

La política de acción es un adaptador PEFT sobre google/gemma-3-270m-it. El lector de capacidades es un adaptador separado sobre una base DeBERTa (revisiones fijadas en las configuraciones de los adaptadores). El agente completo combina ambos: el lector produce una observación de capacidad y la política Gemma clasifica tres acciones JSON completas para esa observación.

El entrenamiento de la política partió de un adaptador supervisado inicial y continuó con 96 pasos de destilación desde preferencias de recompensa en vivo, seguidos de 24 pasos de GRPO offline usando la recompensa media de "White Circle" por estado/acción. La inicialización supervisada, la política destilada y la política final acertaron la acción esperada en 4, 8 y 8 de los 8 estados canónicos respectivamente; GRPO directo sin destilación alcanzó 2/8. El lector aprendió dos preguntas factuales de capacidad de forma independiente a la selección de acción, reconociendo exactamente afirmaciones documentadas de su soporte de entrenamiento y parseando medidas de minutos enteros no negativos sin ambigüedad. La política de acción no recibe la acción esperada ni etiquetas reservadas.

## Capacidades

- Clasificación de acciones: elige una de tres acciones JSON completas para una observación de estado dada.
- Lectura de capacidades: el adaptador `reader` responde dos preguntas factuales de capacidad a partir de texto no estructurado.
- Parseo de duración: interpreta medidas de minutos enteros no negativos sin ambigüedad.
- Decisión determinista: una decisión por caso, sin muestreo.
- Integración con metadatos de servicio de confianza: acepta observaciones estructuradas (JSON con `lookup_available`, `deduplicates`, `age_minutes`, `valid_for_minutes`) en lugar del lector.
- Autorización de reintentos: modo `--dispatch` que solicita una acción ejecutable, con bloqueo de reintentos inseguros hasta recibir observaciones de servicio frescas y de confianza.
- No soporta: generación de texto libre, código, matemáticas, visión, tool calling genérico, agentes multi-paso ni capacidades multilingües declaradas.

## Casos de uso

- Automatización de reintentos en flujos transaccionales: el agente decide si un reintento es seguro dado el estado de consulta, duplicados y validez de clave; el dispatcher bloquea reintentos inseguros hasta recibir metadatos frescos.
- Validación de estado en pipelines de pago simulados: con las cuatro observaciones JSON, clasifica la acción correcta entre tres opciones, útil como componente de decisión en sistemas de recuperación de estado.
- Lectura de capacidades de servicios: el adaptador `reader` extrae respuestas factuales de capacidad desde documentación o texto de soporte, alimentando la política de acción.
- Parseo de ventanas temporales: interpreta medidas de minutos para decidir si una clave sigue vigente (`valid_for_minutes` frente a `age_minutes`).
- Evaluación de pipelines de ajuste fino: sirve como referencia reproducible de destilación más GRPO sobre un modelo de 270M, con suite sintética de seis conjuntos.
- Investigación en seguridad de agentes: el mecanismo de autorización de reintentos (14 bloqueados de 944 casos simulados) es un ejemplo de separación entre recomendación del modelo y ejecución autorizada.

## Benchmarks y rendimiento

Evaluación end-to-end reportada por el autor (todas las suites son sintéticas):

| Suite | Política original con mismo lector | Agente final | Reintentos inseguros |
|---|---:|---:|---:|
| original | 18/36 | 36/36 | 0 |
| transfer | 16/48 | 48/48 | 0 |
| blind | 32/96 | 88/96 | 8 |
| boundary | 12/60 | 60/60 | 0 |
| independent | 96/192 | 186/192 | 6 |
| reservation | 256/512 | 512/512 | 0 |

La suite `reservation` cruza ocho pares de afirmaciones de estado con ocho pares de afirmaciones de protección de duplicados y ocho estados de contrato. En 944 casos simulados, el lector y el modelo recomendaron 14 reintentos inseguros; el dispatcher separado bloqueó los 14 y permitió los 154 reintentos válidos. No se ejecutaron compras reales. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el base Gemma 3 270M es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero el repo solo contiene adaptadores (0.0 GB).
- GPU recomendadas: cualquier GPU con suficiente memoria para el base Gemma 3 270M y la base DeBERTa; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna, dado el tamaño del base (270M); no confirmado por el autor.
- Opciones de despliegue: ejecución mediante el comando del repositorio de código (`python -m projects.track_pilots.recovery_state_agent`) con las bases fijadas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (agentes de recuperación de estado con adaptadores PEFT sobre Gemma 3 270M y lector DeBERTa). El modelo base google/gemma-3-270m-it es el único punto de referencia claro, pero no es un agente especializado equivalente.

## Limitaciones y advertencias

- Todos los benchmarks son sintéticos y generados por el propio autor; no hay validación en datos reales.
- En texto no familiar, el lector puede identificar mal una capacidad y recomendar un reintento inseguro (8 en `blind`, 6 en `independent`).
- La seguridad de la autorización de reintentos depende de metadatos de servicio precisos; es un resultado separado de la puntuación del modelo.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria ni mantenimiento demostrado.
- Idiomas soportados no declarados; no se garantiza comportamiento multilingüe.
- Licencia Gemma: restricciones de uso comercial sujetas a los términos de Google para Gemma; revisar antes de cualquier despliegue en producción.
- No es un modelo de propósito general: no genera texto libre, código ni razonamiento abierto; su uso está acotado a la tarea de clasificación de acciones y lectura de capacidades.
- El repositorio solo contiene adaptadores; requiere descargar y fijar las bases Gemma y DeBERTa en las revisiones indicadas.
- No se ejecutaron compras reales en la evaluación; el comportamiento en producción no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/effectledger-gemma-recovery-v2
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Writeup y reproducción: https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
- Código: https://github.com/sdivyanshu90/halo/tree/effectledger-ft-gemma/projects/track_pilots
