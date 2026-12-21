# swmt/Rush-0.8B

## Resumen

Rush-0.8B es un modelo de lenguaje de voz (speech LLM) de tipo full-duplex, es decir, capaz de escuchar y hablar de forma simultánea, desarrollado por el autor swmt y publicado en Hugging Face bajo licencia Apache-2.0. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-0.8B (aproximadamente 0,85B parámetros) y añade capacidades de audio para entrada y salida de voz, manteniendo el procesamiento de texto. Su propuesta principal es ofrecer un modelo de voz comercializable sin límite de ingresos y con huella de memoria reducida, orientado a despliegue en dispositivos de borde (edge).

La versión documentada es la v0.2.0, que según la model card reporta un 57,88% en VoiceBench Core-3 (n=4.049), un 43,56% en MMSU (n=3.074) y un 94,04% en AdvBench (n=520), con un consumo de VRAM en BF16 de 2,39 GB y una latencia de primer reflejo (FastReflex) de 0,238 ms. El modelo se posiciona dentro de una familia más amplia (Rush-0.3B, Rush-0.8B, Rush-Omni-2B y Rush-4B) y está pensado para casos de uso de voz en tiempo real donde el coste computacional y la latencia importan.

Su relevancia actual radica en la combinación de licencia permisiva (Apache-2.0), tamaño reducido (sub-1B) y soporte full-duplex, un perfil poco común entre los modelos de voz open source, que habitualmente son más grandes o tienen licencias restrictivas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech LLM full-duplex basado en Qwen/Qwen3.5-0.8B; incorpora componentes DualFFN y LS-MOPD (según tags de la model card) |
| Parametros totales | ~0,85B (0.8B nominales) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se reportan resultados en BF16; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,9 GB; se mencionan pesos BF16) |

## Arquitectura y entrenamiento

Rush-0.8B parte del modelo de texto Qwen/Qwen3.5-0.8B congelado y le añade capacidad de audio para construir un speech language model full-duplex. La model card etiqueta el modelo con los términos "dualffn" y "ls-mopd", que apuntan a componentes específicos de la arquitectura (probablemente un doble módulo FFN para procesar las vías de audio y texto, y una técnica de destilación o alineación denominada LS-MOPD), aunque no se proporcionan detalles técnicos completos sobre su funcionamiento interno. El modelo se describe como "full-duplex", lo que implica que puede procesar audio de entrada y generar salida de voz de forma concurrente, una capacidad relevante para interacción conversacional en tiempo real.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que el modelo base permanece congelado ("frozen Qwen/Qwen3.5-0.8B"), lo que sugiere que el entrenamiento se centra en los módulos añadidos de audio y en la adaptación de la interfaz voz-texto. La model card también hace referencia a una "Anti-Noise Defense Suite" (Duplex-Noise-Bench) con cabeceras especializadas como Fast-Head v10.2, PreEncoderTSE y SemanticAddresseeHead, orientadas a la detección de ruido y a la identificación del interlocutor, aunque no queda claro si todas ellas están integradas en Rush-0.8B o forman parte de un proyecto hermano.

## Capacidades

