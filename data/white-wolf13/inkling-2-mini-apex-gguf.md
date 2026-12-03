# White-Wolf13/Inkling-2-Mini-APEX-GGUF

## Resumen

Inkling-2-Mini-APEX-GGUF es una colección de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario White-Wolf13. El modelo original es un MoE disperso de aproximadamente 26.070 millones de parámetros con arquitectura `inkling2_loop`, desarrollado por Thinking Machines. Esta colección no modifica el modelo base: cada fichero es una única pasada de cuantización ajustada manualmente sobre el maestro en BF16, guiada por una importance matrix calculada sobre un corpus de calibración predominantemente inglés con algo de polaco y chino.

La relevancia de esta ficha reside en que ofrece el modelo en formatos ejecutables en hardware de consumo mediante llama.cpp, con seis builds que van de 17,79 GiB (5,86 BPW) a 11,06 GiB (3,64 BPW). La arquitectura del modelo base combina 48 bloques, de los cuales 24 son bloques MoE con 128 expertos enrutados cada uno (top-8 activo, sin experto compartido) y 24 son bloques de atención completa, con un núcleo recurrente que reejecuta los bloques centrales en cada pasada. El contexto nativo declarado es de 1M de tokens y el vocabulario de 201k entradas.

El interés práctico del modelo es doble: por un lado, la ventana de contexto de 1M tokens; por otro, que los expertos enrutados concentran aproximadamente el 94% de la masa de pesos, lo que hace muy eficaz el offload de expertos a RAM del sistema y permite ejecutarlo en GPUs de 12 GB y 16 GB con partición híbrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso `inkling2_loop`: 48 bloques (24 MoE + 24 de atención completa), núcleo recurrente que reejecuta los bloques centrales |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | top-8 de 128 expertos enrutados por bloque MoE; sin experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | GGUF APEX-I con perfiles por tensor: 5,86 / 5,41 / 4,83 / 4,48 / 4,10 / 3,64 BPW |
| Idiomas soportados | en, multilingual, pl (corpus de calibración: inglés predominante, algo de polaco y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original presumiblemente safetensors (no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida y recurrente: 48 bloques en total, alternando 24 bloques MoE con 128 expertos enrutados cada uno (top-8 activo, sin experto compartido) y 24 bloques de atención completa. Un núcleo recurrente ("loopy") reejecuta los bloques centrales en cada pasada, lo que aporta profundidad efectiva sin incrementar linealmente el coste. El vocabulario es de 201k entradas y la ventana de contexto nativa alcanza 1M de tokens. Los expertos enrutados concentran aproximadamente el 94% de la masa de pesos, un reparto que favorece el offload selectivo de expertos a RAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card de esta colección indica únicamente que el modelo base no fue modificado: no hay fine-tuning ni merges, y cada build es una pasada única de cuantización sobre el maestro en BF16. La innovación técnica destacable de esta publicación es el enfoque APEX-I: en lugar de una rejilla de bits uniforme, se aplica un perfil de precisión por tensor ajustado a mano, guiado por importance matrix, manteniendo en precisión completa los routers MoE, las escalas de normalización y los controles de estado del bucle recurrente en todos los builds.

## Capacidades

- Generación de texto conversacional y razonamiento, con control nativo de esfuerzo de razonamiento ("reasoning-effort") embebido en la plantilla de chat del GGUF.
- Razonamiento multi-paso y modos de pensamiento extendido, según la etiqueta `reasoning` del modelo.
- Procesamiento de contextos muy largos gracias a la ventana nativa de 1M tokens.
- Capacidades multilingües declaradas (inglés, multilingüe y polaco en las etiquetas; calibración con inglés, polaco y chino).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio.
- No se ha confirmado en la información disponible soporte de tool calling, function calling, visión, audio ni agentes.

## Casos de uso

- Análisis de documentación extensa: con 1M tokens de contexto nativo, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extracción.
- Asistente conversacional multi-turno: la plantilla de chat embebida y el control de esfuerzo de razonamiento permiten ajustar la profundidad de respuesta según el caso, útil en atención al cliente con historiales largos.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el build PRO (17,79 GiB, 5,86 BPW) cabe entero en VRAM y ofrece la mayor fidelidad de la suite para tareas de razonamiento sensibles a la precisión.
- Inferencia en GPUs de 12 GB: con el build NANO y partición híbrida (tronco y atención en GPU, expertos en RAM del sistema), se sostienen aproximadamente 30 tok/s a 165k de contexto, adecuado para prototipos y uso local.
- Procesamiento por lotes en servidores con llama.cpp: los builds COMPACT y MINI permiten equilibrar calidad y huella de memoria en pipelines de generación masiva.
- Investigación sobre cuantización: la colección sirve como referencia para estudiar el impacto de perfiles por tensor guiados por importance matrix frente a cuantizaciones uniformes, al mantener routers y estados recurrentes en precisión completa.
- Aplicaciones en polaco o entornos multilingües: el corpus de calibración incluye polaco, lo que reduce la degradación en ese idioma respecto a calibraciones solo en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una medida de rendimiento: en una GPU de 12 GB, el build NANO sostiene aproximadamente 30 tok/s a 165k de contexto con los expertos ocupando unos 10 GiB de RAM del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,79 GiB (PRO), 16,42 GiB (QUALITY), 14,68 GiB (BALANCED), 13,61 GiB (COMPACT), 12,46 GiB (MINI) y 11,06 GiB (NANO) para los pesos; añadir overhead de contexto KV.
- GPU de 24 GB: cualquier build hasta PRO cabe completamente en GPU; BALANCED permite contexto muy largo.
- GPU de 16 GB: BALANCED con contexto largo, o COMPACT y MINI con offload de expertos.
- GPU de 12 GB: NANO con partición híbrida (tronco y atención en GPU, expertos en RAM del sistema, ~10 GiB de RAM ocupada).
- No se especifican GPU concretas (A100, H100, RTX 4090); la model card razona por capacidad de VRAM.
- Opciones de despliegue: llama.cpp (requiere build reciente con soporte `inkling2_loop`) y LM Studio, que aplica la plantilla de chat automáticamente.
- Throughput conocido: ~30 tok/s con NANO a 165k de contexto en GPU de 12 GB. Latencia de otros builds no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan validar la calidad de los builds cuantizados frente al modelo base en precisión completa.
- El corpus de calibración es predominantemente inglés con algo de polaco y chino; el rendimiento en otros idiomas puede degradarse más de lo habitual.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos específicos de evaluación en la información disponible.
- La cuantización a 3,64 BPW (NANO) implica pérdida de fidelidad respecto a builds superiores; conviene validar la tarea concreta antes de usarlo en producción.
- Requiere una versión reciente de llama.cpp con soporte de `inkling2_loop`; versiones antiguas no cargarán el modelo.
- La partición híbrida con expertos en RAM del sistema introduce latencia dependiente del ancho de banda de memoria; el rendimiento de ~30 tok/s corresponde a un escenario concreto (NANO, 12 GB, 165k de contexto).
- Licencia Apache-2.0 en el modelo base, lo que permite uso comercial; no obstante, conviene verificar los términos del modelo base original antes de desplegarlo en producción.
- El repositorio tiene 0 likes y 2.402 descargas en el momento de la consulta; es una publicación de terceros, no oficial de Thinking Machines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/White-Wolf13/Inkling-2-Mini-APEX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Metodología apex-quant: https://github.com/mudler/apex-quant
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
