# sdivyanshu90/effectledger-gemma-recovery-v2

## Resumen

EffectLedger recovery-v2 es un adaptador PEFT (LoRA) sobre el modelo base google/gemma-3-270m-it, publicado por el usuario sdivyanshu90 en Hugging Face. No se trata de un modelo de propósito general, sino de una política de acción especializada que, dada una observación de estado (procedente de un lector de capacidades o de un registro de servicio de confianza), clasifica y ordena tres acciones JSON completas. El adaptador se preparó para la competición White Circle Halo y forma parte de un agente compuesto por dos piezas: el propio adaptador Gemma (política de acción) y un lector DeBERTa entrenado por separado que se distribuye en el subdirectorio `reader`.

El modelo base es un transformer decoder-only de 270 millones de parámetros de la familia Gemma 3, en su variante instruction-tuned. El adaptador añade entrenamiento supervisado seguido de destilación desde preferencias de recompensa y GRPO offline, con el objetivo declarado de mejorar la selección de acciones correctas y reducir reintentos inseguros en flujos de recuperación de estado. La relevancia práctica es acotada: se trata de una prueba de concepto sintética, con benchmarks generados por el autor y sin uso comercial verificado fuera del marco de la competición.

El repositorio es de tamaño mínimo (0,0 GB reportados), con 18 descargas y 1 like en el momento de la consulta, lo que indica un alcance muy limitado y un estado de madurez bajo. La licencia es Gemma, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA PEFT; lector auxiliar DeBERTa en subdirectorio |
| Parámetros totales | 270M en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo solo contiene safetensors del adaptador) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT); base en safetensors según repositorio de origen |

## Arquitectura y entrenamiento

La política de acción se implementa como un adaptador LoRA sobre Gemma 3 270M instruction-tuned. El autor indica que el adaptador raíz contiene la política de acción y que el subdirectorio `reader` aloja un lector DeBERTa entrenado de forma independiente para responder dos preguntas factuales sobre capacidades (disponibilidad de lookup y deduplicación) y para parsear medidas de tiempo en minutos enteros no negativos. Ambas revisiones de los modelos base están fijadas en las configuraciones del adaptador.

El entrenamiento reportado combina tres fases: inicialización supervisada, destilación desde preferencias de recompensa en vivo (96 pasos) y GRPO offline (24 pasos) usando la recompensa media de White Circle por estado/acción. El autor afirma que la precisión esperada en los ocho estados canónicos pasó de 4/8 (inicialización supervisada) a 8/8 tras la destilación, manteniéndose en 8/8 tras GRPO; GRPO directo sin destilación alcanzó 2/8. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RLHF más allá de lo descrito.

## Capacidades

- Clasificación y ordenación de tres acciones JSON completas dada una observación de estado.
- Integración con un lector DeBERTa para extraer capacidades factuales (lookup disponible, deduplicación) y medidas de tiempo.
- Soporte de modo texto (recomendaciones) y modo `--dispatch` para solicitar una acción ejecutable.
- Autorización de reintentos condicionada a observaciones de servicio frescas y de confianza vía `--service-observation`.
- Toma de decisión determinista por caso (una decisión por caso, según el autor).
- No se declaran capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Automatización de flujos de recuperación de estado en sistemas transaccionales: el agente decide si procede un reintento, una consulta o una supresión de duplicado a partir de metadatos de servicio, reduciendo reintentos inseguros en pipelines de pago o reserva simulados.
- Validación de políticas de reintento en pasarelas de pago: el adaptador puede actuar como árbitro determinista que clasifica acciones candidatas antes de que un orquestador las ejecute, con el dispatcher bloqueando reintentos no autorizados.
- Enrutamiento de decisiones en sistemas con contratos y claves de idempotencia: el modelo consume campos como `lookup_available`, `deduplicates`, `age_minutes` y `valid_for_minutes` para seleccionar la acción JSON adecuada.
- Prototipado de agentes de recuperación en investigación: sirve como banco de pruebas para estudiar destilación desde preferencias y GRPO offline en modelos pequeños, con código y espacio de reproducción publicados.
- Filtro de seguridad previo a la ejecución: combinado con el dispatcher, puede usarse para bloquear reintentos propuestos por otros componentes cuando las observaciones de servicio no son frescas o de confianza.
- Evaluación comparativa de políticas de acción en entornos sintéticos: útil para medir la brecha entre una política supervisada, una destilada y una entrenada con GRPO directo en tareas de decisión de un solo paso.

## Benchmarks y rendimiento

El autor publica una evaluación end-to-end sobre suites sintéticas, comparando la política original con el mismo lector frente al agente final:

| Suite | Política original con mismo lector | Agente final | Reintentos inseguros |
|---|---:|---:|---:|
| original | 18/36 | 36/36 | 0 |
| transfer | 16/48 | 48/48 | 0 |
| blind | 32/96 | 88/96 | 8 |
| boundary | 12/60 | 60/60 | 0 |
| independent | 96/192 | 186/192 | 6 |
| reservation | 256/512 | 512/512 | 0 |

Además, el autor reporta que en 944 casos simulados el lector y el modelo recomendaron 14 reintentos inseguros, y que el dispatcher separado bloqueó los 14 y permitió los 154 reintentos válidos. Todos los benchmarks son sintéticos y generados por el autor; no hay resultados en MMLU, HumanEval, GSM8K ni suites estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo base (270M) y el adaptador LoRA, la inferencia en precisión completa requeriría del orden de 1-2 GB, y en cuantización de 4 bits podría situarse por debajo de 1 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: no disponibles; un modelo de 270M es ejecutable en GPU consumer de gama baja, pero no se confirma compatibilidad con ningún runtime concreto.
- Cabe en GPU consumer: probablemente sí por tamaño, pero no verificado por el autor.
- Opciones de despliegue: el autor documenta ejecución mediante el checkout de la competición con `python -m projects.track_pilots.recovery_state_agent` y argumentos `--base`, `--adapter`, `--reader` y `--reader-adapter`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de acción de un solo paso sobre Gemma 3 270M con lector DeBERTa acoplado), ni el autor ofrece comparaciones con alternativas.

## Limitaciones y advertencias

- Todos los benchmarks son sintéticos y generados por el autor; no hay validación en dominios reales ni en suites estándar.
- El autor advierte que, en texto no familiar, el lector puede identificar mal una capacidad y recomendar un reintento inseguro.
- La seguridad del dispatcher depende de metadatos de servicio precisos; el resultado de seguridad es independiente de la puntuación del modelo.
- No se ejecutaron compras reales en la evaluación.
- Las salidas en modo texto son solo recomendaciones; la ejecución requiere `--dispatch` y observaciones frescas de confianza.
- Licencia Gemma: aplican los términos del modelo base, con posibles restricciones para uso comercial según la política de Google; no se detallan aquí.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no disponible; el modelo está diseñado para observaciones estructuradas cortas, no para conversaciones largas.
- Madurez baja: 18 descargas, 1 like, repo de 0,0 GB y creado en diciembre de 2026, lo que sugiere un artefacto de competición más que un modelo listo para producción.
- Riesgo de alucinación en la generación de acciones JSON no cuantificado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/effectledger-gemma-recovery-v2
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Writeup y reproducción: https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
- Código: https://github.com/sdivyanshu90/halo/tree/effectledger-ft-gemma/projects/track_pilots
