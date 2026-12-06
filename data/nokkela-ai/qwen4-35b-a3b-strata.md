# nokkela-ai/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una redistribucion cuantizada del modelo Qwen4-35B-A3B, publicado por el equipo Qwen de Alibaba, empaquetada por nokkela-ai para su motor de inferencia Strata. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento y codigo. Esta version concreta no modifica los pesos de forma sustancial: los reempaqueta en tres "packs" de cuantizacion (Compact, Balanced y Ultra) junto con una tabla de lookup (PLE) y un fichero borrador opcional para decodificacion especulativa.

La relevancia de esta publicacion radica en el objetivo de despliegue en hardware de consumo: segun la model card, los tres packs arrancan en una GPU con 6 GB de VRAM o en un Mac con 16 GB de memoria unificada, y escalan en velocidad con mas memoria. El autor reporta fidelidad respecto al modelo original (BF16) medida sobre 36 prompts: Ultra reproduce el siguiente token del original el 97,6 % de las veces, Balanced el 96,8 % y Compact el 89,3 %.

La licencia declarada es Apache 2.0 y el repo ocupa 96,9 GB. El dato de parametros reportado en safetensors (20.480.395.008) no coincide con los 35.000 millones del nombre del modelo base; esto es coherente con que el repo contiene artefactos cuantizados y no los pesos completos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 20.480.395.008 reportados en safetensors del repo |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tres packs propietarios de Strata (Compact 11,49 GB, Balanced 22,64 GB, Ultra 28,08 GB); tabla PLE en Q4 (11,52 GB) y Q8_0 (21,76 GB); fichero MTP opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario del motor Strata) y `.gguf` (tabla PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: de los 35.000 millones de parametros, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por paso de decodificacion manteniendo la capacidad del modelo completo. La model card de esta redistribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base original.

La innovacion principal de esta publicacion es el empaquetado para el motor Strata: los pesos se dividen en tres packs de distinta fidelidad y se complementan con una tabla de lookup (PLE) que se mantiene fuera de la VRAM y se lee desde RAM o disco. Ademas se incluye un fichero MTP (multi-token prediction) opcional que actua como modelo borrador para decodificacion especulativa, acelerando la generacion. El autor documenta la fidelidad de cada pack frente al original en BF16 mediante comparacion token a token sobre 36 prompts y 5.760 tokens generados, con metricas de coincidencia del siguiente token, solapamiento del top-5, divergencia KL y tasa de cambio de palabras "seguras" (probabilidad >= 90 % en el original).

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (activado por defecto) y sin thinking, con hiperparametros recomendados distintos para cada modo.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante fichero MTP opcional para reducir latencia.
- Ejecucion en hardware de consumo con gestion hibrida de memoria (VRAM + RAM + disco).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta redistribucion.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en equipos de desarrollo: un investigador puede ejecutar el pack Compact en una GPU de 12 GB para validar prompts e ideas antes de pasar a infraestructura mayor, con la ventaja de no requerir cuenta ni servicio en la nube.
- Asistentes de codigo en estacion de trabajo: con el pack Balanced en una GPU de 24 GB, el modelo puede generar y revisar codigo en local sin enviar codigo propietario a terceros.
- Despliegue en portatiles Mac con memoria unificada: el pack Compact arranca en Mac con 16 GB, lo que permite usar el modelo en movilidad para redaccion tecnica y resumen de documentos.
- Generacion de texto con modo thinking para tareas de razonamiento: el modo thinking por defecto (temperature 1.0, top_p 0.95) esta pensado para problemas que requieren cadenas de razonamiento largas, como analisis de requisitos o depuracion logica.
- Reduccion de latencia en produccion con MTP: el fichero borrador opcional permite decodificacion especulativa, util en servicios interactivos donde el tiempo hasta el primer token y la velocidad de generacion son criticos.
- Experimentacion con cuantizacion y evaluacion de fidelidad: los tres packs con metricas publicadas de coincidencia token a token permiten estudiar el impacto de la cuantizacion en la calidad de salida sobre un mismo modelo base.
- Uso en entornos con restricciones de privacidad: al ejecutarse integramente en local y con licencia Apache 2.0, encaja en flujos donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cada pack respecto al modelo original en BF16:

| Pack | Mismo siguiente token | Top-5 del original en top-5 del pack | Deriva (KL) | Cambia palabra segura |
|---|---:|---:|---:|---:|
| Ultra (28,08 GB) | 97,622 % | 100,000 % | 0,013379 | 0,04 % |
| Balanced (22,64 GB) | 96,788 % | 99,983 % | 0,026649 | 0,13 % |
| Compact (11,49 GB) | 89,288 % | 99,514 % | 0,213052 | 3,69 % |

El prompt mas dificil de los 36 obtuvo 91,87 % (Ultra), 90,62 % (Balanced) y 75,62 % (Compact). El autor advierte que se trata de un unico conjunto de 36 prompts y no representa el comportamiento en todo tipo de tareas.

## Requisitos de hardware

- VRAM minima: 6 GB en GPU, o 16 GB de memoria unificada en Mac, para cualquiera de los tres packs.
- GPU recomendadas por pack: Compact en 12 GB, Balanced en 24 GB, Ultra en 32 GB.
- Tamano de descarga por pack: 11,49 GB (Compact), 22,64 GB (Balanced), 28,08 GB (Ultra).
- Fichero adicional obligatorio: tabla PLE de 11,52 GB (Q4) o 21,76 GB (Q8_0, para equipos con RAM abundante); no consume VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 12, 24 y 32 GB segun el pack; con menos memoria el motor lee desde RAM o disco a costa de velocidad.
- Opciones de despliegue: motor Strata (aplicacion de escritorio para Windows, Linux y Mac, o CLI `strata launch`); requiere Strata 0.2.26 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que con menos memoria las respuestas son mas lentas pero, en sus pruebas, identicas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata | 35B (MoE) | ~3B | No disponible | Apache 2.0 | `.strata`, `.gguf` (PLE) | Cuantizacion propietaria para motor Strata |
| Qwen4-35B-A3B (original) | 35B (MoE) | ~3B | No disponible | Apache 2.0 | safetensors (BF16) | Referencia de fidelidad; requiere hardware mayor |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El pack Compact pierde calidad de forma apreciable: cambia el 3,69 % de las palabras "seguras" y su deriva KL (0,213) es un orden de magnitud superior a la de Balanced y Ultra.
- Las metricas de fidelidad se basan en un unico conjunto de 36 prompts; no hay evidencia sobre su comportamiento en tareas largas, codigo o matematicas.
- El formato `.strata` es propietario y solo lo interpreta el motor Strata; no es portable a otros runners sin conversion.
- El fichero PLE es obligatorio y anade 11,52 GB (o 21,76 GB) de descarga y almacenamiento adicionales.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si el autor original anade restricciones adicionales.
- El dato de parametros en safetensors (20.480.395.008) no cuadra con los 35B nominales; conviene validar la integridad de los artefactos antes de usarlos en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Strata en GitHub: https://github.com/Niko1221/Strata
- Descargas de Strata: https://github.com/Niko1221/Strata/releases/latest
