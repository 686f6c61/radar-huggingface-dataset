# SECT19N/whisper-small-kurdish-lora

## Resumen

SECT19N/whisper-small-kurdish-lora es un adaptador LoRA sobre el modelo base openai/whisper-small, desarrollado por el usuario SECT19N para reconocimiento automático del habla (ASR) en kurdo. El adaptador se publica en Hugging Face como un repositorio de tipo PEFT (library peft) con pesos en safetensors y un tamaño total de 0,2 GB, lo que refleja que solo se distribuyen los pesos del adaptador y no el modelo completo. El modelo base, whisper-small, es un transformer encoder-decoder de OpenAI con unos 244 millones de parámetros y una ventana de audio de 30 segundos.

El modelo aborda la falta de cobertura de las variantes kurdas (ckm: kurdo central/sorani; kmr: kurdo septentrional/kurmanji) en los modelos ASR multilingües convencionales. Al aplicar LoRA sobre whisper-small se consigue adaptar el reconocimiento a estas lenguas con un coste de entrenamiento y almacenamiento muy reducido, manteniendo la arquitectura original de Whisper. Es relevante para proyectos de transcripción en lenguas de bajos recursos, aunque la información pública disponible sobre el adaptador es mínima (0 descargas, 0 likes, sin benchmarks publicados) y el acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el modelo base whisper-small tiene ~244 M; los parametros del adaptador no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s; la longitud de contexto textual no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ckb (kurdo central/sorani), kmr (kurdo septentrional/kurmanji) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se construye sobre openai/whisper-small, un modelo de reconocimiento automático del habla de tipo transformer encoder-decoder entrenado originalmente por OpenAI sobre audio y transcripciones multilingües. Whisper-small procesa entradas de audio de 30 segundos convertidas a espectrogramas log-Mel y genera tokens de texto de forma autorregresiva. La adaptación se realiza mediante LoRA (Low-Rank Adaptation), técnica que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en las capas de atención, reduciendo drásticamente el número de parámetros a actualizar.

No se dispone de información pública sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas adicionales. El repositorio incluye trazas de TensorBoard (tag tensorboard), lo que sugiere que se registraron métricas de entrenamiento, pero estas no están documentadas en la información disponible. El tamaño del repositorio (0,2 GB) es coherente con un adaptador LoRA más los archivos de configuración de PEFT, no con un modelo completo.

## Capacidades

- Reconocimiento automático del habla (ASR) en kurdo central (ckb) y kurdo septentrional (kmr).
- Transcripción de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audio más largo mediante la lógica estándar de Whisper.
- Generación de transcripciones en texto a partir de espectrogramas de audio.
- Hereda las capacidades del modelo base whisper-small, incluyendo detección de idioma y transcripción multilingüe, aunque el adaptador está especializado en las dos variantes kurdas indicadas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No se documenta capacidad de visión, audio generativo ni otras modalidades más allá del ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en kurdo: el adaptador permite convertir grabaciones de audio en texto para equipos que trabajan con hablantes de kurdo central o septentrional, aprovechando la ventana de 30 segundos de Whisper y el encadenamiento de segmentos para audio largo.
- Subtitulado automático de contenido audiovisual en kurdo: integrado en un pipeline de procesamiento de vídeo, el modelo genera transcripciones que después se sincronizan como subtítulos, reduciendo el coste frente a la transcripción manual.
- Digitalización de archivos orales y patrimonio cultural: archivos de audio históricos en kurdo pueden transcribirse para su indexación y búsqueda, un caso típico de lenguas de bajos recursos donde los modelos ASR generales fallan.
- Atención al ciudadano y servicios públicos en regiones kurdófonas: transcripción de llamadas o mensajes de voz para su clasificación y derivación, con el modelo desplegado en local para cumplir requisitos de privacidad.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de fonética, dialectología o entrenamiento de modelos posteriores en kurdo, aprovechando que el adaptador es ligero y fácil de reentrenar.
- Integración en aplicaciones de accesibilidad: dictado por voz y transcripción en tiempo casi real en aplicaciones para personas con dificultades motoras que hablen kurdo, usando el adaptador sobre whisper-small en hardware modesto.
- Evaluación comparativa de ASR en lenguas de bajos recursos: servir como punto de partida para experimentos de ajuste fino con LoRA en otras variantes o dialectos, dado el reducido tamaño del adaptador (0,2 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, whisper-small en precisión FP16 requiere aproximadamente 1-2 GB de VRAM, y el adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: no se especifican; por el tamaño del modelo base, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no hay datos oficiales del autor.
- Opciones de despliegue: al ser un adaptador PEFT sobre Whisper, se cargaría con la librería transformers más peft; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (estas herramientas no soportan ASR de Whisper de forma estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SECT19N/whisper-small-kurdish-lora | Adaptador LoRA sobre ~244 M (base) | 30 s por ventana | ckb, kmr | MIT | Gated en Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | Multilingüe (incluye kurdo de forma limitada) | MIT | Público en Hugging Face |
| openai/whisper-medium | ~769 M | 30 s por ventana | Multilingüe | MIT | Público en Hugging Face |
| Modelos ASR específicos para kurdo | No disponible | No disponible | ckb, kmr | No disponible | No disponible en la información proporcionada |

La ventaja del adaptador frente a whisper-small es la especialización en las dos variantes kurdas con un coste de almacenamiento mínimo; frente a whisper-medium, ofrece un despliegue mucho más ligero a cambio de una capacidad base menor. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo, lo que puede complicar su uso en pipelines automatizados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad de transcripción (WER/CER) en kurdo, por lo que el rendimiento real es desconocido.
- Información de entrenamiento ausente: se desconoce el dataset, el número de horas de audio y el procedimiento de ajuste, lo que dificulta evaluar sesgos y cobertura dialectal.
- Riesgo de alucinación en ASR: como todos los modelos Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos de silencio, ruido o audio de baja calidad.
- Cobertura limitada a dos variantes: solo se declaran ckb y kmr; otras variantes del kurdo (por ejemplo, kurdo del sur) no están cubiertas.
- Dependencia del modelo base: requiere cargar openai/whisper-small junto con el adaptador, y la licencia MIT del adaptador no altera las condiciones del modelo base (también MIT).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Restricciones de licencia para uso comercial: la licencia MIT permite uso comercial, pero conviene verificar las condiciones del acceso gated y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SECT19N/whisper-small-kurdish-lora
- Modelo base: https://huggingface.co/openai/whisper-small
