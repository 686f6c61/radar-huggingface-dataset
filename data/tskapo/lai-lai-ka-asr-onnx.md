# tskapo/lai-lai-ka-asr-onnx

## Resumen

lai-lai-ka-asr-onnx es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) lukab/ka-fastconformer, especializado en georgiano. Lo publica el desarrollador tskapo como componente de dictado en dispositivo para su aplicación de mensajería Lai-Lai. El modelo base es un FastConformer de 115 millones de parámetros, afinado a partir del checkpoint oficial de NVIDIA `stt_ka_fastconformer_hybrid_large_pc`, y esta exportación aplica cuantización int8 al encoder manteniendo el decoder-joint en precisión original, dentro de una arquitectura transducer RNNT.

La relevancia de esta ficha es doble: por un lado, cubre una lengua de bajos recursos como el georgiano, para la que existen pocos modelos ASR abiertos; por otro, demuestra una ruta de despliegue práctico en dispositivo mediante ONNX cuantizado, con un impacto medido en calidad muy contenido (WER 0,120 frente a 0,115 del original en el test de FLEURS georgiano con 40 clips).

El repositorio ocupa 0,2 GB e incluye el encoder cuantizado, el decoder-joint y un fichero de frontend con el banco de filtros mel, la ventana y el vocabulario. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (RNNT), encoder + decoder-joint |
| Parametros totales | 115 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por inferencia no especificada) |
| Tipos de cuantizacion | int8 en encoder; decoder-joint sin cuantizar |
| Idiomas soportados | georgiano (ka) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-ka-rnnt.int8.onnx`, `decoder_joint-ka-rnnt.onnx`) + `ka-frontend.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante de Conformer con subsampling agresivo pensada para reducir el coste computacional en audio largo, combinada con un decoder transducer RNNT. El checkpoint original de NVIDIA es de tipo híbrido large pc, y lukab/ka-fastconformer lo afina para georgiano con 115 M de parámetros. La exportación de tskapo conserva esa topología y solo modifica la representación de los pesos: cuantiza el encoder a int8 y deja el decoder-joint en su precisión original, lo que suele ser un compromiso habitual para preservar la estabilidad del joint en decodificación.

El frontend acústico está documentado en `ka-frontend.json`: audio mono a 16 kHz, 80 bins mel, n_fft 512, ventana de 400 muestras, hop de 160, preénfasis 0,97 y normalización por características. El identificador de blank es 1024. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un modelo ASR, estos mecanismos no son habituales.

## Capacidades

- Reconocimiento automático del habla en georgiano a partir de audio mono de 16 kHz.
- Decodificación transducer RNNT con vocabulario propio incluido en el frontend.
- Inferencia en dispositivo mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Cuantización int8 del encoder para reducir huella de memoria y latencia.
- Integración en aplicaciones de dictado y mensajería (caso de uso original: Lai-Lai).
- No se documentan capacidades de traducción, diarización, puntuación automática ni marcas de tiempo.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Dictado en la aplicación Lai-Lai: el modelo convierte voz a texto en georgiano directamente en el dispositivo, sin enviar audio a servidores, lo que reduce latencia y preserva la privacidad del usuario.
- Transcripción de notas de voz en apps de mensajería: al ser un modelo de 115 M en ONNX int8, puede ejecutarse en segundo plano en móviles y transcribir mensajes cortos con un consumo de recursos contenido.
- Subtitulado local de reuniones o clases en georgiano: se puede segmentar el audio en ventanas y ejecutar el encoder sobre cada una, acumulando las hipótesis del decoder RNNT.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones presenciales en georgiano en un portátil o dispositivo embebido.
- Investigación en ASR de bajos recursos: sirve como línea base cuantizada para comparar técnicas de compresión y evaluar la degradación de WER en georgiano.
- Despliegue en entornos sin conectividad: al no requerir red, es adecuado para terminales de campo, kioscos o dispositivos industriales que operan con vocabulario georgiano.
- Prototipado rápido con ONNX Runtime: el par encoder/decoder-joint y el JSON de frontend permiten montar un pipeline ASR completo en Python o C++ sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

| Benchmark | Modelo | WER |
|---|---|---|
| FLEURS georgiano (40 clips) | lai-lai-ka-asr-onnx (int8) | 0,120 |
| FLEURS georgiano (40 clips) | lukab/ka-fastconformer (original) | 0,115 |

No se han publicado otros resultados de benchmarks en la información disponible. La muestra de evaluación es pequeña (40 clips), por lo que la diferencia de 0,005 en WER debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 115 M de parámetros en int8, el encoder ocupa del orden de decenas de MB, y el conjunto cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de memoria libre es suficiente, incluidas GTX 1650, RTX 3050 o superiores.
- Cabe en GPU consumer: sí, y también en CPU, que es el objetivo declarado (on-device).
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR transducer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS ka | Licencia | Formato |
|---|---|---|---|---|---|
| lai-lai-ka-asr-onnx | 115 M | no disponible | 0,120 | CC-BY-4.0 | ONNX int8 |
| lukab/ka-fastconformer | 115 M | no disponible | 0,115 | no disponible en esta ficha | no disponible |
| NVIDIA stt_ka_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible | no disponible en esta ficha | NeMo |

No se dispone de datos de otros modelos ASR abiertos para georgiano en la información proporcionada; la comparativa se limita al modelo base y al checkpoint de NVIDIA del que deriva.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenarse sobre corpus de habla georgiana, puede rendir peor con acentos regionales, habla infantil o audio con ruido.
- Alucinación: en ASR se manifiesta como sustituciones o inserciones de palabras; la cuantización int8 puede incrementar ligeramente estos errores frente al modelo original.
- Contexto e idioma: solo georgiano; no se documenta multilingüismo ni cambio de idioma.
- Evaluación limitada: el WER reportado procede de solo 40 clips de FLEURS, insuficiente para extrapolar a producción.
- Licencia: CC-BY-4.0 permite uso comercial, pero exige atribución a los autores originales (lukab y, por derivación, NVIDIA); conviene revisar los términos del checkpoint base.
- Formato: al ser ONNX, requiere un runtime compatible; no hay pesos safetensors ni GGUF en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tskapo/lai-lai-ka-asr-onnx
- Modelo base: https://huggingface.co/lukab/ka-fastconformer
- Repositorio de la aplicación Lai-Lai: https://github.com/tskapo/lai-lai
- Checkpoint de NVIDIA de referencia: `stt_ka_fastconformer_hybrid_large_pc` (no se proporciona URL directa en la información disponible)
