# Tohirju/sl-yttrium

## Resumen

Tohirju/sl-yttrium es un modelo publicado en Hugging Face por el usuario Tohirju bajo una licencia de tipo "other" y con acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de poder descargar los pesos. La etiqueta `whisper` en los metadatos y el volumen de parámetros (aproximadamente 1.543 millones) apuntan a un modelo de la familia Whisper de reconocimiento automático del habla, probablemente un ajuste fino o una variante derivada de Whisper large-v3 (1.550 millones de parámetros), si bien no se dispone de confirmación oficial en la información proporcionada.

El repositorio ocupa 6,2 GB en safetensors, un tamaño coherente con pesos en precisión FP16 de un modelo de ese orden de magnitud. El modelo acumula 4 descargas y 0 likes, lo que sugiere un uso muy limitado y una ausencia total de validación comunitaria. No se han publicado datos sobre el pipeline, los idiomas soportados, el conjunto de entrenamiento ni resultados de evaluación.

Por todo ello, esta ficha debe interpretarse como una descripción estructural del artefacto a partir de sus metadatos verificables, no como una evaluación de capacidades. Cualquier uso en producción requeriría una validación empírica previa por parte del equipo adoptante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `whisper` sugiere arquitectura encoder-decoder transformer de la familia Whisper; sin confirmación oficial) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se han publicado variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens procesados, la composición del corpus ni la existencia de fases de ajuste supervisado, RLHF o DPO. La única señal técnica es la etiqueta `whisper`, que en el ecosistema de Hugging Face identifica modelos de reconocimiento automático del habla derivados de la arquitectura Whisper de OpenAI: un encoder de audio basado en transformer que procesa espectrogramas log-Mel y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos.

El recuento de parámetros (1.543.490.560) coincide casi exactamente con el de Whisper large-v3 (1.550 millones), lo que refuerza la hipótesis de una variante de ese checkpoint, posiblemente con la capa de proyección final ajustada o con algún componente modificado. No obstante, se trata de una inferencia a partir de los metadatos y no de un dato confirmado. Tampoco consta información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Reconocimiento automático del habla (ASR): la etiqueta `whisper` indica que el modelo está orientado a transcribir audio a texto, si bien no se ha verificado su funcionamiento real.
- Procesamiento de audio de entrada: presumiblemente acepta espectrogramas log-Mel como los modelos Whisper, aunque no se detalla la frecuencia de muestreo ni la duración máxima admitida.
- Generación de texto condicionada a audio: propia de la arquitectura encoder-decoder de Whisper.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.
- No consta soporte de function calling, ni de transcripción con marcas de tiempo, ni de traducción de voz, aunque son capacidades habituales en la familia Whisper.

## Casos de uso

- Transcripción de reuniones y actas: si el modelo funciona como un Whisper estándar, podría convertir grabaciones de audio en texto para generar resúmenes posteriores; requiere validación previa con muestras representativas del dominio.
- Subtitulado automático de vídeo: generación de pistas de subtítulos a partir de la banda sonora, integrándose en un pipeline de postproducción; la idoneidad depende del rendimiento real en el idioma objetivo, que no se ha documentado.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo sonoro para permitir búsqueda por texto sobre el contenido hablado.
- Accesibilidad para personas con discapacidad auditiva: conversión de contenido hablado en texto en tiempo casi real, siempre que la latencia medida en pruebas propias sea aceptable.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones telefónicas para extraer métricas y patrones de calidad, con las cautelas habituales sobre datos personales.
- Prototipado e investigación en ASR: uso como punto de partida para experimentos académicos o comparativas de reconocimiento de voz, dado su tamaño contenido y su formato safetensors.
- Generación de datos de entrenamiento: transcripción de corpus de audio para construir datasets de texto alineado con voz, si la calidad medida lo permite.

En todos los casos, la ausencia de benchmarks y de documentación obliga a realizar una evaluación propia antes de comprometer recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 3-4 GB solo para los pesos (1.543 millones de parámetros a 2 bytes por parámetro, aproximadamente 3,1 GB), más el espacio para activaciones y buffers de audio, lo que sitúa el total práctico en 4-6 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6-2 GB para pesos, con un total práctico de 3-4 GB; no se distribuyen cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4); para lotes grandes o baja latencia, A100 o H100.
- GPU de consumo: sí, cabe en tarjetas consumer de gama media con 8 GB o más; en tarjetas con 6 GB podría requerir cuantización o procesamiento por fragmentos.
- Opciones de despliegue: al ser pesos safetensors compatibles con la librería Transformers, cabría servirlo con TGI, vLLM (si soporta la arquitectura concreta), o convertirlo a GGUF para llama.cpp/Ollama; no se ha verificado ninguna de estas rutas para este checkpoint.
- Latencia y throughput: no disponibles; dependerán del hardware, de la duración del audio y de la estrategia de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-yttrium | 1.543.490.560 | no disponible | other | Restringido (gated) | Sin benchmarks ni documentación; 4 descargas |
| OpenAI Whisper large-v3 | 1.550 millones | Ventana de audio de 30 s por segmento | MIT (código y pesos publicados por OpenAI) | Abierto | Referencia de la familia; benchmarks públicos en múltiples idiomas |
| Whisper large-v2 | 1.550 millones | Ventana de audio de 30 s por segmento | MIT | Abierto | Versión anterior, ampliamente validada |
| Whisper medium | 769 millones | Ventana de audio de 30 s por segmento | MIT | Abierto | Menor tamaño, menor precisión, menor coste de inferencia |

La comparación se basa en la hipótesis de que sl-yttrium deriva de Whisper large-v3 por coincidencia de parámetros; no se ha confirmado. Frente a los checkpoints oficiales de OpenAI, la diferencia principal es la licencia restrictiva y la ausencia de validación pública.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card con detalles de entrenamiento, idiomas, evaluación ni uso previsto, lo que impide conocer el alcance real del modelo.
- Licencia "other" con acceso restringido: es imprescindible revisar los términos exactos antes de cualquier uso comercial; la licencia no garantiza derechos de explotación y puede imponer condiciones adicionales.
- Riesgo de alucinación: en modelos ASR de la familia Whisper es conocido el fenómeno de transcripciones inventadas en segmentos con silencio, ruido o audio musical; sin evaluación específica, este riesgo debe asumirse.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en ningún otro idioma sin pruebas propias.
- Sesgos: no documentados; los modelos ASR heredan sesgos de acento, dialecto y género de sus datos de entrenamiento, que aquí se desconocen.
- Sin benchmarks: no hay evidencia pública de calidad, por lo que no es apto para producción sin una evaluación interna con datos representativos.
- Comunidad inexistente: 4 descargas y 0 likes implican ausencia de retroalimentación, informes de errores o correcciones.
- Fecha de creación futura en los metadatos (2026-08-05): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.
- Compatibilidad de despliegue no verificada: la integración con vLLM, TGI o llama.cpp no está confirmada para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/sl-yttrium
- Repositorio de Whisper de OpenAI (referencia de la familia): https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Pesos oficiales de Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Documentación de Transformers para Whisper: https://huggingface.co/docs/transformers/model_doc/whisper
