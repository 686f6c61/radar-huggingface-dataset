# sangwan001/voice-flow-speech-catalog

## Resumen

Voice Flow speech catalog es un repositorio espejo que distribuye ficheros ONNX de reconocimiento automatico del habla (ASR) procedentes del proyecto sherpa-onnx (k2-fsa), que a su vez exporta modelos de OpenAI Whisper y Distil-Whisper. No se trata de un modelo entrenado por el autor del repositorio (sangwan001), sino de una recopilacion de artefactos de inferencia en formato ONNX listos para desplegarse con el runtime sherpa-onnx en entornos de produccion, incluidos dispositivos de borde.

El repositorio ocupa aproximadamente 0,5 GB y esta publicado bajo licencia MIT, con la etiqueta de pipeline automatic-speech-recognition. Su interes practico reside en que agrupa exportaciones inmutables de modelos Whisper y Distil-Whisper con trazabilidad de procedencia: el fichero `PROVENANCE.json` registra el repositorio upstream, la revision fijada, la ruta original, el tamano y el hash SHA-256 de cada variante, lo que facilita la auditoria y la reproducibilidad en pipelines de despliegue.

No se especifican parametros, longitud de contexto ni lista de idiomas en la informacion disponible, ya que el repositorio es un catalogo de artefactos y no una model card con especificaciones propias. El modelo subyacente hereda las caracteristicas de Whisper y Distil-Whisper, pero los datos concretos de cada variante deben consultarse en los repositorios upstream referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper / Distil-Whisper exportado a ONNX) |
| Parametros totales | no disponible (depende de la variante incluida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los exports sherpa-onnx suelen incluir variantes int8, pero no se confirma en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los ficheros son exportaciones ONNX sin modificar de modelos de reconocimiento automatico del habla suministrados por sherpa-onnx (k2-fsa). La arquitectura subyacente corresponde a Whisper, un transformer encoder-decoder con atencion completa entrenado por OpenAI para transcripcion multilingue y traduccion de voz, y a Distil-Whisper, una variante destilada del anterior que reduce el numero de capas del decoder para disminuir la latencia manteniendo una precision cercana en tareas de transcripcion en ingles.

El autor del repositorio no ha realizado entrenamiento ni ajuste fino: se limita a replicar artefactos upstream con revisiones fijadas y hashes SHA-256 documentados en `PROVENANCE.json`. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento como RLHF o DPO en la informacion proporcionada, ya que esos detalles pertenecen a las model cards originales de Whisper y Distil-Whisper.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante inferencia ONNX con el runtime sherpa-onnx.
- Transcripcion multilingue y traduccion de voz heredadas de Whisper, segun la variante incluida (no confirmado en la informacion disponible).
- Ejecucion en dispositivos de borde y entornos sin GPU gracias al formato ONNX y al runtime ligero sherpa-onnx.
- Despliegue offline sin dependencia de servicios en la nube.
- Trazabilidad de artefactos: cada variante se puede descargar por revision inmutable mediante `resolve/<commit>/<variant>/<file>`.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: los ficheros ONNX se cargan con sherpa-onnx en un portatil o servidor sin GPU, permitiendo transcribir audio sin enviar datos a terceros.
- Subtitulado automatico de video en pipelines de postproduccion: se integra el runtime sherpa-onnx en un script que procesa la pista de audio y genera ficheros de subtitulos con marcas de tiempo.
- Asistentes de voz en dispositivos de borde: al ser ONNX y ejecutable con sherpa-onnx, el modelo puede embeberse en aplicaciones de escritorio, moviles o sistemas empotrados con recursos limitados.
- Dictado por voz en herramientas de productividad: la inferencia local evita latencia de red y cumple requisitos de privacidad para datos sensibles.
- Analisis de llamadas en atencion al cliente: transcripcion por lotes de grabaciones para alimentar sistemas de analitica y control de calidad, con la ventaja de que el artefacto queda fijado por hash para auditoria.
- Investigacion en ASR: punto de partida reproducible para comparar variantes Whisper y Distil-Whisper exportadas a ONNX, con procedencia documentada que facilita la replicacion de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la variante concreta incluida en el catalogo (Whisper y Distil-Whisper tienen tamanos muy distintos).
- GPU recomendadas: no disponible. Al ser ONNX, la inferencia puede ejecutarse en CPU o en GPU mediante los execution providers de ONNX Runtime.
- Compatibilidad con GPU de consumo: probable en CPU para variantes pequenas o cuantizadas, pero no se confirma en la informacion disponible.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Voice Flow speech catalog (este repo) | no disponible (segun variante) | no disponible | MIT | ONNX | Hugging Face, 0 descargas |
| OpenAI Whisper (upstream) | 39M a 1550M segun variante | 30 s de audio por ventana | MIT | PyTorch, ONNX | Hugging Face, ampliamente adoptado |
| Distil-Whisper (upstream) | aprox. 756M (distil-large-v3) | 30 s de audio por ventana | MIT | PyTorch | Hugging Face, muy usado en ASR en ingles |
| sherpa-onnx (upstream) | no aplica (runtime) | no aplica | Apache 2.0 | runtime | GitHub, k2-fsa |

## Limitaciones y advertencias

- El repositorio es un espejo de artefactos, no un modelo entrenado; el autor no ofrece garantias sobre el comportamiento de las variantes incluidas.
- La informacion disponible no detalla que variantes concretas contiene el catalogo ni sus tamanos, por lo que no se puede estimar el rendimiento sin inspeccionar `PROVENANCE.json`.
- Whisper y Distil-Whisper heredan sesgos de sus datos de entrenamiento, incluidos sesgos de genero, acento y dialecto en la transcripcion.
- Riesgo de alucinacion en segmentos de audio con ruido, silencios prolongados o habla no cubierta por el entrenamiento; es un fenomeno documentado en Whisper.
- La ventana de audio por inferencia esta limitada por la arquitectura subyacente (tipicamente 30 segundos por segmento en Whisper); no se confirma en la informacion disponible.
- La licencia MIT del repositorio cubre los artefactos empaquetados, pero deben revisarse las notas de `LICENSE-whisper.txt`, `LICENSE-distil-whisper.txt` y `LICENSE-sherpa-onnx.txt` para uso comercial.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion comunitaria; conviene verificar los hashes SHA-256 antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangwan001/voice-flow-speech-catalog
- OpenAI Whisper (upstream): https://github.com/openai/whisper
- Distil-Whisper (upstream): https://huggingface.co/distil-whisper
- sherpa-onnx (upstream): https://github.com/k2-fsa/sherpa-onnx
