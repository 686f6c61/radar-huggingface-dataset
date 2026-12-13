# summerAIO/Irodori-TTS-v4.1-Small-LUNA

## Resumen

Irodori-TTS-v4.1-Small-LUNA es una modificación en el espacio de pesos (weight-space) del modelo de síntesis de voz Aratako/Irodori-TTS-v4.1-Small, publicada por el usuario summerAIO. No se trata de un reentrenamiento: el checkpoint se construye mediante combinación lineal de pesos de modelos públicos ya existentes, transplantando el task vector del modelo Yomi sobre la variante oficial MeanFlow de pocos pasos, e incorporando un parche de velocidad que fuerza bf16 en CPU. El resultado es una variante "turbo" orientada a la inferencia más rápida posible en CPU, con un muestreador MeanFlow de 4 NFE (evaluaciones de función) por defecto.

El modelo resuelve el problema del coste computacional de la síntesis de voz en entornos sin GPU. Frente al modelo original, que emplea 40 pasos de flujo rectificado (RF) en fp32, esta variante reduce el número de pasos a 4 y aplica fusiones de operadores (concatenación QKV/gate, SwiGLU, plegado de weight-norm, RoPE real, DiT y códec en bf16), logrando una reducción drástica del tiempo real de inferencia del DiT. El modelo cuenta con 773.261.345 parámetros y está especializado en japonés.

Es relevante ahora porque demuestra que es posible obtener inferencia de TTS en CPU con latencia competitiva sin reentrenar, únicamente mediante manipulación de pesos y parches de código en tiempo de carga. El autor lo publica junto a una variante "quality-safe" (SUN) de 24 pasos, ofreciendo dos puntos en la curva calidad/velocidad. La licencia es MIT, igual que los modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con muestreador MeanFlow y códec DACVAE |
| Parámetros totales | 773.261.345 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (DiT y códec); fp32 para el estado ODE; no se documentan otras cuantizaciones |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, claves oficiales sin fusionar; codec_folded_fp32.safetensors opcional) |

## Arquitectura y entrenamiento

El modelo base es un DiT (Diffusion Transformer) para text-to-speech con un códec DACVAE para la decodificación de audio. La variante LUNA no introduce entrenamiento nuevo: todos los pesos se obtienen por combinación lineal de checkpoints públicos. Concretamente, la fórmula aplicada es W = MF + 1.0 · (Yomi − v4.1), partiendo de Aratako/Irodori-TTS-v4.1-Small-MF, es decir, se transpone el task vector de Yomi (takuma104/Irodori-TTS-v4.1-Small-Yomi) sobre el modelo MeanFlow oficial. No se ejecutaron actualizaciones de gradiente.

La innovación técnica principal es el parche de velocidad aplicado en tiempo de carga mediante speed_patch.py: plegado de weight_norm del DACVAE, fusión de JointAttention (wq|wk|wv|gate) y de SwiGLU (w1|w3), sustitución de RoPE complejo por aritmética real y conversión a bf16 tanto del DiT como del códec. El muestreador es MeanFlow con 4 NFE por defecto. Adicionalmente se requiere un parche de código (code_patches/cpu_bf16_ode_fp32.patch) para permitir bf16 en CPU y mantener el estado de la ODE en fp32; sin él, la inferencia en CPU con bf16 falla o deriva numéricamente. Todo el trabajo de modificación y benchmark se realizó en una VM con CPU únicamente (8 núcleos).

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Clonación de voz mediante audio de referencia (parámetro --ref).
- Inferencia rápida en CPU gracias al muestreador MeanFlow de 4 NFE.
- Decodificación de audio mediante códec DACVAE integrado.
- Soporte de síntesis de frases simples sin referencia y con referencia en la misma sesión.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidades multilingües limitadas al japonés según la model card.

## Casos de uso

- Síntesis de voz en entornos sin GPU: el modelo está diseñado y benchmarkeado en una VM CPU-only de 8 núcleos, por lo que es adecuado para servidores sin acelerador donde se necesite generar audio en japonés con latencia reducida.
- Generación de audiolibros o contenido narrado en japonés: la clonación de voz permite mantener una voz de referencia consistente a lo largo de múltiples fragmentos de texto.
- Asistentes de voz embebidos o de borde: al reducir el RTF del DiT de aproximadamente 2,43 a 0,12, el modelo puede integrarse en dispositivos con CPU limitada donde el modelo original sería inviable.
- Prototipado rápido de interfaces de voz: el script synthesize.py de ejemplo y el flujo de descarga con huggingface_hub permiten poner en marcha un pipeline de TTS en pocos pasos para validar productos de voz en japonés.
- Doblaje o localización de contenido al japonés: la combinación de texto a voz con clonación permite generar pistas de voz sintética para vídeos o presentaciones.
- Evaluación comparativa de variantes de TTS: al publicarse junto a la variante SUN (24 pasos, quality-safe), permite comparar en el mismo entorno la curva calidad/velocidad para elegir el punto adecuado en producción.
- Investigación en modificación de pesos (weight-space editing): sirve como ejemplo reproducible de transplantación de task vectors y parches de velocidad sin reentrenamiento.

