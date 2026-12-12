# Tohirju/tajik-stt-windows-app

## Resumen

Tohirju/tajik-stt-windows-app es un repositorio de Hugging Face publicado por el usuario Tohirju que empaqueta un sistema de reconocimiento automatico del habla (ASR) para tayiko (codigo ISO `tg`), orientado a su ejecucion offline en Windows. El repositorio combina pesos en formato safetensors con artefactos propios de una aplicacion de escritorio, y esta etiquetado con `parakeet`, lo que sugiere que el motor subyacente deriva de la familia de modelos ASR Parakeet de NVIDIA, aunque la model card no detalla la arquitectura concreta ni el proceso de adaptacion al tayiko.

El interes del proyecto radica en su nicho: el tayiko es un idioma de bajos recursos con muy poca cobertura en sistemas ASR comerciales, y practicamente no existen soluciones empaquetadas para uso sin conexion en Windows. El repositorio ocupa 25,4 GB, un tamano considerable que apunta a la inclusion de multiples variantes de pesos, dependencias de runtime o binarios de la aplicacion, mas que a un unico checkpoint.

Es importante senalar que el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los archivos, y el repositorio no registra descargas en el momento de redactar esta ficha. La informacion publica disponible es escasa y no incluye resultados de evaluacion ni detalles de entrenamiento, por lo que varias secciones de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `parakeet`; probablemente derivada de la familia ASR Parakeet de NVIDIA, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible (en ASR se mide en duracion de audio, no en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (junto con artefactos de aplicacion Windows; el repo pesa 25,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna, el numero de parametros ni la composicion del dataset de entrenamiento. La etiqueta `parakeet` sugiere que el modelo acustico podria basarse en la linea Parakeet de NVIDIA, que emplea arquitecturas conformes o FastConformer con decodificacion CTC o transducer, pero se trata de una inferencia a partir de metadatos y no de un dato confirmado en la model card.

Tampoco hay datos sobre el volumen de audio utilizado, la procedencia de las transcripciones, el uso de aumentacion de datos o tecnicas de adaptacion al tayiko (fine-tuning desde un modelo multilingue, destilacion, etc.). El tamano del repositorio (25,4 GB) es desproporcionado para un unico checkpoint ASR tipico y sugiere que el paquete incluye pesos en varias precisiones, ficheros de la aplicacion de escritorio o dependencias de runtime empaquetadas.

## Capacidades

- Reconocimiento automatico del habla en tayiko, presumiblemente con salida de transcripcion en texto.
- Ejecucion offline en Windows, segun indican las etiquetas `windows-app` y `offline`.
- Distribucion como aplicacion de escritorio empaquetada, no solo como pesos de modelo.
- Soporte de un unico idioma (`tg`); no se documenta capacidad multilingue.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento, vision ni audio mas alla del propio ASR.
- No se documentan capacidades de diarizacion, puntuacion automatica ni marcas de tiempo.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tayiko: el modelo puede procesar audio grabado localmente sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con conectividad limitada o requisitos de confidencialidad.
- Subtitulado de contenido audiovisual en tayiko: integrado en un pipeline de postproduccion, permitiria generar subtitulos para videos educativos o divulgativos en un idioma con escasa cobertura en herramientas comerciales.
- Digitalizacion de archivos orales: bibliotecas, universidades y archivos historicos podrian transcribir grabaciones en tayiko para hacerlas buscables, aprovechando la ejecucion offline para cumplir con restricciones de custodia de materiales.
- Atencion al ciudadano en puntos de servicio: una aplicacion de escritorio offline puede transcribir declaraciones o consultas presenciales en tayiko sin depender de infraestructura cloud, util en administraciones con conectividad irregular.
- Investigacion linguistica y corpus: los investigadores pueden generar transcripciones a escala para estudios de fonetica, lexicografia o dialectologia del tayiko, un idioma con recursos digitales limitados.
- Accesibilidad: transcripcion en tiempo casi real de conversaciones para personas con discapacidad auditiva en entornos Windows, siempre que la latencia del paquete empaquetado sea adecuada.
- Prototipado de asistentes de voz locales: desarrolladores que necesiten un componente ASR tayiko para un asistente de escritorio pueden partir de este paquete en lugar de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER (word error rate), CER ni comparaciones con otros sistemas ASR para tayiko en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (25,4 GB) no equivale al consumo en ejecucion, ya que probablemente incluye varios artefactos.
- GPU recomendadas: no disponible. Al tratarse de una aplicacion Windows offline, es plausible que exista una ruta de inferencia en CPU, pero no esta documentada.
- Compatibilidad con GPU de consumo: no confirmada. Sin datos de parametros ni cuantizacion no puede determinarse si cabe en tarjetas como RTX 3060, 4060 o 4090.
- Opciones de despliegue: la distribucion prevista es la aplicacion Windows empaquetada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/tajik-stt-windows-app | Tayiko | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Whisper (OpenAI) | Multilingue (tayiko no confirmado) | 39M–1,55B segun variante | Ventanas de 30 s | MIT | Abierto |
| NVIDIA Parakeet | Principalmente ingles y europeos | ~0,6B en variantes publicadas | Audio largo con chunking | CC-BY-4.0 en varias variantes | Abierto |
| Vosk | Multilingue (cobertura tayika no confirmada) | 40M–1,5B segun modelo | Streaming | Apache 2.0 | Abierto |

La comparacion es orientativa: no hay datos publicos que permitan contrastar el WER de este paquete frente a alternativas, y la cobertura real del tayiko en Whisper o Vosk no esta verificada en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a la evaluacion y al uso en produccion.
- Ausencia de documentacion tecnica: no hay model card detallada, ficha de parametros, datos de entrenamiento ni evaluacion, lo que impide validar su calidad de forma objetiva.
- Cero descargas registradas: no existen senales de uso de la comunidad que permitan inferir robustez o mantenimiento.
- Un solo idioma: el modelo solo declara tayiko; no debe esperarse transferencia a otros idiomas turquicos como uzbeko, kazajo o azeri.
- Riesgo de alucinacion y errores de transcripcion: sin datos de WER no puede acotarse la tasa de error esperada, especialmente en audio con ruido, acentos regionales o vocabulario tecnico.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no puede evaluarse el sesgo por genero, dialecto o registro.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de redistribuir.
- Tamano del paquete: 25,4 GB dificulta su integracion en entornos con almacenamiento o ancho de banda limitados.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la coherencia de las fechas del repositorio antes de confiar en el versionado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/tajik-stt-windows-app
- Perfil del autor: https://huggingface.co/Tohirju
- Familia Parakeet de NVIDIA (referencia por la etiqueta del repo): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
