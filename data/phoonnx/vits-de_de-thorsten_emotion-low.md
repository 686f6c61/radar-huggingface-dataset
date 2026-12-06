# Phoonnx/vits-de_de-thorsten_emotion-low

## Resumen

`Phoonnx/vits-de_de-thorsten_emotion-low` es un modelo de síntesis de voz (text-to-speech) en alemán basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI como parte de su catálogo de voces para Mimic 3. El modelo se distribuye empaquetado en formato ONNX para su uso con phoonnx, la librería de TTS en Python del proyecto TigreGotico, y está pensado para integrarse en asistentes de voz y entornos OVOS (Open Voice OS).

Se trata de una voz concreta del conjunto `de_DE/thorsten-emotion_low`, identificada por su etiqueta "low" (variante de menor coste computacional dentro del catálogo de voces de Mimic 3) y por incorporar modelado de emoción en el habla. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante el fonemizador gruut a través de la librería scriptconv, lo que condiciona tanto su pipeline de uso como sus requisitos de instalación.

El modelo es relevante para desarrolladores que necesitan una voz alemana ligera, ejecutable en CPU y con licencia CC-BY-SA-4.0, dentro de un stack de código abierto orientado a asistentes de voz. Su tamaño de repositorio (~0,1 GB) y su formato ONNX lo sitúan en el segmento de TTS de bajos recursos, no en el de síntesis neuronal de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | aleman (`de`, `de-DE`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA (via scriptconv) |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales, junto con un alineamiento monotónico latente que sustituye a los tradicionales modelos acústicos y vocoders separados. El resultado es un sistema que genera forma de onda directamente a partir de la secuencia de fonemas, sin necesidad de un vocoder externo.

En este caso, el modelo procede del catálogo de voces de Mimic 3 de Mycroft AI, en la ruta `de_DE/thorsten-emotion_low`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o ajuste fino adicional. La etiqueta "emotion" indica que la voz fue entrenada o ajustada para expresar emoción en el habla, y "low" que corresponde a la variante de menor tamaño o coste del par de voces disponible para ese hablante. El empaquetado para phoonnx añade una capa de conversión a ONNX y una integración con el front-end de texto de scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante gruut antes de pasarlo al modelo.

## Capacidades

- Síntesis de voz en alemán (`de-DE`) a partir de texto, con salida en formato WAV.
- Modelado de emoción en el habla, según la designación de la voz en el catálogo upstream.
- Entrada basada en fonemas IPA generados por gruut, lo que permite un control más fino de la pronunciación que el texto plano.
- Ejecución sobre ONNX, lo que facilita el despliegue en CPU y en entornos sin GPU.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Integración en Python mediante `TTSModelManager` de phoonnx, con carga de voces y síntesis a fichero WAV.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- No soporta visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz domésticos en alemán: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo permite dotar de voz a un asistente local sin depender de servicios en la nube, gracias a su ejecución ONNX en CPU.
- Lectura de notificaciones y avisos en sistemas embebidos: su tamaño reducido (~0,1 GB) y su naturaleza ONNX permiten desplegarlo en dispositivos con recursos limitados, como Raspberry Pi, para leer alertas o estados del sistema en alemán.
- Síntesis de voz para aplicaciones de accesibilidad: conversión de texto a voz en lectores de pantalla o interfaces para personas con discapacidad visual en entornos germanoparlantes, con la ventaja de una licencia abierta que permite redistribución.
- Generación de audiolibros o contenido narrado de bajo coste: la voz puede sintetizar pasajes largos por fragmentos, aunque sin ventana de contexto textual, por lo que la coherencia prosódica entre frases depende del front-end y del troceado manual.
- Pruebas y desarrollo de pipelines TTS: al ser una voz empaquetada para phoonnx, sirve como referencia para validar integraciones de scriptconv, gruut y el propio motor phoonnx antes de pasar a voces de mayor calidad.
- Prototipado de interfaces conversacionales en alemán: equipos que desarrollan chatbots de voz pueden usar esta voz para pruebas de concepto sin incurrir en costes de API de TTS comerciales.
- Investigación en TTS ligero: el modelo es útil como baseline de comparación para estudiar el equilibrio entre calidad, emoción y coste computacional en arquitecturas VITS de baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es previsible que funcione en CPU sin GPU dedicada, pero no se documentan cifras oficiales de memoria.
- GPU recomendadas: no disponible; el modelo no está diseñado específicamente para aceleración por GPU.
- Compatibilidad con GPU de consumo: no disponible; por su tamaño, cualquier GPU de consumo moderna debería poder ejecutarlo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: phoonnx (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-de_de-thorsten_emotion-low | VITS | de-DE | ~0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face |
| Otras voces del catalogo Mimic 3 (de_DE) | VITS | de-DE | no disponible | CC-BY-SA-4.0 (upstream) | ONNX / otros | GitHub MycroftAI/mimic3-voices |
| Modelos TTS neuronales de mayor tamano (p. ej. familia XTTS) | no disponible en la informacion proporcionada | multiidioma | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser una voz entrenada sobre un hablante concreto (thorsten), puede presentar sesgos de prosodia y estilo asociados a ese corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un TTS puede producir pronunciaciones incorrectas o artefactos acústicos ante texto fuera de dominio o fonemas mal generados por el front-end.
- Limitación de idioma: el modelo solo soporta alemán (`de-DE`); no se debe usar con texto en otros idiomas.
- Dependencia del front-end: requiere gruut y scriptconv para generar los fonemas IPA de entrada; un fallo en la normalización de texto afecta directamente a la calidad de la síntesis.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es importante revisar las implicaciones para uso comercial y para la redistribución de voces modificadas.
- Ausencia de benchmarks: no hay métricas publicadas de calidad (MOS, inteligibilidad) que permitan evaluar su rendimiento frente a alternativas.
- Modelo de nicho: con 98 descargas y 0 likes en el momento de la consulta, la comunidad de usuarios es muy reducida, lo que limita el soporte y la documentación disponible.
- Sin ventana de contexto textual: la síntesis se realiza por fragmentos, sin coherencia prosódica global entre frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten_emotion-low
- Upstream en GitHub (MycroftAI/mimic3-voices, voz de_DE/thorsten-emotion_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten-emotion_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