## Benchmarks y rendimiento

Los benchmarks publicados se ejecutaron en una VM Grok Bot (CPU-only, 8 núcleos), con 4 hilos, sobre 40 frases planas y 10 de clonación. Las métricas incluyen RTF total y de modelo, CER y CER de kana (mediante kotoba-whisper-v2.0-faster), UTMOS22-strong, similitud de hablante con WavLM-base-plus-sv y watermarking desactivado. El modelo original usa los valores por defecto oficiales (40 pasos RF, fp32, sin parche de velocidad).

| Modelo | RTF total | RTF modelo | CER | CER kana | MOS | CER clonación | CER kana clonación | MOS clonación | Similitud hablante |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original (v4.1-Small) | 2,959 | 2,17 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| LUNA (Turbo, 4 NFE) | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El extracto de la model card solo incluye la primera fila de la tabla de benchmarks; el resto de valores no está disponible en la información proporcionada. Sí se documentan datos parciales: en la pantalla de velocidad, el RTF del DiT bajó de aproximadamente 2,43 a 0,12; en una pantalla estándar, con a=1.0 el MOS subió ligeramente frente al MF puro (3,263 frente a 3,221) con el mismo CER; con a=0.5 se rompió una utterance de clonación (CER de clonación del 14,4%) y se descartó; en un conjunto de 10 frases de lectura difícil, el MF puro obtuvo mejor resultado (CER 24,6% / MOS 3,358 frente a 28,1% / 3,257).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 773 millones de parámetros en bf16 el peso ronda 1,5 GB, más el códec y el estado de la ODE en fp32.
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU.
- ¿Cabe en GPU de consumo? No se indica, pero por tamaño (773 M de parámetros) es plausible en GPUs de consumo; no confirmado en la información.
- Despliegue: paquete oficial Irodori-TTS de Python con el parche cpu_bf16_ode_fp32.patch aplicado, speed_patch.py en tiempo de carga, script synthesize.py, descarga vía huggingface_hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF del DiT reducido de aproximadamente 2,43 a 0,12 en la pantalla de velocidad; el tiempo de pared restante está dominado por la decodificación del códec. RTF total del original 2,959 (RTF modelo 2,17) en CPU de 8 núcleos con 4 hilos; el RTF total de LUNA no está disponible en el extracto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-LUNA | 773 M | no disponible | TTS japonés, MeanFlow 4 NFE, turbo CPU | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small (original) | no disponible | no disponible | TTS japonés, 40 pasos RF, fp32 | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small-SUN | no disponible | no disponible | TTS japonés, 24 pasos RF, quality-safe | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small-MF | no disponible | no disponible | TTS japonés, variante MeanFlow oficial | MIT | Hugging Face |
| Irodori-TTS-v4.1-Small-Yomi | no disponible | no disponible | TTS japonés, fuente del task vector | MIT | Hugging Face |

Los datos de parámetros y contexto de los modelos comparables no están disponibles en la información proporcionada. La comparación cualitativa principal es de velocidad y calidad: LUNA prioriza velocidad (4 NFE) y SUN prioriza calidad (24 pasos RF).

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- Requiere aplicar un parche de código al paquete oficial irodori-tts; sin él, la inferencia en CPU con bf16 falla o deriva numéricamente.
- El modelo se ha validado únicamente en una VM CPU-only de 8 núcleos; el rendimiento en otros entornos no está documentado.
- Riesgo de degradación en frases de lectura difícil: en el conjunto de 10 frases difíciles, el modelo base MF puro superó a esta variante (CER 24,6% frente a 28,1%).
- La combinación con a=0.5 rompió una utterance de clonación (CER de clonación del 14,4%), lo que indica sensibilidad al escalado del task vector.
- No es un reentrenamiento: la calidad depende enteramente de los checkpoints base y de la combinación lineal de pesos.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la inestabilidad en la clonación.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las licencias de los modelos base y del códec DACVAE.
- El tiempo de inferencia restante está dominado por la decodificación del códec, lo que limita la ganancia adicional de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Variante MeanFlow base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Modelo Yomi (fuente del task vector): https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- Variante quality-safe SUN: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-SUN
- Muestras de audio: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA/resolve/main/samples/original.mp3, https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA/resolve/main/samples/sun.mp3, https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA/resolve/main/samples/luna.mp3
