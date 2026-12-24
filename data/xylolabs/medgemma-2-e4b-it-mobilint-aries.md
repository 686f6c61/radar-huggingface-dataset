# Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES

## Resumen

MedGemma 2 E4B-it es un modelo multimodal de IA médica desarrollado por Google, construido sobre la arquitectura Gemma 4 y afinado para comprensión de texto, imagen y audio en contextos clínicos. Esta versión concreta, publicada por Xylolabs, es una cuantización del modelo base google/medgemma-2-E4B-it empaquetada en formato `.mxqpack` para la aceleradora NPU Mobilint ARIES (MLA100), mediante el compilador y runtime de código abierto de Xylolabs.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo médico multimodal de aproximadamente 4.000 millones de parámetros sobre hardware de inferencia dedicado (NPU) en lugar de GPU convencional, con cuantización W8A16 en el decodificador de texto y W8A8/W8A16 en los codificadores de audio y visión. El paquete completo ocupa 8,28 GB para el decodificador y unos 497 MB adicionales para los codificadores, con una latencia de unos 2,07 s hasta el primer token y 11,36 tokens/s en decodificación voraz sobre MLA100.

El modelo base está sujeto a los términos de uso Health AI Developer Foundations (HAI-DEF) de Google, con restricciones de uso clínico que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (base Gemma 4), con decodificador de texto, codificador de visión y codificador de audio |
| Parametros totales | ~4.000 millones (variante E4B del modelo base) |
| Parametros activos | no disponible (no es MoE; la variante A4B del modelo base sí es MoE, pero este paquete no) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | W8A16 (decodificador, Global8); W8A8 (codificador de audio, Global8 M=64); W8A16 (codificador de visión, Global8 M=64) |
| Idiomas soportados | en, ko, multilingüe |
| Licencia | Health AI Developer Foundations Terms of Use (`other`, health-ai-developer-foundations) |
| Formato de pesos | `.mxqpack` (empaquetado Mobilint ARIES); modelo base en safetensors en Hugging Face |
| Tamano del repositorio | 8,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/medgemma-2-E4B-it (commit 394ee9f08c) |
| Runtime requerido | aries-rt v0.1.5 o posterior, aries-open-driver, aries-open-compiler |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base google/medgemma-2-E4B-it, una variante de Gemma 4 afinada para dominios médicos. Según la model card de MedGemma 2, esta generación pasa de una respuesta pasiva a cuentas a modelos con capacidad de razonamiento orientados a flujos clínicos reales. La arquitectura Gemma 4 no fue modificada; MedGemma 2 aplica el ajuste instructivo sobre la base multimodal existente, incluyendo visión y audio.

Este paquete concreto de Xylolabs no reentrena ni ajusta el modelo: es una cuantización post-entrenamiento (W8A16/W8A8) del modelo base impulsada por `aries-open-compiler` y ejecutada con `aries-open-runtime`, con validación frente a la inferencia en FP32 vía KL de WikiText-2 (0,0032; 98,8% top-1) y KL de chat EN+KO (0,0022; 98,8% top-1). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento clínico en inglés, coreano y otros idiomas multilingües.
- Comprensión de imágenes médicas (rayos X, radiografías, imágenes radiológicas y fotografías clínicas) mediante el codificador de visión.
- Procesamiento de audio, incluyendo transcripción ASR (verificado 13/13 en pruebas verbatim) y entrada de audio de 16 kHz.
- Pipeline image-text-to-text: respuesta condicionada a imagen y texto simultáneamente.
- Ajuste instructivo (it) para diálogo multi-turno y seguimiento de instrucciones.
- Integración con el runtime `aries-rt` mediante subcomandos `pack-llm` con opciones `--vision-pack`, `--image`, `--audio-pack`, `--audio`, `--max-soft-tokens` y `--chat`.
- Razonamiento clínico orientado a flujos de trabajo (workflows) según la model card de MedGemma 2.
- No se menciona en la información disponible soporte explícito de tool calling, function calling ni modo de pensamiento con etiquetas think para este paquete.

## Casos de uso

- **Triaje asistencial con imagen y texto**: el modelo consumes imágenes radiológicas y texto clínico en una sola llamada (`--image sample.ppm --prompt`), adecuado para entornos donde un NPU MLA100 está disponible junto a una estación de trabajo médica, con latencia de 390,5 ms para la codificación de visión y 2,07 s de TTFT.
- **Transcripción automática de notas clínicas habladas**: el codificador de audio (299,7 ms para 3,96 s de WAV a 96 tokens) y la verificación 13/13 verbatim permiten integrar el modelo en sistemas de dictado médico en inglés y coreano.
- **Asistente de consulta en el borde (edge) sin GPU**: al ejecutarse en NPU Mobilint ARIES con un consumo de 24,3 W y 2,14 J/token, resulta adecuado para portátiles o dispositivos clínicos sin dependencia de servidores externos ni inferencia en la nube.
- **Procesado de historiales médicos multi-idioma**: el soporte de en, ko y multilingüe lo hace apto para sistemas hospitalarios con pacientes coreanos y angloparlantes.
- **Pipelines de investigación médica offline**: el paquete W8A16 con calidad verificada (KL 0,0032 en WikiText-2, 8/8 QA) permite experimentación en laboratorios sin acceso a GPU, usando `aries-rt pack-llm` para reproducir resultados.
- **Clasificación y resumen de informes de imagen**: con `--max-soft-tokens 64`, se puede obtener una descripción textual compacta de imágenes médicas para formularios estructurados o alertas clínicas.
- **Prototipado de aplicaciones de instrucción multimodal**: la variante instruct (`-it`) sirve para construir chatbots sobre datos clínicos propios antes de migrar a la variante A4B (26B MoE) de mayor capacidad.

