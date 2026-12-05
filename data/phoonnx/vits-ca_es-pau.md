# Phoonnx/vits-ca_es-pau

## Resumen

vits-ca_es-pau es un modelo de síntesis de voz (text-to-speech) en catalán (ca-ES) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) bajo el identificador HiTZ/TTS-ca_pau y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo convierte texto en catalán, fonemizado mediante espeak-ng en alfabeto IPA, en audio de voz sintetizada. Su relevancia radica en que ofrece una voz catalana de código abierto con licencia Apache 2.0, integrable tanto en Python como en el ecosistema OVOS de asistentes de voz, y ejecutable sin dependencias de GPU gracias a su empaquetado ONNX de aproximadamente 0,1 GB.

El modelo resuelve la necesidad de TTS de calidad para una lengua de recursos limitados como el catalán, permitiendo a desarrolladores integrar síntesis de voz en aplicaciones de accesibilidad, asistentes domésticos o sistemas de lectura. Al estar empaquetado para phoonnx, se beneficia de una cadena de procesamiento de texto (normalización y fonemización vía scriptconv) que simplifica su despliegue en producción.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | catalán (ca-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | HiTZ Center (modelo upstream HiTZ/TTS-ca_pau) |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversario. VITS produce audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. El modelo original fue entrenado por el HiTZ Center; Phoonnx únicamente lo ha convertido a ONNX y lo ha empaquetado para su librería.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada del modelo son fonemas generados por espeak-ng en alfabeto IPA, lo que implica que la calidad de la síntesis depende de la correcta fonemización previa del texto catalán. La cadena de procesamiento incluye la normalización de texto mediante scriptconv antes de la fonemización.

## Capacidades

- Síntesis de voz en catalán (ca-ES) a partir de texto escrito.
- Fonemización de entrada mediante espeak-ng en alfabeto IPA, con soporte del port espyak como alternativa (con posibles divergencias fonéticas).
- Generación de audio en formato WAV a través de la API de phoonnx (`synthesize_wav`).
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con demo disponible.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades propias de modelos de lenguaje.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al catalán.

## Casos de uso

- Asistentes de voz domésticos en OVOS: el modelo se integra como plugin TTS configurando la voz `hitz/ca_pau-vits` en `mycroft.conf`, permitiendo respuestas habladas en catalán en asistentes locales sin conexión a la nube.
- Lectura de textos y accesibilidad: aplicaciones de screen reader o lectores de documentos que conviertan texto catalán en audio para personas con discapacidad visual, aprovechando la licencia Apache 2.0 para uso comercial.
- Sistemas de anuncios públicos: generación de mensajes de audio en catalán para transporte público, aeropuertos o comercios, donde la síntesis local y ligera (0,1 GB) permite desplegar en dispositivos de bajo coste.
- Audiolibros y contenido educativo: conversión de materiales didácticos o narraciones en catalán a audio, con la ventaja de ejecutarse en CPU mediante ONNX.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz catalana para pruebas de concepto de chatbots de voz o IVR, sin depender de servicios comerciales de TTS.
- Síntesis en navegador: mediante phoonnx.js, integrar la voz en aplicaciones web que requieran lectura de contenido en catalán del lado del cliente, sin enviar texto a servidores externos.
- Generación de contenido multimedia: creación de pistas de voz en catalán para vídeos, podcasts o presentaciones automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), MCD ni comparaciones con otros sistemas TTS en catalán.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU dedicada, aunque no se especifican requisitos oficiales.
- GPU recomendadas: no disponibles; por el tamaño del modelo, cualquier GPU consumer moderna sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (0,1 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.
- Dependencia adicional: es necesario instalar espeak-ng (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-ca_es-pau | VITS | ca-ES | Apache 2.0 | ONNX | Hugging Face, phoonnx, OVOS |
| HiTZ/TTS-ca_pau (upstream) | VITS | ca-ES | Apache 2.0 | no disponible en la informacion | Hugging Face |
| Otros modelos TTS en catalán | no disponible | ca | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de otros autores en términos de parámetros, contexto o rendimiento. El modelo upstream HiTZ/TTS-ca_pau es la referencia directa, del cual este es un empaquetado ONNX.

## Limitaciones y advertencias

- El modelo solo sintetiza catalán (ca-ES); no soporta otros idiomas.
- La calidad de la síntesis depende de la fonemización con espeak-ng; el uso del port espyak puede provocar errores de pronunciación en algunas palabras, según advierte la model card.
- No se han publicado métricas de calidad (MOS, inteligibilidad) ni evaluaciones de sesgos, por lo que se desconoce el comportamiento en acentos regionales o registros formales.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta o entonación artificial en textos complejos, siglas o neologismos.
- Aunque la licencia es Apache 2.0, se recomienda verificar la licencia del modelo upstream HiTZ/TTS-ca_pau para uso comercial, ya que la model card indica que la licencia es declarada por el autor original.
- El modelo está empaquetado para phoonnx; su uso fuera de esta librería requeriría manejar directamente el grafo ONNX y la fonemización, sin documentación específica disponible.
- No hay información sobre el tamaño de los parámetros ni sobre el rendimiento en tiempo real, lo que limita la planificación de capacidad en producción.
- La fecha de creación del repositorio (2026-11-14) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos o una programación de publicación; conviene verificar la disponibilidad real.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ca_es-pau
- Modelo upstream: https://huggingface.co/HiTZ/TTS-ca_pau
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
