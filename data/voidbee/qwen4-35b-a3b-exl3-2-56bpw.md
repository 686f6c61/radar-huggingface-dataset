# VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw

## Resumen

VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw es una cuantizacion EXL3 (ExLlamaV3) de 2,56 bits por peso del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. La ficha corresponde a un artefacto de cuantizacion publicado por el usuario VoidBee, no a un modelo entrenado desde cero: hereda arquitectura, capacidades y licencia (Apache 2.0) del modelo original de Qwen.

El objetivo de esta version es reducir drasticamente la huella de memoria del modelo base (35B parametros totales, ~3B activos segun la nomenclatura A3B) para permitir su despliegue en GPUs con menos VRAM, manteniendo el LM head, el encoder de vision y el modulo MTP en precisiones superiores (6 bpw y 4 bpw respectivamente) para preservar calidad en esas componentes sensibles.

Es relevante ahora porque las cuantizaciones de muy bajo bitrate (por debajo de 3 bpw) con ExLlamaV3 estan permitiendo ejecutar modelos MoE grandes en hardware de consumo, algo impensable con cuantizaciones de 4-8 bits clasicas. El repositorio ocupa 14,2 GB y los metadatos del Hub reportan 7.046.921.856 parametros en los pesos almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con encoder de vision y modulo MTP |
| Parametros totales | 35B (modelo base); 7.046.921.856 en pesos del repo cuantizado |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,56 bpw (decoder), 6 bpw (LM head), 6 bpw (vision encoder), 4 bpw (MTP); codebook `mul1`; calibracion 128 x 2048 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, libreria `exllamav3` (EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Incluye componentes adicionales mas alla del decoder: un encoder de vision (lo que indica capacidades multimodales) y un modulo MTP (Multi-Token Prediction), habitual en modelos recientes para acelerar la decodificacion especulativa. El artefacto aqui descrito no ha sido entrenado: es una cuantizacion post-entrenamiento del base.

La cuantizacion se realizo con ExLlamaV3 1.7.1 usando un esquema mixto de precision: el decoder se comprime a 2,56 bpw, mientras que el LM head y el encoder de vision se mantienen a 6 bpw y el modulo MTP a 4 bpw. El codebook `mul1` y una calibracion de 128 muestras de 2048 tokens son los parametros de cuantizacion declarados. No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidades multimodales (vision) por la presencia de un encoder de vision en la cuantizacion.
- Decodificacion especulativa acelerada mediante el modulo MTP incluido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: la cuantizacion a 2,56 bpw reduce el peso del decoder a una fraccion del original, permitiendo ejecutar un MoE de 35B en tarjetas con 16-24 GB de VRAM mediante ExLlamaV3, algo inviable con pesos en fp16 o bf16.
- Inferencia multimodal en local: al conservar el encoder de vision a 6 bpw, el modelo mantiene capacidades de analisis de imagenes con un coste de memoria reducido, adecuado para prototipos de vision-lenguaje en estaciones de trabajo.
- Generacion de codigo asistida en entornos con VRAM limitada: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y razonamiento; la version cuantizada permite integrarlo en flujos de autocompletado o revision de codigo en maquinas sin GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad de EXL3 a 2,56 bpw frente a cuantizaciones de 4-8 bits del mismo modelo base.
- Servicio de chat multi-turno en local: con ExLlamaV3 como backend, se puede levantar un servidor de inferencia para asistencia conversacional en un unico equipo.
- Aceleracion de throughput con MTP: el modulo MTP a 4 bpw permite decodificacion especulativa, util en escenarios de generacion larga donde la latencia por token es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 14,2 GB, por lo que el modelo cuantizado cabe en GPUs de 16 GB (con margen ajustado para cache KV) y comodamente en 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) con contexto reducido; A100/H100 para contextos largos y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores, dependiendo de la longitud de contexto y del tamano de la cache KV.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato), y a traves de sus integraciones habituales (por ejemplo, servidores compatibles con la API de ExLlamaV3). No es compatible directamente con llama.cpp, Ollama o vLLM sin reconversion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,56 bpw: es esperable una degradacion de calidad frente al modelo base en tareas sensibles, aunque no se aportan mediciones.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-22; no hay evidencia publica de validacion por parte de la comunidad.
- No se dispone de informacion sobre idiomas soportados, contexto maximo ni benchmarks.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo original Qwen/Qwen4-35B-A3B antes de uso comercial.
- El formato EXL3 requiere ExLlamaV3; no es portable a otros runtimes sin reconversion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben asumirse los del modelo base.
- El modulo MTP a 4 bpw y el encoder de vision a 6 bpw pueden introducir artefactos propios de la cuantizacion en esas componentes.

## Enlaces

- Hugging Face: https://huggingface.co/VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
