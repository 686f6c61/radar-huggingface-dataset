# SourceHat-Labs/Inkling-2-Mini-EXL3-8.6bpw-abliterated

## Resumen
Inkling-2-Mini-EXL3-8.6bpw-abliterated es una cuantización EXL3 a 8,6 bits por peso (bpw) del modelo base post-entrenado thinkingmachines/Inkling-2-Mini, publicada por SourceHat-Labs. La conversión no añade entrenamiento: parte de un checkpoint original ya empaquetado en NVFP4 y MXFP8 mixto y lo repaqueta con expertos enrutados EXL3 a 8,0 bpw, manteniendo la cabeza de salida original en BF16. Sobre esa base se aplica una ablation de rechazo (abliteration) mediante el modificador ARA de Heretic sobre las proyecciones de salida de atención (`o_proj`) en las capas 2 a 20.

El resultado es un checkpoint de solo pesos de 28.366.156.800 bytes de payload tensorial (8,600230 bpw efectivos), más 327.863.072 bytes del borrador nativo INT8 DSpark. La abliteración se seleccionó del ensayo 43 de un estudio de 100 ensayos, con una tasa de rechazo del 4 % frente a un 80 % de línea base y una divergencia KL de 0,0026. El modelo está pensado para servir dos peticiones activas en 48 GiB de VRAM o cuatro en 64 GiB.

Su relevancia es acotada pero específica: es una variante reducida en memoria de un modelo con decodificador de tres pasadas fijas, expertos EXL3, visión y borrador DSpark nativo, orientada a despliegues con presupuesto de VRAM ajustado y a casos donde se requiere reducir el comportamiento de rechazo. Requiere un runtime consciente de Inkling que no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de tres pasadas fijas con expertos EXL3 (derivada del modelo base Inkling-2-Mini) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 8,600230 bpw efectivos (expertos enrutados a 8,0 bpw), cabeza de salida en BF16, borrador DSpark en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy del modelo base) |
| Formato de pesos | safetensors (weight-only checkpoint) |

## Arquitectura y entrenamiento
El modelo hereda del base thinkingmachines/Inkling-2-Mini una arquitectura de decodificador de tres pasadas fijas con expertos enrutados y soporte de visión, según se deduce de las referencias del README a "fixed three-pass decoder, EXL3 experts, vision and native DSpark". La cuantización EXL3 se aplica a los expertos enrutados a 8,0 bpw, mientras que la cabeza de salida permanece en BF16. El checkpoint incluye un borrador DSpark en INT8 de 327.863.072 bytes, que actúa como modelo de decodificación especulativa nativa.

No hubo entrenamiento adicional durante esta conversión: el origen ya estaba empaquetado en NVFP4 y MXFP8 mixto. La única modificación de pesos sustancial es la abliteración, realizada con el modificador ARA (Arbitrary-Rank Ablation) de Heretic sobre `o_proj` en las capas 2 a 20. Se sustituyen 19 tensores `wo_ud` abliterados en `support.safetensors`; el resto de pesos es idéntico byte a byte a la release estándar de 8,6 bpw. Los detalles de datos de entrenamiento, número de tokens y proceso de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento heredados del modelo base Inkling-2-Mini (capacidades concretas no detalladas en la información disponible).
- Soporte de visión, según se indica en el README ("vision").
- Decodificación especulativa nativa mediante el borrador DSpark en INT8 incluido en el checkpoint.
- Ejecución con decodificador de tres pasadas fijas, que exige un runtime específico.
- Comportamiento de rechazo reducido gracias a la abliteración (4 % frente a 80 % de línea base).
- Soporte de tool calling, agentes, modo de pensamiento y multilingüismo: no disponible en la información proporcionada.

