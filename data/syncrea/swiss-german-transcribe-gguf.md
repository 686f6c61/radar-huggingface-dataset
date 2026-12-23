# syncrea/swiss-german-transcribe-GGUF

## Resumen

Swiss German Transcribe (GGUF) es una versión cuantizada en formato GGUF del modelo de reconocimiento automático del habla `syncrea/swiss-german-transcribe`, desarrollado por syncrea GmbH como un fine-tuning de Cohere Transcribe 2.0 Nano. Su propósito concreto es transcribir audio hablado en alemán suizo (dialectos `gsw`) y producir texto en alemán estándar (`de`), una tarea especialmente difícil porque los dialectos suizos no tienen una ortografía estandarizada y difieren notablemente del alto alemán.

El modelo está pensado para ejecutarse en CPU mediante `llama.cpp`, sin necesidad de GPU, y con un consumo de memoria muy reducido (entre 706 MB y 1,3 GB según la cuantización). El repositorio GGUF incluye cuatro variantes de cuantización (Q4_K_M, Q3_K_M, Q8_0 y BF16) junto con el codificador de audio en formato `mmproj`, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que cubre un nicho poco atendido (ASR de dialectos suizos) con un modelo de tamaño contenido (unos 84 millones de parámetros según los metadatos del Hub), ejecutable en hardware modesto y con un WER de aproximadamente el 22,7 % en el conjunto de test de dialectos suizos, frente al 34,1 % del modelo base de Cohere.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Cohere Transcribe 2.0 Nano; codificador de audio + decodificador de texto) |
| Parámetros totales | 83.901.440 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; audio de entrada de hasta 35 s por petición |
| Tipos de cuantización | Q4_K_M, Q3_K_M, Q8_0, BF16 |
| Idiomas soportados | Alemán suizo (gsw), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador de texto + codificador de audio en `mmproj-`) |
| Tamaño del repositorio | 1,9 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Cohere Transcribe 2.0 Nano realizado por syncrea GmbH. Según la model card, la arquitectura subyacente corresponde a un modelo multimodal de transcripción de audio (codificador de audio más decodificador de texto), aunque no se detallan parámetros internos como número de capas, dimensión oculta o mecanismo de atención. El modelo base tiene 83.901.440 parámetros según los metadatos del Hub.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo base obtiene un WER del 34,1 % en el conjunto de evaluación y que el modelo ajustado lo reduce hasta el 22,6 % en las 5.238 clips del conjunto de informe. La versión GGUF se ha convertido y cuantizado para `llama.cpp`, manteniendo el codificador de audio como archivo `mmproj` separado.

## Capacidades

- Reconocimiento automático del habla (ASR) en dialectos del alemán suizo (`gsw`).
- Traducción implícita durante la transcripción: la salida se genera en alemán estándar (`de`) a partir de audio en dialecto suizo.
- Procesamiento de audio de hasta 35 segundos por petición.
- Ejecución en CPU mediante `llama.cpp` (versión b13558 o posterior), sin GPU.
- Decodificación determinista: la model card indica que los archivos fijan la temperatura a 0, de modo que el mismo audio produce el mismo texto.
- Compatible con la API de transcripciones estilo OpenAI (`/v1/audio/transcriptions`).
- Atiende una sola petición a la vez (`-np 1`).
- No se documentan capacidades de tool calling, agentes, visión ni otros idiomas distintos de `gsw` y `de`.

## Casos de uso

- Transcripción de reuniones y llamadas en empresas suizas: el modelo convierte audio en dialecto suizo a alemán estándar, lo que facilita actas y búsquedas posteriores sin necesidad de personal bilingüe.
- Subtitulado de contenido audiovisual regional: permite generar subtítulos en alemán estándar para vídeos, podcasts o retransmisiones en dialecto suizo, ejecutándose en CPU en servidores modestos.
- Atención al cliente telefónica: transcripción de grabaciones de llamadas en dialecto para análisis de calidad, detección de temas y cumplimiento normativo, con un coste de infraestructura muy bajo.
- Documentación clínica o administrativa: dictado de notas en dialecto suizo que se almacenan directamente en alemán estándar, reduciendo errores de transcripción manual.
- Archivado y accesibilidad de archivos históricos: digitalización de grabaciones orales en dialectos suizos con un modelo ligero que puede desplegarse en estaciones de trabajo sin GPU.
- Integración en pipelines de `llama.cpp` para aplicaciones de escritorio: al requerir menos de 1 GB de memoria en Q4_K_M, puede embeberse en herramientas locales de transcripción para periodistas, investigadores o estudiantes.
- Evaluación comparativa de ASR dialectal: sirve como referencia reproducible para medir mejoras en reconocimiento de dialectos suizos frente al modelo base de Cohere.

