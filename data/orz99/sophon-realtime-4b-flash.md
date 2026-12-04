# orz99/Sophon-Realtime-4B-Flash

## Resumen

Sophon-Realtime-4B-Flash es un modelo de voz full-duplex (speech-to-speech) de 4.000 millones de parámetros desarrollado por orz99 y publicado bajo licencia Apache-2.0. Resuelve el problema de la conversación hablada natural en tiempo real: escucha mientras el usuario habla, espera a través de las pausas a mitad de frase, responde con el primer audio en aproximadamente 0,21 segundos y se detiene en el momento en que el usuario interrumpe. Pertenece a la familia Sophon-Realtime, que ofrece tres variantes sobre el mismo «cerebro» de 4B (Tag, Flash y E2E); esta ficha cubre la variante Flash.

El modelo se apoya en DuplexJev-4B-Para, un modelo de voz de 4B del mismo autor, al que se le ha fusionado un adaptador de escritura de etiquetas de sonido. La variante Flash emplea un modelo de habla más ligero y rápido que pronuncia la respuesta etiquetada con una pasada forward por cada trama de 80 ms. Está pensado para ejecutarse en local en una única GPU de 24 GB (unos 21 GB de uso) o en un Mac con 16 GB o más mediante la build MLX.

Su relevancia actual radica en que combina turn-taking de calidad cercana a los modelos de 32B de la familia (96,3 en Full-Duplex-Bench v1.0) con un coste de hardware de gama consumer-prosumer, licencia permisiva y compatibilidad con la API OpenAI Realtime, además de integración con LiveKit y Pipecat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de voz full-duplex speech-to-speech; cerebro DuplexJev-4B-Para con adaptador de etiquetas fusionado; en la build Flash un modelo de habla ligero genera la respuesta etiquetada (una pasada por trama de 80 ms) |
| Parametros totales | 4B (cerebro); el resto de componentes de audio no se detalla |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; existe build MLX para Mac) |
| Idiomas soportados | chino y ingles (mejor rendimiento); frances, espanol, italiano y aleman (uso practicable) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vllm); build MLX aparte |

## Arquitectura y entrenamiento

Sophon-Realtime-4B-Flash es un sistema full-duplex de audio a audio construido sobre el cerebro DuplexJev-4B-Para, un modelo de voz de 4B al que se ha fusionado un adaptador que escribe etiquetas de sonido (risas, suspiros, énfasis) dentro de la respuesta. En la variante Flash, un modelo de habla más ligero y rápido convierte esa respuesta etiquetada en audio, con una pasada forward por cada trama de 80 ms, lo que permite el streaming de baja latencia. El modelo solo procesa voz: no tiene visión.

El sistema está diseñado para el diálogo continuo: escucha de forma simultánea mientras el usuario habla, decide cuándo ha terminado la intervención (incluidas pausas a mitad de frase), emite back-channels, gestiona el barge-in y detiene la generación en el instante en que el usuario interrumpe. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La tasa de etiquetas de sonido sobre conversaciones reservadas es de 0,36, idéntica a la de los datos de referencia.

## Capacidades

- Conversación de voz full-duplex en tiempo real: escucha mientras habla el usuario y responde con el primer audio en unos 0,21 s (medido en una RTX PRO 6000).
- Turn-taking natural: espera a través de pausas a mitad de frase, emite back-channels y se detiene al ser interrumpido.
- Clonación de voz con unos pocos segundos de audio de referencia, en tiempo real (builds Flash y Tag).
- Habla expresiva mediante etiquetas de sonido: risas, suspiros y énfasis en palabras cuando encaja.
- Percepción paralingüística: capta tono, emoción y acento, no solo las palabras.
- Multilingüe: chino e inglés con el mejor rendimiento; francés, español, italiano y alemán usables.
- Servidor compatible con la API OpenAI Realtime, con integración en LiveKit y Pipecat.
- Fine-tuning con LoRA mediante ms-swift en una sola GPU (unos 12 GB) y fusión en CPU.
- No soporta tool calling ni function calling (limitación explícita de la build de 4B).
- Sin capacidades de visión.

## Casos de uso

- Demos locales de voz: ejecutar el modelo en una única GPU de 24 GB (unos 21 GB) o en un Mac con 16 GB o más mediante la build MLX para mostrar conversación full-duplex sin depender de la nube.
- Compañeros y personajes interactivos: la clonación de voz y las etiquetas de sonido permiten construir personajes con voz propia y expresividad (risas, suspiros) en conversaciones multi-turno.
- Investigación sobre turn-taking: el rendimiento de 96,3 en Full-Duplex-Bench v1.0 y la compatibilidad con la API OpenAI Realtime facilitan experimentos reproducibles sobre pausas, barge-in e interrupciones.
- Atención al cliente de baja latencia: con un primer audio de unos 0,21 s y detección de interrupciones, el modelo puede gestionar diálogos telefónicos o por voz donde la respuesta rápida es crítica, siempre que las respuestas no requieran conocimiento factual extenso.
- Integración en pipelines de agentes de voz: al ser compatible con LiveKit y Pipecat, se puede desplegar como servidor drop-in en aplicaciones de voz existentes que ya usan la API OpenAI Realtime.
- Pruebas de concepto de clonación de voz: con unos segundos de audio de referencia se puede generar una voz personalizada para prototipos y aplicaciones de accesibilidad.
- Fine-tuning específico de dominio: con LoRA y ms-swift en una GPU de unos 12 GB se puede adaptar el modelo a un dominio concreto (por ejemplo, un asistente de un producto) y fusionar los pesos en CPU.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos el 2026-11-16 en una RTX PRO 6000):

