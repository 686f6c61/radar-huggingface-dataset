# roman220220/Mistral-5-Nano-95B-A7B-GGUF-jang-imatrix

## Resumen

Mistral 5 Nano (NemoChonk 95B-A7B) es un modelo de lenguaje multimodal desarrollado por Mistral AI en colaboración con NVIDIA, publicado como vista previa (Preview) bajo el nombre `NemoChonk-Nano-95B-A7B`. Se trata de un modelo de mezcla de expertos (MoE) de 95.200 millones de parámetros totales con 6.700 millones activos por token, diseñado para aceptar texto e imágenes como entrada y generar texto.

La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF publicada por el usuario `roman220220`, orientada a ejecución local con llama.cpp. Incluye el codificador de visión (mmproj), la cabeza MTP (multi-token prediction) para decodificación especulativa y una matriz de importancia (imatrix) para generar cuantizaciones propias.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 100.000 millones de parámetros en hardware de consumo o estaciones de trabajo con GPU de 24-48 GB, gracias a que solo 6.700 millones de parámetros están activos por token y a que los expertos enrutados se almacenan en cuantizaciones de 2 a 4 bits. La arquitectura combina capas de atención lineal DeltaProduct con compuertas, capas de atención dispersa (DSA), un MoE latente de 512 expertos (10 por token) y un residual ancho de 3 flujos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: capas de atención lineal DeltaProduct con compuertas, capas de atención dispersa (DSA), MoE latente de 512 expertos (10 activos por token), residual ancho de 3 flujos, cabeza MTP |
| Parametros totales | 98.492.739.727 (≈95,2 B según el autor del modelo base) |
| Parametros activos | 6,7 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos originales) + Q8_0 (resto); Q3_K (expertos) + Q8_0; Q2_K (expertos) + Q8_0; mmproj Q8_0; imatrix |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros para el build MXFP4 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de atención lineal DeltaProduct con compuertas (gated DeltaProduct linear-attention), capas de atención dispersa (DSA, sparse attention) y un MoE latente con 512 expertos del que se activan 10 por token. El residual es de 3 flujos (3-stream wide residual). Mistral entrenó los expertos enrutados directamente en el formato MXFP4 (de ahí que la cuantización MXFP4 del build GGUF sea la copia sin cambios de los pesos originales), mientras que el resto de pesos se publicaron en FP8/bf16.

