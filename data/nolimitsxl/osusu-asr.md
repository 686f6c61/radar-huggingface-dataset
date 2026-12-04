# nolimitsxl/osusu-asr

## Resumen

osusu-asr es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario nolimitsxl en Hugging Face bajo el identificador `nolimitsxl/osusu-asr`. Por sus etiquetas, se trata de un modelo construido sobre la libreria NeMo de NVIDIA y con arquitectura Parakeet TDT (Token-and-Duration Transducer), una variante de los transductores RNN que predice de forma conjunta tokens y duraciones para acelerar la decodificacion. El checkpoint contiene 617.956.486 parametros en formato safetensors, lo que lo situa en la gama de modelos ASR de tamano medio (aproximadamente 0,6 mil millones de parametros).

El repositorio incluye artefactos de entrenamiento (TensorBoard), exportaciones ONNX y pesos cuantizados a 8 bits mediante torchao, lo que sugiere un flujo de trabajo orientado tanto a la experimentacion como al despliegue en produccion. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de informacion publica: no se declaran idiomas, licencia, pipeline ni resultados de evaluacion, y el tamano del repositorio (629,7 GB) es desproporcionado respecto al numero de parametros, probablemente por la presencia de multiples checkpoints, logs y exportaciones. Cualquier evaluacion seria requiere descargar el modelo y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), implementada en NeMo |
| Parametros totales | 617.956.486 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (torchao); exportacion ONNX |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT, un transductor que combina un encoder acustico con un predictor y un decodificador conjunto que emite simultaneamente el token y su duracion. Este diseno permite decodificacion no autoregresiva por saltos, reduciendo el coste computacional frente a transductores RNN clasicos. La implementacion se apoya en NVIDIA NeMo, lo que facilita el uso de herramientas del ecosistema como el pipeline de ASR, la exportacion a ONNX y la cuantizacion con torchao.

No se dispone de informacion sobre el corpus de entrenamiento (numero de horas de audio, idiomas, composicion del dataset), sobre el uso de tecnicas de aumento de datos, ni sobre si se aplicaron etapas de ajuste fino supervisado adicionales. La presencia de logs de TensorBoard en el repositorio sugiere que el autor registro el proceso de entrenamiento, pero esos datos no son accesibles sin descargar el repositorio. Tampoco se documenta ninguna innovacion tecnica mas alla del uso de la propia arquitectura Parakeet TDT.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) como tarea principal.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones, orientada a baja latencia.
- Exportacion a ONNX para inferencia en entornos sin PyTorch.
- Cuantizacion a 8 bits con torchao para reducir huella de memoria.
- Integracion con el ecosistema NeMo (transcripciones por lotes, pipelines de ASR).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable (modelo ASR).
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir audio en texto dentro de un pipeline NeMo, con la ventaja de la decodificacion TDT para reducir latencia en flujos en tiempo casi real.
- Subtitulado automatico de video: integrado en un pipeline de postproduccion, genera transcripciones con marcas temporales que despues se alinean con el video.
- Analisis de llamadas de atencion al cliente: permite transcribir conversaciones para su posterior analisis de calidad, sentimiento o cumplimiento normativo, siempre que se valide el idioma y la calidad en el dominio concreto.
- Dictado en aplicaciones de productividad: la cuantizacion a 8 bits y la exportacion ONNX facilitan el despliegue en entornos con recursos limitados, aunque el rendimiento real debe medirse.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo historico para habilitar busqueda por texto sobre el contenido hablado.
- Generacion de actas y resumenes a partir de audio: el ASR alimenta un modelo de lenguaje posterior que resume la transcripcion; la arquitectura TDT ayuda a mantener el throughput en lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 618 millones de parametros en fp32, alrededor de 2,5 GB solo para pesos; en 8 bits, aproximadamente 0,7-1 GB, mas memoria para activaciones y buffers de decodificacion.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp32; una RTX 3060 o superior es suficiente para inferencia en 8 bits.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6 GB o mas de VRAM, aunque no hay mediciones publicadas.
- Opciones de despliegue: NeMo (nativo), ONNX Runtime para los artefactos exportados, y potencialmente TensorRT si se convierte el modelo.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del tamano de lote y de la duracion del audio de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osusu-asr | 618 M | no disponible | no disponible | no disponible | Gated en Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | Benchmark publico amplio | MIT | Abierto |
| Parakeet TDT 0.6B (NVIDIA) | 600 M | no disponible | Benchmark publico en NeMo | CC-BY-4.0 (segun version) | Abierto |
| Wav2Vec 2.0 Base (Meta) | 95 M | no disponible | Benchmark publico | MIT | Abierto |

La comparacion con Parakeet TDT 0.6B de NVIDIA es la mas directa por arquitectura y tamano, pero osusu-asr no publica resultados que permitan verificar si mejora, iguala o empeora el modelo base. Whisper large-v3 ofrece una referencia de calidad ampliamente documentada, aunque con el triple de parametros. Wav2Vec 2.0 Base es una alternativa mucho mas ligera para entornos con restricciones severas de recursos.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan idiomas, dominio de entrenamiento, licencia ni condiciones de uso.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue automatizado.
- Riesgo de alucinacion en ASR: como cualquier modelo de transcripcion, puede inventar palabras en audio ruidoso o con acentos no vistos durante el entrenamiento.
- Sesgos desconocidos: sin informacion sobre la composicion del corpus, no es posible evaluar sesgos por idioma, genero, edad o acento.
- Tamano del repositorio desproporcionado (629,7 GB): la descarga y el almacenamiento pueden ser costosos; conviene inspeccionar el contenido antes de clonar.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas establecidas.
- Fecha de creacion futura (2026-11-26): el metadato resulta anomalo y sugiere posibles errores en la publicacion; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nolimitsxl/osusu-asr
- NeMo (framework de NVIDIA): https://github.com/NVIDIA/NeMo
- Paper de Parakeet TDT: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