| Benchmark | Sophon-Realtime-4B | Haru-4B | PersonaPlex-7B | Moshi-7B |
|---|---|---|---|---|
| VoiceBench AlpacaEval (1-5) | 4,30 | 1,81 | 3,20 | 2,62 |
| VoiceBench CommonEval (1-5) | 3,57 | 1,84 | 2,57 | 2,15 |
| VoiceBench SD-QA (US) | 42,1% | 13,7% | 25,7% | 30,0% |
| Big Bench Audio | 45,4% | 15,8% | 24,8% | 27,8% |
| Full-Duplex-Bench v1.0 | 96,3 | 64,7 | 68,7 | 49,4 |

Comparativa interna de la familia:

| Metrica | 4B | 32B |
|---|---|---|
| VoiceBench overall | 62,4 | 82,8 |
| Big Bench Audio (respuesta hablada, transcrita) | 44,3% | 81,8% |
| Full-Duplex-Bench v1.0 (build Flash) | 96,3 | 97,3 |
| Tasa de etiquetas de sonido en conversaciones reservadas (referencia: 0,36) | 0,36 | no disponible |

Según la model card, entre los modelos full-duplex abiertos su puntuación de VoiceBench está por encima de Freeze-Omni (55,2) y Moshi (29,5) y por debajo de MiniCPM-o (71,2).

## Requisitos de hardware

- VRAM estimada: unos 21 GB en la build Flash (GPU de 24 GB); la build Tag usa unos 27 GB en 32 GB y la E2E unos 31 GB en 32 GB.
- GPU recomendadas: una RTX PRO 6000 es la referencia de las mediciones; cualquier GPU con 24 GB o más (por ejemplo, RTX 4090 de 24 GB) debería cubrir la build Flash.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB; en Mac, con 16 GB o más mediante la build MLX.
- Opciones de despliegue: vLLM (librería declarada), servidor compatible con OpenAI Realtime incluido en el repositorio, integración con LiveKit y Pipecat.
- Latencia: primer audio en 0,21 s en la build Flash (0,4 s en Tag y 0,31 s en E2E), medido con un usuario en una RTX PRO 6000.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Full-Duplex-Bench v1.0 | VoiceBench overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash | 4B | 96,3 | 62,4 | Apache-2.0 | Pesos en HF y ModelScope; API alojada |
| Haru-4B | 4B | 64,7 | no disponible (AlpacaEval 1,81; CommonEval 1,84) | no disponible | no disponible |
| PersonaPlex-7B | 7B | 68,7 | no disponible (AlpacaEval 3,20; CommonEval 2,57) | no disponible | no disponible |
| Moshi-7B | 7B | 49,4 | 29,5 | no disponible | no disponible |
| Freeze-Omni | no disponible | no disponible | 55,2 | no disponible | no disponible |
| MiniCPM-o | no disponible | no disponible | 71,2 | no disponible | no disponible |

## Limitaciones y advertencias

- Conocimiento factual limitado: el cerebro de 4B sabe y razona mucho menos que el de 32B (VoiceBench 62,4 frente a 82,8; Big Bench Audio 44,3% frente a 81,8%), por lo que puede afirmar datos incorrectos con seguridad. Para respuestas que deban ser correctas, la model card recomienda las builds de 32B o la API alojada.
- Sin tool calling ni function calling en la build de 4B.
- Solo voz: el cerebro de 4B no tiene visión.
- Idiomas: el mejor rendimiento se limita a chino e inglés; francés, español, italiano y alemán son usables pero no están optimizados.
- Riesgo de alucinación: no se documentan tasas específicas, pero la propia model card advierte de afirmaciones incorrectas con confianza.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permisiva para uso comercial, sin restricciones adicionales documentadas.
- El contenido de la model card referencia enlaces y servicios de terceros (API alojada, espacio de Hugging Face, número de teléfono) que conviene verificar antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/Sophon-Realtime-4B-Flash
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guía de fine-tuning: https://github.com/adventists-ai/sophon-realtime/blob/main/finetune/README.md#7-4b-builds-sophon-realtime-4b-tag---flash---e2e
- Espacio de demostración: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime?mode=rt4b
- API alojada: https://api.adventists.ai/console/
- Comparativa de modelos full-duplex: https://www.adventists.ai/research/sophon-4b-compare/
- Dataset con todas las respuestas de la comparativa: https://huggingface.co/datasets/adventists-ai/sophon-realtime-4b-compare
- Build MLX: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-MLX
- Cerebro base DuplexJev-4B-Para: https://huggingface.co/adventists-ai/DuplexJev-4B-Para
- Visión general de la familia: https://huggingface.co/adventists-ai/Sophon-Realtime-v1
- Build Tag en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Tag
- Build E2E en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Build Tag en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Tag
- Build Flash en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash
- Build E2E en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-E2E
- Build de 32B (Tag): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Tag
- Build de 32B (Flash): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Build de 32B (E2E): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
