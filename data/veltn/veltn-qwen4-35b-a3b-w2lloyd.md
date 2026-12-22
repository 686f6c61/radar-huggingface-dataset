# Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd

## Resumen

VELTN-Qwen4-35B-A3B-W2Lloyd es una version cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Veltn. Se distribuye como un conjunto de 33 shards en formato `.npz` (con un manifiesto y un cargador Python propio, `veltn_loader.py`) que, segun el autor, ocupan 26,46 GB (24,64 GiB) frente a los 114 GB del modelo base en BF16, lo que supone una reduccion del 76,8 %. La ficha del repositorio declara que el modelo conserva una fidelidad de pesos del 96,52 % medida como similitud coseno, y que mantiene las capacidades multimodales (texto, imagen y video) y el contexto de 1M tokens del modelo base.

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, al que el autor anade, segun sus propias cifras, 20B de parametros N-Gram y 2B de MTP (multi-token prediction), alcanzando 57B totales. La cuantizacion emplea un motor propietario denominado VELTN W2-Lloyd ULTRA, que el autor describe como de precision mixta adaptativa y libre de datos de calibracion.

Es relevante para desarrolladores porque propone un formato de pesos alternativo al ecosistema GGUF/safetensors habitual, orientado a reducir el espacio en disco de modelos MoE grandes. Sin embargo, la ausencia de benchmarks publicados, de documentacion tecnica detallada del algoritmo de cuantizacion y de soporte en motores de inferencia estandar hace que deba tratarse como un artefacto experimental que requiere validacion independiente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de nueva generacion (next-gen MoE) multimodal, segun el autor |
| Parametros totales | 57B (35B MoE + 20B N-Gram + 2B MTP, segun el autor) |
| Parametros activos | 3B (por token, segun el autor) |
| Longitud de contexto | 1M tokens (segun el autor) |
| Tipos de cuantizacion | VELTN W2-Lloyd ULTRA (precision mixta adaptativa propietaria) |
| Idiomas soportados | Ingles (en), chino (zh), persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards `.npz` con manifiesto y cargador `veltn_loader.py`; exportacion a `.safetensors` mediante el cargador |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con soporte multimodal (texto, imagen y video) y una ventana de contexto declarada de 1M tokens. Sobre esa base, el autor anade modulos N-Gram (20B parametros) y MTP (2B parametros), aunque no se documenta en la informacion disponible como se integran en el grafo de computo ni que impacto tienen en la inferencia.

La cuantizacion se realiza con el motor VELTN W2-Lloyd ULTRA, descrito por el autor como un esquema de precision mixta adaptativa con proteccion de valores atipicos y sensibilidad por tensor, recuperacion de error residual integrada y "guardrails" automaticos de calidad por tensor. El autor afirma que el proceso es "data-free" (sin dataset de calibracion) y que soporta de forma nativa shards MoE fusionados. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento, ni sobre el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles, chino y persa.
- Procesamiento multimodal de imagen y video (pipeline declarado: `image-text-to-text`).
- Razonamiento de contexto largo, con ventana declarada de 1M tokens.
- Recuperacion mediante modulos N-Gram integrados en el modelo.
- Prediccion multi-token (MTP) para acelerar la decodificacion, segun el autor.
- Capacidades de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada (no se documentan explicitamente).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: la ventana declarada de 1M tokens permitiria procesar libros completos, expedientes o bases de codigo en una sola pasada, aunque la eficacia real a esa longitud no esta verificada.
- Procesamiento de video e imagen en pipelines de vision por computador: el pipeline `image-text-to-text` y la modalidad de video declarada permiten generar descripciones, resumenes o respuestas sobre contenido visual.
- Despliegue en entornos con VRAM limitada: con 26,46 GB de pesos, el modelo podria cargarse en GPUs de 48 GB (A6000, L40S) o, con offloading parcial, en GPUs de 24 GB, algo inviable con la version BF16 de 114 GB.
- Prototipado de investigacion sobre cuantizacion: util para comparar la fidelidad coseno declarada (96,52 %) frente a otros esquemas de cuantizacion en tareas de evaluacion propias.
- Atencion multilingue en ingles, chino y persa: adecuado para aplicaciones que requieran esos tres idiomas, aunque no se documenta calidad por idioma.
- Archivado y distribucion de modelos grandes: el formato `.npz` fragmentado en 33 shards facilita la transferencia y el almacenamiento en repositorios con limites de tamano por fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de compresion y fidelidad de pesos, no de rendimiento en tareas:

