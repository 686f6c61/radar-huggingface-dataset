# staccs/Inkling-2-Mini-QWork-IQ4

## Resumen

Inkling-2-Mini-QWork-IQ4 es una cuantización en formato IQ4_NL (GGUF) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs dentro de lo que el autor denomina flota QwenCoin. El repositorio empaqueta los pesos cuantizados junto con un stack de software orientado a la inferencia local (MLX en Apple Silicon, WebGPU/ROCm en Windows x64) y a la ejecución de una prueba de trabajo denominada QWork/1 dentro del propio forward pass del modelo.

El modelo base tiene 26.070.385.152 parámetros según los metadatos del Hub y una arquitectura identificada en la model card como `inkling2_loop`, con atención lineal y una longitud de contexto de referencia de 8.192 tokens (usada para calcular el consumo de KV en fp16). La cuantización IQ4_NL ocupa 16,42 GiB y el repositorio completo 41,3 GB, lo que permite ejecutarlo en GPUs de 24 GB o superiores.

Su relevancia es doble: por un lado, ofrece una vía de despliegue local y privada de un modelo conversacional grande en hardware de consumo; por otro, incorpora funcionalidades atípicas (minería de prueba de trabajo, inscripciones on-chain con firma Schnorr, nodo de consenso Qwencoin) que lo alejan de un modelo de propósito general y exigen evaluar con cautela su idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal, identificada como `inkling2_loop` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (referencia usada para el cálculo de KV en fp16) |
| Tipos de cuantizacion | IQ4_NL (GGUF); el repo incluye además safetensors de 16,12 GiB en 5 archivos (dtype no especificado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ4_NL), safetensors, MLX y ONNX (según etiquetas del repo) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `inkling2_loop` y menciona atención lineal, cuyo estado no se contabiliza en el cálculo de memoria KV. El modelo base es thinkingmachines/Inkling-2-Mini, de 26.070 millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación no está en el entrenamiento sino en el runtime: el autor describe un circuito de prueba de trabajo de 24 capas con MLP con activaciones binarias (`qwork.bin`) que se ejecuta dentro del forward pass del modelo cuando se activa la opción `--qwork` o `/qwork on`. Este circuito emite recibos verificables (`QWORK_RECEIPT`) que, según la model card, coinciden bit a bit con `qwencoind`, con librerías nativas (`libqwork.so`/`qwork.dll`) y con un oráculo independiente en NumPy. El repositorio incluye además un minero ROCm 7.2 para AMD Radeon 8060S que descompone pesos INT16 en INT8 WMMA y alcanza entre 18.875 y 20.535 H/s. Ninguna de estas afirmaciones está verificada de forma independiente en la información disponible.

## Capacidades

