# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Gemma-4-31B-Tensix-BFP8 es una cuantización del modelo multimodal google/gemma-4-31B realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: bfloat8_b para atención y MLP en la variante BFP8, y bfloat4_b para MLP con bfloat8_b en atención en la variante BFP4. El resultado es un conjunto de pesos que ocupa entre 23,5 GB y 37,9 GB según formato y empaquetado, frente a los 178,6 GB del repositorio completo.

El modelo base es un transformer multimodal de tipo image-text-to-text con 32.682.375.020 parámetros totales. La cuantización busca preservar la calidad del BF16 original con una divergencia KL media de 0,00154 en BFP8 y 0,02813 en BFP4, medidas sobre 8.184 posiciones de texto en inglés y coreano. Es relevante porque demuestra la viabilidad de ejecutar un modelo de más de 30.000 millones de parámetros en NPUs de Tenstorrent con pérdida de calidad acotada y consumo energético moderado.

La ficha se centra en la variante BFP8, que es la que da nombre al repositorio y la que ofrece mejor equilibrio entre tamaño, latencia y fidelidad numérica. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque conviene verificar las condiciones del modelo base original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 32.682.375.020 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP), BFP4 (bfloat4_b en MLP, bfloat8_b en atencion), mas capas en bf16; empaquetado Tensix tile |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; variantes empaquetadas como Tensix tiles (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google orientado a tareas image-text-to-text, con 32.682 millones de parámetros. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento basada en block floating point, un formato nativo de los núcleos Tensix de Tenstorrent. En la variante BFP8, las capas de atención y MLP se almacenan en bfloat8_b mientras el resto de tensores permanece en bf16; en BFP4, el MLP baja a bfloat4_b manteniendo la atención en bfloat8_b.

La metodología de cuantización se documenta en el repositorio tensix-bfp-gptq y en el paper arXiv:2607.02770. La calidad se valida mediante divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El repositorio incluye scripts de empaquetado (pack_tensix.py, verify_grid.py) y utilidades de verificación tensor a tensor, además de comprobaciones de equivalencia en dispositivo: 32 tokens greedy idénticos a transformers y PCC de al menos 0,99997 en las capas 0, 30 y 59.

## Capacidades

- Generación de texto y continuación de texto: el repositorio aloja el modelo preentrenado, sin plantilla de chat.
- Procesamiento multimodal image-text-to-text según el pipeline declarado del modelo base; la torre de visión no se ejecuta todavía en dispositivo Tensix.
- Razonamiento y conocimiento general heredados de gemma-4-31B.
- Capacidades multilingües del modelo base (no detalladas en la información disponible); la evaluación de cuantización cubre inglés y coreano.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y TT-NN.
- Soporte de decodificación trazada (traced decode) en el runtime de Tenstorrent.
- Tool calling, function calling y comportamiento agéntico: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de texto en clústeres Tenstorrent: desplegar el modelo en TT-QuietBox 2 o placas p300c para servir generación de texto con 1.232 tok/s de prefill y 12,2 tok/s de decode en BFP8, aprovechando la eficiencia energética de la NPU.
- Sustitución de GPU en entornos con restricciones de consumo: el decode en BFP8 consume 128,7 W y en BFP4 71,7 W, lo que permite densidades de cómputo por vatio atractivas para servidores de inferencia.
- Prototipado de pipelines multimodales: aunque la torre de visión no corre aún en dispositivo, el modelo puede usarse en transformers sobre GPU o CPU para validar flujos image-text-to-text antes de portarlos a Tensix.
- Evaluación de cuantización en producción: los scripts de verificación y las métricas KL permiten auditar la fidelidad numérica de cada despliegue antes de ponerlo en servicio.
- Investigación en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat8_b y bfloat4_b en modelos de más de 30.000 millones de parámetros.
- Generación de texto por lotes en inglés y coreano: la validación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de continuación y resumen en esos idiomas.
- Despliegue en hardware de bajo consumo por chip: la variante BFP4 con 23,5 GB empaquetados reduce la huella de memoria y el consumo, adecuada para nodos con memoria limitada.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado, relojes de fábrica, media de 3 ejecuciones:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 1.079 | 1.232 |
| Primer token, prompt de 512 tokens (ms) | 474,5 | 415,5 |
| Decode tg128 (tok/s) | 9,8 | 12,2 |
| Decode a profundidad 4096 (tok/s) | 9,4 | 11,6 |
| Consumo en decode (W) | 71,7 | 128,7 |
| KL media frente a BF16 | 0,02813 | 0,00154 |
| Tamano empaquetado (GB) | 27,537 | 37,941 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix: Wormhole y Blackhole; probado en una placa p300c (BFP8 usa ambos chips en tensor parallel).
- Memoria: entre 23,5 GB (BFP4 sin empaquetar) y 37,9 GB (BFP8 empaquetado) de pesos; se requiere DRAM suficiente en el dispositivo para el formato elegido.
- Runtime: tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Inferencia en transformers: posible con dtype bfloat16 y device_map auto, pero requiere hardware convencional con memoria suficiente para 32.682 millones de parámetros.
- GPU consumer: no se documenta soporte; el formato está orientado a Tensix, no a CUDA.
- Opciones de despliegue: tensix-runner sobre TT-NN; transformers para validación en CPU/GPU.
- Latencia y throughput: ver tabla de benchmarks; el primer token con prompt de 512 tokens ronda los 415-475 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-Tensix-BFP8 | 32,68 B | No disponible | Apache-2.0 | Tenstorrent Tensix | Cuantizacion BFP8, KL 0,00154 |
| Xylolabs gemma-4-31B-Tensix-BFP4 | 32,68 B | No disponible | Apache-2.0 | Tenstorrent Tensix | Cuantizacion BFP4, KL 0,02813, menor consumo |
| google/gemma-4-31B | 32,68 B | No disponible | No disponible | GPU/TPU | Modelo base en BF16; referencia de calidad |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es el modelo preentrenado, sin plantilla de chat ni ajuste de instrucciones; no es adecuado para diálogo directo sin post-entrenamiento.
- La torre de visión no se ejecuta todavía en dispositivo Tensix; el uso multimodal queda limitado a entornos con transformers.
- La cuantización introduce degradación: KL media de 0,02813 en BFP4 frente a 0,00154 en BFP8, con impacto potencial en tareas sensibles a la precisión numérica.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos del modelo base no evaluados en la información disponible.
- Idiomas soportados no especificados; la validación se limita a inglés y coreano.
- Dependencia de versiones concretas de tensix-runner, TT-NN, KMD y firmware; incompatibilidades de versión pueden impedir la carga.
- La licencia Apache-2.0 del repositorio de cuantización no exime de verificar los términos del modelo base google/gemma-4-31B para uso comercial.
- El repositorio ocupa 178,6 GB; la descarga selectiva por carpeta es necesaria para evitar transferencias innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