| Metrica | Valor declarado |
|---|---|
| Huella en disco (medida) | 26,46 GB (24,64 GiB) |
| Reduccion frente a BF16 (114 GB) | 76,8 % |
| Factor de compresion frente a BF16 | 4,31x |
| Reduccion frente a FP8 (60,2 GB) | 56,0 % |
| Reduccion frente a INT4/MXFP4 (36 GB) | 26,5 % |
| Fidelidad de pesos (coseno) | 96,52 % |
| Compresion por shard MoE fusionado | 84,4 % (3,22 GB a 478 MB) |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 26,46 GB solo para pesos; con overhead de activaciones y cache KV para contexto largo, se recomienda un minimo de 32 GB y, para contexto de 1M tokens, varios cientos de GB de memoria o tecnicas de offloading.
- GPUs recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para inferencia completa; A6000 48 GB como opcion de gama profesional.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin offloading a CPU o cuantizacion adicional, ya que los pesos solos superan los 24 GB.
- Opciones de despliegue: el repositorio solo distribuye un cargador propio (`veltn_loader.py`) que reconstruye shards a PyTorch FP16 o exporta a `.safetensors`. No hay soporte documentado en vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-Qwen4-35B-A3B-W2Lloyd | 57B totales / 3B activos (segun el autor) | 1M | `.npz`, 26,46 GB | Apache 2.0 | Hugging Face, cargador propio |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1M | safetensors, 114 GB en BF16 | Apache 2.0 | Hugging Face, ecosistema estandar |
| VELTN-K3-2.8T-W2Lloyd | 2,8T totales / 104B activos | no disponible | `.npz`, ~754 GB | no disponible | Hugging Face, mismo autor |
| VELTN-Qwen3.5-397B-A17B-W2Lloyd | 397B totales / 17B activos | no disponible | `.npz`, ~122 GB | no disponible | Hugging Face, mismo autor |

La comparativa con alternativas de cuantizacion estandar (GGUF Q2_K, AWQ, GPTQ) solo puede hacerse a partir de las afirmaciones del autor, que situa a VELTN entre un 26 % y un 51 % por debajo de las cuantizaciones de 4 bits en tamano. No hay datos independientes que confirmen esas cifras ni la fidelidad funcional resultante.

## Limitaciones y advertencias

- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas, vision), por lo que la calidad real del modelo cuantizado frente al base es desconocida.
- La fidelidad de pesos del 96,52 % (coseno) es una metrica agregada que no garantiza el mantenimiento del rendimiento en tareas concretas; una perdida del 3,5 % en pesos puede traducirse en degradaciones mayores en generacion.
- El formato `.npz` y el cargador `veltn_loader.py` son propietarios y no estan integrados en vLLM, llama.cpp, Ollama, TGI ni transformers; el despliegue en produccion requeriria desarrollar integraciones propias.
- El motor de cuantizacion VELTN W2-Lloyd ULTRA es propietario y no se documenta su algoritmo, lo que impide auditar el proceso de compresion.
- El autor anade 20B de parametros N-Gram y 2B de MTP sobre el modelo base; no se explica como se entrenaron ni como afectan a la inferencia, y no hay verificacion independiente de esas cifras.
- Los idiomas soportados se limitan a ingles, chino y persa; el rendimiento en castellano no esta documentado ni garantizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es esperable un comportamiento similar al del modelo base, pero sin datos.
- Sesgos conocidos: no documentados.
- Aunque la licencia es Apache 2.0, el uso comercial del cargador y del motor propietario puede estar sujeto a condiciones no detalladas en la informacion disponible; conviene revisar el fichero LICENSE y los terminos del proyecto VELTN.
- El repositorio tiene un numero muy bajo de descargas (270) y likes (2), y fue creado en diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- VELTN-K3-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- VELTN-GLM-5.3-753B-W2Lloyd: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- VELTN-Qwen3.5-397B-A17B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- VELTN-Qwen3.8-2.4T-A95B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd
- VELTN-K3.1-Pro-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3.1-Pro-2.8T-W2Lloyd
