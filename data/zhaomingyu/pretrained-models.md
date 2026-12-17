# zhaomingyu/pretrained-models

## Resumen

Moshi es un modelo fundacional multimodal de voz y texto desarrollado por Kyutai, diseñado para mantener conversaciones habladas en tiempo real y en modo full-duplex. A diferencia de los asistentes de voz tradicionales basados en una cadena de ASR, LLM y TTS, Moshi formula el diálogo hablado como generación directa de voz a voz: parte de un backbone de lenguaje de texto (Helium) y genera tokens de audio procedentes del cuantizador residual del códec neuronal Mimi, modelando de forma paralela su propia voz y la del usuario. Esta arquitectura elimina la necesidad de turnos de habla explícitos y permite dinámicas conversacionales arbitrarias, con una latencia teórica de 160 ms (200 ms en la práctica).

La versión publicada en este repositorio es una cuantización en precisión bf16 del modelo original, con 7.687.729.152 parámetros en total y un tamaño de repositorio de 37,1 GB. El modelo está orientado al inglés y se distribuye bajo licencia CC-BY-4.0. Su relevancia radica en ser el primer modelo de lenguaje hablado full-duplex en tiempo real publicado abiertamente, junto con el códec Mimi, que combina información semántica y acústica en tokens de audio a 12 Hz y 1,1 kbps.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional multimodal de voz y texto (speech-text) con backbone de lenguaje de texto (Helium) y generación de audio en tokens mediante el códec neuronal Mimi; modelado en flujos paralelos para voz propia y del usuario |
| Parámetros totales | 7.687.729.152 |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (versión publicada en este repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería: moshi; también etiquetado con diffusers) |

## Arquitectura y entrenamiento

Moshi se construye sobre un backbone de modelo de lenguaje de texto (Helium) y genera voz como tokens procedentes del cuantizador residual de Mimi, un códec neuronal de audio que opera a 12 Hz con una tasa de bits de 1,1 kbps y combina información semántica y acústica. El modelo modela de forma separada su propia voz y la del usuario en flujos paralelos, lo que permite eliminar los turnos de habla explícitos y modelar dinámicas conversacionales arbitrarias. Además, predice tokens de texto alineados temporalmente como prefijo de los tokens de audio mediante el método "Inner Monologue", que mejora la calidad lingüística del habla generada y habilita reconocimiento de voz en streaming y texto-a-voz.

El entrenamiento de Helium combina un 12,5 % de fuentes curadas de alta calidad (Wikipedia con cinco dumps de 2017, 2018, 2019, 2021 y 2022, Wikibooks, Wikisource, Wikinews, StackExchange y artículos científicos de peS2o) y un 87,5 % de datos web filtrados de CommonCrawl (crawls 2018-30, 2019-04, 2019-30, 2020-05, 2020-34, 2021-04, 2021-31, 2022-05, 2022-33 y 2023-40). En audio se emplearon 7 millones de horas de audio no supervisado (mayoritariamente habla en inglés, transcrito con Whisper large v3), el dataset Fisher (2000 horas de conversaciones telefónicas a 8 kHz reescaladas a 24 kHz con AudioSR), un dataset supervisado multi-stream de 170 horas de conversaciones naturales y guionizadas recogidas por Kyutai, y 20.000 horas de datos sintéticos generados por su sistema TTS simulando diálogos entre Moshi y un usuario. El entrenamiento se realizó en 127 nodos DGX de Scaleway, con un total de 1016 GPU H100 de Nvidia.

## Capacidades

- Generación de voz y texto en modo conversacional full-duplex en tiempo real, con latencia teórica de 160 ms (200 ms en la práctica).
- Reconocimiento de voz en streaming y texto-a-voz integrados mediante el método "Inner Monologue".
- Modelado paralelo de la voz del asistente y la del usuario, sin turnos de habla explícitos.
- Conversaciones casuales, hechos básicos, consejos sencillos (recetas, trivia) y roleplay.
- Capacidades multilingües limitadas al inglés.
- No dispone de acceso a herramientas (tool calling / function calling no soportado según la model card).
- Capacidades limitadas para tareas complejas; el modelo se centra en interacciones naturales de baja latencia.
- El códec Mimi puede usarse de forma independiente para entrenar modelos de lenguaje de habla o sistemas TTS.

