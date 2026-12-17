# swdq/MOSS-Transcribe-JA-5000

## Resumen

MOSS-Transcribe-JA-5000 es un modelo de reconocimiento automático del habla (ASR) en japonés obtenido mediante ajuste fino completo (full fine-tuning) de OpenMOSS-Team/MOSS-Transcribe-Diarize. Lo publica el usuario `swdq` en Hugging Face y está pensado para transcribir audio japonés de formato largo (grabaciones de decenas de minutos) produciendo texto continuo con saltos de línea, sin marcas de tiempo ni etiquetas de hablante. El modelo cuenta con 908.513.280 parámetros almacenados en precisión BF16 y se distribuye en formato Transformers (`safetensors`), con una licencia Apache 2.0.

El ajuste se realizó sobre el checkpoint base en la revisión `10304d926740cf5a5cee05a268086e3265197910`. A partir del paso 4.906 de entrenamiento, el autor limitó los datos de entrenamiento exclusivamente a grabaciones de más de 20 minutos, lo que orienta el modelo hacia la transcripción de audio largo. El propio autor advierte de que el conjunto de entrenamiento incluye diálogos de obras para adultos, por lo que las salidas pueden contener lenguaje explícito.

Es relevante ahora porque cubre un nicho poco servido: ASR japonés de formato largo con un modelo compacto (alrededor de 0,9 mil millones de parámetros) y de licencia permisiva, desplegable en una única GPU de consumo. No obstante, se trata de un modelo experimental con métricas de validación limitadas y con la diarización y los timestamps sin verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para audio y texto (clase `MossTranscribeDiarizeForConditionalGeneration`, familia MOSS-Transcribe) |
| Parámetros totales | 908.513.280 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No especificados por el autor; al estar en formato Transformers se puede cuantizar a 8 y 4 bits con herramientas estándar (bitsandbytes, AWQ, GPTQ) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (Transformers), precisión BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenMOSS-Team/MOSS-Transcribe-Diarize, un modelo de la familia MOSS-Transcribe implementada en Transformers como `MossTranscribeDiarizeForConditionalGeneration`, con su procesador asociado `MossTranscribeDiarizeProcessor`. La entrada es audio mono a 16 kHz y la salida es texto generado de forma autorregresiva mediante `generate()`, con tokens especiales de fin de secuencia (`eos_token_id=151645`) y de relleno (`pad_token_id=151643`). No se han publicado detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora componentes adicionales para diarización.

El entrenamiento consistió en un full fine-tuning sobre pesos en BF16, sin indicios de RLHF ni DPO en la información disponible. El autor señala que a partir del paso 4.906 se entrenó únicamente con grabaciones de más de 20 minutos, lo que explica la especialización en audio largo. La validación se realizó con tres audios no vistos: la tasa de error de caracteres (CER) agregada fue del 24,49 %, con valores de 4,46 % en un audio de 15 minutos, 49,83 % en uno de 21 minutos y 20,13 % en uno de 30 minutos, calculados excluyendo puntuación y espacios respecto al guion de referencia. El autor advierte explícitamente de que se trata de una selección hecha sobre pocos ejemplos de validación y no de un test independiente, y que se observan repeticiones y omisiones.

## Capacidades

- Reconocimiento automático del habla en japonés sobre audio mono a 16 kHz.
- Transcripción de audio de formato largo (decenas de minutos) en una sola pasada, con `max_new_tokens=8192`.
- Generación de texto con saltos de línea, orientada a reproducir guiones o libretos.
- Salida en texto plano sin marcas de tiempo ni etiquetas de hablante (el prompt de ejemplo pide explícitamente omitir ambos).
- Decodificación determinista recomendada (`do_sample=False`) en el ejemplo del autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Multilingüismo: solo japonés.

## Casos de uso