El modelo incluye una cabeza MTP (multi-token prediction) que permite decodificación especulativa: en las pruebas del cuantizador con llama-server y `--spec-type draft-mtp`, el 61 % de los borradores fueron aceptados. El codificador de visión se distribuye como fichero `mmproj` separado en Q8_0 (1,83 GB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización GGUF se generó con una matriz de importancia calculada sobre 200 × 1024 tokens de wikitext-2 (sin código). Los expertos de la capa 40 quedaron sin datos de calibración, por lo que esos dos tensores se cuantizaron sin imatrix.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imágenes (image-text-to-text) mediante el codificador de visión incluido en `mmproj-Mistral-5-Nano-95B-A7B-Q8_0.gguf`.
- Razonamiento y ajuste de esfuerzo de razonamiento (según la model card del modelo base).
- Soporte de tool calling / function calling: verificado con llama-server, que devolvió una entrada `tool_calls` correcta.
- Decodificación especulativa mediante la cabeza MTP (`--spec-type draft-mtp`), con un 61 % de aceptación medida en el build MXFP4.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la información disponible.

## Casos de uso

- **Asistente local con visión en estación de trabajo**: usar el build Q3_K (45,7 GB) con el mmproj para describir fotos, transcribir imágenes de texto y mantener conversaciones multi-turno sin salida a la nube. El cuantizador verificó descripción de una foto y transcripción exacta de una imagen de texto con llama-server.
- **Agente de código con tool calling**: integrar el modelo en llama-server con `--jinja` y exponer la API compatible con OpenAI para que agentes de programación invoquen herramientas; el soporte de `tool_calls` está verificado.
- **Inferencia acelerada con decodificación especulativa**: activar `--spec-type draft-mtp` para reducir la latencia en generación de texto largo, aprovechando el 61 % de aceptación de borradores medido en el build MXFP4.
- **Despliegue en hardware con 48 GB de VRAM**: el build MXFP4 + Q8_0 (55,18 GB) requiere descarga completa pero puede cargarse parcialmente en GPU con `-ngl`; adecuado para servidores con A6000, L40S o dos RTX 4090.
- **Prototipado en GPU de consumo de 24 GB**: el build Q2_K (36,21 GB) permite ejecución con offload parcial en una RTX 4090 o 3090, aceptando la pérdida de perplejidad del +25 %.
- **Generación de cuantizaciones propias**: usar el fichero `imatrix-Mistral-5-Nano-95B-A7B.gguf` (0,57 GB) para producir builds GGUF personalizados con llama.cpp y ajustar el equilibrio entre tamaño y calidad.
- **Evaluación de modelos MoE grandes en local**: emplear el modelo para comparar calidad de cuantizaciones (perplejidad, KL, coincidencia de top token) frente al original en FP8/bf16.

## Benchmarks y rendimiento

El cuantizador publica métricas de degradación frente al modelo original (expertos MXFP4, resto bf16), medidas con llama-perplexity sobre 20 × 1024 tokens:

| Fichero | PPL vs original, wikitext / código | Divergencia KL, wikitext / código | Mismo top token, wikitext / código |
|---|---|---|---|
| MXFP4 + Q8_0 | +0,01 % / +0,05 % | 0,0017 / 0,0018 | 98,1 % / 99,1 % |
| Q3_K | +5,1 % / +5,5 % | 0,051 / 0,080 | 90,8 % / 93,6 % |
| Q2_K | +25,0 % / +26,9 % | 0,248 / 0,306 | 80,4 % / 85,9 % |

Comparativa de cuantizaciones de 3 bits a igual tamaño: Q3_K frente a IQ3_S (este último con +13,3 % / +10,8 % de perplejidad y KL 0,129 / 0,150). El cuantizador atribuye la ventaja de Q3_K a que los expertos se entrenaron en la rejilla MXFP4 y los niveles uniformes con escala por cada 16 pesos la siguen mejor que la retícula de IQ3_S.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 55,18 GB para el build MXFP4 + Q8_0; 45,70 GB para Q3_K; 36,21 GB para Q2_K; más 1,83 GB del mmproj si se usa visión.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para el build MXFP4 completo; dos RTX 4090 (48 GB combinados) para Q3_K; una RTX 4090 o 3090 (24 GB) solo con Q2_K y offload parcial a CPU.
- **Consumer GPU**: el build Q2_K cabe en GPUs de 24 GB con offload parcial; Q3_K requiere 48 GB o reparto GPU/CPU.
- **Despliegue**: llama.cpp (llama-server) con soporte NemoChonk de diciembre de 2026 o posterior; LLMTray para Windows (x64 y ARM64) y macOS; no hay build MLX disponible (mlx-lm solo soporta texto y está en pull request abierto).
- **Latencia y throughput**: no disponibles. Se conoce un 61 % de aceptación de borradores MTP en el build MXFP4 con `--spec-type draft-mtp`; no se midió en Q3_K ni Q2_K.
- **Comando de referencia**: `llama-server -m Mistral-5-Nano-95B-A7B-Q3_K.gguf --mmproj mmproj-Mistral-5-Nano-95B-A7B-Q8_0.gguf -ngl 99 --jinja -fa on --spec-type draft-mtp`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B (esta cuantización) | 98,5 B / 6,7 B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (139,5 GB repo) |
| Mistral 5 Nano 95B-A7B original (FP8/MXFP4) | 95,2 B / 6,7 B | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| IQ3_S del mismo modelo (cuantización alternativa) | 98,5 B / 6,7 B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF de terceros |
| Modelos MoE comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar variantes del mismo modelo. No se dispone de datos de modelos comparables de otros fabricantes con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- **Q2_K degrada claramente la calidad**: +25 % de perplejidad y divergencia KL de 0,248-0,306. Solo debe usarse cuando Q3_K no quepa en el hardware.
- **Las métricas de perplejidad y KL sobre texto corto no miden razonamiento largo ni ejecuciones de agente**: el cuantizador recomienda usar el build más grande que quepa.
- **Capa 40 sin calibración**: la imatrix no tiene datos para los expertos de la capa 40 (algunos de los 512 expertos no recibieron tokens de calibración), por lo que esos tensores se cuantizaron sin matriz de importancia.
- **Aceptación MTP no medida en Q3_K y Q2_K**: solo se verificó el 61 % en el build MXFP4.
- **Tokenización**: la plantilla de chat incluida es la plantilla comunitaria de llama.cpp para el tokenizador de Mistral; Mistral recomienda `mistral-common` para una tokenización exacta.
- **Parámetros de muestreo recomendados**: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.
- **Licencia**: `mistral-5-ecosystem-open-weight-license`; es necesario revisar `LICENSE.md` para las restricciones de uso comercial.
- **Sin build MLX**: no hay versión para Apple Silicon más allá de llama.cpp, y mlx-lm solo soporta texto.
- **Sesgos y alucinación**: no hay información específica en la documentación disponible; debe consultarse la model card del modelo base para el alcance, los ajustes de esfuerzo de razonamiento y las limitaciones declaradas por Mistral.
- **Idiomas soportados**: no disponibles en la información proporcionada.
- **Versión Preview**: el modelo base se publica como vista previa, por lo que su comportamiento y disponibilidad pueden cambiar.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/roman220220/Mistral-5-Nano-95B-A7B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de código y método de cuantización: https://github.com/rromenskyi/quant-ternary
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- LLMTray para macOS: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- IPSupport: https://www.ipsupport.us
