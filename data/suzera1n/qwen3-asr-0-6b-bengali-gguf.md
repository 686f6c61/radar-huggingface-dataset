# Suzera1n/Qwen3-ASR-0.6B-Bengali-GGUF

## Resumen

Qwen3-ASR 0.6B Bengali (GGUF) es una conversión y cuantización a GGUF Q8_0 del modelo SayedShaun/Qwen3-ASR-0.6B-Bengali, un modelo de reconocimiento automático del habla (ASR) derivado de Qwen/Qwen3-ASR-0.6B-hf. Lo publica el usuario Suzera1n y su único aporte respecto al modelo original es el formato de archivo y la cuantización, pensado para ejecutar reconocimiento de voz en bangla de forma totalmente offline con llama.cpp.

El modelo arrastra el diseño Qwen3-ASR de 0,6B parámetros, con 596.049.920 parámetros de pesos completos según los metadatos del Hub, adaptados al bengalí mediante ajuste fino. El repositorio ocupa 0,9 GB e incluye el peso GGUF y un archivo mmproj para el procesador de audio. Su interés práctico está en que permite inferencia ASR local en hardware modesto y con una licencia permisiva Apache 2.0.

La ficha del autor reporta un WER del 7,9% y un CER del 2,2% en FLEURS bn_in, con resultados mucho peores en audio con mezcla de bangla e inglés (36,2% de WER). Es un modelo estrictamente monolingüe, útil cuando el caso de uso es transcripción de audio bangla y se necesita despliegue sin red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; modelo Qwen3-ASR (transformer con codificador de audio y proyector multimodal mmproj) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada de forma nominal; el ejemplo de uso de llama-server emplea -c 12288 |
| Tipos de cuantizacion | GGUF Q8_0 (peso principal y mmproj) |
| Idiomas soportados | bn (bengalí); el resto de idiomas produce texto corrupto |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere build de llama.cpp con soporte Qwen3-ASR; probado con b11182) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR-0.6B en su variante ajustada al bengalí por SayedShaun, y esta publicación es únicamente su conversión a Q8_0 GGUF para llama.cpp. La conversión conserva el componente multimodal en un archivo mmproj separado, de modo que llama-server procesa el audio y lo proyecta al decodificador de texto. No se publican en la información disponible detalles archivos sobre capas, número de cabezas, tipo de atención ni diseño del codificador de audio.

El proceso de entrenamiento del modelo base no está documentado en esta ficha; la model card señala que el modelo original fue entrenado sobre FLEURS y remite al card de SayedShaun para los datos de entrenamiento. La licencia del modelo subyacente (Qwen3-ASR-0.6B-hf) es Apache 2.0, la misma que aplica a esta conversión. No consta información sobre RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Reconocimiento automático del habla en bengalí (variante bangla) con salida de transcripción de texto.
- Procesamiento de audio de entrada mediante el proyector multimodal mmproj en formato GGUF.
- Ejecución offline en llama.cpp, expuesta mediante endpoint compatible OpenAI (/v1/audio/transcriptions).
- Parámetro de idioma `language=bn` en la petición de transcripción.
- La salida puede incluir un prefijo `language Bengali` seguido de la etiqueta think de ASR (`asr_text`), que debe eliminarse en postprocesado.
- No soporta bilingüismo: las palabras en inglés se transcriben en escritura bengalí. No hay capacidades de visión, tool calling ni razonamiento multietapa más allá del pipeline ASR.

## Casos de uso

- Transcripción offline de reuniones en bangla: el modelo puede ejecutarse en servidor local con llama.cpp y recibir fragmentos de audio en /v1/audio/transcriptions sin conexión a Internet, lo que resulta adecuado en entornos con restricciones de privacidad o redes limitadas.
- Subtitulado y archivo de contenido en bengalí: transcripción de grabaciones de radio, televisión o podcasts en bangla con WER reportado del 7,9% en FLEURS bn_in, suficiente para indexación y búsqueda posterior con revisión humana.
- Asistentes de voz para interfaces de servicio al cliente en bangla: integración del modelo en un pipeline de ASR más LLM de respuesta, usando el endpoint compatible OpenAI para sustituir a servicios en la nube con coste por minuto.
- Anotación de corpus lingüísticos: generación automática de transcripciones iniciales para datasets de habla bangla que después se revisan manualmente, aprovechando que el modelo es pequeño (0,6B) y cabe en GPU de consumo.
- Aplicaciones de accesibilidad: dictado y transcripción en dispositivos con GPU modesta, donde no es viable cargar modelos ASR de varios miles de millones de parámetros ni depender de APIs remotas.
- Análisis de llamadas o entrevistas almacenadas en bangla: proceso batch con llama-server reproduciendo audio por lotes y almacenando las transcripciones en una base de datos para minería de texto.
- Prototipado de ASR multimodal: base para evaluar y fine-tunear el pipeline Qwen3-ASR en bangla antes de decidir si conviene pasar a un modelo más grande o a una alternativa bilingüe.

