# omaribnabdelmajid/quran-warsh-asr

## Resumen

`omaribnabdelmajid/quran-warsh-asr` es un repositorio de distribucion de pesos en formato ggml para reconocimiento automatico de habla (ASR) especializado en recitacion del Coran. No se trata de un modelo entrenado desde cero: el autor ha convertido y cuantizado los fine-tunes de Tarteel AI sobre Whisper (`tarteel-ai/whisper-base-ar-quran` y `tarteel-ai/whisper-tiny-ar-quran`) al formato ggml de whisper.cpp, anadiendo el modelo de deteccion de actividad vocal (VAD) de Silero en el mismo formato, con el objetivo de ejecutar ASR del Coran de forma offline en un telefono movil.

El problema que resuelve es la transcripcion de recitacion coranica en dispositivos con recursos limitados y sin conectividad. Al empaquetar los pesos en ggml cuantizado (q5_0 y q8_0) y fijar el SHA-256 de cada fichero, el autor facilita la integracion via `whisper.rn` en una aplicacion movil, con carpetas inmutables (`v2/`) para garantizar reproducibilidad de las builds.

La relevancia es acotada pero clara: es un artefacto de despliegue, no de investigacion. Aporta pesos listos para produccion movil de un dominio muy especifico (arabe coranico, con mencion explicita a la recitacion Warsh en el nombre del repositorio), con licencia Apache-2.0 y trazabilidad completa de las revisiones de origen y de las herramientas de conversion empleadas (whisper.cpp v1.9.3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a ggml |
| Parametros totales | No disponible (variantes tiny y base de Whisper; el tamano de fichero cuantizado es de 29,9 MB a 81,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper; no especificada en la model card) |
| Tipos de cuantizacion | q5_0 y q8_0 |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ggml (`.bin`) para whisper.cpp; incluye VAD Silero en ggml |

## Arquitectura y entrenamiento

Los pesos derivan de los fine-tunes de Tarteel AI sobre OpenAI Whisper en sus variantes tiny y base, especializados en recitacion coranica en arabe. Este repositorio no reentrena ni modifica los pesos: aplica el script `convert-h5-to-ggml.py` de whisper.cpp (v1.9.3, commit `371b5a7561823ab2bb32142d2751e35e7534727b`) para la conversion y la herramienta `quantize` del mismo proyecto para generar las variantes q5_0 y q8_0. Se incluyen dos tamanos (tiny y base) y dos precisiones por tamano, lo que permite ajustar el equilibrio entre precision y huella en disco.

El paquete incorpora ademas `ggml-silero-v6.2.0.bin`, el modelo de deteccion de actividad vocal de Silero en formato ggml, procedente de `ggml-org/whisper-vad` (licencia MIT). La presencia del VAD permite segmentar el audio antes de la transcripcion, algo relevante en recitacion continua. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a las model cards de Tarteel AI, no a este repositorio.

## Capacidades

- Transcripcion de voz a texto en arabe, especializada en recitacion coranica.
- Ejecucion offline en dispositivos moviles mediante whisper.cpp y `whisper.rn`.
- Deteccion de actividad vocal integrada mediante Silero VAD en formato ggml.
- Dos tamanos de modelo (tiny y base) y dos niveles de cuantizacion (q5_0 y q8_0) para ajustar precision y recursos.
- Verificacion de integridad de los pesos mediante SHA-256 fijado por la aplicacion consumidora.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento.

## Casos de uso

- Aplicacion movil de recitacion coranica offline: el modelo permite transcribir la recitacion del usuario sin conexion, usando la variante tiny q5_0 (29,9 MB) en telefonos con poca memoria y la base q8_0 (81,8 MB) cuando se prioriza precision.
- Correccion de recitacion en tiempo real: combinando el VAD de Silero con el modelo base, la aplicacion puede segmentar la recitacion y comparar la transcripcion con el texto esperado para senalar errores.
- Seguimiento de progreso en apps de memorizacion: la transcripcion permite registrar que versiculos ha recitado el usuario y detectar omisiones o sustituciones.
- Evaluacion de calidad de recitacion en entornos educativos: el modelo base q8_0 ofrece mayor fidelidad para revisar pronunciacion en clases de Coran.
- Despliegue en dispositivos sin conectividad: escuelas, mezquitas o entornos rurales donde no hay red pueden usar los pesos ggml con whisper.cpp en local.
- Integracion en pipelines de investigacion sobre ASR arabe: los pesos cuantizados permiten experimentar con whisper.cpp en entornos con recursos limitados sin necesidad de GPU.
- Prototipado rapido en escritorio: whisper.cpp acepta estos ficheros ggml directamente, lo que facilita pruebas de concepto antes de portar a movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los tamanos de fichero (29,9 MB a 81,8 MB) sugieren un consumo de memoria bajo, apto para ejecucion en CPU.
- GPU recomendadas: no disponibles; el objetivo declarado es la ejecucion en telefono movil, sin GPU dedicada.
- Cabe en GPU consumer: si, por el tamano de los pesos, aunque no se documentan requisitos concretos.
- Opciones de despliegue: whisper.cpp (v1.9.3 o compatible) y `whisper.rn` para React Native.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| omaribnabdelmajid/quran-warsh-asr | No disponible (tiny y base de Whisper) | No disponible | Apache-2.0 | ggml | Hugging Face |
| tarteel-ai/whisper-base-ar-quran | Base de Whisper | No disponible | Apache-2.0 | safetensors (H5) | Hugging Face |
| tarteel-ai/whisper-tiny-ar-quran | Tiny de Whisper | No disponible | Apache-2.0 | safetensors (H5) | Hugging Face |
| OpenAI Whisper (base) | Base de Whisper | No disponible | MIT | safetensors, ggml | Hugging Face, repositorio oficial |

La diferencia principal frente a los modelos de Tarteel AI es el formato: este repositorio entrega pesos ggml cuantizados listos para whisper.cpp, mientras que los originales estan pensados para frameworks de Python. Frente a Whisper generico, la ventaja es la especializacion en recitacion coranica; la desventaja, la cobertura limitada al arabe.

## Limitaciones y advertencias

- Dominio muy restringido: solo arabe y orientado a recitacion coranica; el rendimiento fuera de ese dominio no esta documentado.
- El nombre del repositorio menciona la recitacion Warsh, pero la model card no detalla si los pesos originales de Tarteel AI cubren especificamente esa variante; conviene verificar antes de usarlo en produccion.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no coranicos o recitacion fuera de las reglas tajwid esperadas.
- No se documentan sesgos especificos; al ser un fine-tune sobre Whisper, puede heredar sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE.txt; el VAD de Silero es MIT y los pesos originales de Whisper son MIT.
- Las carpetas `v2/` son inmutables: cualquier actualizacion se publica en una carpeta nueva, por lo que la aplicacion debe fijar el SHA-256 de cada fichero para evitar roturas.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omaribnabdelmajid/quran-warsh-asr
- Modelo base (base): https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Modelo base (tiny): https://huggingface.co/tarteel-ai/whisper-tiny-ar-quran
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- VAD Silero en ggml: https://huggingface.co/ggml-org/whisper-vad
- `whisper.rn`: no disponible como enlace en la informacion proporcionada
