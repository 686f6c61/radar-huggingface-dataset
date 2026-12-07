# peasantsmith/Inkling-2-Mini-exl3-4.0bpw

## Resumen

Inkling-2-Mini-exl3-4.0bpw es una cuantizacion EXL3 de 4 bits del modelo multimodal Thinking Machines Inkling-2-Mini, publicada por el usuario peasantsmith (cuantizacion realizada por needmorevram) para su uso con la libreria exllamav3. El modelo base es un transformer con mezcla de expertos (MoE) de tipo conversacional y vision-lenguaje, con licencia Apache 2.0. Esta version empaqueta los pesos en formato EXL3 a 4.0 bits por peso en las capas del decodificador, con la cabeza de salida a 8 bpw, los embeddings en FP16 y la torre de vision a 6 bpw, ocupando 14,6 GB en disco.

La relevancia de esta publicacion es practica: ofrece una ruta de inferencia de alto rendimiento en GPU de consumo (medida en una RTX 3090) con perdida de calidad muy contenida respecto al checkpoint NVFP4 de referencia. Incluye ademas la cabeza de borrador DSpark (multi-token prediction) que permite decodificacion especulativa, con aceleraciones de hasta 1,86x en cargas agenticas de codigo.

El modelo cuenta con 7.285.686.544 parametros totales segun los safetensors del repositorio. No se dispone de informacion detallada sobre la longitud de contexto, el numero de parametros activos ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (texto + imagen) |
| Parametros totales | 7.285.686.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (decodificador), 8 bpw (cabeza de salida), FP16 (embeddings), 6 bpw (torre de vision), 4 bpw (cabeza borrador DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3 1.6.9 o superior) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos orientado a conversacion y a tareas imagen-texto. Esta cuantizacion parte del checkpoint oficial NVFP4 y aplica cuantizacion EXL3 capa a capa: 4.0 bpw en las capas del decodificador, 8 bpw en la cabeza de salida, embeddings sin cuantizar en FP16, 6 bpw en la torre de vision y 4 bpw en la cabeza borrador DSpark (multi-token prediction). La calibracion se realizo con la traza de autocalibracion de turboderp (250 filas, 433.932 tokens de chat con respuestas de razonamiento del propio modelo), lo que ajusta los parametros de cuantizacion al dominio conversacional.

La innovacion tecnica destacable es la inclusion de la cabeza DSpark para decodificacion especulativa, que exllamav3 puede activar con los modos `--mtp --dynamic_draft`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): entrada de imagenes junto con prompts de texto.
- Razonamiento con modo de pensamiento (la model card menciona respuestas de razonamiento del propio modelo y trazas con reasoning activado).
- Generacion de codigo, incluyendo escenarios agenticos de programacion.
- Traduccion entre idiomas.
- Generacion creativa de texto.
- Decodificacion especulativa mediante la cabeza DSpark incluida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no confirmadas explicitamente, aunque la model card menciona cargas "agentic" en las pruebas de velocidad.

## Casos de uso

- Asistente conversacional en local: el modelo puede mantener dialogos multi-turno en una GPU de consumo gracias a su tamano de 14,6 GB en disco y su rendimiento de generacion superior a 100 tokens/s en una RTX 3090, lo que permite respuestas interactivas sin depender de la nube.
- Programacion asistida en IDE o pipelines de CI/CD: con velocidades de generacion de 98,2 tokens/s en tareas de coding y aceleracion especulativa de 1,86x en cargas agenticas de codigo, es adecuado para autocompletado y generacion de parches en herramientas de desarrollo.
- Analisis de imagenes con descripcion textual: al soportar entrada imagen-texto, puede emplearse para generar descripciones, responder preguntas sobre capturas o extraer informacion de documentos escaneados.
- Traduccion automatica: la model card reporta velocidades de 92,1 tokens/s en traduccion (112,8 con DSpark), lo que lo hace viable para traduccion de documentos o subtitulado en local.
- Generacion creativa de contenido: con 95,6 tokens/s en generacion creativa, sirve para redaccion de borradores, resumenes y textos de marketing en entornos con requisitos de privacidad.
- Despliegue en servidor de inferencia con tabbyAPI: configurando `draft_mode: mtp` se obtiene la aceleracion especulativa en un endpoint compatible con OpenAI, util para equipos que ya usan esa pila.
- Prototipado de agentes que combinan vision y codigo: la combinacion de torre de vision y capacidad de codigo permite construir asistentes que interpretan diagramas o interfaces y generan codigo a partir de ellos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, ofrece metricas de fidelidad de cuantizacion frente al checkpoint NVFP4 de referencia y de velocidad en una RTX 3090.

