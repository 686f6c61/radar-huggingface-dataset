# Saystroke/voxtral-mini-3b-2507-gguf

## Resumen

Voxtral Mini 3B 2507 GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla Voxtral-Mini-3B-2507, desarrollado originalmente por Mistral AI y redistribuido por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicación Saystroke. El problema que resuelve es la transcripción de audio a texto en local, sin depender de servicios en la nube, con detección automática de idioma y capacidad de traducción.

El modelo base tiene aproximadamente 4,7B de parámetros (4.676.297.232 según los metadatos del Hub), cubre ocho idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés e hindi) y se distribuye bajo licencia Apache 2.0. La cuantización concreta disponible es Q8_0, con un tamaño en disco de 5,00 GB.

Es relevante porque permite ejecutar un modelo de speech-to-text de calidad competitiva (1,87 % de WER en LibriSpeech test-clean según mediciones upstream) en hardware local mediante un runtime especializado, lo que facilita aplicaciones de transcripción privadas y sin coste por API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de audio y texto de Mistral AI; detalles de arquitectura no figuran en la información proporcionada) |
| Parámetros totales | 4.676.297.232 (≈4,7B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única publicada en este repo) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Voxtral-Mini-3B-2507-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, los datos de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO, ya que la información proporcionada no los incluye. El modelo base es mistralai/Voxtral-Mini-3B-2507, un modelo de Mistral AI orientado a reconocimiento automático del habla, y esta ficha describe únicamente la cuantización Q8_0 redistribuida.

La innovación relevante de esta distribución es el formato GGUF Q8_0 y su compatibilidad con transcribe.cpp, que permite inferencia local en CPU/GPU sin necesidad de infraestructura de servidor. La conversión procede de la cuantización de Handy (handy-computer/Voxtral-Mini-3B-2507-gguf) y se redistribuye sin cambios.

## Capacidades

- Transcripción automática de audio a texto (speech-to-text / ASR).
- Detección automática del idioma del audio.
- Traducción (según la model card, el modelo soporta traducción además de transcripción).
- Ocho códigos de idioma: inglés, francés, alemán, español, italiano, portugués, neerlandés e hindi.
- Ejecución local mediante el runtime transcribe.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, modo thinking ni generación de código.

## Casos de uso

- Transcripción local de reuniones: el modelo convierte grabaciones de audio a texto en el equipo del usuario con transcribe.cpp, evitando enviar audio confidencial a servicios externos.
- Subtitulado de contenido en varios idiomas: con detección automática de idioma y soporte para ocho lenguas, permite generar transcripciones de vídeos o pódcasts en inglés, español, francés, alemán, etc.
- Actas y notas de voz personales: integrado en la aplicación Saystroke, el usuario graba y obtiene la transcripción al detener la grabación, con inferencia local.
- Traducción de audio: la capacidad de traducción del modelo permite obtener transcripciones traducidas de grabaciones en otro idioma.
- Investigación cualitativa: transcripción de entrevistas y grupos focales sin coste por minuto ni dependencia de API, útil para proyectos con muchos horas de audio.
- Accesibilidad: generación de texto a partir de audio para personas con dificultades auditivas o para indexar contenido hablado.

## Benchmarks y rendimiento

| Evaluación | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,87 % |

Estos resultados proceden de mediciones upstream citadas en la model card (conversión GGUF de Handy) para esta cuantización; Saystroke indica que no ha reproducido independientemente estas puntuaciones. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos similares.

## Requisitos de hardware

- Tamaño en disco del fichero GGUF Q8_0: 5,00 GB; hay que reservar memoria adicional para el motor (transcribe.cpp) y los buffers de audio.
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo de 4,7B en Q8_0 requiere del orden de 5 GB de memoria para los pesos, más overhead del runtime.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada en la información; el tamaño de 5 GB encaja en GPUs consumer con 8 GB o más de VRAM, pero no hay datos oficiales del repo.
- Opciones de despliegue: transcribe.cpp (runtime indicado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de modelos como Whisper u otros ASR). No disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo ASR, cabe esperar sesgos por acento, ruido y dominio, pero no hay datos específicos.
- Riesgo de errores de transcripción (alucinaciones en ASR) en audio con ruido, solapamiento de voces o vocabulario técnico; el WER de 1,87 % corresponde a LibriSpeech test-clean, un conjunto limpio de lectura, y no es representativo de audio real.
- Cobertura limitada a ocho idiomas; no se garantiza el rendimiento en otros.
- La licencia del modelo es Apache 2.0 y es independiente de la licencia MIT de la aplicación Saystroke; para uso comercial debe verificarse el cumplimiento de Apache 2.0 (atribución y avisos).
- Las puntuaciones de calidad no han sido reproducidas por el redistribuidor (Saystroke); conviene validar en el caso de uso concreto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Al ser una cuantización Q8_0, puede haber una ligera degradación respecto al modelo original en precisión completa, no cuantificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/voxtral-mini-3b-2507-gguf
- Fichero GGUF: https://huggingface.co/Saystroke/voxtral-mini-3b-2507-gguf/resolve/main/Voxtral-Mini-3B-2507-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/voxtral-mini-3b-2507-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/voxtral-mini-3b-2507-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/Voxtral-Mini-3B-2507-gguf/blob/5690205813042c07cbaa86d2a9dcc585fcd31304/README.md
- Catálogo de speech models de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
