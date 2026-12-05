# Phoonnx/styletts2-hitz-eu-styletts2

## Resumen

StyleTTS2-eu_es-hitz-ahotts es un modelo de síntesis de voz (text-to-speech) en euskera, empaquetado en formato ONNX por Phoonnx a partir del modelo original HiTZ/StyleTTS2-eu desarrollado por el centro HiTZ (Universidad del País Vasco). El modelo resuelve la conversión de texto a audio en euskera (variante `eu-ES`) empleando la arquitectura StyleTTS2, un sistema de TTS neuronal basado en difusión que combina un codificador de estilo y un decodificador acústico para generar habla con prosodia natural.

Este paquete concreto está pensado para su uso con la librería `phoonnx`, una implementación de inferencia ONNX orientada a entornos Python y al asistente de voz OVOS (OpenVoiceOS). El repositorio ocupa 0,3 GB e incluye los pesos convertidos a ONNX, lo que permite su despliegue en CPU sin necesidad de GPU. El front-end de texto delega en `scriptconv`, que aplica el fonemizador AhoTTS para euskera y convierte el texto a fonemas IPA antes de la síntesis.

La relevancia de este modelo radica en su carácter práctico: es una de las pocas opciones abiertas para TTS en euskera con licencia Apache-2.0, un idioma con escasa cobertura en los sistemas de síntesis comercial. El paquete incluye dos voces (`hitz/eu-antton` y `hitz/eu-maider`), lo que permite alternar entre dos timbres distintos dentro de la misma instalación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal basado en difusión) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantización | no disponible (pesos ONNX; el repo no detalla cuantizaciones adicionales) |
| Idiomas soportados | euskera (`eu-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que combina un codificador de estilo (style encoder) con un decodificador acústico basado en difusión. El modelo aprende a modelar la prosodia y el timbre de forma desacoplada, lo que permite generar habla con entonación natural a partir de fonemas IPA. La entrada al modelo no es texto crudo, sino la secuencia de fonemas producida por el fonemizador AhoTTS, específico para euskera.

El modelo original fue entrenado por HiTZ Center sobre corpus de voz en euskera; sin embargo, la información proporcionada no detalla el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias humanas. Este paquete de Phoonnx es una conversión a ONNX del modelo original, sin reentrenamiento adicional según la model card. La innovación principal reside en el empaquetado para inferencia ligera: los pesos ONNX permiten ejecución en CPU y su integración directa en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Síntesis de voz en euskera (`eu-ES`) a partir de texto normalizado.
- Conversión de texto a fonemas IPA mediante el fonemizador AhoTTS incluido en `scriptconv[eu]`.
- Dos voces disponibles: `hitz/eu-antton` y `hitz/eu-maider`.
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- Integración con OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`).
- Ejecución en CPU mediante inferencia ONNX, sin requerir GPU.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en euskera: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para dotar de voz a asistentes domésticos que operen en euskera, seleccionando la voz en `mycroft.conf` con la clave `voice`.
- Lectura de contenidos en euskera: conversión de artículos, noticias o documentación a audio para aplicaciones de accesibilidad o podcasts automatizados, usando la API `synthesize_wav` para generar ficheros WAV.
- Señalización y anuncios en transporte público: generación de avisos pregrabados o dinámicos en euskera para estaciones y aeropuertos, aprovechando la inferencia en CPU para despliegue en dispositivos de bajo coste.
- Sistemas de navegación y automoción: síntesis de instrucciones de conducción en euskera dentro de sistemas embebidos, gracias al reducido tamaño del paquete ONNX (0,3 GB) y a la ausencia de dependencia de GPU.
- Aplicaciones educativas: lectura en voz alta de materiales didácticos en euskera para plataformas de aprendizaje de idiomas o herramientas de apoyo a la lectoescritura.
- Prototipado de interfaces conversacionales: generación rápida de respuestas habladas en euskera durante el desarrollo de chatbots o sistemas de atención telefónica, alternando entre las dos voces disponibles para simular diálogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está empaquetado en ONNX y está diseñado para ejecución en CPU.
- GPU recomendadas: no necesarias; el paquete no requiere GPU para funcionar.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto, ya que la inferencia se realiza en CPU.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-hitz-eu-styletts2 | StyleTTS2 | euskera (eu-ES) | Apache-2.0 | ONNX | Hugging Face, 138 descargas |
| HiTZ/StyleTTS2-eu | StyleTTS2 | euskera | Apache-2.0 | no disponible | Hugging Face (modelo original) |
| Otros paquetes de la colección Phoonnx StyleTTS2 | StyleTTS2 | según modelo | según modelo | ONNX | Hugging Face (colección Phoonnx) |

No se dispone de datos de benchmarks ni de parámetros totales para establecer una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo solo soporta euskera (`eu-ES`); no es multilingüe y no debe emplearse con texto en otros idiomas sin un fonemizador adecuado.
- La entrada debe ser texto normalizado y fonemizado con AhoTTS; un texto mal normalizado o con caracteres no soportados puede producir una síntesis incorrecta.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, prosodia anómala o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- No se documentan sesgos específicos, pero al estar entrenado sobre un corpus limitado de euskera, la cobertura de acentos y variantes dialectales puede ser reducida.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia y los términos del modelo original HiTZ/StyleTTS2-eu, ya que la model card indica que la licencia se hereda del upstream.
- El paquete está vinculado a la librería `phoonnx` y al ecosistema OVOS; su uso fuera de ese entorno requiere adaptar la carga de pesos ONNX.
- No se dispone de información sobre latencia, calidad perceptual (MOS) ni robustez en producción.

## Enlaces

- [Hugging Face: Phoonnx/styletts2-hitz-eu-styletts2](https://huggingface.co/Phoonnx/styletts2-hitz-eu-styletts2)
- [Modelo original: HiTZ/StyleTTS2-eu](https://huggingface.co/HiTZ/StyleTTS2-eu)
- [Colección StyleTTS2 de Phoonnx](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
