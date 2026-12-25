# Trelis/speaker-separation-1

## Resumen

Trelis/speaker-separation-1 es un modelo de separación de voces multi-hablante desarrollado por Trelis, publicado bajo licencia Apache-2.0 y empaquetado únicamente en formato safetensors. Separa mezclas de audio mono en pistas individuales por hablante a 48 kHz nativos, cubriendo de 1 a N hablantes y 9 idiomas (inglés, español, portugués, francés, alemán, mandarín, japonés, árabe e hindi), sin necesidad de pistas de referencia externas ni marcas temporales manuales.

El modelo combina un codificador partido de 24 capas basado en facebook/w2v-bert-2.0 con un puente de flow matching de 4 pasos y un decodificador de audio de 48 kHz (AudioVAE V2 de openbmb/VoxCPM2). El total de parámetros registrados en los metadatos del Hub es de 638.772.865 y el repositorio ocupa 8,4 GB.

Su relevancia actual radica en que resuelve la separación de hablantes sin indicaciones externas (diarización automática integrada con nvidia/Nemotron-3-Diarization) y con supresión explícita del hablante solapado, un escenario crítico en llamadas reales, reuniones a distancia y transcripción de audio en producción. La ficha se basa únicamente en la información disponible en el Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador w2v-bert-2.0 de 24 capas (partido en dos mitades de 12), con CS-MHA en la capa 18, puente DiT RoPE-Conformer + AdaLN de 48,8 M con flow matching de 4 pasos y decodificador AudioVAE V2 a 48 kHz |
| Parametros totales | 638.772.865 (metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (el modelo procesa audio; no se declara ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, es, pt, fr, de, zh, ja, ar, hi (9 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors y audiovae.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de un codificador facebook/w2v-bert-2.0 de 24 capas que se divide en dos mitades. Las capas 0 a 11 codifican la mezcla mono una sola vez; las capas 12 a 23 se bifurcan en ramas por hablante condicionadas por probabilidades soft de actividad del hablante a 12,5 Hz (Silencio, Objetivo, No objetivo, Solapamiento) y por una referencia de timbre autoextraída. En la capa 18 se introduce Cross-Speaker Self-Attention (CS-MHA) para coordinar conjuntamente los fotogramas solapados entre hablantes.

La referencia de voz se obtiene en inferencia con diarización de grabación completa mediante nvidia/Nemotron-3-Diarization, que detecta fotogramas limpios en solitario (p_target > 0,55 y max_other < 0,15), extrae hasta 3 s de habla solitaria por hablante y genera una latente de timbre. Si un hablante tiene menos de 0,96 s de habla en solitario, el modelo recurre a condicionamiento soft-STNO puro; el llamador puede aportar opcionalmente turnos o indicaciones de voz personalizadas.

El puente generativo es un DiT RoPE-Conformer con AdaLN (48,8 M) que aplica Optimal-Transport Flow Matching destilado de un profesor de 8 pasos a 4 pasos sin classifier-free guidance (cfg_scale = 1,0). Se entrena con pérdida perceptual log-STFT multirresolución sobre audio decodificado y regularización explícita de energía de silencio. Decodifica latentes de 25 Hz x 64-d directamente a 48 kHz mediante el AudioVAE V2 congelado de openbmb/VoxCPM2, sin post-gate de supresión de inactividad. No se indica en la información disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Separación de voz multi-hablante de 1 a N hablantes en una mezcla mono.
- Operación sin indicaciones del llamador: no requiere clips de inscripción externos ni marcas temporales manuales; diarización integrada en inferencia.
- Flujo STNO (Silence, Target, Non-target, Overlap) de tipo soft a 12,5 Hz para condicionamiento por hablante.
- Soporte multilingüe en 9 idiomas: inglés, español, portugués, francés, alemán, mandarín, japonés, árabe e hindi.
- Salida de audio a 48 kHz nativos mediante decodificación lossless.
- Supresión del hablante solapado sin post-gate heurístico de ruido (FSF-2, métrica de tasa de supresión de hablante equivocado).
- Extracción de hablante objetivo (target speaker extraction) con referencia de voz autoextraída o aportada por el llamador.
- Inferencia por lotes mediante latentes; soporte de seed determinista en el sampler de 4 pasos.
- No se declara soporte de tool calling, agentes, visión, ni modo de razonamiento tipo cadena de pensamiento.

## Casos de uso

- **Atención al cliente con llamadas grabadas:** separar grabaciones mono de centros de contacto en una pista por agente y cliente, con supresión del hablante solapado, para alimentar transcripciones por rol; la diarización integrada evita preparar clips de inscripción previos.
- **Transcripción de reuniones a distancia:** procesar audio de sala mono y separar cada participante en una pista de 48 kHz; el soporte de 1 a N hablantes encaja con reuniones de tamaño variable sin fijar el número a priori.
- **Pipeline de ASR con hablante objetivo:** usar como etapa previa a un sistema de reconocimiento de voz para reducir la tasa de error (WER) por hablante; la model card reporta 9,8 % de macro WER en llamadas reales duplex en 9 idiomas.
- **Generación de subtítulos y resúmenes por hablante:** alimentar modelos de ASR y de resumen con pistas separadas por hablante para producir subtítulos atribuidos correctamente en vídeo y podcast.
- **Limpieza de archivos de grabación antiguos:** restaurar archivos mono con ruido de fondo donde varias personas hablan; la salida lossless a 48 kHz y la ausencia de post-gate heurístico preservan los silencios y el timbre original.
- **Investigación en separación de voz y diarización:** usar el modelo como referencia Apache-2.0 en comparativas frente a MT-Sidon (CC-BY-NC-4.0) o FastDialogueSidon-v2; la combinación de codificador partido, CS-MHA y flow matching ofrecen puntos de comparación medibles.
- **Despliegue en servicio propio:** integrar el modelo en un servidor de audio con la API de referencia (separator.py/audiovae.py) y pesos safetensors, sin dependencia de servicio gestionado, apto para entornos con datos sensibles.
- **Extracción de hablante objetivo con referencia:** cuando el llamador aporta turnos o indicaciones de voz de un hablante, aislar solo esa persona en entornos con múltiples hablantes no identificados.

## Benchmarks y rendimiento

Todos los modelos se evalúan sobre audio retenido idéntico y sin indicaciones del llamador. Menor es mejor.

| Benchmark | Metrica | Trelis/speaker-separation-1 (Apache-2.0, 48 kHz) | MT-Sidon (CC-BY-NC-4.0 ref, 24 kHz) | FastDialogueSidon-v2 (Apache-2.0, 24 kHz) |
|---|---|---:|---:|---:|
| Llamadas reales duplex en 9 idiomas | Macro Word Error Rate | 9,8 % | 22,3 % | 26,8 % |
| Estudio no visto en 9 idiomas | Macro Word Error Rate | 6,4 % | 8,7 % | 13,8 % |
| Estudio no visto en 9 idiomas | Supresion del hablante solapado | -21,6 dB | -20,2 dB | -13,1 dB |
| Reuniones dificiles a distancia | Tasa de pista incorrecta | dato truncado en la informacion disponible | dato truncado en la informacion disponible | dato truncado en la informacion disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el modelo tiene 638.772.865 parámetros (en float32, unos 2,5 GB de pesos) además de los componentes auxiliares (diarizador, codificador w2v-bert-2.0 y AudioVAE V2), por lo que el consumo total será superior al de los pesos del repositorio.
- GPU recomendadas: no se listan GPU concretas en la información disponible. El ejemplo de inferencia usa cuda si está disponible y cpu en caso contrario.
- ¿Cabe en GPU de consumo? No disponible; la referencia de código admite ejecución en CPU y en GPU CUDA sin precisar modelos.
- Opciones de despliegue: PyTorch con transformers>=5.27.0, huggingface_hub, safetensors, librosa, soundfile y pydantic, cargando separator.py y audiovae.py desde el Space ZeroGPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El sampler de flow matching usa 4 pasos sin classifier-free guidance (cfg_scale = 1,0) por diseño, lo que reduce el coste frente a los 8 pasos del profesor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Frecuencia de salida | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Trelis/speaker-separation-1 | 638.772.865 | No disponible | 48 kHz | Apache-2.0 | Hugging Face + API Trelis |
| MT-Sidon (CC-BY-NC-4.0 ref) | No disponible | No disponible | 24 kHz | CC-BY-NC-4.0 | Referencia de benchmark en la model card |
| FastDialogueSidon-v2 | No disponible | No disponible | 24 kHz | Apache-2.0 | Referencia de benchmark en la model card |

En la comparativa de benchmarks de la model card, Trelis/speaker-separation-1 obtiene 9,8 % de macro WER frente a 22,3 % de MT-Sidon y 26,8 % de FastDialogueSidon-v2 en llamadas reales duplex en 9 idiomas, y 6,4 % frente a 8,7 % y 13,8 % en estudio no visto. Para el resto de datos comparativos (parámetros, contexto) no hay información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo es generativo (flow matching + VAE) y la model card no detalla evaluación de artefactos o contenido inventado; conviene validar la calidad perceptual de las pistas generadas en producción.
- Limitación de referencia de voz: si un hablante tiene menos de 0,96 s de habla en solitario, el modelo recurre a condicionamiento soft-STNO puro, lo que puede degradar la separación de ese hablante.
- La diarización encadena un modelo externo (nvidia/Nemotron-3-Diarization) que se descarga por separado; su latencia y licencia deben revisarse aparte.
- El benchmark de reuniones difíciles a distancia está truncado en la información disponible y no permite evaluar la tasa de pista incorrecta.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; el codificador base w2v-bert-2.0 y los componentes de VoxCPM2 tienen sus propias licencias (la model card cita MIT para el codificador) que deben comprobarse antes de redistribuir el paquete completo.
- Requisitos de contexto o idioma: 9 idiomas declarados; no se documenta el comportamiento fuera de esos idiomas.
- Caveat de producción: el flujo de referencia combina varios modelos y descargas; la model card no documenta el rendimiento de la ruta en CPU ni con cuantización.
- La API de inferencia de ejemplo carga módulos Python desde el Space y depende de transformers>=5.27.0; la compatibilidad con otras versiones no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/speaker-separation-1
- Identificador y metadatos de la model card: pipeline audio-to-audio, licencia apache-2.0, 4.088 descargas y 13 likes en el momento de la consulta.
- Demo interactiva en ZeroGPU Space: https://huggingface.co/spaces/Trelis/speaker-separation-1
- API gestionada: https://trelis.com/api/speaker-separation/
- Modelo base del codificador: https://huggingface.co/facebook/w2v-bert-2.0
- Diarizador utilizado en inferencia: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Decodificador de audio base: https://huggingface.co/openbmb/VoxCPM2
