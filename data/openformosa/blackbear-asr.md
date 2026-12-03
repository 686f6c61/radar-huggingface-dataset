# OpenFormosa/blackbear-asr

## Resumen

Blackbear-ASR es un modelo de reconocimiento automatico del habla (ASR) desarrollado por OpenFormosa, orientado especificamente a variedades linguisticas de Taiwan: mandarin taiwanes (zh) y hokkien taiwanes (nan). A diferencia de los sistemas ASR genericos centrados en mandarin estandar, este modelo aborda el reconocimiento de una lengua minoritaria con escasa representacion en los corpus comerciales, lo que lo convierte en una pieza relevante para la preservacion digital y el procesamiento de contenido en hokkien taiwanes.

El modelo se distribuye en formato PyTorch con pesos safetensors, con un tamano de repositorio de 5,4 GB, lo que sugiere una arquitectura de escala media (probablemente en el rango de los cientos de millones a pocos miles de millones de parametros, aunque el dato exacto no esta disponible). Incorpora capacidades de streaming y de instruction-following, lo que indica que puede procesar audio en tiempo real y aceptar instrucciones en lenguaje natural para condicionar la transcripcion.

Su relevancia actual radica en dos factores: por un lado, cubre una combinacion de idiomas practicamente inexistente en el ecosistema open source; por otro, su licencia Apache 2.0 permite uso comercial sin restricciones significativas, algo poco habitual en modelos ASR de nicho. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en transformer, inferido del pipeline y tags) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/INT8) |
| Idiomas soportados | zh (mandarin taiwanes), nan (hokkien taiwanes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. Los tags indican un modelo de tipo transformer orientado a ASR, con soporte de streaming, lo que sugiere un encoder capaz de procesar audio por bloques con atencion causal o chunked. La presencia del tag `instruction-following` apunta a un entrenamiento con instrucciones en lenguaje natural para controlar el comportamiento de transcripcion (por ejemplo, seleccion de idioma o estilo de salida), una tendencia reciente en modelos ASR tipo Whisper-large-v3-turbo o Qwen-Audio.

Tampoco se especifican el volumen de datos de entrenamiento, la composicion del corpus (horas de audio por idioma), ni si se aplicaron tecnicas de RLHF o DPO. El tamano del repositorio (5,4 GB) es compatible con un modelo de varios cientos de millones de parametros en precision FP16/FP32, aunque no es posible confirmarlo sin acceso a la model card completa.

## Capacidades

- Reconocimiento automatico del habla en mandarin taiwanes y hokkien taiwanes.
- Transcripcion en modo streaming, adecuada para audio en tiempo real o flujos continuos.
- Instruction-following: capacidad de aceptar instrucciones para condicionar la salida (idioma, formato, estilo), segun el tag del repositorio.
- Procesamiento de audio de entrada (pipeline `automatic-speech-recognition`).
- Soporte multilingue limitado a los dos idiomas declarados (zh, nan).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en hokkien taiwanes: el modelo permite generar subtitulos para programas de television, podcasts y videos de YouTube en una lengua con escasa cobertura en ASR comerciales, facilitando la accesibilidad y la indexacion.
- Transcripcion de reuniones y actas en entornos bilingues zh/nan: adecuado para organismos publicos o empresas taiwanesas donde se alterna mandarin y hokkien en la misma conversacion.
- Archivado y preservacion linguistica: digitalizacion de grabaciones historicas o entrevistas orales en hokkien para corpus linguisticos y estudios academicos, con la ventaja de una licencia Apache 2.0 que permite redistribucion de transcripciones.
- Atencion al cliente por voz en call centers taiwaneses: integracion en pipelines de telefonia para transcribir llamadas en tiempo real gracias al modo streaming, reduciendo la dependencia de proveedores cloud con cobertura limitada de hokkien.
- Investigacion en linguistica computacional: generacion de corpus alineados audio-texto para entrenar o evaluar modelos posteriores de traduccion zh↔nan o de sintesis de voz.
- Sistemas de accesibilidad para personas mayores: muchos hablantes mayores de Taiwan usan predominantemente hokkien; un ASR especializado permite interfaces de voz y asistentes domesticos en su lengua materna.
- Moderacion y analisis de contenido en plataformas: transcripcion masiva de audio generado por usuarios para busqueda, clasificacion y cumplimiento normativo en comunidades taiwanesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; con un repositorio de 5,4 GB en safetensors, la inferencia en FP16 requeriria al menos 6-8 GB de VRAM, y en FP32 en torno a 11-12 GB, como estimacion orientativa.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 3060/4060 Ti (12-16 GB) o superior seria suficiente para inferencia en FP16, y una A100/H100 para procesamiento por lotes a gran escala.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas, aunque no confirmado.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors, es compatible con Hugging Face `transformers` y potencialmente con TGI o vLLM si la arquitectura lo permite; no se documenta soporte para llama.cpp u Ollama (no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Parametros | Contexto | Licencia | Streaming | Disponibilidad |
|---|---|---|---|---|---|---|
| Blackbear-ASR (OpenFormosa) | zh (TW), nan | no disponible | no disponible | Apache 2.0 | Si | Gated en HF |
| Whisper large-v3 (OpenAI) | 99 idiomas (nan no cubierto) | 1,55 B | 30 s por ventana | MIT | Limitado (no nativo) | Abierto |
| Whisper large-v3-turbo (OpenAI) | 99 idiomas | 809 M | 30 s por ventana | MIT | Limitado | Abierto |
| Breeze-ASR-25 (MediaTek) | zh (TW), en | no disponible | no disponible | Apache 2.0 | No documentado | Abierto |

La principal ventaja diferencial de Blackbear-ASR frente a Whisper es la cobertura nativa de hokkien taiwanes, idioma ausente o muy degradado en los modelos de OpenAI. Frente a Breeze-ASR-25, de MediaTek, la diferencia esta en el soporte de `nan` y en el modo streaming. No obstante, la falta de benchmarks publicos impide comparar calidad de transcripcion de forma objetiva.

## Limitaciones y advertencias

- No se han publicado metricas de WER (word error rate) ni evaluaciones comparativas, por lo que la calidad real de transcripcion es desconocida.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la integracion.
- Cobertura limitada a dos idiomas; no es un modelo multilingue generalista y probablemente degrade su rendimiento fuera de zh/nan.
- Riesgo de alucinacion en audio con ruido, acentos no taiwaneses o cambios de codigo frecuentes entre mandarin e ingles.
- No se documentan sesgos especificos, pero al tratarse de un modelo de nicho con corpus probablemente limitado, puede presentar sesgos hacia registros formales o hablantes de determinadas regiones de Taiwan.
- Ausencia de pesos cuantizados publicados (GGUF, AWQ, GPTQ) limita el despliegue en hardware modesto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del gated access por si anaden restricciones adicionales.
- No hay informacion sobre el contexto maximo de audio ni sobre el rendimiento en streaming en produccion (latencia, deriva).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/blackbear-asr
- Organizacion OpenFormosa en Hugging Face: https://huggingface.co/OpenFormosa
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
