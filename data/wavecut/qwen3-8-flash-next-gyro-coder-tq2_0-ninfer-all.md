# WaveCut/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all

## Resumen

Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all es una conversión en formato propietario NInfer v4 (extensión `.ninfer`, 48,08 GiB) del modelo Gyro-Coder de AgentionAI, un build de código derivado de Qwen3.8-Flash-Next. AgentionAI conserva 256 de los 512 expertos enrutados de cada capa y los almacena a 2,125 bits por peso en su formato trellis; esta conversión copia esos bloques sin una segunda cuantización, por lo que no introduce pérdida adicional respecto al GGUF de origen.

El archivo es único y contiene tres componentes: el modelo de texto, un bloque borrador MTP (multi-token prediction) para decodificación especulativa y una tabla de n-gramas (IQ4_NL, leída desde disco, 16 filas por token). El modelo solo procesa y genera texto: no incluye torre de visión. Su interés práctico radica en que permite ejecutar un MoE podado de gran tamaño en una única GPU de 24 GB, ubicando los expertos en la GPU, en memoria host o en disco según el presupuesto disponible.

La conversión la publica el usuario WaveCut y requiere el runtime NInfer-all (versión 2026-12-24.1 o posterior), disponible como binario para Linux y Windows o como imagen Docker. La licencia es la Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), pesos en formato trellis; incluye bloque MTP para decodificación especulativa |
| Parametros totales | No disponible (no se indica el número total; el modelo base tiene 512 expertos enrutados por capa, de los que se conservan 256) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65 536 tokens con `--max-context 65536` (32 768 en modo expertos en disco) |
| Tipos de cuantizacion | TQ2_0 trellis a 2,125 bits por peso (bloques copiados del GGUF de origen, sin recuantizar); tabla de n-gramas IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | NInfer v4 (`.ninfer`, archivo único de 48,08 GiB; repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) basado en Qwen3.8-Flash-Next. AgentionAI aplicó poda de expertos: de los 512 expertos enrutados de cada capa conserva 256, y los almacena a 2,125 bits por peso en su formato trellis propio. La conversión de WaveCut a NInfer v4 copia esos bloques bit a bit, sin una segunda cuantización. El archivo resultante añade un bloque borrador MTP extraído del GGUF draft de AgentionAI (`mtp-Qwen3.8-Flash-Next-draft.gguf`) y una tabla de n-gramas IQ4_NL tomada de ISTA-DASLab, que se lee desde disco (16 filas por token) y no consume VRAM.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo recibió RLHF o DPO. La decodificación especulativa se implementa mediante el bloque MTP y la tabla de n-gramas, con `--spec mtp --draft-tokens 3`; el runtime permite desactivarla con `--spec none`.

## Capacidades

- Generación de texto especializada en código: es un build «Coder» del modelo base.
- Decodificación especulativa con bloque MTP y tabla de n-gramas integrada en el archivo.
- Modo de razonamiento con etiquetas think (no confirmado para este build concreto en la información disponible).
- Ejecución server con API compatible con OpenAI en `http://localhost:8080/v1` mediante `ninfer-serve`.
- Gestión flexible de residencia de expertos: en GPU, en memoria host (`--expert-residency host`) o en disco (`--expert-residency disk`).
- Solo texto: no hay soporte de visión (sin torre de visión en el archivo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling y comportamiento de agente: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en un equipo con una sola GPU de 24 GB: el modelo puede servir como backend local de autocompletado y chat de programación con `ninfer-serve`, colocando los expertos en GPU o en host y manteniendo el contexto hasta 65 536 tokens.
- Evaluación de aproximaciones de cuantización extrema: permite medir en la práctica el impacto de 2,125 bits por peso con poda de expertos al 50 % frente a cuantizaciones estándar en tareas de código.
- Despliegue en un portátil o estación con VRAM limitada: con `--expert-residency disk` el modelo funciona con poca RAM y 32 768 tokens de contexto, a costa de mayor latencia por accesos a disco.
- Generación de código con decodificación acelerada: activando `--spec mtp --draft-tokens 3` con expertos en memoria host, la decodificación especulativa reduce el número de pasos de generación.
- Pruebas de integración en CI/CD: el contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4` expone una API de chat completions, permitiendo levantar el modelo y validarlo de forma reproducible en pipelines con GPU.
- Investigación sobre MoE con expertos externalizados: útil para estudiar el compromiso entre residencia de expertos en GPU/host/disco y el rendimiento de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el modo «expertos en GPU» está diseñado para funcionar en una única tarjeta de 24 GB con `--max-context 65536 --spec none`.
- Memoria host: el modo `--expert-residency host` necesita RAM para unos 16 GB de expertos; permite decodificación especulativa con MTP (`--draft-tokens 3`).
- Disco: el modo `--expert-residency disk` requiere poco RAM y reduce el contexto máximo a 32 768 tokens.
- Almacenamiento: el archivo pesa 48,08 GiB y el repo 51,6 GB; la tabla de n-gramas se lee desde disco, no desde VRAM.
- GPUs compatibles: el runtime publica imágenes Docker `cuda13.4` y `cuda12.9` (esta última para tarjetas Pascal y Volta).
- Runtime: NInfer-all 2026-12-24.1 o posterior, como binario Linux/Windows o contenedor Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo (TQ2_0 NInfer-all) | No disponible (256 de 512 expertos por capa) | 65 536 | TQ2_0 trellis a 2,125 bpp | `.ninfer` (48,08 GiB) | Qwen Community License 1.0 | Solo con runtime NInfer-all |
| AgentionAI Gyro-Coder GGUF (origen) | No disponible | No disponible | TQ2_0 trellis (misma) | GGUF | Qwen Community License 1.0 | GGUF estándar |
| GSQ-RCO Coder IQ1_M (WaveCut) | No disponible | No disponible | IQ1_M | NInfer-all | No disponible | NInfer-all |
| Qwen3.8-Flash-Next (base original) | No disponible | No disponible | No disponible | No disponible | Qwen Community License 1.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere exclusivamente el runtime NInfer-all 2026-12-24.1 o posterior; no es cargable en llama.cpp, vLLM, Ollama ni TGI.
- Modelo solo de texto: no incorpora torre de visión.
- Cuantización muy agresiva: 2,125 bits por peso más poda del 50 % de expertos enrutados; es esperable degradación frente al modelo original, aunque no se publican cifras.
- El modo disco reduce el contexto máximo a 32 768 tokens y penaliza la latencia por accesos a almacenamiento.
- Puede tener un modo de razonamiento con etiquetas think; no se detalla en la información disponible.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- Licencia Qwen Community License 1.0: revisar sus condiciones antes de uso comercial; el repo la etiqueta como `other`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad.
- Proyecto personal con petición explícita de patrocinio para costes de GPU; el mantenimiento del runtime no está garantizado.
- Idiomas soportados no especificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all
- Archivo de pesos: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-NInfer-all/blob/main/Qwen3.8-Flash-Next-Gyro-Coder-TQ2_0-ninferall-v4.ninfer
- Modelo base (GGUF): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Bloque MTP draft: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Tabla IQ4_NL: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Qwen3.8-Flash-Next original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.1
- Guía de configuración: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html#gyro-ggufs
- Contacto para patrocinio: https://selit.ski/#contact