- Generación de texto conversacional en local, con respuestas descritas como libres de deliberación (el autor menciona respuestas limpias sin filtración de etiquetas think).
- Ejecución de prueba de trabajo QWork/1 dentro del forward pass, activable de forma opcional y desactivada por defecto.
- Emisión de recibos criptográficamente verificables compatibles con el nodo `qwencoind`.
- Inscripciones on-chain en la red Qwencoin mediante `ord 0.29.1` con firmas Schnorr (secp256k1), sujetas a revisión explícita del propietario.
- Creación de monedas hijas dual-ancladas Bitcoin + Qwencoin mediante `hashfund` y `hashfun-cli`, con aprobación del propietario y sin gasto automático.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking: la model card menciona etiquetas think y deliberación, pero no detalla su funcionamiento.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Chat local privado en Apple Silicon: el paquete incluye binarios firmados con Developer ID y notarizados por Apple, junto con un runtime de Python 3.14 y MLX 0.32.4, de modo que el usuario puede ejecutar conversaciones multi-turno sin dependencias externas ni envío de prompts a la nube.
- Inferencia en Windows x64 con WebGPU: el lanzador `launch_inkling_windows.py` configura automáticamente el EP 0.6.0 de WebGPU y verifica su SHA-256, lo que permite desplegar el modelo en equipos con GPUs AMD, NVIDIA o Intel sin configurar variables de entorno manualmente.
- Experimentación con prueba de trabajo integrada en el modelo: investigadores interesados en PoW verificable pueden activar `--qwork` y comparar los recibos emitidos con el oráculo en NumPy incluido, lo que sirve como banco de pruebas para circuitos de consenso ejecutados durante la inferencia.
- Minería GPU de QWork en AMD Radeon 8060S: el minero ROCm incluido alcanza entre 18.875 y 20.535 H/s con paridad bit a bit frente a `qwork.dll`, útil para quienes quieran medir rendimiento de kernels INT8 WMMA en `gfx1151`.
- Publicación de inscripciones on-chain con revisión humana: el flujo con `ord` permite que el modelo proponga inscripciones en la red Qwencoin y que el propietario las apruebe antes de firmar y difundir, un patrón aplicable a registros auditables de decisiones generadas por IA.
- Despliegue en estaciones de trabajo de 24 GB: con 16,42 GiB de pesos y 0,75 GiB de KV en fp16 a 8.192 tokens, el modelo cabe en GPUs de 24 GB, lo que habilita prototipos de asistentes locales con contexto medio sin infraestructura cloud.
- Evaluación de cuantizaciones IQ4_NL: el repositorio sirve como referencia para medir la pérdida de calidad de IQ4_NL frente a Q8_0 (publicado por el mismo autor para equipos de 64-128 GB) en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rendimiento del minero ROCm (18.875-20.535 H/s en AMD Radeon 8060S, frente a 13,2 H/s en CPU con 8 workers y 1,23 H/s en Vulkan ggml) y cifras de memoria (16,42 GiB de pesos IQ4_NL, 17,17 GiB totales con KV fp16 a 8.192 tokens).

## Requisitos de hardware

- VRAM estimada: 16,42 GiB para los pesos IQ4_NL y 17,17 GiB totales incluyendo KV en fp16 a 8.192 tokens (el estado de atención lineal no se contabiliza).
- GPU recomendadas: el autor valida 24 GB, 36 GB y 128 GB (Strix Halo, con un pool HIP medido de 107,87 GiB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o superiores según la tabla de compatibilidad del autor.
- Opciones de despliegue: MLX en Apple Silicon (macOS arm64, binarios notarizados), WebGPU en Windows x64 con ROCm 7.2, y el runtime parcheado `qwork` de la flota. El soporte de llama.cpp estándar no está verificado según la propia model card. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el autor, todavía no ha generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles para inferencia de texto; solo se reportan cifras del minero QWork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-QWork-IQ4 | 26,07 B | 8.192 tokens | Apache 2.0 | GGUF IQ4_NL, safetensors, MLX, ONNX |
| Inkling-2-Mini-QWork-Q8 (mismo autor) | 26,07 B | 8.192 tokens | Apache 2.0 | GGUF Q8_0 para equipos de 64-128 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B | 8.192 tokens | Apache 2.0 | Pesos originales en el Hub |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- La model card mezcla funcionalidades de inferencia con minería de criptomonedas, inscripciones on-chain y creación de monedas; el alcance real del modelo como generador de texto queda en segundo plano y no está documentado con detalle.
- El soporte de llama.cpp estándar no está verificado; el autor indica que se requiere un runtime parcheado (`qwork`), lo que limita la portabilidad.
- TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el propio autor, ningún checkpoint ha generado tokens todavía a través de esos loaders.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, y el modo de circuitos figura como `pending bake`.
- Los binarios de Windows x64 están sin firmar (`NotSigned`), a diferencia de los de macOS.
- La minería está desactivada por defecto, pero su activación implica gasto de cómputo y, en el caso de las funciones on-chain, interacción con la red principal; conviene revisar el código antes de habilitarla.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluaciones de calidad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las funcionalidades cripto (inscripciones, monedas hijas, minería) pueden estar sujetas a normativa adicional según la jurisdicción.
- Las cifras de rendimiento del minero y la paridad bit a bit son afirmaciones del autor no verificadas de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Q8_0: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Colección Inkling-2-Mini × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
- TensorFold (repositorio): https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- FullStacc Radio: https://fullstacc.fun
- Los resultados de búsqueda web devueltos corresponden a un juego de cartas homónimo (STACCS) y no guardan relación con el modelo.
