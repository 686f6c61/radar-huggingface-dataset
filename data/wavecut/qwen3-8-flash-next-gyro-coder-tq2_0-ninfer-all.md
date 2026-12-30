# WaveCut/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all

## Resumen

Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all es una conversion al formato propietario NInfer v4 realizada por WaveCut sobre el modelo Gyro-Coder de AgentionAI, que a su vez es un build especializado en codigo de Qwen3.8-Flash-Next. Se trata de un transformer de tipo Mixture of Experts (MoE) con poda de expertos: AgentionAI conservo 256 de los 512 expertos enrutados de cada capa y los almacena a 2,125 bits por peso en su formato trellis (TQ2_0, sin PLE). La conversion copia esos bloques sin recuantizar.

El fichero principal pesa 21,25 GiB (22,8 GB de repositorio) e incluye el modelo de texto y un bloque MTP (multi-token prediction) para decodificacion especulativa. Necesita una tabla de n-gramas externa, compartida por todos los builds de Flash-Next, y un runtime concreto: NInfer-all 2026-12-24.1 o posterior.

Su relevancia practica es que permite ejecutar un MoE de codigo con expertos podados en una sola GPU de 24 GB, o bien repartir los expertos entre VRAM, memoria de host o disco segun el presupuesto disponible, con contexto maximo de 65.536 tokens cuando los expertos caben en GPU o en RAM. El modelo es solo de texto: no incluye torre de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con poda de expertos (256 de 512 expertos enrutados por capa) y bloque MTP para decodificacion especulativa |
| Parametros totales | no disponible (el autor no publica el recuento de parametros; 256 de 512 expertos conservados) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens con expertos en GPU o en memoria de host; 32.768 tokens con expertos en disco |
| Tipos de cuantizacion | TQ2_0 (trellis, 2,125 bits por peso), sin PLE, copiada sin recuantizar desde el GGUF de origen |
| Idiomas soportados | no disponible (el autor no publica la lista) |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | NInfer v4 (`.ninfer`); el modelo base esta en GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de Qwen3.8-Flash-Next, sobre la que AgentionAI aplico una poda de expertos que retiene la mitad (256 de 512 rutados por capa) y cuantiza esos expertos a 2,125 bits por peso mediante un esquema trellis denominado TQ2_0 noPLE. WaveCut copia esos bloques directamente al formato NInfer v4 sin una segunda cuantizacion, de modo que la perdida de precision respecto al GGUF de origen proviene unicamente del procedimiento de AgentionAI.

El fichero contiene ademas un bloque MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa, y el runtime admite una tabla de n-gramas externa (en FP8 o IQ4_NL) para acelerar la decodificacion. No hay informacion publicada sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo original o en el build Gyro-Coder.

## Capacidades

- Generacion de texto y de codigo: el build Gyro-Coder esta orientado a tareas de programacion.
- Razonamiento multi-paso y decodificacion especulativa mediante el bloque MTP y, opcionalmente, mediante la tabla de n-gramas.
- Contexto largo: hasta 65.536 tokens con expertos en GPU o en host, y 32.768 con expertos en disco.
- Ejecucion controlada del reparto de expertos entre GPU, RAM de host y disco (`--expert-residency gpu|host|disk`).
- No hay capacidades multimodal: el autor indica explicitamente que no hay torre de vision y que el modelo solo lee y escribe texto.
- No hay datos publicados sobre soporte de tool calling, function calling, modo agente, ni sobre idiomas distintos del que se derive del modelo base.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo: con 21,25 GiB de pesos y expertos en una GPU de 24 GB, se puede servir modelado de codigo con 65.536 tokens de contexto sin depender de la nube; adecuado cuando la privacidad del codigo es un requisito.
- Autocompletado y generacion en entornos air-gapped: el despliegue con `ninfer-serve` y una tabla de n-gramas local permite inferencia sin salida a Internet, util en entornos con restricciones de red.
- Experimentacion con decodificacion especulativa: el bloque MTP y la tabla de n-gramas opcional permiten medir ganancias de velocidad frente a `--spec none` en un mismo conjunto de prompts.
- Reflexion y planificacion de cambios sobre repositorios medianos: el contexto de 65.536 tokens admite pegar varios ficheros grandes o diffs extensos, util para revisiones de codigo asistidas.
- Migracion y reescritura de codigo entre lenguajes dentro de una misma sesion: el contexto largo permite mantener la definicion de la API origen y destino simultaneamente.
- Evaluacion de cuantizacion extrema (2,125 bits por peso) en cargas reales: el fichero sirve para medir la perdida de calidad que introduce TQ2_0 frente a cuantizaciones mayores del mismo modelo base en tareas de generacion de codigo.
- Despliegue en un servidor con poca VRAM: con `--expert-residency disk` el modelo opera en 32.768 tokens de contexto apoyandose en el almacenamiento, util para demos o pruebas en maquinas modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta MMLU, HumanEval, GSM8K ni mediciones de perplejidad para esta conversion.