## Benchmarks y rendimiento

Los resultados publicados en la model card del autor son los siguientes. Menor es mejor.

| Modelo | FLEURS WER | FLEURS CER | Mixed Bangla-English WER |
|---|---:|---:|---:|
| Este modelo (Q8_0) | 7,9% | 2,2% | 36,2% |
| Code-mixed fine-tune (Q8_0) | 11,9% | 3,4% | 22,6% |

Notas del autor: FLEURS corresponde a 100 frases de validación bn_in; Mixed corresponde a 126 clips de CMWhisper. El modelo original fue entrenado sobre FLEURS y su card no especifica los splits, por lo que las cifras de FLEURS podrían ser optimistas. El card original reporta 14,74% de WER sobre su propio conjunto de test de 10.485 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF pesa 0,9 GB, por lo que con Q8_0 la huella de pesos es aproximadamente 1 GB y el total con mmproj y overhead de llama.cpp se sitúa en torno a 1,5-2,5 GB; no se publica una medición oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; funciona también en CPU con llama.cpp. No se especifican requisitos de A100, H100 o RTX 4090, pero el tamaño lo permite holgadamente en GPU de consumo (GTX 1660, RTX 3050/3060, RTX 4060, entre otras).
- Cabe en GPU de consumo: sí, dado el tamaño de 0,6B en Q8_0.
- Opciones de despliegue: llama.cpp (llama-server), con build que soporte Qwen3-ASR; probado con build b11182. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de uso fija -c 12288 para el contexto del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS bn_in | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Bengali GGUF (este) | 0,6B (596.049.920) | -c 12288 en el ejemplo | 7,9% (Q8_0) | apache-2.0 | GGUF Q8_0 |
| Qwen3-ASR-0.6B-Bengali-mixed-GGUF | 0,6B | no disponible | 11,9% (Q8_0) | apache-2.0 | GGUF Q8_0 |
| SayedShaun/Qwen3-ASR-0.6B-Bengali (base) | 0,6B | no disponible | 14,74% en su test propio | apache-2.0 | safetensors (probable, no confirmado) |
| Qwen/Qwen3-ASR-0.6B-hf (modelo origen) | 0,6B | no disponible | no disponible para bn | apache-2.0 | safetensors (probable, no confirmado) |

## Limitaciones y advertencias

- Monolingüe en bangla: el autor advierte que otros idiomas producen texto corrupto.
- El inglés se transcribe en escritura bengalí; para contenido mixto bangla-inglés es preferible la variante code-mixed de Suzera1n, que reduce el WER mixto a 22,6% frente al 36,2% de este modelo.
- Riesgo de alucinación en audio ruidoso o con mezcla de idiomas, evidenciado por el 36,2% de WER en clips code-mixed.
- Las métricas de FLEURS pueden ser optimistas porque el conjunto de entrenamiento pudo incluir esos datos.
- Requiere una build de llama.cpp con soporte Qwen3-ASR; versiones anteriores fallarán.
- La salida puede incluir el prefijo `language Bengali` y la etiqueta think de ASR, que hay que eliminar en el postprocesado.
- Licencia Apache 2.0: permite uso comercial, pero conviene remitirse al card del modelo base (SayedShaun/Qwen3-ASR-0.6B-Bengali) para datos de entrenamiento y atribución.
- No hay datos públicos de latencia, throughput ni de compatibilidad con motores como vLLM u Ollama.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Suzera1n/Qwen3-ASR-0.6B-Bengali-GGUF
- Modelo base: https://huggingface.co/SayedShaun/Qwen3-ASR-0.6B-Bengali
- Modelo origen Qwen3-ASR-0.6B-hf: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Variante code-mixed GGUF: https://huggingface.co/Suzera1n/Qwen3-ASR-0.6B-Bengali-mixed-GGUF
