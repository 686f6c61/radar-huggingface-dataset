# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed es un paquete cuantizado del modelo abierto Qwen4-35B-A3B de Qwen (Alibaba), preparado por el usuario Youssofal para ejecutarse en Macs con Apple Silicon mediante MTPLX, un motor de inferencia local optimizado para macOS. El modelo original es un Mixture-of-Experts de 35.000 millones de parametros totales, de los cuales 3.000 millones estan activos por token, con una ventana de contexto de 1 millon de tokens, una tabla de n-gramas de 20.000 millones de parametros, una cabeza de borrador propia y soporte de vision.

Este paquete concreto ocupa 38,32 GB de descarga y esta pensado para equipos con 48-95 GB de memoria unificada (M3, M4 o M5), consumiendo aproximadamente 26 GiB en ejecucion. Usa cuantizacion mixta: expertos en 4 bits con rotacion Hadamard y GPTQ, con 19 capas criticas, expertos compartidos, atencion, routers y tabla de salida en 8 bits, y la torre de vision intacta en BF16. La propuesta es ofrecer decodificacion especulativa con verificacion exacta (multi-token prediction) manteniendo la fidelidad respecto al modelo original.

Es relevante porque muestra el estado del arte en ejecucion local de modelos MoE grandes en hardware de consumo Apple: 200-294 tokens/s en M5 Max y M5 Ultra respectivamente, con una divergencia KL media de 0,0339 respecto al BF16 original, y compatibilidad directa con agentes de codigo como Claude Code, Codex, OpenCode, Pi y Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE) con cabeza de borrador MTP y tabla de n-gramas |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4-bit y 8-bit (mixta: expertos 4-bit con Hadamard+GPTQ, 19 capas y componentes criticos en 8-bit, torre de vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MTPLX/MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una tabla de n-gramas de 20.000 millones de parametros, una cabeza de prediccion multi-token (draft head) que habilita decodificacion especulativa, y un tower de vision completo para tareas image-text-to-text. El contexto alcanza 1 millon de tokens.

La cuantizacion aplicada por el autor usa rotacion Hadamard en bloques de 32 antes del redondeo, lo que dispersa valores atipicos, seguida de GPTQ calibrado con textos de hasta 64.000 tokens de codigo y prosa. Los expertos se cuantizan a 4 bits, mientras que 19 capas especialmente sensibles, los expertos compartidos, la atencion, los routers, la tabla de palabras y la salida permanecen en 8 bits. La torre de vision (333 tensores) conserva los valores BF16 originales. La tabla de n-gramas ocupa 12,80 GB del paquete y es 4-bit en los tres packs. No se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

El motor MTPLX realiza decodificacion especulativa con verificacion exacta: cada token borrador se valida con el modelo completo mediante la regla de rechazo exacta, de modo que no se altera la distribucion de probabilidad del modelo original.

## Capacidades

- Generacion de texto, razonamiento matematico y generacion de codigo.
- Vision: lectura de capturas de pantalla, diagramas y fotografias (pipeline image-text-to-text).
- Soporte de tool calling / function calling.
- Compatibilidad con agentes de codigo multi-paso: Claude Code, Codex, OpenCode, Pi y Hermes.
- Capacidad de razonamiento extendido en conversaciones de hasta 32.000 tokens (evaluado con 40 sesiones reales de agentes).
- Contexto de 1 millon de tokens, adecuado para repositorios y documentos extensos.
- Exposicion de APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000`.

## Casos de uso

- Agentes de codigo integrados en el IDE o terminal: conexion directa con Claude Code, Codex, OpenCode, Pi y Hermes mediante una sola orden, apropiado por la combinacion de tool calling, ventana de 1 millon de tokens y decodificacion especulativa en M5 Max (200,3 tokens/s).
- Revision de repositorios extensos: el contexto de 1 millon de tokens permite cargar arboles de codigo completos y razonar sobre ellos sin fragmentacion, con calidad verificada en sesiones reales de agentes de hasta 32.000 tokens.
- Asistentes de soporte tecnico con imagenes: la torre de vision en BF16 permite interpretar capturas de errores, diagramas de arquitectura y fotografias de pantallas en conversaciones multi-turno.
- Automatizacion de pipelines de desarrollo local: servidor local con API OpenAI y Anthropic (`mtplx serve`), adecuado para pruebas offline en entornos macOS con estrictas restricciones de privacidad.
- Analisis de documentacion y codigo de larga extension: lectura de 4.000 tokens a 5.592-10.049 tokens/s (caché caliente) en M5 Max/Ultra, util para indexado y consulta sobre manuales tecnicos.
- Prototipado de agentes multi-paso en MacBook Pro o Mac Studio: disponibilidad de 38,32 GB con vision incluida en un portatil con 48 GB de memoria, sin cloud ni dependencia externa.
- Educacion y desarrollo de funciones de razonamiento: la cabeza MTP y la tabla de n-gramas ofrecen generacion acelerada, idonea para iterar rapidamente sobre prompts y evaluaciones locales.

## Benchmarks y rendimiento

Calidad respecto a Qwen4-35B-A3B en BF16 (textos >=12.000 tokens):

| Pack | Descarga | Expertos | Divergencia KL media | Top-1 coincide | KL en chats de codigo |
|---|---:|---|---:|---:|---:|
| Bare Speed | 35,72 GB | 4-bit | 0,0379 | 93,4 % | 0,0182 |
| **Optimized Speed** | 38,32 GB | 4-bit, 19 capas en 8-bit | 0,0339 | 94,0 % | 0,0158 |
| Optimized Quality | 52,22 GB | 8-bit | 0,0213 | 95,2 % | 0,0094 |

Rendimiento (tokens/s, MTPLX 3.0.0):

| Mac | Lossless (por defecto) | S-Mode | Lectura de 4.000 tokens (caché caliente) |
|---|---:|---:|---:|
| M5 Max (40 GPU cores, 128 GB) | 200,3 | 221,7 | 5.592 |
| M5 Ultra (80 GPU cores, 512 GB) | 257,9 | 293,9 | 10.049 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 48 GB o mas (M3, M4, M5); el autor indica que consume aproximadamente 26 GiB en ejecucion. La descarga es de 38,32 GB.
- Equipos recomendados: MacBook Pro, Mac Studio con M3/M4/M5 y 48-95 GB de memoria unificada. Para 96 GB o mas, el autor recomienda el pack Optimized Quality; para 36-47 GB, Bare Speed; para 32 GB, un modelo menor.
- No cabe en GPUs de consumo convencionales (no es un formato GGUF/CUDA; es exclusivo de MLX/MTPLX).
- Despliegue: MTPLX (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con soporte de `mtplx start` y `mtplx serve`. Requiere MTPLX 3.0 o posterior y macOS 14 o posterior.
- Rendimiento estimado: 200,3 tokens/s en M5 Max y 257,9 tokens/s en M5 Ultra en modo por defecto; con S-Mode sube a 221,7 y 293,9 tokens/s respectivamente.
- Nota de memoria: la tabla de n-gramas (12,80 GB) permanece en SSD hasta 128 GB de memoria y se mueve a RAM desde 192 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed | 35B (3B activos) | 1.000.000 | 4-bit mixta + 8-bit | Apache 2.0 | Apple Silicon / MLX |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1.000.000 | BF16 | Apache 2.0 | Multiplataforma (peso completo) |
| Qwen4-35B-A3B-MTPLX-Optimized-Quality | 35B (3B activos) | 1.000.000 | 8-bit | Apache 2.0 | Apple Silicon / MLX (96 GB+) |
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B (3B activos) | 1.000.000 | 4-bit | Apache 2.0 | Apple Silicon / MLX (36-47 GB) |

## Limitaciones y advertencias

- Formato exclusivo MLX/MTPLX: no puede ejecutarse en vLLM, llama.cpp, Ollama ni GPUs CUDA.
- Requiere macOS 14 o posterior y MTPLX 3.0 o posterior; depende de hardware Apple Silicon M3, M4 o M5.
- En equipos con menos de 48 GB de memoria el pack no cabe; con 32 GB apenas quedan ~4.000 tokens para contexto, lo que invalida el uso del contexto de 1 millon de tokens.
- Divergencia KL respecto al BF16 original de 0,0339: pequena pero no nula, con mayor impacto en tareas muy sensibles al token exacto.
- La tabla de n-gramas permanece en SSD hasta 128 GB de memoria; es posible que la latencia inicial sea mayor en equipos por debajo de 192 GB.
- Riesgo de alucinacion habitual en modelos de lenguaje y agentes de codigo, sin mitigacion especifica documentada.
- Idiomas soportados no disponibles en la informacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- El aviso del autor indica que la cuantizacion de los expertos se realizo con GPTQ calibrado con textos de hasta 64.000 tokens; la calidad puede degradarse mas alla de ese rango.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MTPLX: https://mtplx.com
- Pack Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Pack Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Pack Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Pack Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Pack Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Modelo menor Inkling 2 Mini: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