## Casos de uso

- Asistente conversacional de voz en tiempo real: Moshi puede gestionar diálogos full-duplex con latencia de 200 ms en la práctica, adecuado para interacciones naturales donde el usuario y el asistente hablan de forma solapada sin turnos rígidos.
- Atención al cliente automatizada de baja complejidad: para consultas casuales, preguntas frecuentes o trivia, el modelo responde por voz en inglés con baja latencia, aunque no puede acceder a herramientas ni bases de datos externas.
- Investigación en modelos de lenguaje hablado: el modelo y el códec Mimi sirven como base para experimentos sobre diálogo full-duplex, streaming ASR y TTS, dado que Mimi opera a 12 Hz y 1,1 kbps.
- Sistemas de texto-a-voz: el componente Mimi, que combina información semántica y acústica en tokens de audio, puede reutilizarse para entrenar sistemas TTS o modelos de lenguaje de habla.
- Roleplay y entretenimiento conversacional: la model card indica que el modelo es adecuado para roleplay y conversaciones casuales en inglés.
- Reconocimiento de voz en streaming: la predicción de tokens de texto alineados temporalmente como prefijo de los tokens de audio habilita ASR en streaming integrado en la misma arquitectura.
- Prototipado de agentes de voz con adaptación de dominio: usos downstream requerirían fine-tuning o adaptación al dominio, según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Parámetros totales: 7.687.729.152; el repositorio ocupa 37,1 GB, coherente con pesos en bf16 (aproximadamente 2 bytes por parámetro más componentes auxiliares).
- VRAM estimada para inferencia en bf16: no disponible de forma explícita en la información proporcionada; por el tamaño de pesos, se requiere una GPU con al menos ~16 GB de VRAM para cargar el modelo completo en bf16, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó con 1016 GPU H100 de Nvidia en 127 nodos DGX, pero no se especifican requisitos de inferencia.
- ¿Cabe en GPU consumer?: no disponible de forma explícita; el tamaño de pesos en bf16 (37,1 GB de repositorio) sugiere que no cabe en GPUs consumer de 24 GB sin cuantización adicional, pero no hay confirmación en la información disponible.
- Opciones de despliegue: la librería indicada es `moshi`; la model card remite al README del repositorio de Kyutai para instrucciones de inicio. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: latencia teórica de 160 ms y 200 ms en la práctica, según la model card. Throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con modelos similares en la información disponible. La model card menciona que, en su análisis de toxicidad, Moshi se sitúa en la media de los modelos existentes respecto a la generación textual, pero no ofrece una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Sesgos: el modelo muestra sesgo hacia ciertos dominios y temas sobrerrepresentados en los datos de entrenamiento.
- Toxicidad: aunque se entrenó con algunas salvaguardas, el análisis de toxicidad indica un comportamiento en la media de los modelos existentes en generación textual.
- Alucinación: no se detalla explícitamente, pero el modelo tiene capacidades relativamente limitadas y está orientado a interacciones naturales, no a tareas complejas.
- Idioma: entrenado únicamente en inglés; no hay soporte multilingüe.
- Restricciones de uso: la model card indica que el modelo es solo para investigación y no se recomienda para dar consejos ni para desempeñar funciones profesionales. No debe usarse para suplantar a otras personas ni con fines maliciosos.
- Voz única: el modelo está entrenado para producir una sola voz para evitar la suplantación de identidad.
- Sin acceso a herramientas: no dispone de tool calling ni function calling, lo que limita su uso en flujos agénticos.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero la model card restringe el uso a investigación y desaconseja aplicaciones profesionales; conviene revisar la compatibilidad entre la licencia y las advertencias del autor.
- Caveat de producción: las limitaciones sociotécnicas del modelo requieren perspectiva temporal para establecerse, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/zhaomingyu/pretrained-models
- Repositorio principal: https://github.com/kyutai-labs/moshi
- Paper: http://kyutai.org/Moshi.pdf
- Demo: https://moshi.chat/
- Especificación de model card de Hugging Face: https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Documentación de model cards: https://huggingface.co/docs/hub/model-cards
