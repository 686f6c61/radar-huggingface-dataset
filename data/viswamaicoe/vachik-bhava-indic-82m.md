# viswamaicoe/vachik-bhava-indic-82M

## Resumen

Vachik Bhava Indic 82M es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Se trata de un ajuste fino del modelo Kokoro-82M de hexgrad, adaptado para dar servicio a siete lenguas indias (telugu, kannada, malayalam, tamil, hindi, marathi y bengalí) además de inglés indio, con un total de 21 voces y estilos. El modelo resuelve el problema de la síntesis de voz multilingüe de calidad en lenguas indias con un coste computacional muy bajo: 42,1 MB de pesos cuantizados frente a los 327 MB del Kokoro original.

La arquitectura es la de Kokoro-82M (un modelo de TTS basado en StyleTTS2 con vectores de estilo aprendidos), adaptada a los nuevos idiomas y empaquetada en 4 bits, con 8 bits en algunas capas sensibles. El modelo declara 41.207.701 parámetros reales en los safetensors, lo que lo sitúa en la categoría de modelos ultraligeros capaces de ejecutarse en CPU a aproximadamente 3 veces la velocidad de tiempo real con 8 hilos, generando audio a 24 kHz.

Su relevancia actual radica en la combinación de cobertura lingüística (siete lenguas indias más inglés indio), tamaño reducido y precisión fonética declarada: en frases de centro de llamadas no vistas durante el entrenamiento, el autor reporta un CER del 1,37 % en hindi y del 0,49 % en telugu, con MOS predicho de 3,66 y 3,59 respectivamente. El modelo se distribuye bajo licencia CC-BY-SA 4.0 y está pensado para despliegues en producción con recursos limitados, como centralitas telefónicas o asistentes embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 con vector de estilo aprendido), adaptada a lenguas indias |
| Parametros totales | 41.207.701 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (mayoría de pesos) y 8 bits (capas sensibles) |
| Idiomas soportados | Telugu, kannada, malayalam, tamil, hindi, marathi, bengalí e inglés indio |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Safetensors |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces disponibles | 21 voces y estilos (incluye estilos de centro de llamadas y de agente) |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |
| Modelo base | hexgrad/Kokoro-82M |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, un sistema de TTS basado en la familia StyleTTS2 que emplea un vector de estilo aprendido para transportar la expresión y la prosodia de cada voz. Sobre esa base, el autor ha adaptado el modelo a siete lenguas indias y al inglés indio, manteniendo la filosofía de "bhava" (expresión) que da nombre a la serie: cada voz se define por un vector de estilo que controla el timbre y la entonación. La adaptación incluye un front-end determinista propio para cada idioma, con reglas de eliminación de schwa, nukta, reglas específicas para bengalí y marathi, y sandhi tamil, junto con un conjunto de fonemas propio, sin G2P neuronal.

El modelo se distribuye cuantizado a 4 bits en la mayoría de los pesos y a 8 bits en algunas capas sensibles, lo que reduce el tamaño a 42,1 MB (frente a los 327 MB del Kokoro original) y permite inferencia en CPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es la combinación de un front-end fonético determinista multilingüe con una cuantización agresiva que preserva la calidad declarada.

## Capacidades

- Síntesis de voz (text-to-speech) en telugu, kannada, malayalam, tamil, hindi, marathi, bengalí e inglés indio.
- 21 voces y estilos predefinidos, incluyendo voces masculinas y femeninas, estilos de centro de llamadas (`te_ccF`) y estilos de agente (`app_agent_f`, `app_agent_m`).
- Control de expresión y prosodia mediante vectores de estilo aprendidos (arquitectura "bhava").
- Front-end fonético determinista multilingüe con reglas de schwa, nukta, sandhi tamil y reglas específicas de bengalí y marathi.
- Generación de audio a 24 kHz.
- Inferencia en CPU a aproximadamente 3 veces la velocidad de tiempo real con 8 hilos.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; el modelo es exclusivamente de síntesis de voz.

## Casos de uso

