# sherif1313/3arab-TTS-500M-v2-VoiceDesign

## Resumen

3arab-TTS-500M-v2-VoiceDesign es un modelo de síntesis de voz (text-to-speech) en árabe desarrollado por el usuario sherif1313, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino del modelo base 3arab-TTS-500M-v2 que añade capacidades de "Voice Design": la generación de voces controlables mediante descripciones en lenguaje natural, sin necesidad de audio de referencia para clonar una voz.

El modelo emplea una arquitectura Rectified Flow Diffusion Transformer (RF-DiT) con un códec latente DACVAE y genera audio a 48 kHz. Cuenta con aproximadamente 522 millones de parámetros según los metadatos del Hub (la model card indica ~553M) y fue entrenado con unas 700 horas de voz en árabe, recogidas y filtradas a partir de contenido público ante la escasez de grandes corpus abiertos en árabe.

Su relevancia radica en que combina por primera vez en un modelo abierto de TTS en árabe la síntesis de alta fidelidad a 48 kHz, el control de identidad y estilo del hablante mediante captions, el soporte de árabe estándar moderno (MSA) y árabe coloquial egipcio, estilos de recitación religiosa y marcado de agua digital con SilentCipher integrado en la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Rectified Flow Diffusion Transformer (RF-DiT) con códec latente DACVAE |
| Parámetros totales | 522.282.529 (metadatos del Hub); ~553M según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (MSA y árabe coloquial egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo diffusion transformer basada en Rectified Flow (RF-DiT), acoplada a un códec latente DACVAE que reconstruye audio de alta fidelidad a 48 kHz. El modelo acústico se entrenó completamente desde cero sobre datos de voz en árabe con inicialización aleatoria, con pipelines de entrenamiento e inferencia desarrollados de forma independiente por el autor.

El conjunto de entrenamiento comprende aproximadamente 700 horas de voz en árabe. Dado que existen pocos corpus abiertos de gran escala en árabe, buena parte de los datos se recopiló de contenido público y se filtró cuidadosamente por calidad. Las anotaciones y captions iniciales de voz se generaron con Qwen3-Omni-30B-A3B-Instruct y después se revisaron, filtraron y refinaron a mano. Los captions describen características del hablante, timbre y tono, estilo de habla, prosodia y ritmo, tono emocional, estilos de recitación religiosa y patrones dialectales. No se informa en la documentación disponible del uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Síntesis de voz en árabe a 48 kHz con reconstrucción de alta fidelidad mediante DACVAE.
- Voice Design: generación de voces a partir de descripciones en lenguaje natural (captions) sin necesidad de audio de referencia; la model card menciona 70 voces diferentes.
- Control de identidad del hablante, tono, estilo, prosodia y entrega emocional mediante captions.
- Soporte de árabe estándar moderno (MSA) y árabe coloquial egipcio, con mejoras notables en pronunciación, fluidez y naturalidad en egipcio respecto a versiones anteriores.
- Estilos de narración, predicación, locución de noticias, recitación de poesía y recitación religiosa con entonación tipo Tajweed.
- Marcado de agua de audio integrado con SilentCipher durante la inferencia, sin degradación perceptible de la calidad.
- Pipeline de Hugging Face: `text-to-speech`.
- Tool calling, function calling, capacidades de agente y visión/audio de entrada: no disponibles en este modelo.

## Casos de uso

- Audiolibros y narración en árabe: el modelo permite generar voces con estilos y tonos concretos (narrador, solemnidad, emoción) describiéndolos en un caption, lo que facilita la producción de narraciones sin grabaciones de referencia.
- Asistentes de voz y atención al cliente en árabe egipcio: la mejora en árabe coloquial egipcio y la naturalidad conversacional lo hacen adecuado para respuestas habladas en aplicaciones de servicio al cliente regionales.
- Locución de noticias y contenidos periodísticos: el soporte de MSA con prosodia de presentador permite generar boletines y resúmenes de audio de forma automatizada.
- Aplicaciones de aprendizaje de árabe: la generación de distintas voces y estilos (lento, formal, coloquial) sirve para crear materiales didácticos variados.
- Recitación religiosa y contenido islámico: el modelo maneja vocabulario religioso, versículos coránicos y estilos de recitación con entonación apropiada mediante captions, aunque no sustituye a sistemas dedicados de recitación coránica.
- Accesibilidad y lectura de texto: la síntesis de 48 kHz es adecuada para leer noticias, documentos o mensajes a usuarios con discapacidad visual en árabe.
- Generación de voces para doblaje y contenido audiovisual: la posibilidad de describir y variar la identidad del hablante permite producir pistas de voz para prototipos y contenido de baja producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación descrita en la model card se basa en pruebas de escucha humana y valoración cualitativa, sin cifras cuantitativas. Los puntos fuertes citados por el autor son pronunciación natural en árabe, buena consistencia de hablante, alta fidelidad de reconstrucción con DACVAE y buen desempeño en árabe estándar moderno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con ~522M parámetros, el tamaño del repo (1.0 GB) sugiere que la inferencia cabe holgadamente en GPU de consumo, pero no se publican cifras oficiales de memoria.
- GPU recomendadas: no se especifican GPU concretas en la documentación (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: probable por tamaño, pero sin confirmación oficial; no se informa de cuantizaciones (GGUF u otras) publicadas.
- Opciones de despliegue: integrable vía transformers con el pipeline `text-to-speech`; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos cuantitativos ni de referencias a modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3arab-TTS-500M-v2-VoiceDesign | ~522M | no disponible | solo evaluación humana cualitativa | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto de datos se recolectó de contenido público árabe y puede reflejar sesgos de procedencia, estilo o temática no documentados.
- Riesgo de alucinación: en TTS el riesgo se manifiesta en pronunciación errónea o prosodia atípica en textos fuera de distribución; la evaluación es mayoritariamente subjetiva y no hay métricas cuantitativas publicadas.
- Cobertura lingüística: solo árabe (MSA y egipcio); no se documenta soporte de otros dialectos ni de otros idiomas.
- Recitación coránica: el modelo puede generar entonación religiosa pero no está pensado para sustituir sistemas dedicados de recitación coránica.
- Uso comercial: la licencia Apache 2.0 permite uso comercial; conviene aplicar las medidas éticas habituales sobre suplantación de voz, aunque el marcado de agua SilentCipher integrado en la inferencia ayuda al trazado.
- Producción: el modelo tiene 0 descargas en el momento de la ficha y un historial limitado, por lo que conviene validar calidad y estabilidad en casos reales antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sherif1313/3arab-TTS-500M-v2-VoiceDesign
- Repositorio GitHub: https://github.com/sherif1313/3arab-TTS/
- Perfil Hugging Face del autor: https://huggingface.co/sherif1313/
- Cookbooks (enlace citado en la model card): https://github.com/sherif1313/Arabic-English-handwritten-OCR-v3/tree/main
- Demo en Spaces: https://huggingface.co/spaces/sherif1313/3arab-TTS-VoiceDesign-v2
