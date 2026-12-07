# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 es un artefacto de cuantizacion empaquetado por el usuario WaveCut para el motor de inferencia NInfer (rama `ninfer-all`). No es un modelo entrenado desde cero, sino una conversion del GGUF `unsloth/Qwen4-35B-A3B-GGUF` (variante Dynamic UD-IQ1_S) a un formato propietario `.ninfer` que conserva los bloques de cuantizacion ggml tensor a tensor y anade un cabezal de propuesta para decodificacion especulativa basada en MTP (multi-token prediction). El modelo subyacente, Qwen4-35B-A3B, es un mixto de expertos de 35B parametros totales con unos 3B activos por token.

La arquitectura combina 40 capas hibridas: 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa, ocho activos mas un experto compartido. Incluye ademas una torre de vision y un bloque MTP, lo que permite entrada image-text-to-text y decodificacion especulativa. La cuantizacion agresiva a 1-2 bits en los expertos (IQ1_S, IQ1_M, IQ2_XXS) reduce el peso a 10,10 GiB, pensado para ejecutarse en GPUs de consumo como la RTX 3090 o profesionales como la A6000.

Su relevancia es practica: permite servir un MoE de 35B con vision y contexto largo en una sola GPU de 24 GB, a costa de requerir un motor especifico (NInfer-all desde el commit `e626020593`) y una tabla n-gram externa. La licencia Apache 2.0 facilita uso comercial, aunque la calidad de la cuantizacion a 1 bit introduce degradaciones notables frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), 256 expertos enrutados + 1 compartido, torre de vision, bloque MTP |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 (mixta por tensor) |
| Idiomas soportados | no disponible (la tabla de propuesta incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco convencional: 30 de sus 40 capas usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional frente a la atencion cuadratica clasica, mientras que las 10 restantes usan atencion dispersa (QSA). El componente MoE tiene 256 expertos enrutados por capa con activacion de 8 mas un experto compartido, lo que da ~3B parametros activos sobre 35B totales. Incorpora un embedding n-gram con hash, una torre de vision y un bloque MTP para prediccion multi-token.

Este artefacto concreto no entrena nada: es una conversion del GGUF de Unsloth que preserva los bloques ggml byte a byte, salvo las matrices de hiper-conexion (re-cuantizadas de Q4_K a Q8_0) y las 80 matrices "up" re-cuantizadas con el redondeo de referencia de ggml. El cabezal de propuesta se construye tomando 131.072 filas del cabezal de salida (los tokens mas frecuentes del corpus de ranking del autor). No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text mediante la torre de vision incluida en BF16 (0.9 GB), con preprocesadores de imagen y video.
- Decodificacion especulativa mediante bloque MTP y cabezal de propuesta: el bloque MTP genera borradores que el cabezal completo verifica.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la tabla de propuesta incluye tokens rusos frecuentes, lo que sugiere cierto sesgo hacia ese idioma.
- Modo thinking (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 10,10 GiB de pesos, el modelo cabe en una RTX 3090 (24 GB) o RTX 4090, dejando margen para el contexto y la torre de vision. Adecuado para prototipado local de un MoE de 35B.
- Servicio de vision-lenguaje en una sola GPU: la torre de vision en BF16 permite tareas de captioning, VQA o extraccion de informacion de imagenes sin infraestructura multi-GPU.
- Investigacion sobre cuantizacion extrema: util para estudiar la degradacion de calidad de un MoE a 1-2 bits frente al modelo en BF16, con la receta exacta de conversion documentada.
- Evaluacion de decodificacion especulativa: el bloque MTP y el cabezal de propuesta permiten medir aceleraciones de throughput en NInfer-all frente a decodificacion autoregresiva estandar.
- Procesamiento de documentos con OCR asistido: combinando vision y contexto, para extraer texto estructurado de facturas o formularios en entornos con GPU limitada.
- Benchmarking de motores de inferencia: como artefacto de referencia para comparar NInfer-all con llama.cpp u otros motores sobre el mismo GGUF de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~10,10 GiB solo para pesos; anadir overhead de contexto KV, torre de vision (0,9 GB) y buffers del motor. Estimar 14-18 GB en uso real con contexto moderado.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), segun los tags del autor; RTX 4090 tambien viable por VRAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090; previsiblemente tambien en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `e626020593` o posterior). Los builds estandar de NInfer rechazan el archivo; llama.cpp, vLLM, Ollama y TGI no soportan el formato `.ninfer`.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP deberia mejorar el throughput frente a decodificacion estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 | 35B | ~3B | no disponible | Apache 2.0 | `.ninfer` | Requiere NInfer-all; vision + MTP |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 35B | ~3B | no disponible | Apache 2.0 | GGUF | Mismo modelo, formato estandar, compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | ~3B | no disponible | Apache 2.0 | safetensors | Calidad maxima, requiere ~70 GB en BF16 |

## Limitaciones y advertencias

- Cuantizacion extrema: IQ1_S e IQ2_XXS en los expertos degradan sustancialmente la calidad frente al modelo en BF16; esperar mayor tasa de error en razonamiento y generacion de codigo.
- Dependencia de motor: solo funciona con NInfer-all desde el commit `e626020593`; los builds estandar de NInfer lo rechazan y ningun otro motor lo soporta.
- Dependencia externa: requiere descargar por separado la tabla n-gram (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el modelo no arranca.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsiblemente elevado por la cuantizacion a 1 bit.
- Sesgos: no documentados. La tabla de propuesta incluye 1.024 tokens rusos frecuentes, lo que puede sesgar la decodificacion especulativa hacia ese idioma.
- Idiomas: no declarados; el soporte multilingue del modelo base no esta verificado en este artefacto.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada y la dependencia de un motor no estandar limitan su idoneidad en produccion.
- Proyecto mantenido por un unico autor que solicita patrocinio para costear GPUs; riesgo de continuidad del motor.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer (original): https://github.com/Neroued/ninfer
- Motor NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Contacto del autor: https://selit.ski/#contact
