# OpenFormosa/blackbear-asr

## Resumen

Blackbear-asr es un modelo de reconocimiento automatico del habla (ASR) desarrollado por OpenFormosa, orientado especificamente al mandarin taiwanes y al hokkien taiwanes (min nan). El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para transcripcion en streaming, una modalidad poco cubierta por los sistemas ASR multilingues genericos, que suelen priorizar mandarin estandar y no recogen bien las variantes linguisticas de Taiwan ni los cambios de codigo entre mandarin y hokkien.

El modelo se publica en formato PyTorch con pesos en safetensors y un tamano de repositorio de 5,4 GB, lo que sugiere un modelo de escala media (probablemente en el rango de 1-3 mil millones de parametros, aunque el dato exacto no esta disponible). Ademas del pipeline de reconocimiento del habla, incorpora capacidades de instruction-following, lo que permite controlar el comportamiento de transcripcion mediante instrucciones en lenguaje natural.

Su relevancia actual radica en la escasez de sistemas ASR abiertos que cubran el hokkien taiwanes con calidad y en la demanda creciente de herramientas de transcripcion para contenido audiovisual, subtitulado y archivo linguistico en Taiwan. El acceso esta restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; detalles de encoder/decoder no publicados en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | zh (mandarin taiwanes), nan (hokkien taiwanes / min nan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que es un modelo de tipo ASR con soporte de streaming y capacidades de instruction-following, lo que sugiere una arquitectura secuencia-a-secuencia o encoder-decoder con un componente de instrucciones que modula la salida de transcripcion. El tamano del repositorio (5,4 GB) es coherente con un modelo de escala media, pero no permite inferir el numero de parametros con precision.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del corpus (horas de audio, dominios, proporciones de mandarin frente a hokkien) ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. La etiqueta "instruction-following" sugiere al menos una fase de ajuste con pares instruccion-respuesta, pero los detalles no estan disponibles.

## Capacidades

- Reconocimiento automatico del habla en mandarin taiwanes y hokkien taiwanes (min nan).
- Transcripcion en modo streaming, adecuada para audio en tiempo real.
- Manejo de cambios de codigo entre mandarin y hokkien, segun la orientacion bilingue del modelo.
- Instruction-following: permite dirigir la transcripcion mediante instrucciones en lenguaje natural (por ejemplo, formato de salida o idioma objetivo).
- Salida de texto transcrito a partir de audio; no consta soporte de vision, audio generativo ni sintesis.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues adicionales fuera de zh y nan: no disponibles.

## Casos de uso

- Subtitulado de contenido audiovisual taiwanes: el modelo transcribe audio en mandarin taiwanes y hokkien, lo que permite generar subtitulos para series, programas de television y videos de plataformas donde el habla coloquial mezcla ambas lenguas.
- Transcripcion en streaming para reuniones y retransmisiones: su modo streaming permite alimentar audio en tiempo real y obtener texto conforme se habla, util para actas de reuniones o subtitulado en directo.
- Archivo y documentacion linguistica: investigadores de variedades de min nan pueden transcribir grabaciones de campo y construir corpus anotados, un caso poco cubierto por ASR genericos.
- Atencion al cliente en call centers taiwaneseses: la transcripcion de llamadas con cambio de codigo mandarin-hokkien facilita el analisis de calidad y la busqueda en grabaciones.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones de contenido hablado en las variantes locales, alli donde los sistemas estandar fallan.
- Indexacion y busqueda de archivos de audio: convertir grandes volumenes de audio historico o periodistico en texto buscable, aprovechando el soporte de las dos lenguas.
- Asistentes de voz locales: integracion como capa ASR en pipelines de asistentes que necesiten comprender habla taiwanesa sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con un repositorio de 5,4 GB en safetensors, la carga en fp16 requeriria aproximadamente 11 GB de VRAM si el peso corresponde integramente a parametros del modelo, aunque este calculo es orientativo y no confirmado.
- GPU recomendadas: no disponibles; por el tamano del repositorio, una GPU con 16-24 GB (RTX 4090, A10, L4) seria un punto de partida razonable, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16 GB o mas si el modelo cabe en fp16; no confirmado.
- Opciones de despliegue: al publicarse solo en formato PyTorch/safetensors, el despliegue requeriria frameworks de inferencia compatibles con PyTorch (por ejemplo, un servidor propio o integraciones con la libreria transformers); no consta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OpenFormosa/blackbear-asr | zh (mandarin taiwanes), nan (hokkien) | no disponible | Apache 2.0 | safetensors | gated en Hugging Face |
| Whisper (OpenAI) | multilingue (incluye zh, pero no hokkien especifico) | 30 s por ventana | MIT | safetensors, GGUF, etc. | abierto |
| Modelos ASR multilingues genericos | multilingue | variable | variable | variable | abierto |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de parametros, contexto y rendimiento de blackbear-asr no se han publicado.

## Limitaciones y advertencias

- Acceso restringido: los pesos estan en modo gated y requieren aceptar condiciones en Hugging Face antes de la descarga.
- Cobertura linguistica limitada a mandarin taiwanes y hokkien taiwanes; no se documenta soporte de otras lenguas ni de variantes del mandarin continental.
- No hay informacion publicada sobre sesgos, tasas de error por dialecto o comportamiento ante ruido y acentos.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo con instruction-following, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o con cambio de codigo.
- No se documentan limites de longitud de audio ni de contexto; el modo streaming sugiere procesamiento por fragmentos, pero sin cifras oficiales.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones adicionales del acceso gated antes de un uso comercial.
- Ausencia de benchmarks publicos: la evaluacion en produccion requiere validacion propia con datos del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/blackbear-asr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
