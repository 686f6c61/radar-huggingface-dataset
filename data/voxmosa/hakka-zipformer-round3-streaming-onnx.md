# voxmosa/hakka-zipformer-round3-streaming-onnx

## Resumen

voxmosa/hakka-zipformer-round3-streaming-onnx es un modelo de reconocimiento automatico del habla (ASR) en formato ONNX, disenado especificamente para la variante taiwanesa del hakka (codigo de idioma `hak`). Lo desarrolla el usuario voxmosa bajo la etiqueta de proyecto "formospeech", y se distribuye con licencia Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. Su enfoque es el streaming causal: esta pensado para transcripcion en tiempo real, no solo por lotes.

Tecnicamente se apoya en una arquitectura Zipformer2 (la evolucion del encoder Zipformer usado en los sistemas de ASR de ultima generacion) combinada con una cabeza de decodificacion RNNT modificada (modified-RNNT). El modelo se exporta a ONNX en cuantizacion int8 y esta preparado para ejecutarse con sherpa-onnx, el runtime de inferencia de k2-fsa orientado a despliegue en produccion y en dispositivos de borde. El repositorio ocupa aproximadamente 0,4 GB, lo que es coherente con un modelo compacto de streaming.

La relevancia de esta ficha es acotada pero clara: el hakka taiwanes es un idioma de bajos recursos con muy pocos modelos ASR publicos, y menos aun en formato streaming y ONNX listo para produccion. Este modelo cubre ese hueco para desarrolladores que necesiten transcripcion en vivo de habla hakka en aplicaciones de subtitulado, asistentes de voz o archivado de audio, sin depender de infraestructura de GPU pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (encoder) + modified-RNNT (decodificador), streaming causal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por tramas de audio) |
| Tipos de cuantizacion | int8 (exportacion ONNX cuantizada) |
| Idiomas soportados | hak (hakka taiwanes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |
| Runtime de inferencia | sherpa-onnx |
| Tamano del repositorio | ~0,4 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo sigue el esquema de los sistemas ASR de k2-fsa/icefall: un encoder Zipformer2 de tipo streaming causal, es decir, con atención y convoluciones disenadas para no mirar al futuro, lo que permite emitir transcripciones parciales con baja latencia. Sobre el encoder se monta una cabeza RNNT modificada (modified-RNNT), una variante que simplifica el predictor y el joiner respecto al RNNT estandar para reducir coste computacional manteniendo la calidad de decodificacion. El resultado se exporta a ONNX en precision int8 para despliegue eficiente en CPU y dispositivos de borde mediante sherpa-onnx.

No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, la composicion del corpus hakka utilizado, ni sobre si se aplicaron etapas de aumento de datos, destilacion o ajuste fino adicional. La etiqueta "round3" sugiere que se trata de la tercera iteracion de un pipeline de entrenamiento iterativo del mismo autor, pero no se documenta en la informacion proporcionada el contenido concreto de esa ronda. Tampoco hay datos sobre tecnicas de regularizacion, decodificacion especulativa ni innovaciones adicionales mas alla del propio diseno streaming del Zipformer2.

## Capacidades

- Reconocimiento automatico del habla en hakka taiwanes (`hak`), en modo streaming causal.
- Transcripcion en tiempo real con emision incremental de hipotesis parciales.
- Ejecucion en ONNX int8, optimizada para CPU y despliegue en sherpa-onnx.
- Adecuado para integracion en pipelines de audio de baja latencia.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte multilingue: el modelo esta especializado exclusivamente en hakka.
- No se documentan capacidades de vision, audio mas alla de ASR, ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado en vivo de retransmisiones o reuniones en hakka: el caracter streaming del encoder Zipformer2 permite emitir texto parcial mientras se habla, lo que encaja en herramientas de subtitulado en tiempo real con latencia acotada.
- Transcripcion de archivos de audio historicos o de archivo en hakka: el modelo puede procesarse por lotes usando el mismo runtime sherpa-onnx, facilitando la digitalizacion y busqueda de contenido en una lengua de bajos recursos.
- Asistentes de voz para hablantes de hakka: al ser un modelo compacto en ONNX int8, puede desplegarse en dispositivos de borde o en servidores modestos para reconocer comandos y dictado en esta lengua.
- Investigacion linguistica y preservacion del hakka: permite generar corpus transcritos de forma automatica para estudios foneticos, lexicos o de variacion dialectal, un ambito donde escasean herramientas ASR especificas.
- Integracion en aplicaciones de accesibilidad: transcripcion en vivo para personas con dificultades auditivas en entornos donde se habla hakka, aprovechando la baja huella del modelo int8.
- Automatizacion de actas y notas en entornos comunitarios o institucionales taiwaneses: el modelo puede alimentar pipelines de resumen posteriores, siempre que se acepte el acceso restringido del repositorio y se valide la calidad en el dominio concreto.
- Prototipado rapido con sherpa-onnx: al estar ya exportado a ONNX int8 y ser compatible con sherpa-onnx, sirve como base para experimentar con ASR streaming en hakka sin necesidad de reentrenar ni convertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser un modelo ONNX int8 de ~0,4 GB de repositorio, la huella en memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; una RTX 3060 o superior es mas que suficiente para inferencia en streaming. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU moderna de consumo (RTX 20xx en adelante) e incluso en CPU.
- Opciones de despliegue: sherpa-onnx es el runtime previsto; tambien puede usarse ONNX Runtime directamente si se respeta el grafo exportado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno causal streaming sugiere latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| voxmosa/hakka-zipformer-round3-streaming-onnx | hak (hakka taiwanes) | Zipformer2 + modified-RNNT, streaming | ONNX int8 | Apache 2.0 | Restringido (gated) |
| Modelos ASR genericos multilingues (p. ej. Whisper) | Multiples, hak no garantizado | Transformer encoder-decoder | Diversos (incl. ONNX) | Variable | Abierto |
| Otros modelos k2-fsa/icefall para lenguas de bajos recursos | Segun receta | Zipformer / Conformer | ONNX / PyTorch | Apache 2.0 tipicamente | Abierto |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la informacion proporcionada, por lo que la comparacion se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Cobertura limitada a hakka taiwanes: no es un modelo multilingue y su uso fuera de esa lengua producira transcripciones incorrectas.
- Sin benchmarks publicados: no hay cifras de WER ni de latencia verificables en la informacion disponible, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinacion y errores en audio ruidoso: como todo ASR, puede generar hipotesis erroneas o repetir segmentos en condiciones acusticas adversas; conviene validar en el dominio de despliegue.
- Sesgos potenciales derivados del corpus de entrenamiento: al no documentarse la composicion de los datos, no puede evaluarse el sesgo por acento, genero o registro.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse que las condiciones de acceso del repositorio no impongan restricciones adicionales.
- Formato ONNX int8: la cuantizacion puede degradar ligeramente la precision frente a pesos en punto flotante; no se documenta una version no cuantizada.
- Sin soporte documentado de tool calling, agentes ni otras capacidades mas alla de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxmosa/hakka-zipformer-round3-streaming-onnx
- sherpa-onnx (runtime): https://github.com/k2-fsa/sherpa-onnx
- icefall (framework de entrenamiento ASR de k2-fsa): https://github.com/k2-fsa/icefall
- k2 (libreria de autómatas y perdidas): https://github.com/k2-fsa/k2
