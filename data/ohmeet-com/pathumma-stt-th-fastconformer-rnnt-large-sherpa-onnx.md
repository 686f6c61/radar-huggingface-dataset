# ohmeet-com/pathumma-stt-th-fastconformer-rnnt-large-sherpa-onnx

## Resumen

Pathumma STT Fastconformer RNNT Large (TH) es un modelo de reconocimiento automático del habla (ASR) para tailandés desarrollado por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia), obra de Wayupuk Sommuang, Siwakorn Kaewwichai, Sakson Bunta y Pattara Tipaksorn. La ficha que nos ocupa no es el modelo original, sino la conversión a ONNX en precisión completa (fp32) publicada por OhMeet, una aplicación de captura de reuniones para macOS, para su uso con el reconocedor offline de sherpa-onnx.

El modelo resuelve el problema de la transcripción de voz en tailandés con una arquitectura FastConformer con decodificador RNN-T (transducer). El peso del encoder es de 456 MB en fp32, lo que da una idea del tamaño del modelo (del orden de cientos de millones de parámetros, aunque el número exacto no está disponible en la información proporcionada). El contexto de atención es completo (`att_context_size [-1, -1]`), por lo que funciona en modo offline, no en streaming nativo.

Su relevancia ahora es doble: por un lado, ofrece una vía práctica de desplegar ASR tailandés en producción sin depender de frameworks pesados de NeMo, gracias al formato ONNX y a sherpa-onnx; por otro, la conversión viene acompañada de una evaluación honesta en FLEURS Thai (9,11 % CER offline frente a 8,72 % del decode original de NeMo), lo que permite calibrar la pérdida de precisión que introduce la exportación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador RNN-T (transducer), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | atención de contexto completo (`att_context_size [-1, -1]`), reconocimiento offline; no se especifica duración máxima de audio |
| Tipos de cuantización | solo fp32 en este repositorio (sin cuantizar); el autor indica que no se aplicó poda ni cuantización |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`) + `tokens.txt` |
| Frecuencia de muestreo | 16 kHz mono float32 |
| Dimensión de features | 80 |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | nectec/Pathumma-stt-th-fastconformer-rnnt-large (commit `c9074ec12890932fe8bfe2e0380b52612201a596`) |

## Arquitectura y entrenamiento

La arquitectura es un transducer RNN-T con encoder FastConformer, una variante de Conformer con downsampling agresivo pensada para reducir el coste computacional en audio largo. El modelo se compone de tres grafos ONNX independientes: encoder (456.048.428 bytes), decoder o predictor (18.374.527 bytes) y joiner (8.209.571 bytes). El vocabulario se distribuye en `tokens.txt` (31.888 bytes). El encoder usa atención de contexto completo, lo que implica que el modelo procesa el audio entero de una vez y no soporta streaming incremental nativo dentro de sherpa-onnx.

Sobre el entrenamiento no hay información detallada en la documentación disponible: se desconoce el número de horas de audio, la composición del dataset y si hubo etapas de aumento de datos o ajuste fino. El autor de la conversión advierte que FLEURS, el conjunto usado para evaluar, puede formar parte de los datos de entrenamiento del modelo original, lo que invalidaría parcialmente la comparación como medida de generalización. La conversión en sí no retrenó, podó ni cuantizó pesos: solo cambió el formato desde el `.nemo` original (462.479.360 bytes, SHA-256 `da2a54dd...`) a ONNX fp32 mediante los scripts de exportación de transductores NeMo de sherpa-onnx v1.13.8, modificados únicamente para cargar el `.nemo`, exportar un RNN-T puro y escribir los metadatos del modelo.

## Capacidades

- Reconocimiento de voz en tailandés en modo offline (fichero completo o segmento cerrado).
- Decodificación greedy search con el reconocedor `OfflineRecognizer` de sherpa-onnx, tipo `nemo_transducer`.
- Entrada de audio a 16 kHz mono float32 con features de 80 dimensiones.
- Salida de texto plano con puntuación y espaciado según el vocabulario del modelo base.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada: en pruebas con habla tailandesa con palabras inglesas intercaladas, apenas transcribió los términos ingleses en alfabeto latino, por lo que el autor lo describe como adecuado para habla exclusivamente tailandesa.
- No soporta streaming nativo en sherpa-onnx; el autor simula streaming re-decodificando el tramo abierto de habla cada segundo, con un CER de 10,24 % en esa modalidad.

## Casos de uso

- Transcripción de reuniones en tailandés: la aplicación OhMeet ya lo usa como opción de transcripción "Thai Live and Refine"; el modelo procesa segmentos de audio de reunión y devuelve texto para actas, con la ventaja de que el despliegue ONNX evita dependencias de NeMo.
- Subtitulado de vídeo y pódcast en tailandés: al ser offline y de contexto completo, encaja en pipelines por lotes donde se transcribe el fichero entero y se generan subtítulos con marcas de tiempo por segmento.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones tailandesas para indexar y permitir búsqueda textual sobre el audio.
- Atención al cliente y análisis de llamadas: transcripción de grabaciones de call center en tailandés para control de calidad, extracción de motivos de llamada y cumplimiento normativo.
- Dictado y notas de voz: integración en aplicaciones de escritorio o móviles que conviertan notas de voz en tailandés a texto, aprovechando el tamaño contenido del modelo (0,5 GB) y su formato ONNX multiplataforma.
- Investigación en ASR de bajos recursos: servir de línea base reproducible para comparar exportaciones ONNX frente a NeMo, o para experimentar con cuantización y decodificación en sherpa-onnx sin reentrenar.
- Despliegue en entornos sin GPU: al ser fp32 y ONNX, puede ejecutarse en CPU con sherpa-onnx, útil para servidores modestos o aplicaciones de escritorio.

## Benchmarks y rendimiento

| Conjunto | Métrica | Este export (ONNX) | NeMo original | Diferencia |
|---|---|---|---|---|
| FLEURS Thai (60 ficheros) | CER offline | 9,11 % | 8,72 % | +0,38 pp (IC 95 % [−0,62, +1,66]) |
| FLEURS Thai (60 ficheros) | CER en modo streaming simulado (re-decode cada segundo) | 10,24 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje. El autor advierte que FLEURS puede estar presente en los datos de entrenamiento del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder fp32 ocupa unos 456 MB en disco, por lo que en GPU la huella sería del orden de 1-2 GB incluyendo activaciones y buffers, aunque no se ha medido.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre debería bastar; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente con unos pocos GB de VRAM, aunque no hay medición publicada.
- Opciones de despliegue: sherpa-onnx (reconocedor offline, `OfflineRecognizer.from_transducer`), con soporte para CPU y GPU según la build de sherpa-onnx; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo reporta el CER en modo streaming simulado, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | CER FLEURS Thai |
|---|---|---|---|---|---|
| Este export (OhMeet) | FastConformer + RNN-T, ONNX fp32 | th | ONNX (sherpa-onnx) | CC BY 4.0 | 9,11 % |
| nectec/Pathumma-stt-th-fastconformer-rnnt-large | FastConformer + RNN-T, NeMo | th | .nemo | CC BY 4.0 | 8,72 % |
| Otros ASR tailandeses (p. ej. Whisper large-v3, wav2vec2-th) | Transformer / CTC | th, multilingüe | safetensors, GGUF, ONNX | variable (MIT, Apache 2.0, CC BY 4.0) | no disponible en la información proporcionada |

La comparación directa más fiable es con el modelo base de NECTEC, del que este export es una conversión de formato: la diferencia de 0,38 pp de CER es pequeña y el intervalo de confianza incluye el cero, lo que sugiere que la pérdida por la exportación es marginal en este conjunto. Frente a alternativas multilingües como Whisper no hay datos de CER tailandés en la información disponible, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo tailandés: en habla con code-switching inglés-tailandés, el modelo apenas transcribe las palabras inglesas en alfabeto latino; el autor no probó code-switching real con acento.
- El CER de 9,11 % se midió en FLEURS, que puede formar parte del entrenamiento del modelo original, por lo que la cifra real en dominios nuevos podría ser peor.
- El modo streaming es simulado (re-decodificación cada segundo) y degrada el CER a 10,24 %; no hay streaming nativo.
- Riesgo de alucinación y errores en nombres propios, siglas y términos técnicos, como en cualquier ASR; no se documentan sesgos específicos.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar el modelo original de NECTEC y conservar el aviso de licencia. NECTEC no respalda esta conversión ni a OhMeet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- No hay información sobre el número de parámetros, datos de entrenamiento ni latencia, lo que dificulta estimar costes de despliegue con precisión.
- La conversión solo existe en fp32; no se ofrece una versión cuantizada (int8) en este repositorio, lo que limita la optimización en CPU.

## Enlaces

- Repositorio Hugging Face de este export: https://huggingface.co/ohmeet-com/pathumma-stt-th-fastconformer-rnnt-large-sherpa-onnx
- Modelo base de NECTEC: https://huggingface.co/nectec/Pathumma-stt-th-fastconformer-rnnt-large
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Script de exportación incluido en el repo: `export/export_onnx.py` (dentro del repositorio de Hugging Face)
- Cita del modelo original (BibTeX): incluida en la model card del repositorio de Hugging Face