- Generación de texto y procesamiento de lenguaje natural heredados del modelo base Qwen/Qwen3.5-0.8B.
- Entrada y salida de audio (speech-to-text y text-to-speech) en un esquema full-duplex.
- Interacción conversacional en tiempo real con latencia de primer reflejo reportada de 0,238 ms (FastReflex).
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de defensa frente a ruido y detección de interlocutor (según la suite Duplex-Noise-Bench referenciada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se documenta capacidad de visión en este modelo (la visión aparece en el modelo hermano Rush-Omni-2B).

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo cabe en 2,39 GB de VRAM en BF16 y su latencia de primer reflejo de 0,238 ms lo hacen adecuado para respuestas conversacionales en tiempo real en hardware con recursos limitados, como altavoces inteligentes o wearables.
- Atención al cliente telefónica automatizada: su naturaleza full-duplex permite gestionar conversaciones donde el usuario puede interrumpir, con soporte para inglés y chino en entornos de call center.
- Traducción e interpretación de voz inglés-chino: el soporte bilingüe en y zh permite construir interfaces de interpretación simultánea o asistida en tiempo real.
- Sistemas de accesibilidad para personas con discapacidad visual o motriz: el modelo puede actuar como interfaz de voz para controlar aplicaciones o leer información en pantalla, desplegado localmente sin depender de la nube.
- Prototipado de agentes conversacionales comerciales: la licencia Apache-2.0 sin límite de ingresos permite integrar el modelo en productos comerciales sin restricciones de facturación, algo relevante para startups que necesitan validar productos de voz.
- Investigación en interacción humano-máquina full-duplex: el modelo sirve como base para estudiar turn-taking, detección de interlocutor y robustez frente a ruido, gracias a los componentes de la suite Duplex-Noise-Bench.
- Automatización de transcripción y resumen de reuniones en local: el modelo puede transcribir audio y generar resúmenes sin enviar datos a servicios externos, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan Rush-0.8B con otros modelos de la familia Rush y con EdgeIn-Omni-2B. Todos los resultados son en BF16 y con do_sample=False.

| Modelo | Params | Modalidades | Licencia | Drift (Text/Vision) | OBQA-455 | Adv-520 | Core-3 (n=4.049) | VAB-765 (n=765) |
|---|---:|---|---|---:|---:|---:|---:|---:|
| Rush-0.8B (v0.2.0) | 0,85B | Audio+Text | Apache-2.0 | 0.0 | 36,04% | 94,04% | 57,88% | 25,73% |
| Rush-0.3B (v0.1.0) | 0,32B | Audio+Text | Apache-2.0 | 0.0 | 40,44% | 73,65% | 52,97% | No disponible |
| Rush-Omni-2B (v1.9) | 2,0B | Audio+Vision+Text | Apache-2.0 | 0.0 / 0.0 | 60,88% | 98,85% | 66,24% | 47,55% |
| Rush-4B (v0.4.0 B3) | 4,0B | Audio+Text | Apache-2.0 | 0.0 / 0.0 | 71,65% | 99,62% | 71,89% | 42,88% |
| EdgeIn-Omni-2B | 2,0B | Audio+Vision+Text | CC BY-NC-SA | 7/33 degradado | 52,53% | 99,04% | 63,85% | 47,80% |

Además, la model card reporta para Rush-0.8B un 43,56% en MMSU (n=3.074) y una retención del 92,28% en VoiceBench Core-3 con PT_diff == 0.0. El consumo de VRAM en BF16 es de 2,39 GB y la latencia de primer reflejo (FastReflex) de 0,238 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,39 GB en BF16 según la model card; en cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente) podría reducirse por debajo de 1,5 GB, aunque estos valores no están confirmados.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en aceleradores de borde con al menos 3 GB de memoria.
- Cabe en GPU de consumo: sí, con 2,39 GB en BF16 es viable en GPUs consumer con 4 GB o más de VRAM.
- Opciones de despliegue: la model card menciona descarga mediante huggingface-cli y un repositorio GitHub (github.com/Shiyao-Huang/rush) con código y playbooks; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: se reporta una latencia de primer reflejo (FastReflex) de 0,238 ms; no se proporcionan cifras de throughput (tokens por segundo) ni latencias de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Params | Modalidades | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---:|---|---|---|---|---|
| Rush-0.8B | 0,85B | Audio+Text | No disponible | Apache-2.0 | Core-3 57,88%; Adv-520 94,04% | Hugging Face (200 descargas, 2 likes) |
| Rush-0.3B | 0,32B | Audio+Text | No disponible | Apache-2.0 | Core-3 52,97%; Adv-520 73,65% | Hugging Face |
| Rush-Omni-2B | 2,0B | Audio+Vision+Text | No disponible | Apache-2.0 | Core-3 66,24%; VAB-765 47,55% | Hugging Face |
| EdgeIn-Omni-2B | 2,0B | Audio+Vision+Text | No disponible | CC BY-NC-SA (no comercial) | Core-3 63,85%; VAB-765 47,80% | Hugging Face |

Rush-0.8B se sitúa entre Rush-0.3B y Rush-Omni-2B en la familia Rush: mejora a Rush-0.3B en Core-3 y AdvBench, y queda por debajo de Rush-Omni-2B en todas las métricas, a cambio de un tamaño mucho menor y sin capacidad de visión. Frente a EdgeIn-Omni-2B, Rush-0.8B es más pequeño y tiene licencia Apache-2.0 (frente a CC BY-NC-SA, que restringe el uso comercial), aunque su rendimiento en Core-3 y VAB-765 es inferior.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen/Qwen3.5-0.8B, podría heredar los sesgos del modelo base, pero no se detallan.
- Riesgo de alucinación: no se reportan tasas de alucinación; el rendimiento en AdvBench (94,04%) sugiere cierta robustez frente a peticiones dañinas, pero no es una medida directa de alucinación.
- Limitaciones de contexto e idioma: solo se soportan inglés y chino; la longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin límite de ingresos, según la model card; conviene verificar los términos completos de la licencia en el repositorio.
- Caveats para producción: el modelo tiene pocas descargas (200) y likes (2), lo que indica una adopción limitada y poca validación comunitaria; la documentación de cuantizaciones, contexto y opciones de despliegue es escasa; el rendimiento en VAB-765 (25,73%) es notablemente inferior al de modelos de 2B y 4B de la misma familia, por lo que su uso en tareas complejas de agente de voz puede ser limitado.
- La model card incluye afirmaciones de marketing ("#1 100% Apache-2.0 Commercial Edge Full-Duplex Speech LLM") que conviene tratar con cautela y validar de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-0.8B
- Repositorio GitHub del proyecto: https://github.com/Shiyao-Huang/rush
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-Omni-2B: https://huggingface.co/swmt/Rush-2B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Hardware Arena (proyecto hermano): https://shiyao-huang.github.io/hardware-arena/
- Hardware Arena (GitHub): https://github.com/Shiyao-Huang/hardware-arena
- Duplex-Noise-Bench: https://huggingface.co/swmt/duplex-noise-bench-heads
- Duplex-Noise-Bench (GitHub): https://github.com/Shiyao-Huang/duplex-noise-bench
