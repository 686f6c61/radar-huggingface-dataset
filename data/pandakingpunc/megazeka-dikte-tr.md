# pandakingpunc/megazeka-dikte-tr

## Resumen

Megazeka-Dikte es un adaptador LoRA en castellano de uso practico para la limpieza de transcripciones automaticas de turco. Lo desarrolla el usuario independiente pandakingpunc y se monta sobre el modelo base `unsloth/Qwen3.5-4B`. Su funcion concreta no es la generacion de texto general, sino el post-procesado de dictado: elimina muletillas, repeticiones, titubeos y palabras cortadas, resuelve autocorrecciones del hablante (se queda con la ultima version de lo dicho) y corrige ortografia y puntuacion sin alterar el significado ni anadir informacion.

La version publicada, v1.4, es la primera abierta del proyecto. El adaptador pesa unos 0,1 GB y se distribuye bajo licencia MIT, con un GGUF separado para despliegue local. El modelo esta especializado en turco y su pipeline declarado es text-generation, aunque su aplicacion real es ASR post-processing.

Su relevancia actual esta en que ataca un problema practico muy concreto de los flujos de dictado (Whisper, dictado de Windows): la salida cruda del ASR es usable pero ruidosa, y un modelo pequeno afinado con QLoRA puede limpiarla con latencia baja y sin depender de APIs externas. Ademas permite inyectar notas de contexto en el mensaje de sistema para corregir nombres mal transcritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3.5 |
| Parametros totales | no disponible (adaptador LoRA; base Qwen3.5-4B de ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | adaptador en safetensors; version GGUF disponible en repo aparte |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en `pandakingpunc/megazeka-dikte-tr-GGUF` |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre `unsloth/Qwen3.5-4B` con r = 16 y alfa = 32. El pipeline de datos es sintetico: se generan parrafos limpios con IA y se degradan de forma controlada mediante un script basado en reglas (`src/kirlet.py`), que introduce muletillas, repeticiones, titubeos y autocorrecciones. El conjunto de entrenamiento final tiene 14.632 ejemplos sinteticos y el entrenamiento se ejecuto en una Colab L4 durante 1.830 pasos, con una duracion total de 2 horas y 22 minutos.

La innovacion principal no esta en la arquitectura, sino en el diseno de la tarea y en el uso de notas de contexto en el mensaje de sistema: el usuario puede indicar correspondencias como "si digo Klod Kod me refiero a Claude Code" y el modelo aplica esa correccion de nombres propios mal transcritos. El modo de razonamiento se desactiva en la plantilla de chat con `enable_thinking=False`, lo que reduce latencia y evita que el modelo divague en una tarea de reescritura acotada. El adaptador se carga con PEFT sobre el base, sin fusion de pesos obligatoria.

## Capacidades

- Limpieza de transcripciones de dictado en turco: eliminacion de muletillas, repeticiones y palabras cortadas.
- Resolucion de autocorrecciones: cuando el hablante se rectifica, conserva la ultima version.
- Correccion ortografica y de puntuacion manteniendo el significado y el tono.
- Correccion de nombres propios mal transcritos mediante notas en el mensaje de sistema.
- Generacion de texto conversacional (heredada del base Qwen3.5-4B).
- Soporte de plantilla de chat Qwen con control de modo pensamiento (`enable_thinking`).
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Post-procesado de dictado con Whisper: se encadena la salida cruda del ASR al adaptador para obtener texto limpio y puntuado antes de guardarlo en un documento o base de notas.
- Dictado en Windows: integracion en la aplicacion de escritorio del propio proyecto (`megazeka-dikte-app`) para limpiar en local la transcripcion del dictado del sistema.
- Transcripcion de reuniones y notas de voz: conversion de grabaciones habladas en actas legibles, eliminando titubeos y repeticiones sin perder el contenido informativo.
- Correccion de terminologia tecnica: uso de notas de sistema para mapear nombres de herramientas, librerias o productos mal reconocidos por el ASR (por ejemplo, "Vercel", "GitHub", "Obsidian").
- Asistencia clinica o de campo: limpieza de dictados donde el hablante se corrige a mitad de frase, manteniendo solo la version final de la informacion.
- Pipelines de subtitulado o documentacion: normalizacion de transcripciones antes de publicarlas, con correccion de puntuacion y mayusculas.

## Benchmarks y rendimiento

Los resultados publicados son de WER (word error rate) sobre conjuntos ciegos y sinteticos. Menor es mejor.

| Version | kor1 WER | kor2 WER | kor2 autocorreccion WER | test sintetico v1.4 WER |
|---|---:|---:|---:|---:|
| v1 | 0,112 | 0,192 | 0,517 | — |
| v1.1 | 0,057 | 0,072 | 0,129 | — |
| v1.2 | 0,059 | 0,123 | 0,292 | — |
| v1.3 | 0,071 | 0,138 | 0,356 | 0,043 |
| v1.4 | 0,061 | 0,085 | 0,187 | 0,011 |

La v1.4 mejora a la v1.3 en los conjuntos ciegos, pero la v1.1 sigue siendo la mejor en las tres metricas ciegas. El autor reporta tambien conjuntos locales no publicados (`gercek`, `gercek2`, `gercek3`, `agnogad`) sin cifras en la informacion disponible. No hay comparacion con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa ~0,1 GB; el modelo base Qwen3.5-4B en fp16 requiere en torno a 8-9 GB, y en cuantizacion de 4 bits baja a unos 3-4 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB para fp16; una RTX 3060/4060 de 8-12 GB es suficiente para la version cuantizada.
- Cabe en GPU de consumo: si, con la version GGUF o cuantizada en 4 bits.
- Despliegue: transformers + PEFT (ejemplo oficial), llama.cpp/Ollama mediante el GGUF del repo separado, y potencialmente vLLM o TGI fusionando el adaptador al base.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (2 h 22 min en L4), no de inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de limpieza de dictado en turco en la informacion proporcionada. Como referencia estructural, el adaptador comparte base con cualquier derivado de Qwen3.5-4B, pero no hay datos de rendimiento cruzado.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Megazeka-Dikte v1.4 | base ~4B + LoRA | no disponible | MIT | Post-procesado de dictado en turco |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en turco; no se garantiza un comportamiento correcto en otros idiomas.
- Entrenado con datos sinteticos generados por reglas: puede no generalizar a todos los patrones de habla real, y los conjuntos ciegos usados son limitados.
- Error conocido documentado por el autor: ante "yemekten sonra cay icelim yok turk kahvesi icelim ya da bos ver ihlamur icelim" produce "Yemekten sonra cay icelim, yok ihlamur icelim." en lugar de "Yemekten sonra ihlamur icelim."; es decir, la resolucion de autocorrecciones multiples puede fallar.
- Riesgo de alucinacion o de reescritura que altere el contenido, aunque el entrenamiento penaliza anadir informacion.
- No se documentan sesgos especificos, pero al ser un modelo de reescritura puede reflejar sesgos del base Qwen3.5-4B.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe respetarse al redistribuir.
- La version v1.4 es la primera publica; las versiones v1 a v1.3 fueron internas y no estan disponibles.
- No hay datos publicados de latencia ni de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-dikte-tr
- Version GGUF: https://huggingface.co/pandakingpunc/megazeka-dikte-tr-GGUF
- Dataset de pares: https://huggingface.co/datasets/pandakingpunc/megazeka-dikte-tr-pairs
- Repositorio GitHub: https://github.com/pandakingpunc/megazeka-dikte
- Aplicacion Windows: https://github.com/pandakingpunc/megazeka-dikte-app
- Datos de entrenamiento (MIT): https://github.com/pandakingpunc/megazeka-dikte/tree/main/data/v1.4
- Configuracion de entrenamiento: https://github.com/pandakingpunc/megazeka-dikte/blob/main/configs/v14-q35-4b.json
- Formato de mensajes: https://github.com/pandakingpunc/megazeka-dikte/blob/main/src/ortak.py
- Plantilla de chat Qwen: https://huggingface.co/unsloth/Qwen3.5-4B/blob/main/chat_template.jinja
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
