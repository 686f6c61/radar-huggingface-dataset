# skhromov/caramel-2-int8

## Resumen

Caramel-2 (int8) es una copia cuantizada a 8 bits de `naklecha/caramel-2`, un modelo de texto a voz (TTS) de 1.115 millones de parámetros desarrollado por Cloudy (Cloudy Softwares Inc.). El modelo original fue destilado a partir de VoxCPM2 de OpenBMB y esta versión ha sido producida por el usuario `skhromov` con el objetivo específico de ejecutar el modelo en navegador mediante WebGPU, reduciendo el tamaño de descarga de aproximadamente 2,4 GB a unos 1,5 GB y necesitando aproximadamente la mitad de memoria GPU.

La relevancia de esta variante radica en su enfoque práctico: mantiene la fidelidad acústica del modelo original (una distancia log-mel de 0,9–1,7 dB frente a la referencia float32 de MLX, muy por debajo de los 16–34 dB que separan dos semillas distintas de la misma frase) mientras habilita despliegues en entornos con recursos limitados, como aplicaciones web del lado del cliente. La cuantización se aplica únicamente a las capas lineales grandes de las cuatro pilas transformer y a unas pocas proyecciones auxiliares, dejando embeddings, normalizaciones, sesgos y proyecciones pequeñas en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (cuatro pilas) con proyecciones de fusión y vocoder separado |
| Parámetros totales | 1.115.525.696 (~1,1B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 simétrica por grupos de 64 con escalas en float32; resto de pesos en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` int8 + `vocoder.safetensors` + `voices.safetensors`) |

## Arquitectura y entrenamiento

Caramel-2 es un modelo de texto a voz de 1,1B parámetros con cuatro pilas transformer. La cuantización de esta variante afecta a las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de las cuatro pilas, además de `enc_to_lm_proj`, `fusion_concat_proj` y `stop_proj`. Cada matriz cuantizada se almacena como `X.weight` en `I8` con forma `[out_features, in_features]` acompañada de `X.weight_scale` en `F32` con forma `[out_features, in_features / 64]`. La cuantización es simétrica con grupos de 64 a lo largo de la dimensión de entrada, usando `scale = max(|w|) / 127` y `q = floor(w / scale + 0.5)`. El resto de parámetros (embeddings, normalizaciones, sesgos y proyecciones pequeñas) permanece en bf16, igual que en el modelo original.

El modelo base fue destilado a partir de VoxCPM2 de OpenBMB (licencia Apache 2.0). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor de la cuantización probó también una versión de 4 bits, que fue descartada porque producía aproximadamente veinte veces más deriva a cambio de solo un 8 % adicional de velocidad.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Generación de audio con vocoder dedicado (`vocoder.safetensors`) y selección de voces predefinidas (`voices.safetensors`).
- Ejecución en navegador mediante WebGPU gracias a la cuantización int8 y a la reducción de memoria.
- Compatibilidad con el motor de referencia `caramel.py` (requiere desquantización previa con MLX a bf16).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Síntesis de voz en el navegador: la cuantización int8 y el tamaño de 1,5 GB permiten cargar el modelo en aplicaciones web con WebGPU sin depender de un servidor de inferencia, reduciendo la latencia de red y los costes de infraestructura.
- Lectura de contenido accesible: integración en lectores de pantalla o extensiones del navegador que conviertan texto en audio para usuarios con discapacidad visual, aprovechando la ejecución local.
- Generación de audiolibros y narraciones: el modelo produce tomas de voz consistentes con una misma semilla, adecuadas para narrar capítulos largos con una voz estable.
- Prototipado de asistentes conversacionales: el modelo puede generar respuestas habladas en inglés dentro de un pipeline de chat, con la ventaja de que la inferencia ocurre en el dispositivo del usuario.
- Pruebas de doblaje y preproducción de audio: generación rápida de locuciones para maquetas o vídeos internos sin necesidad de grabar con actores de voz.
- Educación y aprendizaje de idiomas: reproducción de frases en inglés con distintas voces para ejercicios de escucha y pronunciación en aplicaciones educativas.
- Investigación en TTS: base cuantizada para experimentar con cuantización, destilación y despliegue en entornos de recursos limitados, dado que el autor documenta las métricas de deriva frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad acústica frente a la referencia MLX en float32:

| Configuración | Error por paso | Distancia log-mel frente a MLX float32 |
|---|---|---|
| Pesos bf16 originales con matemáticas float32 | ~10⁻⁶ | 0,00 dB |
| Motor bf16 propio de MLX | No disponible | 0,5–1,3 dB |
| Este modelo int8 | ~9 × 10⁻³ | 0,9–1,7 dB |
| Distintas semillas de la misma frase | No disponible | 16–34 dB |

## Requisitos de hardware

- VRAM estimada: aproximadamente la mitad que el modelo original bf16 (el autor indica que necesita "about half the GPU memory"); el tamaño de descarga es de 1,5 GB frente a 2,4 GB del original.
- GPU recomendadas: no se especifican modelos concretos; el caso de uso principal es WebGPU en navegador, por lo que cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de consumo con soporte WebGPU, aunque no se detallan modelos concretos.
- Opciones de despliegue: WebGPU en navegador; `caramel.py` con desquantización previa mediante MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que una versión de 4 bits ofrecía solo un 8 % más de velocidad, lo que sugiere que la ganancia de velocidad de int8 frente a bf16 es moderada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 (int8) | ~1,1B | No disponible | Distancia log-mel 0,9–1,7 dB frente a float32 | Apache 2.0 | Hugging Face |
| Caramel-2 (bf16 original) | ~1,1B | No disponible | Referencia (0,00 dB frente a sí mismo) | Apache 2.0 | Hugging Face (`naklecha/caramel-2`) |
| VoxCPM2 (OpenBMB) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- Riesgo de alucinación acústica o artefactos en la síntesis: la cuantización introduce una deriva de 0,9–1,7 dB frente a la referencia, aunque el autor indica que las tomas "suenan parecidas".
- La licencia Apache 2.0 exige conservar `LICENSE` y `NOTICE` y acreditar a Cloudy (Cloudy Softwares Inc.) al compartir el modelo o trabajos derivados; Caramel-2 fue destilado de VoxCPM2 de OpenBMB (Apache 2.0).
- `caramel.py` espera pesos en bf16, por lo que es necesario desquantizar con MLX antes de usarlo con ese motor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una variante reciente y poco validada por la comunidad.
- No se documentan restricciones de uso comercial más allá de las condiciones de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skhromov/caramel-2-int8
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Sitio de Cloudy: https://cloudy.so
