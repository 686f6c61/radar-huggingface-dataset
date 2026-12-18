# Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF

## Resumen

`Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` es una cuantizacion GGUF del modelo multimodal `google/gemma-4-26B-A4B-it`, una arquitectura Mixture-of-Experts (MoE) de 26B parametros totales con aproximadamente 4B activos por token. La cuantizacion, desarrollada por Qtensor (ZeroFold), emplea una mezcla sensible de precisión MXFP4 + IQ3_S + Q8_0 sin reentrenamiento, empaquetada en un archivo de 12,54 GiB mas un proyector de vision `mmproj-Q8_0.gguf` de 0,75 GiB.

El objetivo es claro: hacer viable un modelo MoE multimodal de 26B en GPUs de consumo de 16 GB (RTX 5080, 4080, etc.) manteniendo una precision competitiva (88% en MATH-500 con evaluacion SymPy y 96% en HumanEval, segun el autor). Esto lo posiciona como una opcion practica para despliegues edge con vision integrada en `llama.cpp`, LM Studio y Ollama, sin necesidad de infraestructura de servidor.

Su relevancia actual radica en que demuestra que las tecnicas de cuantizacion mixta por capa permiten conservar capacidades de razonamiento y codigo en un modelo MoE multimodal dentro de un presupuesto de VRAM de 16 GB, algo que las cuantizaciones uniformes de 4 bits suelen degradar de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (A4B, segun nombre del modelo base) |
| Longitud de contexto | 8192 tokens configurados en los ejemplos; modelo base con contexto mayor (no especificado en la info) |
| Tipos de cuantizacion | MXFP4 + IQ3_S + Q8_0 (mixta por sensibilidad); proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (12,54 GiB) + `mmproj-Q8_0.gguf` (0,75 GiB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer Mixture-of-Experts multimodal con 26B parametros totales y ~4B activos por token, disenado para procesar texto e imagenes (pipeline `image-text-to-text`). La cuantizacion GGUF de Qtensor es "training-free, zero-retraining": no se ha reentrenado el modelo, sino que se ha aplicado una asignacion de precision sensible por capa y por tensor, combinando MXFP4 (formato de 4 bits de bloque) en las capas mas tolerantes, IQ3_S en las capas criticas para preservar calidad, y Q8_0 para embeddings y componentes sensibles. El proyector visual se mantiene en Q8_0 para no degradar la entrada de imagen.

Segun el autor, la cuantizacion esta calibrada para GPUs de consumo de 16 GB con `llama.cpp` (CUDA 13.5), LM Studio y Ollama. El modelo base fijado corresponde al SHA `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. No se dispone de informacion sobre el dataset de entrenamiento, tokens vistos, ni si hubo RLHF/DPO en el modelo base mas alla de la informacion publica de Google.

## Capacidades

- Generacion de texto conversacional e instruccional (variante `-it`).
- Razonamiento matematico y de cadena de pensamiento (CoT), con evaluacion reportada en MATH-500.
- Generacion de codigo (evaluado en HumanEval con 48/50 en el sandbox del autor).
- Vision: entrada de imagen y texto (image-text-to-text) mediante el proyector `mmproj-Q8_0.gguf`.
- Compatibilidad con `llama.cpp`, LM Studio y Ollama; endpoint compatible con OpenAI en Ollama (`http://localhost:11434`).
- Soporte de plantilla de chat Jinja (`--jinja`) en `llama.cpp`.
- Capacidades de agente y tool calling: no confirmadas explicitamente en la informacion disponible.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de vision en escritorio: el modelo puede procesar imagenes junto con texto (p. ej. capturas de pantalla, diagramas tecnicos) en una GPU de 16 GB, gracias al proyector `mmproj-Q8_0.gguf` y a los 8192 tokens de contexto configurados.
- Generacion de codigo en local: con 96% en HumanEval segun el autor, es adecuado para autocompletado, generacion de funciones y scripts Python en entornos de desarrollo sin conexion a la nube.
- Razonamiento matematico asistido: util para resolver problemas de nivel competicion (MATH-500 Levels 3-5) con CoT, integrable en herramientas de estudio o tutoria automatizada.
- Chat conversacional con plantilla Jinja: soporta conversaciones multi-turno mediante `--jinja` en `llama.cpp`, apto para prototipos de atencion al cliente en local.
- Despliegue edge en Ollama/LM Studio: al caber en 16 GB con 100% de capas en GPU (`-ngl 99 --fit off`), es una opcion para estaciones de trabajo sin servidor dedicado.
- Evaluacion y benchmarking reproducible: el autor publica trazas Parquet por problema en `Qtensor/gemma-4-edge-benchmarks`, lo que permite reproducir y comparar resultados en pipelines de investigacion.
- Prototipado de agentes multimodales: combinando vision y generacion de texto en un solo modelo, sirve para demos de analisis de documentos o imagenes con bajo presupuesto de VRAM.

## Benchmarks y rendimiento

Resultados reportados por el autor en RTX 5080 (16 GB, Windows WDDM), decodificacion greedy, contexto 8192, `enable_thinking=False`:

| Variante / Runtime | Disco (GiB) | GPU pico 8K (GiB) | tok/s 512 / 8K | MATH-500 (SymPy) | HumanEval (50) | CoT 4K |
|---|---|---|---|---|---|---|
| `QTensor-16G-MXFP4` (`-ngl 99 --fit off`, 100% GPU) | 12,54 + 0,75 | 14,418 | 163,57 / 150,28 | 88% (82% estricto) | 96% (48/50) | 4/5 |
| `QTensor-16G-MXFP4` (`--fit on`, 3 capas MoE parciales en CPU) | 12,54 + 0,75 | 13,912 | 121,87 / 117,93 | 88% (82% estricto) | 96% (48/50) | 4/5 |
| `QTensor-16G-MXFP4` (solo texto, `--fit on`) | 12,54 | 13,494 | no disponible | no disponible | no disponible | no disponible |

Comparativa declarada por el autor frente a Unsloth `UD-IQ4_NL`: +5% en MATH-500 estricto (82% frente a 77% implicito) y empate con la version nativa PyTorch `v0.04`. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,4-14,4 GiB en contexto 8K con vision activada (segun configuracion `--fit on` o `-ngl 99 --fit off`); 12,54 GiB solo para pesos de texto y 0,75 GiB para el proyector visual.
- GPU recomendadas: RTX 5080 16 GB (verificado por el autor), RTX 4080 16 GB, RTX 4090 24 GB (con margen amplio), A100/H100 para despliegues de servidor.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores; en 12 GB requeriria offload parcial de capas MoE a RAM del host.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj`), LM Studio, Ollama (`ollama run hf.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF`).
- Latencia y throughput estimados: 150,28 tok/s a 8K con 100% GPU (`-ngl 99 --fit off`); 117,93 tok/s a 8K con `--fit on` y 3 capas MoE parciales en CPU; 163,57 tok/s a 512 tokens con 100% GPU.
- Consejos del autor: usar `--fit-target 512` o KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) para contextos de 16K+ o cuando otros procesos comparten VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` | 26B totales, ~4B activos (MoE) | 8192 (configurado) | MATH-500 88% SymPy, HumanEval 96% | Apache-2.0 | GGUF en HF; llama.cpp, LM Studio, Ollama |
| `google/gemma-4-26B-A4B-it` (original) | 26B totales, ~4B activos (MoE) | no disponible | Referencia base; cuantizacion reporta empate con PyTorch `v0.04` | Gemma 4 License | Pesos originales en HF |
| Unsloth `UD-IQ4_NL` (mismo base) | 26B totales, ~4B activos (MoE) | no disponible | MATH-500 estricto ~77% (5 puntos por debajo del autor) | Apache-2.0 (derivada) | GGUF en HF |
| `Qtensor/gemma-4-26b-a4b-it-qtensor` (PyTorch/Triton) | 26B totales, ~4B activos (MoE) | no disponible | Empate con la version GGUF | Apache-2.0 | Pesos PyTorch en HF |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base `google/gemma-4-26B-A4B-it`.
- Riesgo de alucinacion: presente como en cualquier LLM; el autor reporta 0 bucles de repeticion y 0 NaN en las pruebas de CoT 4K, pero no elimina el riesgo en dominios abiertos.
- Limitaciones de contexto: los ejemplos y benchmarks usan 8192 tokens; para 16K+ se recomienda KV cache cuantizada o `--fit-target 512`, con posible offload de capas MoE a CPU.
- Limitaciones de idioma: no se especifican idiomas soportados en la informacion disponible; la variante `-it` del modelo base esta orientada a instrucciones, pero no se confirma cobertura multilingue.
- Restricciones de licencia: la model card declara Apache-2.0 pero enlaza a la licencia Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los terminos de uso comercial de Gemma 4 antes de produccion, ya que pueden imponer condiciones adicionales.
- Caveat de produccion: la cuantizacion es training-free y no ha sido validada por Google; los benchmarks son del autor y no independientes. En Windows con `--fit on` por defecto se produce offload parcial de 3 capas MoE a CPU, con caida de throughput (~117,93 frente a 150,28 tok/s).
- Vision en Ollama: el autor indica que para entrada multimodal con `mmproj-Q8_0.gguf` se use `llama.cpp` o LM Studio directamente, ya que Ollama no gestiona el proyector en el flujo mostrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version PyTorch/Triton: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Coleccion QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
