# yykt/Irodori-TTS-v5-Small-GGUF

## Resumen

Irodori-TTS v5-Small es un modelo de síntesis de voz (text-to-speech) especializado en japonés, desarrollado originalmente por Aratako y distribuido aquí en formato GGUF por el usuario yykt. El modelo base resuelve la generación de audio a partir de texto con control fino sobre el estilo, el timbre y la expresividad de la voz, incluyendo clonación por referencia de audio y descripciones en lenguaje natural del habla deseada. Esta ficha concreta no es el modelo original en PyTorch, sino una conversión a GGUF para su uso con speech.cpp, un runtime de inferencia en C++.

La arquitectura subyacente es un modelo de aproximadamente 1.280 millones de parámetros (1.3B), empaquetado junto con el códec semántico Semantic-DACVAE-Japanese-32dim en un único archivo. El modelo está pensado para entornos donde no se dispone de PyTorch o se busca un despliegue ligero y portable en CPU o Apple Silicon, con soporte para cuantización mediante la herramienta `speech quantize`.

Es relevante ahora porque permite ejecutar un TTS japonés expresivo con control de estilo y clonación de voz sin depender del stack de Python, aunque con una advertencia importante: el formato de layout 4 generado no es compatible con la versión oficial de speech.cpp (v0.14.0), sino con un fork específico. El modelo se publica bajo licencia MIT, lo que facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (TTS) con códec semántico Semantic-DACVAE-Japanese-32dim; detalles internos de la red no disponibles |
| Parametros totales | 1.279.598.980 (~1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 y F32 incluidos; la herramienta `speech quantize` permite generar otras cuantizaciones |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (layout 4, formato `irodori-tts`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Se sabe que es un modelo TTS de 1.3B parámetros que trabaja junto con un códec semántico dedicado al japonés (Semantic-DACVAE-Japanese-32dim), que convierte representaciones latentes en audio. La conversión a GGUF empaqueta tanto los pesos del modelo como los del códec en un mismo archivo.

El proceso de conversión se realizó con el script `convert_v5.py` del fork `katya4oyu/speech.cpp` (rama `irodori-tts-v5`), partiendo de la revisión `3cb234a8a617ae9acfbb96daf86580800ba4e482` del modelo base y la revisión `47376ee24834d7a05a48ebabfe3cde29b3c5e214` del códec. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Una innovación destacable del ecosistema es la verificación de fidelidad numérica: el autor comparó los latentes generados por speech.cpp con los del modelo original en PyTorch, obteniendo relaciones señal-ruido (SNR) de entre 47 y 63 dB en la mayoría de configuraciones, lo que indica una conversión muy fiel.

## Capacidades

- Síntesis de voz en japonés a partir de texto.
- Clonación de voz mediante audio de referencia (opción `voice`).
- Control de estilo mediante descripción en lenguaje natural (opción `instructions`).
- Control del timbre mediante descripción de voz (opción `voice_instructions`, solo cuando `voice` es `none`).
- Etiquetado expresivo dentro del texto: etiquetas libres `[...]` con descripciones cortas en inglés y etiquetas de rango como `<whisper>`, `<emphasis>`, `<soft>`, `<fast>`, `<slow>`, `<stress>` y `<forceful>`.
- Generación de continuación de audio a partir de un WAV previo y el texto original (`continuation_wav` y `original_text`).
- Estimación de la duración del audio coherente con el modelo original.
- No incluye marcado de agua digital (SilentCipher), a diferencia del entorno de ejecución original.

## Casos de uso

- **Doblaje y locución automatizada en japonés**: el modelo permite generar voces expresivas con control de emoción y ritmo mediante `instructions` y etiquetas de rango, adecuado para producir narraciones o anuncios sin estudio de grabación.
- **Clonación de voz para accesibilidad**: con la opción `voice` se puede preservar el timbre de una persona y generar nuevos audios a partir de texto, útil en sistemas de comunicación aumentativa.
- **Prototipado de asistentes conversacionales en japonés**: al integrarse en un runtime C++ ligero, puede embeberse en aplicaciones de escritorio o dispositivos sin stack de Python para dar respuesta hablada.
- **Generación de audiolibros con estilo controlado**: la combinación de `instructions` y etiquetas permite alternar susurros, énfasis o velocidad según el fragmento, manteniendo coherencia de voz entre capítulos.
- **Continuación de audio existente**: la opción `continuation_wav` permite alargar una locución ya generada manteniendo el contexto, útil en pipelines de producción por segmentos.
- **Investigación en TTS y evaluación de fidelidad de cuantización**: al incluir versiones F16 y F32 y herramientas de cuantización, sirve para estudiar el impacto de la precisión numérica en la calidad del audio generado.
- **Integración en herramientas de creación de contenido**: al ser GGUF y ejecutable con speech.cpp, puede incorporarse en editores de vídeo o podcasts que necesiten síntesis local sin dependencias de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí documenta una comparación de fidelidad numérica frente al modelo original en PyTorch (MPS, M4 Pro, commit 8761685): la duración estimada coincide en las 11 frases probadas, y los latentes generados alcanzan una SNR de 47 a 63 dB en seis configuraciones y con 1, 2, 8 y 40 pasos, salvo la generación de continuación a 40 pasos, que baja a 20 dB. Esta comparación se realizó con el archivo F32; el F16 solo se verificó en coincidencia de duración y reconocimiento de voz.

## Requisitos de hardware

- **VRAM estimada**: el archivo F16 ocupa 2,75 GB y el F32 5,12 GB; la inferencia requiere al menos esa cantidad de memoria, más overhead del runtime.
- **GPU recomendadas**: no se especifican; el autor verificó el funcionamiento en un Apple M4 Pro. Por tamaño, cabe en GPUs de consumo con 8 GB o más de VRAM en F16.
- **Cabe en GPU de consumo**: sí, en F16 en tarjetas con 8 GB o más; F32 requiere al menos 6 GB solo para pesos, por lo que se recomienda 8-12 GB.
- **Opciones de despliegue**: speech.cpp (obligatorio el fork `katya4oyu/speech.cpp`, rama `irodori-tts-v5`; la versión oficial v0.14.0 no lee este layout). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el archivo usa el layout 4 del formato `irodori-tts` y no se puede leer con speech.cpp oficial v0.14.0; requiere el fork indicado.
- **Solo japonés**: el modelo está entrenado únicamente para japonés, por lo que no se debe esperar calidad en otros idiomas.
- **Sin marca de agua**: a diferencia del entorno original, speech.cpp no inserta la marca SilentCipher, lo que puede afectar a requisitos de trazabilidad o políticas de uso responsable.
- **Riesgo de uso indebido de clonación de voz**: la funcionalidad `voice` permite imitar timbres; es responsabilidad del usuario cumplir la normativa y obtener consentimiento.
- **Alucinación y artefactos de audio**: no se documentan tasas de error; como todo TTS, puede producir pronunciaciones incorrectas o artefactos, especialmente en textos largos o con etiquetas mal formadas.
- **Fidelidad numérica limitada en continuación a 40 pasos**: la SNR cae a 20 dB en ese caso concreto, lo que puede implicar diferencias audibles frente al modelo original.
- **Licencia MIT**: permite uso comercial, pero se deben respetar las notas y restricciones del modelo base original.
- **Sin datos de benchmarks**: no hay métricas objetivas de calidad (MOS, WER) publicadas en la información disponible.

## Enlaces

- [Modelo en Hugging Face (yykt/Irodori-TTS-v5-Small-GGUF)](https://huggingface.co/yykt/Irodori-TTS-v5-Small-GGUF)
- [Modelo base (Aratako/Irodori-TTS-v5-Small)](https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [Códec (Aratako/Semantic-DACVAE-Japanese-32dim)](https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim)
- [speech.cpp (repositorio oficial)](https://github.com/nyosegawa/speech.cpp)
- [Fork katya4oyu/speech.cpp, rama irodori-tts-v5](https://github.com/katya4oyu/speech.cpp/tree/irodori-tts-v5)
