# StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit

## Resumen

Haas-ja v1.5 Ternary & 4bit es un derivado no oficial del modelo de reconocimiento automático del habla (ASR) en japonés third-intelligence/Haas-ja-v1.5, publicado por StudioYebisu-ship-it. El autor ha aplicado cuantización ternaria (pesos en {-1, 0, +1} con escalas por grupo) y de 4 bits sobre los pesos principales del codificador, además de un proceso de destilación con audio en japonés, para reducir el tamaño del modelo original desde 1.225,90 MiB hasta 168,05 MiB (versión ternaria) o 322,85 MiB (versión 4 bits).

El modelo resuelve transcripción de voz a texto en japonés con dos modos de salida: `verbatim` (transcripción fiel a lo pronunciado) e `intended` (reescritura que elimina repeticiones y corrige reformulaciones). Su relevancia radica en que demuestra que es posible comprimir un ASR japonés a menos de 170 MiB manteniendo un CER de 4,97 % en FLEURS japonés, apenas 0,94 puntos por encima del modelo original, lo que lo hace viable en CPU y en entornos con memoria muy limitada.

El repositorio incluye dos ficheros de pesos en formato safetensors, un script de inferencia en PyTorch (`haas.py`) y los resultados de evaluación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de reconocimiento del habla derivado de Haas-ja-v1.5 (detalle de bloques no disponible) |
| Parametros totales | No disponible en número; tamaño en disco de 168,05 MiB (ternario) y 322,85 MiB (4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (pesos -1/0/+1 con escalas por grupo) y 4 bits; parte de los pesos se mantiene en INT8 o BF16 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`output/haas-ja-ternary.safetensors`, `output/haas-ja-q4.safetensors`) |
| Pipeline | automatic-speech-recognition |
| Modelo base | third-intelligence/Haas-ja-v1.5 |
| Dataset de evaluación/entrenamiento | google/fleurs (train 2.292, validation 266, test 650) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado y destilado del ASR japonés Haas-ja-v1.5. El autor representa los pesos principales del codificador en forma ternaria (-1, 0, +1) con escalas por grupo, y mantiene una parte de los pesos en INT8 o BF16. Adicionalmente se distribuye una variante de 4 bits con mayor fidelidad al original. No se especifica en la información disponible el tipo exacto de bloque (transformer, conformer, etc.) ni el número de capas del modelo base.

El proceso de destilación utilizó 2.292 ejemplos del split de entrenamiento de google/fleurs en japonés y 266 ejemplos de validación. La evaluación se realizó sobre las 650 muestras del split de test (32.655 caracteres tras normalización). Las mediciones se hicieron con el mismo código de inferencia, en una RTX PRO 6000 Blackwell, en BF16, con batch 16 y en modo offline. La cuantización ternaria sin destilación degrada el CER hasta el 37,99 %, y es la destilación posterior la que recupera la precisión hasta el 4,97 %. El modelo no incluye vocabulario personalizado, marcas de tiempo ni diarización de hablantes.

## Capacidades

- Transcripción de voz a texto en japonés a partir de ficheros WAV.
- Dos modos de decodificación: `verbatim` (fiel a lo pronunciado) e `intended` (normaliza repeticiones y reformulaciones).
- Streaming con búfer mediante la opción `--stream`.
- Ejecución en CPU: el pico medido en BF16 en CPU es de aproximadamente 2,11 GiB de memoria, superior al tamaño del fichero porque los pesos se expanden en tiempo de ejecución.
- No incluye: vocabulario personalizado (custom vocabulary boost), marcas de tiempo, diarización de hablantes ni selección de hablante por audio de referencia (requiere un codificador de hablante aparte).
- No dispone de tool calling, razonamiento multi-paso, visión ni otras capacidades multimodales.

## Casos de uso