| Metrica (WikiText-2 test, 155.496 tokens) | Valor |
|---|---|
| Coincidencia top-1 con NVFP4 | 95,80% ± 0,05 |
| Top token de NVFP4 dentro del top-5 EXL3 | 99,976% |
| KLD media | 0,00988 |
| Perplejidad NVFP4 | 5,9363 |
| Perplejidad EXL3 | 5,9651 (+0,49%) |
| Cambio medio en probabilidad del token correcto | -0,13% |

| Metrica (chat held-out, 38.874 tokens) | Valor |
|---|---|
| Coincidencia top-1 con NVFP4 | 95,91% ± 0,10 |
| KLD media | 0,01653 |
| Perplejidad NVFP4 | 2,5612 |
| Perplejidad EXL3 | 2,5737 (+0,49%) |

| Velocidad en RTX 3090 | EXL3 4.0 bpw | NVFP4 GGUF |
|---|---|---|
| Procesamiento de prompt 1.024 tokens (t/s) | 2.658 | 1.998 |
| Procesamiento de prompt 8.192 tokens (t/s) | 3.587 | 1.784 |
| Generacion a profundidad 0 (t/s) | 105,3 | 83,6 |
| Generacion a profundidad 7.936 (t/s) | 102,0 | 80,2 |

| Decodificacion especulativa DSpark | Sin borrador | Con DSpark | Aceleracion |
|---|---|---|---|
| Agentico, codigo | 88,6 t/s | 165,1 t/s | 1,86x |
| Agentico, curl | 81,1 t/s | 126,6 t/s | 1,56x |
| Traduccion | 92,1 t/s | 112,8 t/s | 1,22x |
| Creativo (con razonamiento) | 97,1 t/s | 109,4 t/s | 1,13x |
| Coding | 98,2 t/s | 98,7 t/s | 1,00x |
| Creativo | 95,6 t/s | 90,6 t/s | 0,95x |

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GB para los pesos mas la cache KV; con contexto de 8.192 tokens y cache de 16.384 el consumo se situa por encima de los 15 GB, por lo que una GPU de 16 GB es el minimo practico y 24 GB ofrece margen comodo.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) como opciones de consumo; A100 o H100 para despliegues multiusuario.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM (RTX 4080, 4090, 3090, A4000 de 16 GB).
- Opciones de despliegue: exllamav3 1.6.9 o superior (ejemplo `examples/chat.py`), tabbyAPI con `draft_mode: mtp`, y la utilidad `eval/perf.py` para medir rendimiento.
- Latencia y throughput: en RTX 3090, generacion de 102 a 105 tokens/s segun profundidad de contexto; procesamiento de prompt de 2.658 a 3.587 tokens/s en contextos de 1.024 a 8.192 tokens; con DSpark se alcanzan 165,1 tokens/s en cargas agenticas de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-exl3-4.0bpw (este) | 7,29 B | EXL3 4.0 bpw | no disponible | Apache 2.0 | Cuantizacion EXL3 con DSpark; 105 t/s en RTX 3090 |
| Inkling-2-Mini NVFP4 GGUF (ggml-org) | 7,29 B (base) | GGUF NVFP4 | no disponible | Apache 2.0 | Referencia de calidad; 83,6 t/s en RTX 3090 con llama.cpp |
| Inkling-2-Mini (base, thinkingmachines) | 7,29 B | safetensors | no disponible | Apache 2.0 | Pesos originales sin cuantizar |
| turboderp/Inkling-2-Mini-exl3 | 7,29 B (base) | EXL3 | no disponible | Apache 2.0 | Calibracion de origen; esta version reutiliza su traza |

No se dispone de datos de benchmarks estandar para comparar el rendimiento de tareas con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: la perplejidad aumenta un 0,49% en WikiText-2 y un 0,49% en chat held-out, y el token top-1 coincide con NVFP4 en aproximadamente el 95,9% de los casos.
- La decodificacion especulativa DSpark puede ralentizar cargas creativas (0,95x en generacion creativa), por lo que conviene activarla solo en escenarios agenticos o de codigo.
- Requiere exllamav3 1.6.9 o superior; versiones anteriores no cargaran el modelo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada; se recomienda consultar la model card del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion al modelo base y a los autores de la cuantizacion.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que impide garantizar el comportamiento en conversaciones muy largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Inkling-2-Mini-exl3-4.0bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de referencia de turboderp: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- GGUF NVFP4 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Perfil del autor de la cuantizacion: https://huggingface.co/needmorevramog
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
