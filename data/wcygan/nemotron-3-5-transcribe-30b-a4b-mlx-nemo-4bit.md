# wcygan/Nemotron-3.5-Transcribe-30B-A4B-MLX-Nemo-4bit

## Resumen

Nemotron 3.5 Transcribe 30B-A4B MLX Nemo 4bit es una cuantización comunitaria del modelo de reconocimiento automático del habla Nemotron 3.5 Transcribe 30B-A4B de NVIDIA, adaptada al ecosistema MLX de Apple Silicon. La publica el usuario wcygan como parte de Nemo, una aplicación de dictado local para macOS, y toma como punto de partida el paquete MLX de Divergent Labs (revisión `40d4c32`), al que sustituye los expertos enrutados de 3 bits por expertos de 4 bits.

El modelo es un transformer con mezcla de expertos (MoE) de 32.311.569.792 parámetros totales, de los cuales solo se activan una fracción por token (la variante A4B indica aproximadamente 4.000 millones de parámetros activos). Está especializado en transcripción de voz a texto en inglés y se distribuye en formato safetensors para la librería MLX, con un tamaño de repositorio de 19,5 GB.

Su relevancia es doble: por un lado, demuestra que es posible ejecutar un modelo de transcripción de 30B con calidad cercana a la versión NVFP4 de NVIDIA en hardware de consumo Apple Silicon, con un pico de memoria de 19 GB y una latencia de parada a texto de 27,4 ms (p50). Por otro, documenta de forma reproducible el proceso de recuantización de expertos NVFP4 a 4 bits afines con MLX, lo que lo convierte en una referencia técnica útil para quien quiera portar modelos MoE grandes a Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); encoder, LLM de 4 bits, encoders de 8 bits, cabecera CTC final y borrador MTP |
| Parametros totales | 32.311.569.792 |
| Parametros activos | Aproximadamente 4.000 millones (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a 4 bits (MLX affine, group_size=64); LLM a 4 bits; encoders a 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de audio con un modelo de lenguaje con mezcla de expertos y una cabecera CTC para el cierre de secuencia, además de un borrador MTP (multi-token prediction) para decodificación especulativa. Los detalles del entrenamiento original de NVIDIA (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha concreta es el proceso de cuantización: cada experto enrutado (`switch_mlp.fc1`, `switch_mlp.fc2`) procede de la release NVFP4 de NVIDIA (revisión `66c6adc`), cuyos valores se decodifican de forma exacta (código E2M1 × escala de bloque E4M3 × escala global por experto) y se recuantizan con `mx.quantize(group_size=64, bits=4)` en MLX 0.32.4 con esquema affine. Los tensores resultantes se almacenan en `experts-4bit-0{0..3}.safetensors` y el archivo `conversion.json` registra ambas fuentes. El resto de componentes (código de runtime, LLM de 4 bits, encoders de 8 bits, borrador MTP, tokenizador y cabecera CTC) se mantiene sin cambios respecto al paquete de Divergent Labs. Nemo lee estos expertos de 4 bits in situ mediante un kernel Metal dedicado.

## Capacidades

- Transcripción de voz a texto en inglés (pipeline `automatic-speech-recognition`).
- Dictado en streaming con latencia de parada a texto baja (p50 de 27,4 ms en Apple M5 Max).
- Procesamiento de clips cortos (5-15 s) y de fragmentos más largos (22-36 s) con una tasa de error medida en LibriSpeech dev.
- Decodificación especulativa mediante borrador MTP, que acelera la generación.
- Ejecución local en Apple Silicon a través de MLX, sin dependencia de servicios en la nube.
- Integración con la aplicación Nemo de macOS para dictado en el sistema.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado local en macOS: la aplicación Nemo usa este modelo para convertir voz en texto en tiempo real con un pico de 19 GB de memoria, adecuado para equipos Apple Silicon de gama alta con 24 GB o más de memoria unificada.
- Transcripción de reuniones y notas de voz: los clips de 22-36 s se transcriben con 25 errores sobre 1.582 palabras en la evaluación del autor, lo que lo hace viable para actas y resúmenes posteriores.
- Subtitulado de contenido en inglés: la latencia de parada a texto de 27,4 ms permite generar subtítulos casi en directo en flujos de streaming.
- Investigación en ASR: el repositorio documenta la recuantización NVFP4 a 4 bits con MLX, por lo que sirve como base reproducible para experimentos de compresión de modelos MoE de audio.
- Prototipado de asistentes de voz sin nube: al ejecutarse íntegramente en local, es apto para entornos con requisitos de privacidad donde no se puede enviar audio a servidores externos.
- Evaluación comparativa de cuantizaciones: las tablas de errores sobre LibriSpeech dev permiten contrastar 3 bits, 4 bits y NVFP4 en el mismo motor de streaming, útil para decidir qué variante desplegar.
- Integración en pipelines de accesibilidad: transcripción de voz a texto para personas con movilidad reducida en aplicaciones de escritorio Mac.

## Benchmarks y rendimiento

Resultados de dictado en inglés medidos en un Apple M5 Max con el motor de streaming de Nemo, sin puntuación ni mayúsculas. La métrica es el número de errores (menor es mejor).

| Conjunto de evaluación | Expertos 3 bits (Divergent) | Expertos 4 bits (este modelo) | Expertos NVFP4 |
|---|---:|---:|---:|
| 150 clips LibriSpeech dev, 5-15 s (3.539 palabras), dos ejecuciones | 95 / 96 errores | 90 / 90 errores | 90 / 89 errores |
| 20 clips LibriSpeech dev, 22-36 s (1.582 palabras) | 34 errores | 25 errores | 25 errores (archivo completo) |

El ahorro en los 150 clips es de 5,5 errores con un intervalo de confianza bootstrap pareado del 95 % de 0,5 a 11,5. Usar los expertos NVFP4 exactos de NVIDIA no aportó ninguna mejora adicional. En cuanto a recursos, el motor alcanzó un pico de 19 GB frente a 26 GB del paquete de 3 bits con la copia empaquetada de Nemo, con una latencia de parada a texto p50 de 27,4 ms frente a 28,9 ms (n = 36 en cada caso).

## Requisitos de hardware

- VRAM o memoria unificada estimada: pico de 19 GB medido con el motor de Nemo en Apple M5 Max; el repositorio ocupa 19,5 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max medido; se requiere memoria unificada suficiente para alojar los 19 GB del modelo más el runtime).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 24 GB o más de memoria unificada; no está pensado para GPU NVIDIA de consumo por su formato MLX.
- Opciones de despliegue: MLX (librería `mlx`) y la aplicación Nemo; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: p50 de 27,4 ms de parada a texto en M5 Max con streaming; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Errores LibriSpeech dev (150 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4 bits, Nemo) | 32,3B totales, ~4B activos | no disponible | 90 / 90 | OpenMDW-1.1 | MLX, safetensors |
| Divergent Labs MLX (3 bits) | 32,3B totales, ~4B activos | no disponible | 95 / 96 | OpenMDW-1.1 | MLX, safetensors |
| NVIDIA NVFP4 | 32,3B totales, ~4B activos | no disponible | 90 / 89 | OpenMDW-1.1 | NVFP4 |

No se dispone de datos de otros modelos de ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Es una cuantización comunitaria de 4 bits: puede introducir degradaciones frente al modelo original de NVIDIA en dominios distintos de LibriSpeech.
- Los benchmarks se limitan a LibriSpeech dev y a un único hardware (Apple M5 Max); no hay evaluación en otros acentos, ruido de fondo ni audio telefónico.
- Riesgo de alucinación y de errores en nombres propios, términos técnicos y cifras, habitual en modelos ASR.
- La licencia OpenMDW-1.1 impone condiciones específicas para uso comercial; conviene revisar `LICENSE`, `THIRD_PARTY_NOTICES.md` y `licenses/` antes de desplegarlo en producción.
- Se distribuye "tal cual", sin garantía, y depende del kernel Metal de Nemo para leer los expertos de 4 bits; otros runtimes pueden no ser compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- No se dispone de información sobre sesgos demográficos o lingüísticos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcygan/Nemotron-3.5-Transcribe-30B-A4B-MLX-Nemo-4bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Release NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Paquete MLX de Divergent Labs: https://huggingface.co/divergentlabs/Nemotron-3.5-Transcribe-30B-A4B-MLX
- Aplicación Nemo: https://github.com/nu-sync/nemo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