## Benchmarks y rendimiento

La model card proporciona resultados de WER sobre el All Swiss German Dialects Test Set y métricas de memoria y velocidad medidas en 4 hilos de un Ryzen 9 9950X3D:

| Versión | Tamaño de archivos | WER | Memoria pico | Veces tiempo real |
|---|---|---|---|---|
| Q4_K_M (recomendada) | 283 MB | 22,9 % | 787 MB | 47 |
| Q3_K_M | 217 MB | 22,8 % | 706 MB | 50 |
| Q8_0 | 473 MB | 22,7 % | 935 MB | 31 |
| BF16 (sin cuantizar) | 887 MB | 22,7 % | 1.331 MB | 29 |

Notas de la model card: el WER se midió sobre 512 clips del conjunto de test; las diferencias entre cuantizaciones son demasiado pequeñas para ser significativas. El modelo sin cuantizar obtiene 22,6 % sobre las 5.238 clips del conjunto de informe, frente al 34,1 % del modelo base. La velocidad de Q3_K_M se midió sobre 34 clips (Q4_K_M sobre 49 en esa misma medición).

## Requisitos de hardware

- Memoria pico en inferencia: 706 MB (Q3_K_M), 787 MB (Q4_K_M), 935 MB (Q8_0) y 1.331 MB (BF16), según las mediciones del autor.
- GPU: no se requiere GPU; el modelo está diseñado para ejecutarse en CPU con `llama.cpp`.
- Cabe en cualquier equipo de consumo con al menos 1 GB de RAM libre; no se especifican GPU concretas porque el despliegue documentado es en CPU.
- Despliegue: `llama.cpp` (versión b13558 o posterior) mediante `llama-server`; la model card muestra el comando `llama-server -hf syncrea/swiss-german-transcribe-GGUF:Q4_K_M -np 1`.
- Throughput: entre 29 y 50 veces tiempo real según la cuantización, medido en 4 hilos de un Ryzen 9 9950X3D.
- Concurrencia: una petición simultánea (`-np 1`), según la model card.
- No se documentan despliegues con vLLM, TGI u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER (dialectos suizos) | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| syncrea/swiss-german-transcribe-GGUF (Q4_K_M) | 83,9 M | Audio hasta 35 s | 22,9 % (512 clips) | Apache 2.0 | GGUF / llama.cpp en CPU |
| syncrea/swiss-german-transcribe (base del GGUF) | 83,9 M | Audio hasta 35 s | 22,6 % (5.238 clips) | Apache 2.0 | No disponible en la información |
| Cohere Transcribe 2.0 Nano (modelo base) | No disponible | No disponible | 34,1 % | Apache 2.0 | No disponible en la información |
| Otros modelos ASR multilingües (p. ej. Whisper) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos aportados por la model card; no se dispone de cifras de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tuning no oficial de Cohere Transcribe 2.0 Nano; la model card indica explícitamente que no está hecho, revisado ni respaldado por Cohere.
- WER de entorno al 22,7–22,9 % en dialectos suizos: sigue siendo un error considerable, por lo que no es adecuado para transcripciones que exijan precisión literal sin revisión humana.
- Límite de audio de 35 segundos por petición; los audios más largos deben segmentarse.
- Solo admite los idiomas `gsw` y `de`; la model card recomienda indicar siempre `language=de`.
- La temperatura está fijada a 0 en los archivos; la model card advierte de que no debe incrementarse.
- Solo procesa una petición a la vez (`-np 1`), lo que limita el despliegue en escenarios de alta concurrencia.
- No se documentan sesgos específicos, pero al estar entrenado sobre dialectos suizos y alemán estándar, su comportamiento fuera de ese dominio lingüístico es desconocido.
- Riesgo de alucinación en pasajes de audio ambiguo, ruidoso o con solapamiento de voces: no se aportan métricas específicas al respecto.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a Cohere (modelo base) y a syncrea GmbH (fine-tuning, conversión y cuantización).
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles restricciones derivadas de los datos utilizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/syncrea/swiss-german-transcribe-GGUF
- Modelo base (fine-tuning sin cuantizar): https://huggingface.co/syncrea/swiss-german-transcribe
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de syncrea en GitHub: https://github.com/syncrea
- llama.cpp: https://github.com/ggml-org/llama.cpp
