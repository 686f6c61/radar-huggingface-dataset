# zenlm/zen3-asr-0.6B

## Resumen
Zen3 ASR 0.6B es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos publicado bajo el proyecto Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. La model card lo clasifica explicitamente como un checkpoint "legacy / archival o utility", no certificado como modelo estrella para generacion de texto, y remite a otros modelos activos de la familia (zen7-35b-a3b, zen6-nano). Su proposito declarado es la transcripcion multilingue, agentes de voz y audio en streaming dentro de la suite de voz de Zen LM.

El modelo se distribuye en formato transformers y safetensors con el pipeline `automatic-speech-recognition`. Los metadatos del Hub indican 938.008.576 parametros en los pesos (aproximadamente 0,94 B, aunque el nombre comercial sea 0.6B) y un repositorio de 1.9 GB. Su relevancia actual es limitada: apenas tiene 14 descargas y 0 likes, y el autor mismo lo degrada a utilidad archivada, por lo que resulta interesante como pieza de la familia Zen LM mas que como modelo ASR de referencia.

Los idiomas declarados son ingles y chino. La licencia Apache 2.0 facilita su uso comercial, y las etiquetas del repositorio lo orientan a despliegue en el borde (edge) y baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura `qwen3_asr`; detalle interno no especificado) |
| Parametros totales | 938.008.576 segun metadatos de pesos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo mas alla de que pertenece al tipo `qwen3_asr` (etiqueta del repositorio) y de que se ejecuta con la libreria `transformers` en el pipeline de ASR. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion, encoder de audio ni longitud de contexto.

Tampoco hay datos sobre el conjunto de entrenamiento: no se indican horas de audio, composicion del dataset, tecnicas de alineacion o aumentacion, ni si se aplico ajuste supervisado, RLHF o DPO. La model card unicamente cita caracteristicas de despliegue (borde, baja latencia) y un estado de lanzamiento de tipo legacy/archival.

## Capacidades
- Reconocimiento automatico del habla en ingles y chino.
- Transcripcion de audio orientada a agentes de voz y audio en streaming, segun la descripcion del autor.
- Etiquetado como modelo pensado para entornos edge y baja latencia (no se aportan metricas de latencia).
- Compatibilidad con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso
- Transcripcion de reuniones internas en ingles o chino: el modelo procesa audio a texto porque esta publicado en el pipeline ASR y con licencia Apache 2.0, lo que permite uso empresarial sin restricciones de licencia.
- Subtitulado de videos cortos para plataformas de contenido: su orientacion a baja latencia y despliegue edge permite ejecutarlo cerca del usuario en dispositivos o servidores modestos.
- Agentes de voz en atencion al cliente para mercados bilingues (ingles y chino): la salida del modelo alimenta el modulo de comprension del dialogo; sin embargo, dado su estado legacy conviene validar la calidad de transcripcion antes de produccion.
- Prototipado academico de sistemas ASR: sirve como checkpoint de referencia en investigaciones comparativas por su licencia permisiva y facil integracion con `transformers`.
- Procesado de audio en dispositivos de borde (edge): las etiquetas del repositorio sugieren adecuacion a despliegues locales, aunque no se publican cifras de consumo de memoria o latencia.
- Dictado de notas por voz en aplicaciones para hablantes de ingles o chino: la descarga directa via `huggingface_hub` y el formato safetensors simplifican la integracion en aplicaciones cliente.
- Evaluacion del ecosistema Zen LM: util para research sobre la familia de modelos de voz del proyecto Hanzo AI/Zoo Labs.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 938 M parametros en pesos y un repo de 1.9 GB, una ejecucion en float32 ocuparia alrededor de 3,7 GB solo en pesos; no se han confirmado cuantizaciones disponibles ni memoria total necesaria (encoder de audio incluido).
- GPU recomendadas: no disponibles. El etiquetado como edge/low-latency sugiere GPUs de consumo, pero el autor no lo documenta.
- Cabe en GPU de consumo: probablemente si (dadas las dimensiones del checkpoint), pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (unica integracion confirmada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Estado | Contexto/ASR detallado |
|---|---|---|---|---|---|
| zenlm/zen3-asr-0.6B | 938.008.576 (metadatos) | en, zh | Apache 2.0 | Legacy/archival | no disponible |
| Whisper (por ejemplo, large-v3) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no evaluado | no disponible |
| Qwen-Audio / Qwen3-ASR (familia indicada por tag) | no disponible | no disponible | no disponible | no evaluado | no disponible |

Nota: no hay datos suficientes en la informacion proporcionada para realizar una comparativa cuantitativa con alternativas concretas; se indican categorias generales sin afirmar cifras.

## Limitaciones y advertencias
- Estado de lanzamiento: el propio autor lo declara "legacy / archival o utility checkpoint", no certificado como modelo estrella, lo que desaconseja usarlo como solucion principal en produccion.
- Solo se declaran ingles y chino como idiomas soportados; no hay informacion sobre rendimiento en otros idiomas.
- No se publican benchmarks, metricas de tasa de error de palabras (WER) ni evaluaciones de sesgo, por lo que no se puede estimar su calidad de transcripcion.
- Sin datos sobre el dataset de entrenamiento, no es posible evaluar sesgos linguisticos, acusticos o de dominio.
- No se documenta como se comporta ante audio ruidoso, acentos no estandar, cambios de hablante o jerga tecnica.
- Aunque la licencia Apache 2.0 permite uso comercial y modificaciones, el autor no ofrece garantias de calidad, soporte ni mantenimiento activo.
- No hay informacion sobre cuantizaciones soportadas ni requisitos de despliegue, lo que aumenta la incertidumbre operativa.
- Riesgo de alucinacion: no documentado; en ASR este fenomeno suele manifestarse como transcripciones plausibles pero incorrectas, especialmente con poca visibilidad del dataset.
- Repositorio con actividad minima (14 descargas, 0 likes): comunidad reducida y escasa validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-asr-0.6B
- Proyecto Zen LM: https://zenlm.org
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo relacionado citado: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo relacionado citado: https://huggingface.co/zenlm/zen6-nano