- Transcripción de reuniones y notas de voz en japonés en entornos sin GPU: la versión ternaria ocupa 168,05 MiB y puede ejecutarse en CPU con un pico de unos 2,11 GiB, lo que permite desplegarla en portátiles o servidores pequeños.
- Subtitulado y transcripción de archivos de audio en japonés en pipelines por lotes: el script `haas.py` procesa ficheros WAV y permite elegir entre `verbatim` e `intended` según se necesite fidelidad literal o texto limpio.
- Aplicaciones de voz en el borde (edge) o en dispositivos con memoria limitada: al caber en menos de 350 MiB en disco y con inferencia en CPU, es adecuado para asistentes locales que solo necesitan reconocimiento en japonés.
- Normalización de transcripciones para actas: el modo `intended` elimina repeticiones y reformulaciones, útil para generar texto legible a partir de grabaciones improvisadas.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica `results.json` y gráficas de tamaño frente a CER, por lo que sirve como referencia para estudiar el impacto de la cuantización ternaria y de 4 bits en ASR.
- Integración en flujos de transcripción con búfer en tiempo casi real: la opción `--stream` permite procesar audio por fragmentos, adecuada para dictado o toma de notas en directo.
- Prototipado de sistemas de reconocimiento de voz en japonés con presupuesto de cómputo reducido: al ser Apache 2.0 y estar en safetensors, se puede integrar en prototipos sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Evaluación sobre Google FLEURS japonés, split de test (650 muestras, 32.655 caracteres normalizados), en RTX PRO 6000 Blackwell, BF16, batch 16, offline. El CER es menor cuanto mejor.

| Modelo / variante | Tamaño distribuido | CER verbatim | CER intended |
|---|---:|---:|---:|
| Original .nemo | 1.225,90 MiB | 4,0300 % | 3,9718 % |
| 4 bits | 322,85 MiB | 4,0637 % | No medido |
| Ternario sin destilar | 168,05 MiB | 37,9911 % | No medido |
| Ternario destilado (publicado) | 168,05 MiB | 4,9732 % | 4,9487 % |

La versión ternaria publicada reduce el tamaño un 86,29 % respecto al original y aumenta el CER verbatim en 0,9432 puntos porcentuales. La versión de 4 bits mantiene un CER de 4,0637 %, muy próximo al original, con un tamaño de 322,85 MiB. El autor advierte de que los resultados pueden variar con audio ruidoso o con terminología especializada. El repositorio incluye además mediciones de velocidad en CPU (siete repeticiones) y experimentos de enfoque por hablante en `results.json`.

## Requisitos de hardware

- VRAM/RAM para inferencia: el pico medido en CPU en BF16 es de aproximadamente 2,11 GiB, superior al tamaño del fichero porque los pesos se expanden al cargar. En GPU se espera un consumo similar al de la memoria de los pesos expandidos.
- GPU recomendadas: no se especifican; el autor midió en una RTX PRO 6000 Blackwell. Por tamaño, el modelo cabe en cualquier GPU con al menos unos pocos GiB de memoria.
- GPU de consumo: sí, cabe en tarjetas de gama media y baja (por ejemplo, RTX 3060 o superiores) y también en CPU.
- Opciones de despliegue: el repositorio proporciona un script propio (`haas.py`) con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput; solo gráficas de velocidad en CPU con siete mediciones.
- Requisitos de entorno: Python 3.11 con entorno virtual, `huggingface_hub` y las dependencias de `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Tamaño | CER (FLEURS ja, verbatim) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Haas-ja-v1.5 original (.nemo) | 1.225,90 MiB | 4,0300 % | No disponible en la información | Hugging Face (third-intelligence/Haas-ja-v1.5) |
| Haas-ja-v1.5 Ternary (este) | 168,05 MiB | 4,9732 % | Apache 2.0 | Hugging Face |
| Haas-ja-v1.5 4 bits (este repo) | 322,85 MiB | 4,0637 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR en japonés comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- El CER empeora en audio con ruido o con terminología especializada, según advierte el autor.
- La cuantización ternaria sin destilación degrada gravemente el CER (37,99 %); la calidad depende del proceso de destilación aplicado.
- No incluye vocabulario personalizado, marcas de tiempo ni diarización de hablantes; la selección de hablante requiere un codificador de hablante aparte.
- El consumo de memoria en ejecución es mayor que el tamaño del fichero (unos 2,11 GiB de pico en CPU en BF16).
- Es un derivado no oficial; el autor no es el creador del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones de terceros indicadas en `NOTICE` y `LICENSE`.
- No se han publicado datos sobre sesgos, alucinaciones o comportamiento fuera del dominio de FLEURS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Pesos ternarios: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/resolve/main/output/haas-ja-ternary.safetensors
- Pesos 4 bits: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/resolve/main/output/haas-ja-q4.safetensors
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Resultados de medición: `results.json` (en el repositorio)
- Licencia y avisos: `LICENSE` y `NOTICE` (en el repositorio)
