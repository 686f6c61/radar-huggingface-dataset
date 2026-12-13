# SECT19N/whisper-small-kurdish-lora

## Resumen

Whisper-small-kurdish-lora es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo de reconocimiento automatico del habla openai/whisper-small, desarrollado por el usuario SECT19N y publicado en Hugging Face. Su objetivo es especializar un modelo generico de ASR en dos variedades del kurdo: el kurdo central o sorani (codigo ISO `ckb`) y el kurdo septentrional o kurmanji (codigo ISO `kmr`), idiomas con escasa representacion en los corpus de entrenamiento de los modelos multilingues convencionales.

El modelo se distribuye como adaptador PEFT (libreria `peft`) en formato safetensors, con un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja que solo se publican los pesos del adaptador y no el modelo base completo. La licencia es MIT, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card publica con detalles de entrenamiento ni benchmarks. No obstante, es un ejemplo representativo de como LoRA permite extender Whisper a lenguas de bajos recursos sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible (el modelo base openai/whisper-small tiene 244 M de parametros; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s; el contexto textual depende del decoder) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kurdo central/sorani (`ckb`) y kurdo septentrional/kurmanji (`kmr`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre openai/whisper-small, un transformer encoder-decoder con 244 millones de parametros disenado para transcripcion de audio. Whisper convierte el audio en espectrogramas log-Mel que alimentan un encoder, y el decoder genera la transcripcion de forma autoregresiva. La tecnica LoRA congela los pesos originales e inserta matrices de baja dimensionalidad en determinadas capas, de modo que solo se entrenan esos parametros adicionales, reduciendo drasticamente el coste computacional y el tamano del artefacto publicado.

No se dispone de informacion publica sobre el dataset de entrenamiento (horas de audio, procedencia, composicion entre `ckb` y `kmr`), el numero de pasos, la configuracion de LoRA (rango, alpha, capas objetivo) ni si se aplicaron tecnicas de aumento de datos o validacion cruzada. El repositorio incluye tensorboard entre las etiquetas, lo que sugiere que se registraron curvas de entrenamiento, pero no se han hecho publicos los resultados en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) para kurdo central (sorani) y kurdo septentrional (kurmanji).
- Transcripcion de audio a texto en las dos variedades cubiertas, presumiblemente con el tokenizador y el vocabulario del modelo base Whisper-small.
- Herencia de las capacidades generales de Whisper-small en tareas de ASR, aunque el ajuste fino puede degradar el rendimiento en otros idiomas no contemplados en el adaptador.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los dos codigos de idioma declarados (`ckb`, `kmr`); no hay evidencia de transferencia a otras lenguas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kurdo sorani: el adaptador puede integrarse en un pipeline de ASR para convertir grabaciones en texto, aprovechando la ventana de 30 s de Whisper y el ajuste especifico al idioma.
- Subtitulado automatico de contenido audiovisual en kurmanji: util para medios de comunicacion o creadores que necesiten generar subtitulos en kurdo septentrional sin depender de servicios comerciales.
- Archivado y busqueda de material oral: transcripcion de archivos de audio historicos o etnograficos en kurdo para permitir busqueda textual posterior.
- Asistentes de voz para comunidades kurdoparlantes: base para sistemas de dictado o interfaces conversacionales en entornos donde los modelos multilingues genericos rinden mal.
- Investigacion en lenguas de bajos recursos: punto de partida reproducible (licencia MIT) para experimentos de adaptacion LoRA sobre Whisper en variedades kurdas.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de ~0,1 GB sobre un modelo de 244 M de parametros, puede ejecutarse en hardware modesto para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base Whisper-small (244 M de parametros) cabe holgadamente en GPUs de consumo, tipicamente por debajo de 2-4 GB en precision fp16, y el adaptador anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base; para produccion a gran escala se podrian usar A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar openai/whisper-small y aplicar el adaptador mediante la libreria `peft`; es compatible con frameworks de inferencia que soporten Whisper (por ejemplo, transformers, y potencialmente vLLM o TGI si admiten adaptadores PEFT). No se documenta soporte directo en llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SECT19N/whisper-small-kurdish-lora | 244 M (base) + adaptador LoRA | ckb, kmr | 30 s | MIT | Gated en HF |
| openai/whisper-small | 244 M | Multilingue (~99 idiomas) | 30 s | MIT | Abierto en HF |
| openai/whisper-large-v3 | 1,55 B | Multilingue | 30 s | MIT | Abierto en HF |
| Otros adaptadores LoRA para kurdo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con alternativas especificas para kurdo no esta disponible en la informacion proporcionada. Frente a whisper-small y whisper-large-v3, la diferencia clave es la especializacion en dos variedades kurdas, a costa de un alcance linguistico mucho menor y de la ausencia de datos publicos de rendimiento.

## Limitaciones y advertencias

- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, hiperparametros de LoRA ni evaluacion, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion y de transcripciones incorrectas, especialmente en audio con ruido, acentos no representados o variedades dialectales distintas de `ckb` y `kmr`.
- Posible degradacion del rendimiento en otros idiomas distintos del kurdo, ya que el ajuste fino puede alterar el comportamiento multilingue del modelo base.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion para su uso en produccion o en pipelines automatizados.
- Licencia MIT del adaptador, pero conviene verificar las condiciones del modelo base openai/whisper-small (tambien MIT) antes de un despliegue comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- No se documentan sesgos especificos, pero al entrenarse sobre datos presumiblemente limitados de kurdo, puede reflejar sesgos de la fuente de audio utilizada.
- No apto para tareas fuera de ASR (traduccion, razonamiento, codigo) sin verificacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SECT19N/whisper-small-kurdish-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
