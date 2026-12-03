# zaltahir/qwen3-asr-0.6b-urdu

## Resumen

Qwen3-ASR-0.6B Urdu es un ajuste fino completo del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario zaltahir. Resuelve un problema concreto: el modelo base, ante audio en urdu, transcribe por defecto en escritura hindi y comete aproximadamente la mitad de las palabras con error incluso cuando se le indica el idioma. Este ajuste reduce ese error a la mitad y añade la capacidad de transcribir en escritura urdu o en roman urdu (urdu escrito con letras latinas, la forma en que la mayoría de los paquistaníes escribe en teclados y mensajería).

El modelo tiene 782 millones de parámetros (0,6B de decoder más el encoder de audio) y se distribuye en safetensors y en formato GGUF cuantizado para llama.cpp. Su ventana de contexto y arquitectura interna no están detalladas en la model card; lo relevante es que está diseñado para ejecutarse en CPU de portátil, sin GPU, con un decodificador de 639 MB en q8_0 y 397 MB en q4_k_m, más un encoder de audio f16 de 379 MB.

Es relevante ahora porque demuestra que un ajuste fino de bajo coste (2,2 horas en una única RTX 5060 Ti de 16 GB) sobre un modelo ASR pequeño puede llevar una tarea de un idioma con poca cobertura a un error de palabra del 24,6% en Common Voice y 26,1% en FLEURS, cifras utilizables en producción para un idioma históricamente mal servido por los modelos multilingües genéricos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR basada en Qwen3-ASR (encoder de audio + decoder tipo transformer), no disponible el detalle interno |
| Parámetros totales | 782.426.112 (dato real de safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF q8_0 y q4_k_m (decoder); encoder de audio en f16 |
| Idiomas soportados | Urdu (escritura urdu y roman urdu); degradación severa en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del checkpoint Qwen3-ASR-0.6B, que combina un encoder de audio con un decoder de lenguaje. No se especifican en la model card detalles sobre el número de capas, atención o mecanismo de fusión multimodal; la información disponible se limita a la receta de entrenamiento y al comportamiento observado.

Los datos de entrenamiento son Mozilla Common Voice Urdu (33.046 clips) y FLEURS Urdu train (2.103 clips), un total de 43,5 horas de audio. Cada clip se usa dos veces: una con su transcripción en urdu y otra con una transcripción en roman urdu generada por un romanizador propio (zaltahir/qwen3.5-0.8b-urdu-romanizer), lo que da 70.293 ejemplos. El ajuste se hizo con el script oficial de SFT de Qwen3-ASR, 2 épocas, learning rate 2e-5, batch efectivo 64 y precisión bf16, conservando el checkpoint con menor pérdida de validación (actualización 1.800 de 2.198). El entrenamiento completo consumió unas 2,2 horas en una NVIDIA RTX 5060 Ti de 16 GB. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre transcripciones.

La innovación principal no es arquitectónica sino de datos y de control por etiqueta de idioma: el modelo acepta las etiquetas "Urdu" y "Roman urdu" para seleccionar el sistema de escritura de salida, algo que el modelo base no ofrecía para urdu.

## Capacidades

- Transcripción de voz a texto en urdu, con salida en escritura urdu (nastaliq) o en roman urdu según la etiqueta de idioma indicada.
- Selección explícita de sistema de escritura mediante las etiquetas de idioma "Urdu" y "Roman urdu"; el modelo no elige de forma fiable entre ambas por sí solo.
- Reconocimiento de habla leída y conversacional dentro de los dominios cubiertos por Common Voice y FLEURS.
- Ejecución offline en CPU mediante llama.cpp, sin dependencia de servicios en la nube.
- Integración con la librería Python qwen-asr para inferencia en GPU o CPU con dtype bfloat16.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá de la transcripción ni razonamiento multi-paso; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y notas de voz en urdu: el modelo convierte audio de voz a texto en escritura urdu con un error de palabra del 24,6% en Common Voice, suficiente para generar actas revisables por un humano en entornos de oficina paquistaníes.
- Subtitulado de vídeo y pódcast en urdu: al ejecutarse en CPU con llama.cpp y un decoder de 639 MB en q8_0, se puede desplegar en un servidor modesto para generar subtítulos por lotes sin GPU.
- Mensajería y chat con entrada por voz en roman urdu: la salida en roman urdu (31,2% WER en Common Voice) encaja con la forma en que los usuarios escriben en aplicaciones de mensajería, lo que permite dictado en apps de chat sin teclado urdu.
- Digitalización de archivos orales y entrevistas: 43,5 horas de entrenamiento sobre habla leída de Common Voice y FLEURS lo hacen adecuado para transcribir grabaciones de calidad media en un solo paso, con revisión posterior.
- Asistentes de voz locales y sin conexión: el paquete GGUF con encoder f16 de 379 MB y decoder q4_k_m de 397 MB permite empaquetar el modelo en un portátil o dispositivo edge para dictado offline en urdu.
- Investigación lingüística y corpus: la doble salida (urdu y roman urdu) facilita crear corpus paralelos y estudiar variación ortográfica del roman urdu, que carece de spelling fijo.
- Preprocesado de atención al cliente: transcripción de llamadas en urdu para su clasificación y enrutamiento posteriores, con la advertencia de que el habla ruidosa o rápida degrada la calidad.

## Benchmarks y rendimiento

Resultados de la model card sobre test no vistos en entrenamiento, tras eliminar puntuación. Common Voice test: 5.071 clips de hablantes no vistos. FLEURS test: 299 clips. Métricas WER / CER (menor es mejor).

| Modelo | Common Voice | FLEURS |
|---|---|---|
| Qwen3-ASR-0.6B, idioma automático (escribe hindi) | 100,8% / 84,3% | 100,6% / 86,3% |
| Qwen3-ASR-0.6B, indicando urdu | 51,3% / 27,0% | 58,6% / 38,6% |
| Este modelo, escritura urdu | 24,6% / 9,4% | 26,1% / 10,6% |
| Este modelo, roman urdu | 31,2% / 12,3% | 35,5% / 14,0% |

Cuantizado en GGUF con llama.cpp, test FLEURS en CPU, mismo encoder f16 de 379 MB:

| Fichero | Tamaño decoder | Urdu | Roman urdu |
|---|---|---|---|
| q8_0 | 639 MB | 25,8% / 10,4% | 35,1% / 13,9% |
| q4_k_m | 397 MB | 29,6% / 12,8% | 38,3% / 15,3% |

Degradación en otros idiomas (FLEURS, WER / CER), base frente a este modelo:

| Idioma | Base | Este modelo |
|---|---|---|
| Inglés, indicando inglés | 4,9% / 2,3% | 8,0% / 3,4% |
| Hindi, indicando hindi | 19,3% / 8,8% | 62,5% / 46,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en bf16 ocupa aproximadamente 1,6 GB de pesos (782 M de parámetros), más overhead de activaciones y audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve; el autor entrenó en una RTX 5060 Ti de 16 GB, pero la inferencia no requiere esa capacidad. Para producción con concurrencia, A100 o H100 son innecesarias para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, y también en CPU.
- Despliegue: llama.cpp con `llama-server` y el fichero GGUF más el `mmproj` f16; librería Python qwen-asr con `device_map="cuda:0"` o CPU; no se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que el benchmark GGUF se ejecutó en CPU y que el entrenamiento completo tardó 2,2 horas en una RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zaltahir/qwen3-asr-0.6b-urdu | 782 M | no disponible | Urdu (urdu y roman urdu) | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | no disponible | Multilingüe | Apache 2.0 | safetensors |
| Whisper large-v3 | 1.550 M | 30 s de audio por ventana | Multilingüe (incluye urdu) | MIT | safetensors, GGUF, otros |

Frente al modelo base, este ajuste reduce el WER en urdu de 51,3% a 24,6% en Common Voice y de 58,6% a 26,1% en FLEURS, y añade roman urdu, a costa de degradar otros idiomas (hindi pasa de 19,3% a 62,5% WER). Frente a Whisper large-v3, este modelo es menos de la mitad de tamaño y está especializado en un solo idioma, lo que permite ejecución en CPU; no se dispone de cifras comparativas de Whisper en urdu en la información proporcionada, por lo que la comparación de rendimiento entre ambos no está disponible.

## Limitaciones y advertencias

- Es obligatorio indicar el idioma: el modelo fue entrenado solo con etiquetas de urdu y tiende a etiquetar casi cualquier habla como urdu cuando se deja la detección automática.
- Olvido catastrófico en otros idiomas: el hindi es el más afectado (WER del 62,5% frente al 19,3% del base) y aproximadamente la mitad de las salidas en hindi salen en escritura urdu. El inglés también empeora (8,0% frente a 4,9%).
- El roman urdu no tiene ortografía fija, por lo que las métricas de WER y CER sobre esa salida sobreestiman los errores reales; la referencia se generó con un romanizador propio, no con transcripción humana.
- Los préstamos del inglés y los nombres propios se escriben mal con frecuencia, especialmente en roman urdu.
- El entrenamiento está dominado por habla leída (Common Voice y FLEURS); el habla ruidosa, rápida o conversacional será más difícil y no se han publicado métricas para esos dominios.
- Riesgo de alucinación y de errores de segmentación inherente a los modelos ASR pequeños; se recomienda revisión humana en usos críticos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (Common Voice y FLEURS) para la redistribución de datos derivados.
- No se documentan sesgos demográficos ni de acento; la cobertura de hablantes y micrófonos de los datasets de entrenamiento limita la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/qwen3-asr-0.6b-urdu
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Romanizador usado para generar las referencias: https://huggingface.co/zaltahir/qwen3.5-0.8b-urdu-romanizer
- Repositorio con código, scripts de entrenamiento y write-up: https://github.com/ozalt/urdu-asr
- Kit para portátil (benchmark y demo de navegador con micrófono): https://github.com/ozalt/urdu-asr/tree/main/Deliverables/laptop
- Dataset Common Voice: https://huggingface.co/datasets/google/fleurs (referenciado en la model card como google/fleurs)
- Dataset de transcripciones en roman urdu: https://huggingface.co/datasets/zaltahir/urdu-speech-transcripts-roman
