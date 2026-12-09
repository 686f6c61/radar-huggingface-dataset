# wojtke/fastconformer-pl-stream-26m

## Resumen

FastConformer-pl-stream-26m es un modelo de reconocimiento automático del habla (ASR) en streaming para polaco, publicado por el usuario wojtke en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms, un FastConformer hibrido CTC/RNNT de NVIDIA entrenado originalmente en ingles con latencia de 80 ms. El autor lo ha adaptado al polaco y lo distribuye en formato ONNX y NeMo, con un tamano de repositorio de 0,2 GB.

El modelo resuelve el problema de la transcripcion de voz en tiempo real para polaco, un idioma con menos recursos que el ingles en el ecosistema ASR. Su caracteristica principal es que opera en modo streaming, lo que lo hace adecuado para aplicaciones de transcripcion en vivo, subtitulado y asistentes de voz que necesitan resultados parciales con baja latencia en lugar de esperar al final del audio.

La relevancia de este modelo es limitada pero concreta: cubre un nicho (ASR streaming en polaco) con un modelo compacto derivado de una arquitectura bien establecida. Sin embargo, la licencia es de solo evaluacion (evaluation-only) y el acceso esta restringido (gated), lo que condiciona fuertemente su uso en produccion. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido CTC/RNNT (derivado de nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR en streaming, ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y NeMo; no se detallan variantes cuantizadas) |
| Idiomas soportados | polaco (pl) |
| Licencia | evaluation-only (otra, acceso restringido/gated) |
| Formato de pesos | ONNX y NeMo (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante del Conformer con atencion por bloques que reduce el coste computacional y permite inferencia en streaming. El modelo base de NVIDIA es un hibrido que combina una cabeza CTC con una cabeza RNNT (transducer), lo que permite elegir entre decodificacion no autorregresiva rapida (CTC) y decodificacion autorregresiva mas precisa (RNNT). El modelo base esta configurado para streaming con una latencia de 80 ms.

El autor ha realizado un ajuste fino sobre el modelo base en ingles para adaptarlo al polaco. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO (poco habitual en ASR) ni detalles sobre tecnicas de aumento de datos. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del FastConformer hibrido. El modelo se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia sin dependencia de NeMo, aunque la libreria declarada es nemo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en polaco, con salida de transcripcion de audio.
- Modo streaming: genera resultados parciales con baja latencia (herencia del modelo base con 80 ms), adecuado para transcripcion en vivo.
- Decodificacion hibrida: soporta CTC (rapida) y RNNT (mas precisa), segun la configuracion de inferencia.
- Exportacion a ONNX para despliegue en runtimes de inferencia genericos.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica, tool calling ni agentes.
- Capacidad multilingue limitada al polaco.
- No se documentan modos especiales como thinking, vision o audio adicional.

## Casos de uso

- Transcripcion en vivo de reuniones y videoconferencias en polaco: el modo streaming permite mostrar subtitulos parciales mientras se habla, con latencia baja gracias a la configuracion de 80 ms heredada del modelo base.
- Subtitulado automatico de retransmisiones y eventos: el modelo puede generar texto sincronizado con el audio en tiempo real, adecuado para plataformas de streaming que emiten en polaco.
- Asistentes de voz para polaco: la salida CTC de baja latencia permite integrar el reconocimiento en pipelines de comandos de voz sin esperar al final de la locucion.
- Transcripcion de llamadas de atencion al cliente: el modelo puede procesar audio telefonico en polaco y generar transcripciones para analisis posterior o busqueda, aunque la licencia evaluation-only limita su uso comercial.
- Prototipado e investigacion en ASR para lenguas eslavas: sirve como punto de partida para experimentos de ajuste fino o comparacion de arquitecturas streaming en polaco.
- Despliegue en entornos con recursos limitados: al ser un modelo compacto (repo de 0,2 GB) y exportable a ONNX, puede ejecutarse en dispositivos edge o servidores modestos para tareas de transcripcion acotadas.
- Evaluacion comparativa de modelos ASR streaming: util para investigadores que necesiten un baseline en polaco frente a modelos multilingues o de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,2 GB) y la arquitectura medium del modelo base, se estima un consumo moderado, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el perfil del modelo base (FastConformer medium), es plausible que funcione en GPU consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (por la exportacion ONNX) y NeMo (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a ASR).
- Latencia y throughput: no disponibles; el modelo base declara streaming con 80 ms, pero no se confirma el rendimiento tras el ajuste fino.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wojtke/fastconformer-pl-stream-26m | no disponible | streaming (base 80 ms) | pl | evaluation-only | gated en Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms | no disponible | streaming (80 ms) | en | no disponible en la informacion | Hugging Face (NVIDIA) |
| Whisper (variantes) | segun variante | no streaming nativo | multilingue | licencia abierta (segun variante) | amplia |

No se dispone de datos de rendimiento para comparar numericamente con alternativas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia evaluation-only: no permite uso comercial ni de produccion sin autorizacion expresa; es un caveat critico para cualquier despliegue real.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue y a la reproducibilidad.
- Idiomas limitados al polaco; no soporta otros idiomas de forma documentada.
- No se han publicado benchmarks ni metricas de error (WER/CER), por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido, acentos o vocabulario tecnico; no cuantificado.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste fino, por lo que no se pueden evaluar sesgos de dominio, genero o dialecto.
- Sin informacion sobre el volumen de datos de entrenamiento ni sobre el proceso de ajuste, lo que dificulta evaluar la robustez del modelo.
- El modelo base es en ingles; el ajuste fino al polaco puede arrastrar sesgos o artefactos del dominio original.
- No se documentan garantias de calidad ni procesos de validacion por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wojtke/fastconformer-pl-stream-26m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_medium_streaming_80ms
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