## Requisitos de hardware

- VRAM: 21,25 GiB de pesos mas la tabla de n-gramas. Con expertos en GPU, el autor indica que el modelo cabe en una tarjeta de 24 GB.
- Tarjetas recomendadas: GPU NVIDIA de 24 GB o superior para expertos en GPU; con `--expert-residency host` se liberan 16 GB de expertos hacia la RAM de host.
- Reparto por niveles: `--expert-residency gpu` (24 GB de VRAM, sin borradores), `--expert-residency host` (requiere unos 16 GB de RAM para los expertos, permite `--spec mtp --draft-tokens 3`), `--expert-residency disk` (expertos en el fichero, pensado para poca RAM).
- Tabla de n-gramas: la version FP8 ocupa 51,9 GB y es la recomendada; la version IQ4_NL ocupa 28,9 GB y solo se aconseja si falta espacio en disco.
- Despliegue: exclusivamente NInfer-all 2026-12-24.1 o posterior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`; las tarjetas Pascal y Volta usan la etiqueta `cuda12.9`). El servidor expone una API compatible en `http://localhost:8080/v1`.
- No es compatible con vLLM, llama.cpp, TGI ni Ollama: el formato `.ninfer` solo lo carga el runtime NInfer.
- Latencia y throughput: no disponibles. El autor solo afirma cualitativamente que el modo con expertos en host y borradores MTP es mas rapido que el modo sin borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all | no disponible (256 de 512 expertos por capa) | 65.536 (GPU/host) / 32.768 (disco) | no disponible | qwen-community-license-1.0 | Solo NInfer-all |
| agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF | no disponible (256 de 512 expertos por capa) | no disponible | no disponible | no disponible | Formato GGUF (requiere runtime compatible con el formato trellis de AgentionAI) |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | no aplica (tabla de n-gramas, 28,9 GB en IQ4_NL) | no aplica | no aplica | no disponible | Complemento obligatorio de esta ficha |

## Limitaciones y advertencias

- La conversion solo funciona con NInfer-all 2026-12-24.1 o posterior; no es cargable en el ecosistema GGUF habitual (llama.cpp, Ollama, vLLM).
- Requiere una tabla de n-gramas externa adicional de 28,9 GB o 51,9 GB, lo que aumenta sustancialmente el espacio en disco y la descarga total.
- Es un modelo solo de texto: no hay torre de vision ni entrada de imagenes.
- La cuantizacion trellis a 2,125 bits por peso y la poda al 50 % de expertos implican riesgo de degradacion de calidad; no hay benchmarks publicados que cuantifiquen esa perdida.
- La licencia es la Qwen Community License 1.0 (`other` en el Hub): hay que revisar los terminos del fichero LICENSE antes de cualquier uso comercial.
- El autor no publica recuento de parametros, idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion.
- El proyecto NInfer-all depende de financiacion individual del autor; su continuidad a largo plazo no esta garantizada.
- El numero de descargas (89) y de likes (0) indica una adopcion muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all
- Modelo base (GGUF): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Bloque MTP: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.1
- Guia de configuracion: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html#gyro-ggufs
