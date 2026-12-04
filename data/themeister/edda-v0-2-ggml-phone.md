# themeister/edda-v0.2-ggml-phone

## Resumen

Edda v0.2 GGML phone es una conversión al formato GGML de whisper.cpp del modelo Edda v0.2, un ajuste fino en danés de Whisper large-v3-turbo desarrollado por Danish Foundation Models. Este repositorio, publicado por el usuario themeister, no contiene pesos entrenados desde cero, sino únicamente los ficheros convertidos y cuantizados para su ejecución en dispositivos móviles, con el objetivo declarado de habilitar reconocimiento automático del habla en danés directamente en teléfonos.

El modelo resuelve el problema de desplegar ASR de calidad en danés sobre hardware limitado: parte de un modelo grande de Whisper y lo comprime a dos variantes cuantizadas, q4_K (unos 474 MB) y q8_0 (unos 874 MB), manteniendo una tasa de error de palabra cercana a la de la cuantización q5_0 de referencia. La licencia Apache 2.0 del modelo original se conserva.

La relevancia actual reside en la combinación de un modelo específico de idioma (danés, con cobertura de dialectos) y un formato de inferencia ligero compatible con whisper.cpp, lo que permite ejecución local sin GPU dedicada y sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, ajustado en danés) |
| Parametros totales | no disponible (deriva de Whisper large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la información) |
| Tipos de cuantizacion | q4_K y q8_0 (GGML); se menciona q5_0 como referencia comparativa |
| Idiomas soportados | danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML binario para whisper.cpp (`edda-v0.2-own-q4_k.bin`, `edda-v0.2-own-q8_0.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es Edda v0.2 de Danish Foundation Models, descrito en la model card como un ajuste fino en danés de Whisper large-v3-turbo. Whisper es una arquitectura transformer encoder-decoder entrenada para transcripción y traducción de voz; el ajuste fino en danés especializa el modelo en ese idioma. No se proporcionan en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este repositorio es puramente de despliegue: la conversión se realizó con `convert-h5-to-ggml.py` (f16) y la cuantización con `whisper-quantize` en las variantes q4_k y q8_0 usando whisper.cpp 1.9.5. En ARM, ggml reorganiza q4_K y q8_0 en kernels rápidos que solo requieren DOTPROD, sin necesidad de i8mm. La variante q4_K ocupa aproximadamente la mitad que q8_0 y está pensada para teléfonos más antiguos, mientras que q8_0 es la más precisa de las dos.

## Capacidades

- Reconocimiento automático del habla en danés (transcripción de audio a texto).
- Manejo de múltiples dialectos del danés: el conjunto de evaluación CoRal v3 incluye 17 dialectos.
- Ejecución en dispositivo (on-device) mediante whisper.cpp, sin dependencia de servicios en la nube.
- Funcionamiento con micrófono de teléfono: se reportan evaluaciones con audio capturado por micrófono de móvil.
- Dos niveles de cuantización para adaptarse a distintos presupuestos de memoria y cómputo.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de voz a texto en aplicaciones móviles danesas: el modelo q4_K (unos 474 MB más 230 MB de buffers) cabe en teléfonos con memoria limitada y permite dictado o notas de voz sin conexión.
- Subtitulado local de reuniones o entrevistas en danés: la variante q8_0 ofrece la mayor precisión de las dos y puede ejecutarse en portátiles o dispositivos con más memoria.
- Asistentes de voz embebidos: al ejecutarse con whisper.cpp sobre CPU, se integra en pipelines de reconocimiento de comandos en danés sin GPU.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con dificultades auditivas, aprovechando el soporte de dialectos evaluado en CoRal.
- Procesamiento por lotes de archivos de audio en danés en servidores modestos: whisper.cpp permite desplegar la inferencia en CPU, reduciendo costes frente a GPU.
- Investigación en ASR de bajos recursos para lenguas nórdicas: sirve como base cuantizada reproducible para comparar q4_K frente a q8_0 y q5_0 en condiciones controladas.

## Benchmarks y rendimiento

Tasa de error de palabra (WER), texto en minúsculas y sin puntuación, medido con whisper.cpp sobre los mismos clips para cada formato:

| Formato | 50 clips de test CoRal v3 (17 dialectos) | 25 frases, un hablante (micrófono de teléfono) |
|---|---|---|
| q5_0 | 12,0 % | 7,4 % |
| q8_0 (este repo) | 12,4 % | 7,7 % |
| q4_K (este repo) | 12,6 % | 7,7 % |

Comparación emparejada frente a q5_0 en los clips de CoRal: +0,5 puntos de WER en CPU (IC 95 % −0,5 a +1,5) y +0,6 en GPU (−0,4 a +1,6). Ningún clip empeora más de 10 puntos salvo una conversación de dialecto difícil. El autor advierte que los conjuntos de test son pequeños y que diferencias inferiores a ~1,5 puntos deben tratarse como ruido.

## Requisitos de hardware

- Memoria al cargar en whisper.cpp: q4_K ≈ 473 MB de modelo + ~230 MB de buffers; q8_0 ≈ 874 MB de modelo + ~230 MB de buffers.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y a ejecución en dispositivo.
- Cabe en GPU de consumo y en teléfonos: q4_K está pensado para teléfonos más antiguos; q8_0 para dispositivos con más memoria.
- Opciones de despliegue: whisper.cpp (versión 1.9.5 verificada para q4_K); no se mencionan vLLM, TGI, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada. Se documenta que en ARM los kernels usan DOTPROD sin requerir i8mm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (CoRal v3) | Licencia | Formato |
|---|---|---|---|---|---|
| Edda v0.2 q4_K (este repo) | no disponible | no disponible | 12,6 % | Apache 2.0 | GGML |
| Edda v0.2 q8_0 (este repo) | no disponible | no disponible | 12,4 % | Apache 2.0 | GGML |
| Edda v0.2 q5_0 (referencia del autor) | no disponible | no disponible | 12,0 % | Apache 2.0 | GGML |
| Whisper large-v3-turbo (base) | no disponible | no disponible | no disponible | no disponible | safetensors/binario |

No se dispone en la información proporcionada de resultados de otros modelos ASR en danés para una comparación más amplia.

## Limitaciones y advertencias

- Solo soporta danés; no se documenta multilingüismo.
- Los conjuntos de evaluación son pequeños (50 clips y 25 frases); diferencias por debajo de ~1,5 puntos de WER no son significativas.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente con audio ruidoso o silencios largos; no se documenta mitigación específica.
- Sesgos dialectales: se evalúan 17 dialectos, pero un clip de conversación de dialecto difícil empeora más de 10 puntos frente a q5_0.
- Licencia Apache 2.0 permite uso comercial, pero el crédito del modelo corresponde a Danish Foundation Models; este repositorio solo aloja los ficheros convertidos.
- El formato GGML está ligado a whisper.cpp; no es directamente compatible con frameworks de inferencia basados en safetensors.
- No hay datos publicados sobre latencia, throughput ni consumo energético en dispositivos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/themeister/edda-v0.2-ggml-phone
- Modelo base: https://huggingface.co/danish-foundation-models/edda-v0.2
- whisper.cpp: no disponible en la información proporcionada (se cita la versión 1.9.5)
- Paper o blog de Edda v0.2: no disponible en la información proporcionada
- Conjunto de evaluación CoRal v3: no disponible en la información proporcionada
