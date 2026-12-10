# TimoTM/gseit-swissgerman-ggml

## Resumen

El modelo `TimoTM/gseit-swissgerman-ggml` es una conversión al formato ggml del modelo de reconocimiento automático del habla `Flix-AI/flix-swissgerman-full`, cuantizado en Q5_0 y empaquetado específicamente para su uso con whisper.cpp. Lo publica el usuario TimoTM y su función principal es transcribir audio en alemán suizo (código ISO `gsw`) generando la salida en alemán estándar, una tarea para la que los modelos Whisper originales rinden de forma deficiente por la gran distancia entre el dialecto hablado y el alemán escrito. El resultado es un único fichero binario de aproximadamente 1,1 GB que se ejecuta localmente sin necesidad de GPU.

El modelo deriva de un fine-tuning de Whisper sobre datos en suizo-alemán realizado por Flix-AI, y esta versión no introduce reentrenamiento alguno: solo convierte los pesos y los cuantiza. Está pensado para la aplicación de escritorio Gseit, que transcribe y resume reuniones de forma local. Por su naturaleza (formato ggml, cuantización Q5_0, licencia Apache-2.0), resulta interesante para desarrolladores que necesiten ASR dialectal suizo en entornos sin conectividad o con recursos de hardware limitados.

La relevancia actual del modelo es acotada pero concreta: cubre un nicho lingüístico mal atendido (el suizo-alemán) y lo hace en un formato de inferencia ligero y ampliamente soportado por el ecosistema whisper.cpp. No obstante, la información pública disponible es muy escasa y no se han publicado métricas de rendimiento ni detalles del entrenamiento original en la documentación accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) heredada del modelo base; empaquetado en ggml |
| Parametros totales | no disponible (el tamaño del fichero Q5_0 es de aproximadamente 1,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q5_0 (única cuantización publicada en este repo) |
| Idiomas soportados | gsw (suizo-alemán), de (alemán) |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (fichero `.bin` para whisper.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder diseñado para ASR que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. El modelo original `Flix-AI/flix-swissgerman-full` es un fine-tuning de Whisper sobre datos de habla en suizo-alemán, orientado a la transcripción de dialecto con normalización a alemán estándar. Esta versión de TimoTM no reentrena nada: aplica únicamente la conversión de pesos al formato ggml y la cuantización Q5_0, reduciendo el tamaño a aproximadamente 1,1 GB para facilitar la inferencia en CPU.

No se dispone de información sobre el número de tokens de audio empleados en el entrenamiento original, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste adicional. Tampoco se documentan innovaciones técnicas propias más allá de la cuantización y el empaquetado para whisper.cpp. La única modificación respecto al modelo base, según la model card, es la conversión de formato y la cuantización.

## Capacidades

- Transcripción automática de voz (ASR) en suizo-alemán con salida en alemán estándar.
- Reconocimiento de habla en alemán estándar (idioma `de` declarado).
- Ejecución local en CPU mediante whisper.cpp, sin dependencia de servicios en la nube.
- Procesamiento de audio por ventanas de 30 segundos, propio de la arquitectura Whisper.
- Uso previsto en la aplicación de escritorio Gseit para transcribir y resumir reuniones de forma local.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- No se documentan capacidades de traducción a otros idiomas distintos del par gsw/de.

## Casos de uso

- Transcripción de reuniones internas en empresas suizas: el modelo convierte audio de conversaciones en dialecto suizo-alemán a texto en alemán estándar, adecuado para actas y resúmenes, y funciona en local gracias al formato ggml.
- Subtitulado de vídeos y pódcasts en suizo-alemán: permite generar pistas de subtítulos en alemán estándar sin subir el audio a un servicio externo, lo que resulta útil por privacidad y por coste.
- Aplicaciones de accesibilidad para hablantes de dialecto: transcripción en tiempo casi real de conversaciones para personas con dificultades auditivas, ejecutándose en un portátil de gama media.
- Documentación clínica o legal en regiones germanoparlantes de Suiza: dictado de notas en dialecto que se normalizan a alemán escrito, con la ventaja de que los datos no salen del equipo.
- Integración en la app Gseit y herramientas similares de productividad: transcripción y resumen de reuniones locales, donde el modelo actúa como motor ASR dentro de un pipeline de escritorio.
- Investigación lingüística y creación de corpus: generación de transcripciones normalizadas de grabaciones dialectales para estudios del suizo-alemán, aprovechando la salida en alemán estándar.
- Prototipado de asistentes de voz para el mercado suizo: al ser Apache-2.0 y ejecutable en CPU, sirve para validar productos de voz antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ejecutarse en formato ggml con whisper.cpp, el modelo puede correr en CPU sin GPU; en GPU la huella es reducida, en torno a 1-2 GB según el backend y el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria (por ejemplo, GTX 1650, RTX 3060, RTX 4090) si se usa un backend acelerado; también funciona íntegramente en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: whisper.cpp (whisper-cli), con posible integración en aplicaciones de escritorio; no se documenta soporte para vLLM, TGI u Ollama, que no están orientados a modelos ggml de Whisper.
- Latencia y throughput: no disponibles; dependen del hardware y del backend (CPU frente a GPU) y no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TimoTM/gseit-swissgerman-ggml | no disponible (fichero ~1,1 GB) | ventanas de 30 s (Whisper) | gsw, de | Apache-2.0 | ggml Q5_0 |
| Flix-AI/flix-swissgerman-full | no disponible | ventanas de 30 s (Whisper) | gsw, de | Apache-2.0 | safetensors (modelo original) |
| Whisper large-v3 (OpenAI) | 1550 M | ventanas de 30 s | multilingüe (incluye de, no gsw específico) | MIT | safetensors, ggml, etc. |

La comparación con Whisper large-v3 es relevante porque este último cubre alemán estándar pero no está ajustado al dialecto suizo-alemán, que es precisamente el punto fuerte del modelo de Flix-AI y de esta conversión. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (WER) ni evaluaciones formales; el rendimiento real en dialecto suizo-alemán es desconocido.
- Riesgo de alucinación y de errores de normalización al convertir dialecto a alemán estándar, especialmente en audio con ruido o solapamiento de hablantes.
- La cuantización Q5_0 introduce una pérdida de precisión respecto a los pesos originales en safetensors; no se documenta el impacto en la calidad de transcripción.
- El modelo solo cubre gsw y de; no es adecuado para otros idiomas ni para traducción más allá de ese par.
- La ventana de procesamiento de 30 segundos es propia de Whisper y requiere segmentación previa para audios largos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base `Flix-AI/flix-swissgerman-full` y de los datos de entrenamiento originales.
- El repo tiene cero descargas y cero likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan sesgos específicos, pero al derivar de Whisper puede heredar sesgos de sus datos de entrenamiento originales.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/TimoTM/gseit-swissgerman-ggml)
- [Modelo base Flix-AI/flix-swissgerman-full](https://huggingface.co/Flix-AI/flix-swissgerman-full)
- [Repositorio whisper.cpp](https://github.com/ggml-org/whisper.cpp)
