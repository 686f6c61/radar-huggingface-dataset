# themohal/saraiki-speecht5

## Resumen

Saraiki SpeechT5 es un modelo de síntesis de voz (text-to-speech) obtenido por ajuste fino del modelo base microsoft/speecht5_tts sobre un corpus propio de saraiki, una lengua indoaria hablada principalmente en el sur de la provincia de Punyab (Pakistán). Lo desarrolla el usuario themohal y su objetivo es dotar a una lengua de bajos recursos de una voz sintética funcional, algo relevante para accesibilidad, preservación lingüística y aplicaciones locales de lectura en voz alta o asistentes.

El modelo conserva la arquitectura original de SpeechT5: un encoder-decoder transformer con un encoder de texto y un decoder autorregresivo de espectrogramas mel, acoplado a un vocoder HiFi-GAN para la generación de la forma de onda. Cuenta con aproximadamente 144,4 millones de parámetros en formato safetensors y se distribuye a través de la librería transformers con pipeline text-to-speech.

Su relevancia actual radica en que amplía la cobertura de TTS más allá de las lenguas mayoritarias, aunque con limitaciones importantes: la licencia es CC BY-NC 4.0 (no permite uso comercial), el acceso está restringido en Hugging Face y el repositorio ocupa 507,9 GB, lo que sugiere la inclusión de artefactos de entrenamiento o checkpoints intermedios además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con vocoder HiFi-GAN) |
| Parametros totales | 144.436.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por secuencia de texto; sin ventana documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | saraiki (skr); lista oficial de idiomas no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/speecht5_tts y se ajusta de forma supervisada sobre el dataset themohal/saraiki-s2s-dataset. SpeechT5 unifica texto y voz en un mismo espacio latente: un encoder procesa la secuencia de texto y un decoder autorregresivo genera marcos de espectrograma mel, que posteriormente un vocoder HiFi-GAN convierte en audio. Es una arquitectura consolidada para TTS de bajos recursos porque permite ajustar el decoder y el vocabulario de texto sin rediseñar el modelo completo.

No se dispone de información sobre el número de tokens de audio utilizados, la composición exacta del corpus, la duración total de las grabaciones ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste fino estándar sobre el modelo base. El tamaño del repositorio (507,9 GB) sugiere que se han subido checkpoints intermedios o datos de entrenamiento junto con los pesos finales, pero no se especifica su contenido.

## Capacidades

- Síntesis de voz a partir de texto en saraiki, con salida de audio en formato mel y waveform mediante el vocoder asociado.
- Integración con el pipeline text-to-speech de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Orientado a accesibilidad y preservación de una lengua de bajos recursos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta capacidad multilingüe más allá del saraiki.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- Lectura en voz alta de textos en saraiki: el modelo convierte artículos, noticias o documentos en audio, útil para personas con discapacidad visual o baja alfabetización en la lengua.
- Preservación lingüística: generar audiolibros y material didáctico en saraiki para escuelas y comunidades, dado el escaso material sonoro existente.
- Asistentes de voz locales: integrar el modelo en aplicaciones de atención ciudadana o información pública en saraiki mediante el pipeline de transformers.
- Accesibilidad en interfaces: dotar de voz a aplicaciones móviles o web dirigidas a hablantes de saraiki, usando la salida de audio del modelo.
- Investigación en TTS de bajos recursos: servir como punto de partida para experimentos de ajuste fino, evaluación de inteligibilidad o comparación con otros modelos SpeechT5 en lenguas indoarias.
- Generación de avisos y anuncios: producir mensajes de audio automatizados para radios comunitarias o sistemas de megafonía en zonas donde el saraiki es la lengua principal.
- Prototipado de doblaje o locución: crear borradores de voz para vídeos y materiales divulgativos antes de una grabación profesional, siempre que el uso sea no comercial por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 144,4 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,58 GB; en fp16 unos 0,29 GB. La inferencia completa requiere además el vocoder HiFi-GAN y memoria para los buffers de audio, por lo que se estima un consumo total en torno a 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para despliegues por lotes se pueden usar A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers (pipeline text-to-speech), endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no están orientados a TTS.
- Latencia y throughput: no disponibles. Al ser un decoder autorregresivo, la latencia crece con la longitud del texto de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/saraiki-speecht5 | 144,4 M | no disponible | saraiki | CC BY-NC 4.0 | Gated en HF |
| microsoft/speecht5_tts | ~144 M | no disponible | inglés principalmente | MIT | Abierto en HF |
| Modelos TTS multilingües tipo VITS/MMS | variable | no disponible | decenas de lenguas | variable (a menudo CC BY-NC) | Abiertos en HF |

La comparación directa con alternativas concretas para saraiki no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es el idioma objetivo y la licencia más restrictiva (CC BY-NC 4.0 frente a MIT).

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier producto o servicio de pago que lo integre infringe los términos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a la automatización.
- Tamaño del repositorio de 507,9 GB: la descarga completa es inviable en muchos entornos; conviene descargar solo los archivos safetensors necesarios.
- Riesgo de alucinación y artefactos acústicos: como todo TTS, puede producir pronunciaciones incorrectas, ruido o inestabilidad en textos largos o con caracteres fuera del vocabulario de entrenamiento.
- Cobertura limitada al saraiki: no se documenta soporte para otras lenguas ni variantes dialectales.
- Sesgos potenciales: al entrenarse con un corpus probablemente limitado en hablantes y registros, la voz puede no representar la diversidad de género, edad o acento de la comunidad saraiki.
- Falta de documentación técnica: no se publican detalles de entrenamiento, métricas de inteligibilidad (MOS) ni evaluación objetiva, lo que dificulta valorar su calidad en producción.
- Sin garantías de mantenimiento: el modelo tiene pocas descargas y likes, lo que sugiere un proyecto individual sin soporte continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-speecht5
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-s2s-dataset
- Documentación del pipeline text-to-speech de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextToSpeechPipeline
