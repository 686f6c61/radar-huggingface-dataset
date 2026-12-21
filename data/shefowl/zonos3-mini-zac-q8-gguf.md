# shefowl/ZONOS3-Mini-zac-q8-GGUF

## Resumen

ZONOS3-Mini-zac-q8-GGUF es una cuantización en formato GGUF (Q8_0) del decodificador de audio del modelo ZONOS3-Mini, desarrollado originalmente por Zyphra. Se trata de un artefacto derivado publicado por el usuario shefowl que reempaqueta el fichero `zac-keep2.gguf` del repositorio base, reduciendo su tamaño de 452 MB a 198 MB mediante cuantización Q8_0 sobre las matrices de pesos del transformer, la cabeza de salida y las tablas de codebook.

El modelo base ZONOS3-Mini es un sistema de síntesis de voz (text-to-speech) con 184.497.088 parámetros según los metadatos del Hub. Este repositorio no contiene el modelo completo, sino únicamente el decodificador de audio cuantizado, pensado para sustituir al decodificador original dentro del motor ggml del proyecto ZONOS3. Es relevante para desarrolladores que quieran ejecutar síntesis de voz en CPU con menor huella de memoria manteniendo una calidad cercana al original (SNR de 37 dB según el autor).

La licencia es Apache-2.0, heredada de los pesos originales, y el pipeline declarado en el Hub es text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de audio basado en transformer con tablas de codebook (derivado de ZONOS3-Mini) |
| Parametros totales | 184.497.088 (metadatos del Hub para el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (transformer, cabeza y codebooks); F32 para norms, convoluciones depthwise y mixer |
| Idiomas soportados | No disponible (el ejemplo de la model card usa una frase en polaco) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el decodificador de audio de ZONOS3-Mini en formato GGUF. Según la model card, la cuantización Q8_0 se aplica a 86 tensores correspondientes a las matrices de pesos del transformer, la cabeza de salida y las tablas de codebook, mientras que 152 tensores (norms, convoluciones depthwise y el mixer) permanecen en F32. El fichero resultante, `zac-keep2-q8.gguf`, ocupa 198 MB frente a los 452 MB del `zac-keep2.gguf` original.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de este repositorio derivado no los detalla y no se ha proporcionado la del modelo base. La innovación técnica destacable de este artefacto es la propia cuantización selectiva: se cuantizan solo las capas sensibles a la compresión de tamaño y se mantienen en precisión completa las operaciones numéricamente críticas, logrando una relación señal-ruido de 37 dB en la decodificación de una frase de prueba.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de tokens del backbone de ZONOS3-Mini.
- Decodificación de audio condicionada por un speaker embedding externo (`speaker.npy`), lo que permite controlar la voz.
- Control de loudness mediante el parámetro `--loudness` (el ejemplo usa -23).
- Ejecución en CPU con el motor ggml upstream (`servers/ggml` del repositorio ZONOS3).
- No incluye el backbone de texto ni el tokenizador; solo el decodificador de audio.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en local sin GPU: el decodificador Q8_0 de 198 MB puede ejecutarse en CPU con el motor ggml, lo que permite integrar TTS en aplicaciones de escritorio o servidores sin acelerador gráfico.
- Sustitución directa del decodificador original: al ser un derivado compatible con la CLI `zonos3-cli`, se puede reemplazar `zac-keep2.gguf` por `zac-keep2-q8.gguf` sin cambiar el pipeline de inferencia.
- Generación de audiolibros o locuciones por lotes: el menor tamaño del fichero facilita el despliegue en contenedores o entornos con memoria limitada, manteniendo la calidad del decodificador original.
- Prototipado de voces personalizadas: combinando el decodificador con distintos speaker embeddings (`speaker.npy`) se pueden generar muestras con timbres diferentes para evaluar opciones de voz.
- Integración en asistentes conversacionales: el decodificador puede formar parte de un pipeline de TTS dentro de un asistente de voz que ya disponga del backbone de ZONOS3-Mini.
- Evaluación de cuantizaciones: el repositorio incluye el script `zacq.py`, útil para reproducir la cuantización y comparar calidad (SNR) frente a otras precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta dos métricas: una SNR de 37 dB frente al decodificador original en una frase de prueba y una velocidad de 0,24× tiempo real en un escritorio x86 con 2 hilos.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el fichero GGUF ocupa 198 MB en disco y en memoria.
- GPU recomendadas: no disponible; el ejemplo de uso es en CPU (`--cpu`).
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: motor ggml upstream (`servers/ggml` del repositorio ZONOS3) mediante la CLI `zonos3-cli`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24× tiempo real en x86 de escritorio con 2 hilos, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Mini-zac-q8-GGUF (este) | 184.497.088 (modelo base) | No disponible | GGUF (Q8_0) | Apache-2.0 | Hugging Face |
| Zyphra/ZONOS3-Mini (original) | 184.497.088 | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otras alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos TTS de la misma categoría.

## Limitaciones y advertencias

- Este repositorio contiene solo el decodificador de audio, no el modelo completo; requiere el backbone y el motor ggml de ZONOS3 para funcionar.
- La cuantización Q8_0 introduce una pérdida de calidad medible (SNR de 37 dB frente al original), aunque el autor la considera aceptable.
- La velocidad reportada (0,24× tiempo real en CPU con 2 hilos) implica que la generación es más lenta que el tiempo real en ese entorno.
- No se documentan los idiomas soportados por el modelo base; el único ejemplo disponible está en polaco.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base ZONOS3-Mini.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shefowl/ZONOS3-Mini-zac-q8-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
