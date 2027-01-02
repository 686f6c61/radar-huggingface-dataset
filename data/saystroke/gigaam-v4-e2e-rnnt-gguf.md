# Saystroke/gigaam-v4-e2e-rnnt-gguf

## Resumen

GigaAM v4 E2E-RNN-T en GGUF es una cuantización del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-v4`, redistribuida por Saystroke para su uso con el runtime `transcribe.cpp` dentro de la aplicación Saystroke. El modelo original lo desarrolla el equipo GigaAM de Sber (ai-sage) y está orientado a transcripción de voz en ruso e inglés. Esta ficha describe la variante Q8_0 publicada en GGUF, con 239 millones de parámetros y aproximadamente 255 MB en disco.

La pieza resuelve la transcripción local de audio en escritorio sin depender de servicios en la nube: el usuario graba, detiene la grabación y obtiene la transcripción con marcas de tiempo. Su interés práctico radica en que un modelo ASR de 239M parámetros cuantizado a Q8_0 cabe en cualquier equipo moderno, con un WER reportado de 2,05 % en LibriSpeech test-clean, 4,36 % en FLEURS ruso y 4,92 % en FLEURS inglés según las mediciones enlazadas por el autor.

Es relevante ahora porque el ecosistema de inferencia local de voz está convergiendo hacia GGUF y runtimes ligeros como `transcribe.cpp`, lo que permite integrar ASR en aplicaciones de escritorio y pipelines sin GPU dedicada. La redistribución de Saystroke es un empaquetado, no un reentrenamiento: los pesos provienen de la conversión de Handy y se redistribuyen sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con salida CTC/RNN-T extremo a extremo (E2E-RNN-T); detalles internos del codificador no disponibles |
| Parametros totales | 239.090.433 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de audio no documentada) |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | Ruso (`ru`) e inglés (`en`) |
| Licencia | MIT (según metadatos del repositorio; la model card advierte de que el modelo base tiene su propia licencia, separada de la aplicación Saystroke) |
| Formato de pesos | GGUF (`gigaam-v4-e2e-rnnt-Q8_0.gguf`) |

Otros datos del repositorio: tamaño del repo 0,3 GB, archivo de pesos de aproximadamente 255,1 MB, SHA-256 `debd6179b9948beba5c60c0944285e577f732610dd50dee1233884e4b46e3e29`, runtime `transcribe.cpp`, pipeline `automatic-speech-recognition`.

## Arquitectura y entrenamiento

La información disponible identifica el modelo como E2E-RNN-T, es decir, una arquitectura de reconocimiento de voz extremo a extremo con salida RNN-T (transductor recurrente), que modela conjuntamente la secuencia acústica y la secuencia de tokens de texto sin necesidad de un decodificador léxico o modelo de lenguaje externo. El modelo base es `ai-sage/GigaAM-v4` y esta variante es una cuantización Q8_0 de 239M de parámetros producida por Handy y redistribuida por Saystroke. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del codificador o del predictor.

Tampoco se detalla el esquema de cuantización más allá de la etiqueta Q8_0 (8 bits por peso), ni si se cuantizan todas las capas o solo las matrices de proyección. La model card indica únicamente que el modelo produce marcas de tiempo (`timestamps`) y que la inferencia se ejecuta con `transcribe.cpp`.

## Capacidades

- Transcripción de voz a texto (ASR) en ruso e inglés.
- Generación de marcas de tiempo por segmento, según la model card.
- Inferencia local en el equipo del usuario mediante `transcribe.cpp`, sin llamadas a servicios externos.
- Integración en la aplicación Saystroke: descarga del modelo desde el catálogo, selección y uso tras detener la grabación.
- Salida en formato GGUF cuantizado Q8_0, compatible con runtimes que soporten GGUF y `transcribe.cpp`.
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma automática, puntuación o formato, ni tool calling.

## Casos de uso

- Transcripción de reuniones en ruso: el modelo convierte grabaciones de voz en texto con marcas de tiempo, ejecutándose en local con 239M de parámetros Q8_0, lo que evita enviar audio confidencial a la nube.
- Notas de voz en aplicaciones de escritorio: la integración de Saystroke permite grabar, detener y obtener el texto en el mismo equipo, con unos 255 MB en disco y sin GPU dedicada.
- Subtitulado offline de vídeo en ruso o inglés: las marcas de tiempo permiten alinear texto y audio en pipelines de postproducción sin conexión.
- Dictado en entornos con restricciones de privacidad (sanidad, legal, administración pública): la inferencia local elimina la exposición de datos de voz a terceros.
- Transcripción por lotes de archivos de audio en servidores CPU: un modelo de 239M en Q8_0 puede procesar colas de grabaciones en máquinas sin GPU, con throughput a medir según el hardware.
- Prototipado de asistentes de voz bilingües ru/en: el soporte de ambos idiomas permite construir interfaces de voz que alternan entre ruso e inglés sin cambiar de modelo.
- Evaluación comparativa de cuantizaciones ASR: al tratarse de una cuantización Q8_0 con WER publicado, sirve como referencia frente a variantes de menor precisión en pruebas de calidad y tamaño.

## Benchmarks y rendimiento

Los resultados siguientes proceden de las mediciones enlazadas por el autor (upstream measurements), no reproducidas de forma independiente por Saystroke. Menor WER es mejor.

| Evaluación | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,05 % |
| FLEURS · ru | 4,36 % |
| FLEURS · en | 4,92 % |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25–0,3 GB para los pesos Q8_0 (255,1 MB en disco), más memoria para el motor `transcribe.cpp`, buffers de audio y estado del decodificador. La model card indica que hay que reservar memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con más de 1 GB de VRAM libre puede alojar los pesos; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (por ejemplo RTX 3060, RTX 4060 o RTX 4090) y también en CPU, dado el tamaño de 239M de parámetros en Q8_0.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado por el autor) y la aplicación Saystroke. No se confirma compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI para este modelo concreto.
- Latencia y throughput estimados: no disponibles. No se publican tiempos de transcripción ni factores de tiempo real en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Saystroke/gigaam-v4-e2e-rnnt-gguf (Q8_0) | 239M | ru, en | GGUF | MIT (según metadatos) | WER 2,05 % LibriSpeech test-clean; 4,36 % FLEURS ru; 4,92 % FLEURS en |
| ai-sage/GigaAM-v4 (original) | 239M | ru, en | No disponible en la información | Propia del modelo base | Modelo fuente sin cuantizar; pesos y runtime originales no detallados |
| handy-computer/gigaam-v4-e2e-rnnt-gguf | 239M | ru, en | GGUF | No disponible en la información | Conversión GGUF de origen de la que deriva esta redistribución |

No se dispone de datos de benchmarks de los modelos originales ni de otras alternativas ASR en la información proporcionada, por lo que la comparativa se limita a parámetros, idiomas, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente para ruso e inglés, el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: en ASR, riesgo de transcripciones incorrectas o inventadas en audio con ruido, solapamiento de hablantes o acentos no cubiertos; la model card no aporta tasas de error en condiciones adversas.
- Limitaciones de contexto o idioma: solo ruso e inglés; no se documenta detección automática de idioma ni soporte de otros idiomas.
- Restricciones de licencia: los metadatos del repositorio indican MIT, pero la model card advierte de que el modelo tiene su propia licencia, separada de la licencia MIT de la aplicación Saystroke. Conviene verificar la licencia del modelo base `ai-sage/GigaAM-v4` antes de uso comercial.
- Los resultados de WER son mediciones upstream no reproducidas de forma independiente por Saystroke; deben validarse en el conjunto de datos y dominio de producción.
- Es una redistribución sin cambios de la conversión de Handy; no hay mejoras ni ajustes propios de Saystroke.
- Solo se publica la cuantización Q8_0; no hay variantes Q4_0, Q4_K_M u otras en este repositorio.
- Requiere memoria adicional para el motor y los buffers de audio más allá de los 255,1 MB de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/gigaam-v4-e2e-rnnt-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/gigaam-v4-e2e-rnnt-gguf/resolve/main/gigaam-v4-e2e-rnnt-Q8_0.gguf?download=true
- Licencia en el repositorio: https://huggingface.co/Saystroke/gigaam-v4-e2e-rnnt-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/gigaam-v4-e2e-rnnt-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Conversión GGUF de origen (Handy): https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf/blob/442d9ac7b0e71f6db48ad8021600a51bf48509c8/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
