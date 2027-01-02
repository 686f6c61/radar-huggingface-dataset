# Xylolabs/drama-3-GGUF

## Resumen

drama-3-GGUF es una cuantización en formato GGUF del modelo de text-to-speech fishaudio/drama-3, publicada por Xylolabs. Se trata de un sistema de síntesis de voz multi-hablante que genera audio a 44,1 kHz a partir de texto con etiquetas de hablante para diálogo, con un modelo de texto cuantizado (22,12 GB en Q4_K_M y 36,88 GB en Q8_0) más un decoder de audio y códec en BF16 (3,44 GB) que comparten todas las variantes. El modelo base, con 34.676.863.616 parámetros, está orientado a conversación multi-turno y soporta ocho idiomas: inglés, coreano, japonés, chino, alemán, francés, español y portugués.

La relevancia de esta versión reside en que permite ejecutar un modelo TTS de gran tamaño en llama.cpp mediante el servidor `llama-server` con soporte de `--mmproj`, usando cuantización con imatrix para preservar la fidelidad de los tokens de voz. Los datos publicados por el autor muestran una divergencia KL de 0,0108 y un 92,29% de coincidencia top-1 con BF16 para Q4_K_M, y 0,0033 y 96,16% para Q8_0.

La licencia es la Fish Audio Community License 1.0, heredada del modelo base, con uso gratuito para investigación y fines no comerciales, y uso comercial restringido a las condiciones de la Sección III.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de texto para TTS con decoder de audio y codec separados) |
| Parametros totales | 34.676.863.616 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (en el ejemplo de ejecución se usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (con imatrix); decoder y codec en BF16 |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt |
| Licencia | fish-audio-community-license (Fish Audio Community License 1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene un modelo de texto en GGUF y un archivo BF16 independiente (`mmproj-drama-3-BF16.gguf`) que aloja el decoder de audio y el códec, necesario en todas las variantes. El modelo genera habla a 44,1 kHz y acepta etiquetas de hablante (`<|speaker:0|>`, `<|speaker:1|>`, etc.) para construir diálogos. No se proporcionan detalles sobre la arquitectura interna del transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO.

Sí se documenta el proceso de cuantización: se emplea imatrix para conservar la precisión de los tokens de voz. Las métricas de fidelidad se calculan sobre 11.007 posiciones de 56 frases del conjunto de test FLEURS en siete idiomas, ejecutando llama.cpp sobre una NVIDIA H200. No se indica si el modelo base incorporó otras técnicas como decodificación especulativa.

## Capacidades

- Síntesis de voz (text-to-speech) a 44,1 kHz a partir de texto.
- Diálogo multi-hablante mediante etiquetas de hablante (`<|speaker:N|>`).
- Soporte multilingüe en ocho idiomas: inglés, coreano, japonés, chino, alemán, francés, español y portugués.
- Generación de audio compatible con el endpoint `/tts` de `llama-server`.
- Uso con cuantización Q4_K_M y Q8_0, con decoder y códec compartidos en BF16.
- No se documentan en la información disponible capacidades de clonación de voz, tool calling, agentes o modo de razonamiento.

## Casos de uso

- Doblaje y localización de contenido: el modelo genera voz a 44,1 kHz en ocho idiomas, lo que permite producir pistas de audio para vídeo y materiales formativos con calidad de estudio y un único pipeline GGUF.
- Audiolibros y narraciones: la etiqueta de hablante permite alternar narrador y personajes en una misma transcripción, manteniendo consistencia entre turnos.
- Asistentes de voz embebidos: al ejecutarse en llama.cpp con `llama-server`, puede desplegarse en infraestructura local con control de latencia y contexto ajustable (`-c 4096` en el ejemplo).
- Prototipado de diálogos para videojuegos: el formato de etiquetas de hablante facilita generar conversaciones multilocutor a partir de guiones estructurados.
- Accesibilidad: conversión de texto a voz en aplicaciones para personas con discapacidad visual, aprovechando el soporte de español y portugués.
- Evaluación y benchmarking de TTS: la versión Q8_0 con un 96,16% de coincidencia top-1 frente a BF16 es adecuada como referencia de fidelidad en estudios comparativos.

## Benchmarks y rendimiento

Se han publicado métricas de fidelidad de la cuantización por el autor. La divergencia KL y la coincidencia top-1 comparan la elección del siguiente token de voz con BF16 sobre 11.007 posiciones de 56 frases de test de FLEURS en siete idiomas (llama.cpp sobre NVIDIA H200):

| Cuantización | Tamaño | KL | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 36,88 GB | 0,0033 | 96,16% |
| Q4_K_M | 22,12 GB | 0,0108 | 92,29% |

Prueba de habla (una frase en inglés, coreano y japonés, tres semillas, transcripción con Whisper large-v3-turbo, tasa de error de caracteres de la mejor lectura):

| Cuantización | Inglés | Coreano | Japonés |
|---|---:|---:|---:|
| Q8_0 | 0,0% | 0,0% | 0,0% |
| Q4_K_M | 0,0% | 0,0% | 0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada: alrededor de 22 GB para Q4_K_M y 37 GB para Q8_0, más los 3,44 GB del archivo `mmproj` BF16, que se comparten entre variantes.
- GPU recomendadas: NVIDIA H200 (usada en las pruebas del autor) y tarjetas con suficiente VRAM para cargar el modelo completo con `-ngl 99`.
- En GPU de consumo: Q8_0 (37 GB + 3,44 GB) no cabe en tarjetas de 24 GB; Q4_K_M (22 GB + 3,44 GB) exige tarjetas de gama alta con más de 24 GB o descarga parcial a CPU.
- Despliegue: `llama-server` de llama.cpp, con commit `5f50718317` o superior, usando `--mmproj` para el decoder de audio y el códec.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/drama-3-GGUF (Q8_0) | 34.676.863.616 | No disponible | KL 0,0033; top-1 96,16% | Fish Audio Community License 1.0 | GGUF (Q4_K_M, Q8_0 + mmproj BF16) |
| Xylolabs/drama-3-GGUF (Q4_K_M) | 34.676.863.616 | No disponible | KL 0,0108; top-1 92,29% | Fish Audio Community License 1.0 | GGUF |
| fishaudio/drama-3 (BF16 original) | 34.676.863.616 | No disponible | Referencia | Fish Audio Community License 1.0 | Pesos originales en Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias

- Licencia: la Fish Audio Community License 1.0 permite uso gratuito para investigación y fines no comerciales (Sección II), pero el uso comercial está restringido a la Sección III y no se licencia ningún servicio de habla alojado (Sección III(c)).
- Restricciones de uso de la Sección IV(b): se aplican a los archivos y a su salida, incluida la prohibición de imitar la voz de una persona sin consentimiento.
- Sesgos: no se documentan sesgos del modelo en la información disponible.
- Alucinación: no se reportan datos específicos; la precisión depende de la cuantización (KL 0,0108 en Q4_K_M frente a 0,0033 en Q8_0).
- Idioma y contexto: la longitud de contexto no está documentada; solo se sugiere `-c 4096` en el ejemplo de ejecución.
- Requisito de versión: se necesita llama.cpp commit `5f50718317` o posterior para el soporte de TTS.
- Precaución en producción: la salida de voz debe cumplir las restricciones de la licencia y el modelo Q4_K_M tiene una fidelidad de tokens inferior al Q8_0.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/drama-3-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks: https://huggingface.co/Xylolabs/drama-3-GGUF/blob/main/BENCHMARKS.md
- Métricas por tamaño: https://huggingface.co/Xylolabs/drama-3-GGUF/blob/main/accuracy-by-size.csv
- Gráfica de KL: https://huggingface.co/Xylolabs/drama-3-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/drama-3-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/drama-3-GGUF/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Xylolabs/drama-3-GGUF/blob/main/Notice
