# tencent/LIVoice-Simul-4B

## Resumen

LIVoice-Simul-4B es un modelo de traducción simultánea de voz a voz (*speech-to-speech*) desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/LIVoice-Simul-4B`. El modelo está orientado a la traducción en *streaming*, es decir, a convertir audio hablado en un idioma a audio hablado en otro idioma de forma continua y con baja latencia, sin esperar a que termine la frase completa del hablante. Este tipo de sistema es relevante para aplicaciones de interpretación en tiempo real, reuniones multilingües y atención al cliente internacional.

El modelo se apoya en varios modelos base (`Qwen/Qwen3.5-4B`, `Qwen/Qwen3-0.6B` y `mistralai/Voxtral-Mini-4B-Realtime-2602`), lo que sugiere una arquitectura compuesta que combina un codificador de audio en tiempo real, un componente de razonamiento lingüístico y un módulo de síntesis o generación de voz. Los metadatos del Hub indican 6.318.465.280 parámetros de pesos completos y un tamaño de repositorio de 15,1 GB, con pesos en safetensors y ONNX. Soporta cuatro idiomas (chino, inglés, japonés y coreano) y se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (*gated*) que requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compuesta sobre modelos base Qwen3.5-4B, Qwen3-0.6B y Voxtral-Mini-4B-Realtime-2602 (detalle exacto no disponible) |
| Parametros totales | 6.318.465.280 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona el modelo base Qwen3-0.6B como cuantizado) |
| Idiomas soportados | chino (zh), ingles (en), japones (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Los metadatos del Hub indican que el modelo se construye sobre tres modelos base: `Qwen/Qwen3.5-4B`, `Qwen/Qwen3-0.6B` (marcado como cuantizado) y `mistralai/Voxtral-Mini-4B-Realtime-2602`. Voxtral-Mini-4B-Realtime es un modelo de audio en tiempo real, lo que encaja con la naturaleza de traducción simultánea del sistema; los modelos Qwen aportarían la capacidad lingüística y de generación de texto. El pipeline declarado es `audio-to-audio` y las etiquetas incluyen `streaming_si`, `simultaneous-translation`, `speech-to-speech-translation` y `streaming`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de lo que sugieren las etiquetas (traducción simultánea y streaming). Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Traducción simultánea de voz a voz (*speech-to-speech*) en modo streaming.
- Traducción de audio a audio entre los cuatro idiomas soportados: chino, inglés, japonés y coreano.
- Procesamiento de audio en tiempo real con baja latencia (según la etiqueta `streaming`).
- Soporte multilingüe limitado a los idiomas declarados (zh, en, ja, ko).
- Exportación en ONNX, lo que facilita el despliegue en entornos de inferencia optimizados.
- No se dispone de información sobre soporte de *tool calling*, agentes, razonamiento multi-paso, visión, modo de pensamiento ni otras capacidades especiales.

## Casos de uso

- Interpretación en reuniones multilingües: el modelo puede traducir en tiempo real las intervenciones de hablantes en chino, inglés, japonés o coreano, permitiendo que participantes de distintos idiomas sigan la conversación sin esperar a la traducción completa de cada frase.
- Atención al cliente internacional: integrado en un sistema de telefonía o VoIP, permite atender llamadas en un idioma y responder en otro con audio sintetizado, reduciendo la necesidad de agentes políglotas.
- Subtitulado y doblaje en directo: en retransmisiones o eventos, el modelo puede generar audio traducido en streaming para audiencias de distintos idiomas.
- Asistentes de viaje o atención presencial: dispositivos o aplicaciones que traducción conversaciones cara a cara entre un usuario y un interlocutor local en tiempo real.
- Mediación en soporte técnico remoto: técnicos que atienden a clientes en otro idioma pueden usar el modelo para comunicarse por voz sin intermediarios.
- Accesibilidad y contenidos educativos: traducción simultánea de clases, conferencias o vídeos en directo a los idiomas soportados.
- Integración en pipelines de comunicación empresarial: dado el formato ONNX y el soporte de streaming, puede desplegarse en servicios de mensajería de voz o plataformas de colaboración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 6.318 millones de parámetros en precisión completa (FP16), el modelo requeriría aproximadamente 12-13 GB de VRAM solo para los pesos, más memoria adicional para el estado de streaming y el procesamiento de audio. En cuantización de 8 bits podría situarse en torno a 6-7 GB, y en 4 bits alrededor de 3-4 GB, aunque estos cálculos son estimaciones y no datos oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs de gama alta para consumo (RTX 4090, 24 GB) en FP16, y en GPUs de datacenter (A100, H100) para despliegues de producción.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; por el tamaño de pesos, es plausible en RTX 4090 y GPUs con 16 GB o más en cuantización, pero no hay datos verificados.
- Opciones de despliegue: se distribuyen pesos en ONNX y safetensors, lo que permite usar ONNX Runtime, así como frameworks estándar de inferencia (vLLM, TGI, llama.cpp) si el modelo base lo permite. No se especifican opciones oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de traducción simultánea de voz a voz. Los modelos base mencionados (Qwen3.5-4B, Qwen3-0.6B y Voxtral-Mini-4B-Realtime-2602) son componentes del propio sistema, no alternativas comparables. No se han encontrado en la información proporcionada modelos de la misma categoría con datos verificables para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Acceso restringido (*gated*): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Cobertura lingüística limitada a cuatro idiomas (zh, en, ja, ko); no se declara soporte para español ni otros idiomas.
- No se dispone de información sobre sesgos, tasas de alucinación o calidad de traducción en dominios específicos.
- Al ser un modelo de audio a audio en streaming, la latencia y la calidad pueden verse afectadas por la duración de las frases y la calidad del audio de entrada.
- Aunque la licencia es Apache 2.0, el acceso restringido puede imponer condiciones adicionales de uso que deben revisarse antes de un despliegue comercial.
- No hay datos públicos de benchmarks que permitan validar el rendimiento frente a alternativas.
- El tamaño del repositorio (15,1 GB) y el número de parámetros (6.318 millones) implican requisitos de hardware considerables para inferencia en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/LIVoice-Simul-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Voxtral-Mini-4B-Realtime-2602: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Web de Tencent: https://www.tencent.com/
- Wikipedia (Tencent): https://en.wikipedia.org/wiki/Tencent