## Casos de uso
- Despliegue con VRAM limitada: el checkpoint está dimensionado para servir dos peticiones activas en 48 GiB o cuatro en 64 GiB, lo que permite montar un servicio de inferencia en una única GPU de gama alta sin recurrir a paralelismo de tensor.
- Evaluación de abliteración: al mantener todos los pesos idénticos salvo los 19 tensores `wo_ud` modificados, sirve como referencia controlada para medir el efecto de ARA sobre la tasa de rechazo (4 % frente a 80 %) y la divergencia KL (0,0026) en comparación con la release estándar de 8,6 bpw.
- Inferencia con decodificación especulativa: el borrador DSpark en INT8 incluido permite acelerar la generación en runtimes que implementen la decodificación especulativa nativa de Inkling.
- Investigación sobre cuantización EXL3: el empaquetado a 8,600230 bpw efectivos con expertos a 8,0 bpw y cabeza BF16 es un punto de referencia para estudiar el compromiso entre tamaño de pesos (28,37 GB de payload tensorial) y calidad frente al origen NVFP4/MXFP8.
- Flujos con entrada visual: el soporte de visión del modelo base permite tareas de comprensión de imagen, siempre que el runtime de Inkling esté disponible.
- Entornos con requisitos de contenido permisivo: la reducción del comportamiento de rechazo puede resultar adecuada en aplicaciones donde las negativas del modelo base resultan excesivas, asumiendo los riesgos de seguridad asociados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Payload tensorial de 28.366.156.800 bytes (8,600230 bpw efectivos) más 327.863.072 bytes del borrador DSpark en INT8; son tamaños de pesos, no mediciones de memoria CUDA.
- Objetivos de servicio declarados: dos peticiones activas en 48 GiB de VRAM y cuatro en 64 GiB.
- GPU recomendadas: no disponible de forma explícita; los objetivos de 48 GiB y 64 GiB apuntan a GPU profesionales de gama alta (por ejemplo, A100 80 GB o H100), pero la información no lo confirma.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos de 28,37 GB supera la VRAM de las tarjetas de consumo habituales de 24 GB.
- Opciones de despliegue: requiere un runtime consciente de Inkling para el decodificador de tres pasadas fijas, los expertos EXL3, la visión y DSpark. Transformers estándar y ExLlamaV3 no cargan este paquete directamente. El runtime no se incluye.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-8.6bpw-abliterated | No disponible | No disponible | EXL3 8,6 bpw + DSpark INT8 | Apache 2.0 | Hugging Face (SourceHat-Labs) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | NVFP4 y MXFP8 mixto | Apache 2.0 | Hugging Face (thinkingmachines) |
| Release estándar EXL3 8,6 bpw | No disponible | No disponible | EXL3 8,6 bpw | Apache 2.0 | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a la release estándar de 8,6 bpw mencionados en el README; no se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa. No se identifican alternativas de otras familias en la información proporcionada.

## Limitaciones y advertencias
- La abliteración reduce deliberadamente el comportamiento de rechazo (del 80 % al 4 %), lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; debe evaluarse el riesgo antes de usarlo en producción.
- La abliteración introduce una divergencia KL de 0,0026 respecto al modelo base, por lo que la calidad puede degradarse ligeramente en tareas sensibles.
- Es un checkpoint de solo pesos: no incluye el runtime necesario y no se carga con Transformers estándar ni con ExLlamaV3; sin un runtime consciente de Inkling el modelo es inutilizable.
- Los tamaños indicados son de pesos, no de memoria CUDA; la VRAM real necesaria para servir puede ser mayor que el payload tensorial.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos; no hay datos de longitud de contexto ni de idiomas soportados.
- La licencia Apache 2.0 del modelo base va acompañada de su Model Acceptable Use Policy, que puede restringir usos concretos aunque la licencia sea permisiva.
- No se han publicado benchmarks ni mediciones de servicio y evaluación emparejada en la información disponible, por lo que el rendimiento real es desconocido.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-EXL3-8.6bpw-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Heretic (ARA): https://github.com/pewdiwoldmann/heretic
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