- Transcripción de entrevistas y podcasts en japonés: el modelo está ajustado para procesar grabaciones de más de 20 minutos en una sola pasada, lo que evita segmentar manualmente el audio y conserva el flujo continuo del discurso en el texto generado.
- Generación de subtítulos y guiones para vídeo largo: la salida con saltos de línea y sin timestamps puede postprocesarse para alinear subtítulos, aunque la ausencia de marcas temporales obliga a un paso de alineación posterior.
- Archivado de reuniones y clases grabadas: con 908 millones de parámetros y pesos BF16 (1,8 GB de repositorio), se puede desplegar en una GPU de consumo para procesar lotes nocturnos de grabaciones.
- Investigación en ASR japonés de formato largo: sirve como punto de partida para experimentos de fine-tuning adicional o para comparar estrategias de entrenamiento con audio de más de 20 minutos.
- Evaluación de pipelines de ASR con Transformers: el ejemplo del autor usa Transformers 5.27.1, PyTorch y CUDA, por lo que encaja en flujos de experimentación con la librería estándar.
- Transcripción de material audiovisual con diálogo: el autor indica que el entrenamiento incluyó diálogos de obras para adultos, de modo que el modelo puede manejar registros coloquiales y soeces, con la advertencia de que esas expresiones pueden aparecer en la salida.
- Prototipado de sistemas de accesibilidad para contenido en japonés: transcripción de audio a texto para lectores de pantalla o búsqueda en archivos de audio, siempre con revisión humana por las tasas de error reportadas.

## Benchmarks y rendimiento

El autor solo publica tasas de error de caracteres (CER) sobre tres audios de validación no vistos, excluyendo puntuación y espacios:

| Audio de validación | Duración | CER |
|---|---|---|
| Muestra 1 | 15 minutos | 4,46 % |
| Muestra 2 | 21 minutos | 49,83 % |
| Muestra 3 | 30 minutos | 20,13 % |
| Agregado | — | 24,49 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, Common Voice, JSUT u otros) en la información disponible. El autor advierte de que la selección se hizo sobre pocos ejemplos de validación y no constituye un test independiente, y que la diarización y la salida de timestamps no se han verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 para los pesos (908 millones de parámetros a 2 bytes), más memoria para el procesador de audio, la caché KV y hasta 8.192 tokens generados; en la práctica, entre 4 y 8 GB según la longitud del audio y de la salida.
- Cuantización: al estar en formato Transformers, se puede reducir a 8 bits (unos 1 GB) o 4 bits (unos 0,5 GB) con bitsandbytes u otras herramientas, aunque el autor no publica configuraciones probadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: Transformers 5.27.1 con PyTorch y CUDA (flujo documentado por el autor). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y la clase `MossTranscribeDiarizeForConditionalGeneration` no es estándar en esos servidores.
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia ni factores de tiempo real.
- Requisito adicional: el ejemplo del autor menciona que se necesita acceso a un modelo no público, lo que sugiere dependencias o pesos restringidos en el flujo de uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Transcribe-JA-5000 | 908.513.280 | No disponible | Japonés | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Whisper large-v3 | 1.550 millones | 30 s por ventana | Multilingüe (incluye japonés) | MIT | Hugging Face, ampliamente usado |
| Whisper medium | 769 millones | 30 s por ventana | Multilingüe (incluye japonés) | MIT | Hugging Face |

La comparación con Whisper es la más directa por tamaño y tarea, pero conviene señalar las diferencias: Whisper procesa ventanas de 30 segundos y requiere segmentación para audio largo, mientras que MOSS-Transcribe-JA-5000 está entrenado específicamente con grabaciones de más de 20 minutos. No se dispone de métricas comparativas en las mismas condiciones, por lo que no es posible afirmar superioridad de ninguno de los dos.

## Limitaciones y advertencias

- El autor reporta repeticiones y omisiones en las transcripciones, y advierte de que la aparición del token de fin de secuencia no garantiza que la transcripción se haya completado correctamente.
- La CER agregada del 24,49 % se obtuvo sobre tres ejemplos de validación seleccionados, no sobre un test independiente; la cifra de 49,83 % en el audio de 21 minutos indica una variabilidad alta según la grabación.
- La diarización de hablantes y la salida de marcas de tiempo no están verificadas, pese al nombre de la arquitectura base.
- El entrenamiento incluyó diálogos de obras para adultos, por lo que la salida puede contener lenguaje explícito; es un riesgo relevante para aplicaciones en producción orientadas a público general.
- Solo soporta japonés; no hay evidencia de generalización a otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el flujo de uso pueden tener restricciones adicionales no detalladas; el ejemplo menciona la necesidad de acceso a un modelo no público.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 17 de diciembre de 2026, lo que indica que no ha sido validado por la comunidad.
- No se documenta la longitud máxima de audio soportada ni el comportamiento ante entradas más largas que las de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swdq/MOSS-Transcribe-JA-5000
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Revisión del modelo base citada: `10304d926740cf5a5cee05a268086e3265197910`
