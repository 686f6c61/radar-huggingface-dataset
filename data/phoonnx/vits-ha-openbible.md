# Phoonnx/vits-ha-openbible

## Resumen

vits-ha-openbible es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su librería de inferencia ONNX del mismo nombre. El modelo convierte texto en hausa (código ISO `ha`) en audio inteligible, partiendo de una entrada a nivel de carácter (grafemática) sin fonemización intermedia. Su origen es el modelo `tts_models--hau--openbible--vits` publicado en las releases de Coqui TTS v0.6.2, entrenado presumiblemente con datos del corpus OpenBible en hausa.

La relevancia de este modelo reside en su carácter de recurso de código abierto para una lengua de bajos recursos como el hausa (más de 80 millones de hablantes, principalmente en Nigeria y Níger), donde las opciones TTS comerciales son escasas. Al estar empaquetado en ONNX y distribuido vía la librería phoonnx, se integra en el ecosistema OVOS (Open Voice OS) como plugin de voz, lo que facilita su despliegue en asistentes de voz locales sin dependencia de servicios en la nube.

El repositorio es de pequeño tamaño (0,1 GB), coherente con un modelo VITS de una sola hablante y vocabulario de caracteres. No se dispone de datos sobre número de parámetros ni longitud de contexto en la información proporcionada. La licencia es CC-BY-SA 4.0, lo que permite uso comercial con atribución y compartir-al-igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech, Coqui) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por caracteres, sin ventana declarada) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | hausa (`ha`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. Permite generar audio de forma no autorregresiva, lo que se traduce en inferencia rápida y estable. En esta variante, la entrada de texto se procesa a nivel de grafemas mediante `GraphemePhonemizer` de la librería scriptconv, sin conversión a fonemas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino. El nombre `openbible` sugiere que los datos provienen del corpus OpenBible en hausa, un conjunto de dominio público frecuentemente utilizado para lenguas de bajos recursos. No se documentan innovaciones técnicas adicionales más allá de las propias de VITS.

## Capacidades

- Síntesis de voz a partir de texto en hausa, con salida en formato WAV.
- Entrada a nivel de carácter (grafemas), sin necesidad de fonemización manual.
- Integración con la librería phoonnx para inferencia ONNX en Python.
- Disponibilidad como plugin de voz OVOS (`ovos-tts-plugin-phoonnx`) para asistentes locales.
- Voz única (el modelo declara una sola voz: `coqui/hau-openbible-vits`).
- No se documentan capacidades de clonación de voz, control de prosodia, tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en hausa: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en dispositivos sin conexión a servicios en la nube.
- Lectura de textos y noticias en hausa: dado que acepta entrada a nivel de carácter, puede sintetizar frases arbitrarias del dominio general sin un lexicón fonético previo.
- Accesibilidad para personas con discapacidad visual: conversión de contenido escrito en hausa a audio para lectores de pantalla o aplicaciones de accesibilidad.
- Sistemas de información pública: anuncios automatizados en hausa en contextos de salud, agricultura o servicios ciudadanos, donde el despliegue en hardware modesto es viable por el tamaño reducido del modelo (0,1 GB).
- Investigación en TTS para lenguas de bajos recursos: sirve como línea base reproducible y de código abierto para comparar con modelos entrenados con corpus mayores.
- Prototipado de aplicaciones de voz en Python: la API de phoonnx permite generar archivos WAV en pocas líneas de código, útil para demos y validación de producto.
- Educación y aprendizaje de hausa: generación de audio de apoyo para materiales didácticos, siempre que se respete la licencia CC-BY-SA 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requieren aceleradores de gama alta. Una RTX 3060 o superior es más que suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: phoonnx (Python y OVOS), ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ha-openbible (este) | VITS | hausa | 0,1 GB (repo) | CC-BY-SA 4.0 | Hugging Face, phoonnx |
| Coqui TTS hau-openbible (upstream) | VITS | hausa | no disponible | CC-BY-SA 4.0 | Releases de Coqui TTS v0.6.2 |
| Otros TTS multilingües (p. ej. MMS-TTS de Meta) | VITS | multilingüe (incluye hausa) | no disponible | CC-BY-NC 4.0 (según variante) | Hugging Face |

La comparación con MMS-TTS se ofrece como referencia de categoría (TTS para lenguas de bajos recursos); no se dispone de datos de rendimiento comparativo en la información proporcionada. El modelo upstream de Coqui es funcionalmente equivalente a este empaquetado, diferenciándose solo en el formato de distribución (ONNX para phoonnx frente a checkpoint original).

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse presumiblemente con OpenBible, el dominio y el estilo pueden estar sesgados hacia registro religioso y formal; el rendimiento en lenguaje coloquial o dominios técnicos puede degradarse.
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos de audio ante texto fuera del dominio de entrenamiento, especialmente con números, siglas o préstamos lingüísticos.
- Limitaciones de idioma: solo soporta hausa (`ha`); no se documenta cobertura de dialectos ni de otras lenguas.
- Limitaciones de contexto: no se declara una ventana máxima; entradas muy largas pueden requerir segmentación manual en frases.
- Restricciones de licencia: CC-BY-SA 4.0 obliga a atribuir al autor y a compartir las obras derivadas bajo la misma licencia; verificar compatibilidad en productos comerciales cerrados.
- Caveat para producción: el modelo tiene 84 descargas y 0 likes, lo que sugiere escasa validación comunitaria; conviene evaluar la calidad de audio en el dominio objetivo antes de desplegarlo.
- No se documentan métricas de calidad (MOS, WER) ni pruebas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ha-openbible
- Modelo upstream (Coqui TTS v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--hau--openbible--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