- **Atención al cliente telefónica automatizada**: el modelo puede generar respuestas habladas en hindi, telugu o inglés indio con estilos de centro de llamadas (`te_ccF`, `app_agent_f`), adecuados para sistemas IVR y centralitas. Su bajo coste (42 MB) permite desplegarlo en servidores modestos o incluso en el borde.
- **Asistentes de voz embebidos en dispositivos**: al ejecutarse en CPU a 3× tiempo real con 8 hilos, es viable integrarlo en routers, televisiones o electrodomésticos con recursos limitados que necesiten respuestas habladas en lenguas indias.
- **Locución de contenidos multilingües**: generación de audiolibros, noticias o avisos en siete lenguas indias con una única instalación de 42 MB, seleccionando la voz adecuada por idioma y género.
- **Sistemas de accesibilidad**: lectura en voz alta de textos en pantalla para usuarios de lenguas indias, con voces masculinas y femeninas y estilos variados para adaptarse al contexto.
- **Prototipado rápido de aplicaciones de voz**: al ser un modelo ligero y de licencia CC-BY-SA 4.0, permite iterar en demos y pruebas de concepto de asistentes conversacionales sin infraestructura GPU.
- **Generación de avisos y alertas en inglés indio**: con WER declarado del 3,3–4,7 % y MOS predicho de 3,67–4,13 en inglés indio, es adecuado para mensajes de emergencia, notificaciones y sistemas de megafonía automatizada.
- **Investigación en TTS de bajos recursos**: sirve como punto de partida para experimentos de cuantización, adaptación de dominio o evaluación de front-ends fonéticos deterministas en lenguas indias.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) son los siguientes:

| Dataset | Métrica | Valor |
|---|---|---|
| Frases de centro de llamadas no vistas, hindi (30) | CER % (IndicConformer-600M) | 1,37 |
| Frases de centro de llamadas no vistas, hindi (30) | MOS predicho (UTMOS22) | 3,66 |
| Frases de centro de llamadas no vistas, telugu (30) | CER % (IndicConformer-600M) | 0,49 |
| Frases de centro de llamadas no vistas, telugu (30) | MOS predicho (UTMOS22) | 3,59 |
| Frases retenidas en inglés indio (50), voz `en_ta_f` | WER % (Whisper large-v3) | 3,3 |
| Frases retenidas en inglés indio (50), voz `en_ta_f` | MOS predicho (UTMOS22) | 4,13 |

El autor indica además que, en frases de centro de llamadas no vistas, el modelo comete un 1,4 % de errores de carácter en hindi y un 0,5 % en telugu, frente al 1,0–1,2 % en hindi de IndicF5, Indic Parler-TTS y Veena, que son entre 30 y 180 veces más grandes. El MOS corresponde a la predicción de UTMOS22 (escala 1–5), no a una prueba de escucha humana.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el caso base; el modelo está diseñado para inferencia en CPU. En GPU, el tamaño de pesos (42,1 MB) implica un consumo de VRAM mínimo, aunque no se especifica en la información disponible.
- **GPU recomendadas**: no se especifican; cualquier GPU con al menos unos cientos de MB de VRAM podría alojar los pesos, pero el autor no documenta requisitos de GPU.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo, aunque el caso de uso principal declarado es CPU.
- **CPU**: aproximadamente 3 veces la velocidad de tiempo real con 8 hilos.
- **Opciones de despliegue**: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de TTS).
- **Latencia y throughput**: el autor declara 3× tiempo real en CPU con 8 hilos; no se proporcionan cifras de latencia por petición ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas indios | Tamaño | Licencia | CER hindi declarado |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 41,2 M | 7 + inglés indio | 42,1 MB (4/8 bits) | CC-BY-SA 4.0 | 1,37 % |
| IndicF5 | No disponible (30–180× mayor según el autor) | Lenguas indias | No disponible | No disponible | 1,0–1,2 % |
| Indic Parler-TTS | No disponible (30–180× mayor según el autor) | Lenguas indias | No disponible | No disponible | 1,0–1,2 % |
| Veena | No disponible (30–180× mayor según el autor) | Lenguas indias | No disponible | No disponible | 1,0–1,2 % |

La comparativa se basa en las afirmaciones del autor de la model card; no se dispone de parámetros, licencias ni tamaños exactos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); el MOS es una predicción de UTMOS22, no una prueba de escucha humana.
- El modelo solo realiza síntesis de voz; no admite entrada de audio, tool calling ni razonamiento multi-paso.
- No se documentan sesgos conocidos, pero al entrenarse en lenguas indias y inglés indio puede presentar sesgos de acento, género o registro en función de las voces disponibles.
- Riesgo de alucinación fonética en palabras fuera del dominio de entrenamiento, especialmente en frases con code-switching o nombres propios.
- La licencia CC-BY-SA 4.0 permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor.
- No se especifican limitaciones de longitud de contexto ni de número máximo de caracteres por petición.
- El front-end determinista puede fallar en casos edge de sandhi, nukta o schwa no cubiertos por las reglas.
- El tamaño del repositorio aparece como 0,0 GB en Hugging Face, lo que puede indicar que los pesos no están alojados en el repositorio principal o que el dato no es fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample (ruta base de los ejemplos de la model card)
