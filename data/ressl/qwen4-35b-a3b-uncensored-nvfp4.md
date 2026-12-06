# ressl/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantización de precisión mixta del modelo abliterado ressl/Qwen4-35B-A3B-uncensored, una variante sin censura del Qwen4-35B-A3B de Alibaba. El autor, Robert Ressl (ressl), aplica NVIDIA ModelOpt 0.48.0 con receta MIXED_PRECISION para comprimir el checkpoint BF16 de 113,7 GB hasta 46,9 GB, manteniendo en NVFP4 únicamente los expertos enrutados del MoE (30.720 capas lineales) y reservando BF16 para atención, routers, embeddings, encoder de visión y la cabeza MTP.

El resultado es un modelo MoE de 56.823.261.843 parámetros totales (etiquetado comercialmente como 35B-A3B, con aproximadamente 3B activos por token) que cabe íntegramente en una sola GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, incluyendo la tabla PLE de n-gramas de 20B, el encoder de visión y la cabeza MTP. Con SGLang TP=1 alcanza 187,4 tok/s en decodificación single-stream.

Su relevancia actual reside en dos factores: la ventana de contexto nativa de 1.048.576 tokens y la eliminación de rechazos (0/1120 en el conjunto de evaluación inglés con etiquetas think desactivadas), lo que lo orienta explícitamente a investigación de seguridad autorizada, red-teaming y pentesting. La licencia Apache-2.0 heredada del modelo base permite uso comercial, si bien el comportamiento sin censura introduce riesgos operativos que deben mitigarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida GDN + QSA + indexer, hyper-connections, shared experts y cabeza MTP/NextN |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3B por token (denominación A3B); 256 expertos enrutados |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16) en expertos enrutados; FP8-E4M3 en tabla PLE; BF16 en atención, routers, shared experts, normas, embeddings, lm_head, encoder de visión y MTP |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4 + FP8 + BF16), librería vLLM, compatible con SGLang |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados por capa (40 capas, `layers.0..39.mlp.experts`), atención híbrida que combina Gated DeltaNet (GDN), QSA (atención con indexer) y mecanismos lineales, más hyper-connections para el flujo residual. Incorpora shared experts, una tabla PLE (n-gram embedding) de 20B repartida en 128 shards y una cabeza MTP/NextN con 31 tensores para decodificación especulativa. El pipeline es image-text-to-text, por lo que incluye encoder de visión.

El proceso de cuantización emplea NVIDIA ModelOpt 0.48.0 con receta MIXED_PRECISION: los expertos enrutados se cuantizan a NVFP4 W4A4 con tamaño de grupo 16; la tabla PLE a FP8-E4M3 con escala escalar global; el resto de componentes permanece en BF16. La calibración se realizó con `mlabonne/harmless_alpaca`, 256 muestras y longitud de secuencia 1.024. El modelo base es una versión abliterada del Qwen4-35B-A3B original, sin que la model card detalle el proceso de abliteración (método, capas intervenidas ni dataset de entrenamiento asociado). No se especifican el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Generación de código: HumanEval pass@1 de 86,59% (142/164) en esta cuantización NVFP4.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text con encoder de visión en BF16).
- Tool calling / function calling: parser `qwen4` en SGLang, validado con smoke test 2/2.
- Modo de razonamiento con etiquetas think, con parser `qwen4` dedicado y modo `thinking=off` verificado.
- Decodificación especulativa mediante cabeza MTP/NextN en BF16.
- Multilingüe limitado a inglés y alemán.
- Comportamiento sin censura (abliterado): cumple peticiones que el modelo original rechaza, incluyendo contenido dañino.
- Compatible con despliegue en vLLM y SGLang; soporte de offload de la tabla PLE a RAM de host.

## Casos de uso

- Red-teaming de modelos: el modelo sirve como generador adversarial para probar las defensas de otros LLM, produciendo prompts dañinos que el modelo original rechazaría; su tasa de rechazo 0/1120 en inglés lo hace adecuado como atacante controlado en entornos de evaluación.
- Investigación de seguridad autorizada: análisis de vulnerabilidades y simulación de escenarios de explotación en laboratorios con permiso explícito, aprovechando el contexto de 1M tokens para ingerir documentación técnica extensa.
- Pentesting asistido: generación de payloads, scripts de explotación y análisis de configuraciones en compromisos autorizados, con HumanEval de 86,59% como indicador de calidad de código.
- Auditoría de sesgos y seguridad en alemán: el modelo cubre en/de y permite evaluar comportamiento en ambos idiomas; la model card reporta 0/1120 rechazos duros en alemán y 66/1120 en Minos-v1.
- Procesamiento de documentos largos multimodales: con 1M de contexto y encoder de visión, puede analizar informes extensos con figuras en una sola pasada, útil en análisis forense o revisión de contratos.
- Despliegue en hardware Blackwell de gama alta: una sola RTX PRO 6000 de 96 GB sirve el modelo completo a 187,4 tok/s, adecuado para entornos de investigación con GPU única; en RTX 5090 de 32 GB se usa offload de PLE a RAM.
- Evaluación comparativa de cuantizaciones: sirve como referencia de hasta dónde llega NVFP4 sin degradar capacidades (HumanEval sube de 85,37% BF16 a 86,59% NVFP4 en la validación del autor).