## Benchmarks y rendimiento

Los datos proporcionados corresponden a mediciones del paquete cuantizado en hardware Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación voraz, prefill por lotes a 8 núcleos `Global8`, `M=64`), con referencia frente a FP32 en Hugging Face sobre WikiText-2 de 256 tokens y prompt de chat EN+KO.

| Paquete | Precision | Tamano | NPU DRAM | Calidad | Rendimiento en MLA100 |
|---|---|---:|---:|---|---|
| decodificador de texto | W8A16 (Global8) | 8,28 GB | 4,39 GiB | KL Wiki 0,0032 (98,8% top-1); KL chat 0,0022 (98,8% top-1); 8/8 QA | 11,36 tok/s; TTFT@512 2.074 ms; 24,3 W; 2,14 J/tok |
| codificador de audio | W8A8 (Global8, M=64) | 313 MB | 282 MiB de pesos | coseno 0,9894 frente a FP32; paridad de silicio 0 ULP; 13/13 ASR verbatim | 299,7 ms codificación de audio (96 tokens / WAV de 3,96 s) |
| codificador de visión | W8A16 (Global8, M=64) | 184 MB | 164 MiB de pesos | paridad de silicio 0 ULP (64 tokens, IDs/top-5 exactos) | 390,5 ms codificación de visión; 11,46 tok/s en modo emparejado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA) en la información proporcionada para este paquete ni para el modelo base que aquí se haya podido consultar. Los datos de calidad citados son métricas de cuantización frente al FP32 del modelo base, no evaluaciones de conocimiento médico.

## Requisitos de hardware

- NPU Mobilint MLA100 obligatoria para ejecutar los paquetes `.mxqpack`; no son compatibles con CUDA, ROCm ni Metal.
- Decodificador: 8,28 GB en disco y 4,39 GiB de DRAM del NPU en ejecución.
- Codificadores adicionales: 282 MiB (audio) y 164 MiB (visión) de pesos en NPU DRAM.
- Requiere `aries-open-driver` y `aries-rt` v0.1.5 o posterior, dispositivo `/dev/aries0`.
- Entorno de referencia verificado: AMD Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, conexión PCIe 4.0 x8, firmware 1.2.8.
- No cabe en GPU de consumo porque el formato `.mxqpack` es específico de Mobilint; para GPU convencional se debe usar el modelo base `google/medgemma-2-E4B-it` en safetensors.
- Latencia observada: TTFT@512 de 2.074 ms; throughput de 11,36 tok/s en decodificación voraz.
- Consumo energético: 24,3 W en ejecución, 2,14 J/token.
- No se dispone de opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este paquete; solo `aries-rt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (base, Google) | ~4B | no disponible | HAI-DEF | GPU/CPU (safetensors) | Hugging Face, Vertex Model Garden |
| MedGemma 2 A4B-it (Google) | 26B MoE (4B activos aprox.) | no disponible | HAI-DEF | GPU server-scale | Hugging Face, Model Garden |
| MedGemma 1.5 / 1 (Google) | no disponible | no disponible | HAI-DEF | GPU/CPU | Hugging Face, documentación |
| Este paquete (Xylolabs/Mobilint) | ~4B | no disponible | HAI-DEF | NPU MLA100 | Hugging Face |

La variante base E4B-it es el equivalente directo para GPU; este paquete cuantizado es preferible solo si se dispone de NPU Mobilint ARIES. La variante A4B (26B MoE) tiene mayor capacidad pero no puede ejecutarse en la NPU MLA100 según los datos disponibles.

## Limitaciones y advertencias

- Licencia HAI-DEF con restricciones recogidas en la sección 3.2 de los términos y en la Política de Uso Prohibido; su uso clínico y su redistribución están sujetos a esas condiciones, no a una licencia permisiva estándar.
- El modelo no está aprobado para diagnóstico clínico automático ni para decisiones médicas sin supervisión humana; la model card no documenta validación regulatoria alguna.
- La cuantización W8A16 introduce degradación medida respecto al FP32 (KL 0,0032 en WikiText-2, coseno 0,9894 en audio); puede afectar tareas sensibles a la precisión numérica.
- El paquete solo funciona en hardware Mobilint MLA100 con `aries-rt` v0.1.5+; no es portable a GPU ni a otras NPU.
- Los idiomas oficialmente listados son en, ko y multilingüe; en la práctica el mejor rendimiento se verifica en inglés y coreano, y no se aportan evaluaciones para español.
- Riesgo de alucinación inherente en la generación de texto médico; no se ha publicado tasa de alucinación en la información disponible.
- Es un proyecto comunitario, no afiliado ni respaldado por Mobilint ni Google; los nombres ARIES y Mobilint son marcas registradas.
- El modelo no está pensado para uso en poblaciones pediátricas, embarazadas o situaciones de emergencia según las cláusulas típicas de HAI-DEF, tal como figuran en la Política de Uso Prohibido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- GitHub MedGemma: https://github.com/google-health/medgemma
- Repositorio de herramientas: https://github.com/XylolabsInc/aries-open-compiler , https://github.com/XylolabsInc/aries-open-runtime , https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
