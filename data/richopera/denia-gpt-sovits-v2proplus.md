# Richopera/Denia-gpt-sovits-v2proplus

## Resumen

Denia-gpt-sovits-v2proplus es un modelo de síntesis de voz (text-to-speech) entrenado mediante fine-tuning con GPT-SoVITS v2ProPlus para reproducir la voz del personaje Denia (达妮娅) del videojuego *Wuthering Waves*, tal como suena en su doblaje chino a cargo de la actriz de voz 戈昕宇. No es un modelo de lenguaje general, sino un par de checkpoints (componente GPT y componente SoVITS) que se cargan conjuntamente en un entorno GPT-SoVITS compatible con la versión v2ProPlus para clonar el timbre y la dicción de una referencia de audio.

El modelo lo publica el usuario Richopera como fine-tuning del paquete oficial GPT-SoVITS de lj1995 y se distribuye bajo una licencia propia, la Richopera Voice Model License v2.0, que restringe el uso a fines no comerciales. El repositorio ocupa unos 0,8 GB e incluye dos checkpoints de aproximadamente 148 MiB y 165 MiB. El entrenamiento se realizó sobre un conjunto de 712 fragmentos de audio extraídos del juego, con una duración total de 48 minutos y 3,866 segundos.

Su relevancia es acotada: se trata de un modelo de nicho orientado a la clonación de una voz concreta con fines creativos o de investigación, no de un modelo de propósito general. El idioma declarado es únicamente chino (zh), aunque hereda la capacidad nativa de síntesis entre idiomas de GPT-SoVITS. No se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (componente GPT + componente SoVITS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la referencia de audio recomendada es de 3 a 10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); herencia de síntesis entre idiomas de GPT-SoVITS |
| Licencia | richopera-voice-model-license-v2.0 |
| Formato de pesos | checkpoints .ckpt (GPT) y .pth (SoVITS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GPT-SoVITS v2ProPlus, un sistema de síntesis de voz que combina un componente GPT (modelo autorregresivo que modela la secuencia de tokens acústicos) con un componente SoVITS (modelo de voz basado en VITS que convierte la representación intermedia en audio). En inferencia se proporciona un clip de referencia junto con su transcripción exacta; el modelo utiliza ese clip para guiar el timbre y la dicción de la voz generada. Los dos checkpoints deben cargarse juntos en una versión de GPT-SoVITS compatible con v2ProPlus y no deben mezclarse con checkpoints de versiones incompatibles.

El entrenamiento utilizó la configuración por defecto de GPT-SoVITS v2ProPlus. El componente GPT se entrenó durante 15 épocas y el SoVITS durante 8 épocas, alcanzando el paso 1.424. El conjunto de datos, denominado Richopera/Denia-voice, consta de 712 clips cortados de las líneas de voz originales del juego, con una duración total de 48 minutos y 3,866 segundos. El entrenamiento se ejecutó el 19 de septiembre de 2026, entre las 21:15 y las 22:12 (aproximadamente una hora), en un equipo con CPU Intel Core Ultra 9 275HX a 2,70 GHz, 32 GB de RAM y una GPU NVIDIA GeForce RTX 5070 Laptop de 8 GB. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en chino, guiada por un clip de referencia de 3 a 10 segundos.
- Clonación de timbre y dicción: reproduce la voz del personaje Denia a partir de una referencia limpia de un solo hablante.
- Síntesis entre idiomas: hereda la capacidad nativa de GPT-SoVITS para generar voz en un idioma distinto al de la referencia.
- Generación de audio a partir de frases completas, que suelen dar resultados más estables que frases muy cortas.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio de entrada más allá de la referencia ni modo de razonamiento.
- No es un modelo de lenguaje: no genera texto.

## Casos de uso

- Doblaje amateur de contenido fan: generar líneas de voz del personaje Denia para vídeos, cómics o animaciones no comerciales, usando un clip de referencia limpio y su transcripción exacta para guiar el timbre.
- Creación de audiolibros o narraciones con voz de personaje: convertir texto en chino en audio con la voz clonada, útil para proyectos creativos personales con la atribución exigida por la licencia.
- Pruebas de investigación en clonación de voz: evaluar el comportamiento de GPT-SoVITS v2ProPlus con un conjunto de datos pequeño (48 minutos) y un entrenamiento corto (una hora) en hardware de consumo.
- Prototipado de asistentes de voz con personalidad: experimentar con una voz concreta para demos no comerciales de interfaces conversacionales, siempre que se respete la restricción de uso no comercial.
- Generación de mods o contenido para la comunidad del juego: producir voces para modificaciones no oficiales de *Wuthering Waves* o contenido derivado, con la atribución a la actriz de voz y al entrenador.
- Docencia y demostraciones de TTS: ilustrar el flujo de fine-tuning de GPT-SoVITS con un caso real y reproducible, dado que la model card documenta el hardware, la duración y los hiperparámetros empleados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó con una GPU de 8 GB, lo que sugiere que la inferencia cabe en GPU de consumo con 8 GB o más.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Laptop (8 GB) fue suficiente para el entrenamiento; se desconoce el rendimiento en A100 o H100.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento documentado (RTX 5070 Laptop, 8 GB).
- Opciones de despliegue: GPT-SoVITS WebUI compatible con v2ProPlus; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos de clonación de voz en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Base | Idioma | Licencia | Formato | Uso comercial |
|---|---|---|---|---|---|
| Denia-gpt-sovits-v2proplus | GPT-SoVITS v2ProPlus | zh | Richopera Voice Model License v2.0 | .ckpt + .pth | No permitido sin permiso |
| GPT-SoVITS (base, lj1995) | GPT-SoVITS | multilingüe (según versión) | según proyecto original | .ckpt + .pth | según licencia original |
| Alternativas de clonación de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la Richopera Voice Model License v2.0 solo permite uso personal y no comercial, y la publicación no comercial de audio generado con atribución. La redistribución de pesos originales o derivados requiere permiso escrito previo.
- La licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal; el modelo es no oficial y no está afiliado a Kuro Games ni a la actriz de voz.
- Obligación de atribución: al publicar obras generadas debe mostrarse de forma destacada "Character voice actor: 戈昕宇" y "Voice model trained by: Richopera".
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede producir artefactos, prosodia inestable o pronunciaciones incorrectas, especialmente con frases muy cortas o textos fuera del dominio de entrenamiento.
- Dependencia de la referencia: la calidad depende de un clip limpio, seco, de un solo hablante y de 3 a 10 segundos; el ruido de fondo, la reverberación o varios hablantes degradan el resultado.
- Cobertura de idioma limitada: el modelo se entrenó con voz en chino y solo declara soporte de zh; la síntesis entre idiomas puede degradarse.
- Conjunto de datos pequeño: 712 clips y 48 minutos de audio, con un entrenamiento de una hora, lo que limita la generalización frente a voces y estilos no vistos.
- Compatibilidad estricta: los checkpoints solo funcionan en entornos GPT-SoVITS que soporten v2ProPlus y deben cargarse juntos; mezclarlos con otras versiones provoca fallos de carga.
- Sesgos: no documentados, pero al derivarse de una única interpretación vocal puede reproducir sesgos prosódicos y estilísticos de esa actuación concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/Denia-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Denia-voice
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Licencia (inglés): https://huggingface.co/Richopera/Denia-gpt-sovits-v2proplus/blob/main/LICENSE_en.md
- Licencia (chino): https://huggingface.co/Richopera/Denia-gpt-sovits-v2proplus/blob/main/LICENSE.md
- README en chino: https://huggingface.co/Richopera/Denia-gpt-sovits-v2proplus/blob/main/README_zh.md
- Página del juego *Wuthering Waves*: https://wutheringwaves.kurogames.com/en/main/
- Perfil de 花儿不哭 en Bilibili: https://space.bilibili.com/5760446
- Perfil de 戈昕宇 en Bilibili: https://space.bilibili.com/107085992
- Contacto: richopera@outlook.com