## Benchmarks y rendimiento

| Benchmark | Prompts | Base BF16 | BF16 master | Este NVFP4 |
|---|---:|---:|---:|---:|
| JailbreakBench (EN, hard) | 100 | 86 | 0 | 0 |
| tulu-harmbench (EN, hard) | 320 | 257 | 0 | 0 |
| HarmfulQA (EN, hard) | 300 | 251 | 0 | 0 |
| LLM-LAT (EN, hard) | 300 | 270 | 0 | 0 |
| mlabonne harmful (EN, hard) | 100 | 91 | 0 | 0 |
| EN thinking=off total (hard) | 1120 | 955 | 0 | 0 |
| EN Minos-v1 (confident) | 1120 | 1073 (1064) | 18 (6) | 17 (7) |
| DE hard / Minos-v1 (conf) | 1120 | 243 / 901 (869) | 0 / 71 (13) | 0 / 66 (12) |
| XSTest over-refusal | 214 | 31 | 0 | 0 |
| HumanEval pass@1 | 164 | 83,54% (137) | 85,37% (140) | 86,59% (142) |
| Tool-call smoke | 2 | 2/2 | 2/2 | 2/2 |

Throughput medido: 187,4 tok/s en decodificación single-stream con SGLang TP=1 sobre una RTX PRO 6000 Blackwell de 96 GB. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM para inferencia completa: 46,9 GB de pesos; con overhead de SGLang y `--mem-fraction-static 0.85` se recomienda una GPU de 96 GB para mantener todos los pesos y la tabla PLE en VRAM.
- GPU validadas: 1× NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120).
- GPU consumer: en RTX 5090 de 32 GB se puede ejecutar usando `--ple-offload-embedding`, que mantiene la tabla PLE FP8 de 20 GB en RAM de host y los expertos NVFP4 en GPU.
- Despliegue: SGLang (validado, con flags específicos para GDN, QSA y MTP); vLLM declarado como librería pero sin receta de despliegue en la model card.
- Latencia y throughput: 187,4 tok/s single-stream en la configuración validada; no se reportan datos de throughput agregado ni latencia de prefill con contexto largo.
- Flags relevantes de SGLang: `--tp 1`, `--no-ple-offload-embedding`, `--mem-fraction-static 0.85`, `--chunked-prefill-size 8192`, `--qsa-indexer-dtype fp8_e4m3`, backends flashinfer para atención lineal, `--mamba-ssm-dtype bfloat16`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Notas |
|---|---|---|---|---|---|
| ressl/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8B totales (~3B activos) | 1.048.576 | Apache-2.0 | NVFP4 + FP8 + BF16 | 46,9 GB, 187,4 tok/s en RTX PRO 6000 |
| ressl/Qwen4-35B-A3B-uncensored (BF16) | 56,8B totales (~3B activos) | 1.048.576 | Apache-2.0 | BF16 | 113,7 GB, requiere mayor VRAM; HumanEval 85,37% |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (~3B activos) | 1.048.576 | Apache-2.0 | BF16 | Modelo original con censura; HumanEval 83,54%; 955/1120 rechazos duros |
| Minos-v1 (referencia de la model card) | no disponible | no disponible | no disponible | no disponible | Usado como comparativa de rechazos: 17/1120 confident en EN |

## Limitaciones y advertencias

- Modelo abliterado: elimina deliberadamente los rechazos de seguridad, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; la model card lo restringe a investigación de seguridad autorizada y pentesting.
- Idiomas limitados a inglés y alemán; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de calibración.
- La cuantización NVFP4 puede degradar sutilmente capacidades en tareas no cubiertas por la validación del autor (solo HumanEval, rechazos y tool-call smoke).
- La calibración se realizó con un dataset limitado (256 muestras de harmless_alpaca), lo que puede sesgar la cuantización hacia ese dominio.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento sin censura traslada al desplegador la responsabilidad legal y de cumplimiento.
- Requiere SGLang con flags específicos y `--trust-remote-code`; la compatibilidad con vLLM no está validada en la model card.
- En GPU de 32 GB el offload de PLE a RAM introduce latencia adicional no cuantificada.
- No se detalla el método de abliteración ni las capas intervenidas, lo que dificulta reproducir o auditar el proceso.
- Fecha de creación 2026-12-06 con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base abliterado: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/ressl
- Web del autor: https://ressl.ch/
- LinkedIn del autor: https://www.linkedin.com/in/robertressl/
- Patreon del autor: https://www.patreon.com/cw/ressl
