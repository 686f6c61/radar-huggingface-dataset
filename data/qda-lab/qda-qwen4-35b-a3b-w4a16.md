# qda-lab/QDA-Qwen4-35B-A3B-W4A16

## Resumen

QDA-Qwen4-35B-A3B-W4A16 es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollada por qda-lab mediante su pipeline automatizado de diseno de cuantizacion QDA (Closed-Loop LLM Quantization Design with Agents). El modelo base es un transformer de tipo Mixture-of-Experts con 56.800 millones de parametros totales (de ahi el sufijo A3B, que indica aproximadamente 3.000 millones de parametros activos por token) y capacidad de procesamiento de imagen y texto.

El objetivo del modelo es reducir el coste de despliegue del Qwen4-35B-A3B original manteniendo la precision: pasa de 113,6 GB en BF16 a 43,9 GB, un 2,6 veces mas pequeno, conservando segun el autor el 99,2 % de la precision del modelo original. Emplea cuantizacion de pesos INT4 en grupos de 128 con GPTQ y un posterior ajuste fino de las escalas de grupo mediante destilacion.

Es relevante para desarrolladores que quieran servir el modelo en hardware mas modesto (una sola H100 o H200) sin renunciar practicamente a las capacidades de razonamiento, codigo y vision del modelo original. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (image-text-to-text), con atencion lineal y mecanismo QSA |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones por token (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4 en grupos de 128 con GPTQ, escalas ajustadas por destilacion); atencion, proyecciones de atencion lineal y expertos compartidos en 8 bits; tabla PLE n-gram en FP8; routers MoE, mixers de hiperconexion, indexador QSA, embeddings, cabeza de salida, cabeza MTP y encoder de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), libreria transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal parcial, un indexador QSA, mixers de hiperconexion y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Incluye ademas un encoder de vision, lo que lo convierte en un modelo multimodal de entrada imagen-texto y salida texto.

La cuantizacion se realizo en dos fases documentadas en la model card. La primera es una construccion GPTQ sobre 1.024 secuencias de calibracion de 2.048 tokens. La segunda destila las escalas de grupo sobre 248 secuencias de 2.048 tokens. Todo el proceso se ejecuto en 2 GPU H100 de 80 GB y las recetas e insumos son publicos en el dataset `qda-lab/qda-recipe-inputs`. El checkpoint reconstruido no es bit-identico al publicado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (las respuestas de razonamiento terminan con etiquetas think).
- Resolucion de problemas matematicos de competicion (AIME, HMMT) y razonamiento cientifico de nivel experto (GPQA-Diamond).
- Generacion y comprension de codigo, incluida la resolucion de problemas de programacion competitiva (LiveCodeBench v6).
- Seguimiento de instrucciones complejas y formato (IFEval, IFBench).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision en BF16.
- Soporte de tool calling y function calling: la receta de vLLM incluye `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Decodificacion especulativa mediante cabeza MTP (desactivada por defecto en la evaluacion publicada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo obtiene 95,4 en AIME 2025 y 87,3 en GPQA-Diamond en modo thinking, por lo que es adecuado para tutoria avanzada, verificacion de demostraciones y generacion de problemas resueltos.
- Generacion de codigo en produccion: con tool calling y 72,8 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para revision automatica de parches, generacion de tests y correccion de errores.
- Agentes autonomos multi-paso: el soporte de function calling y el modo thinking permiten construir agentes que planifican, invocan herramientas y verifican resultados en tareas de larga duracion.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual.
- Atencion al cliente tecnica: el seguimiento de instrucciones (81,6 en IFEval) y el razonamiento permiten gestionar conversaciones multi-turno con respuestas precisas y consistentes.
- Despliegue en infraestructura contenida: con 43,9 GB en W4A16 cabe en una sola H100 o H200 de 80 GB, lo que permite servir el modelo en entornos con presupuesto de VRAM limitado.
- Evaluacion y benchmarking interno: util como modelo de referencia cuantizado para comparar pipelines de inferencia (vLLM) frente a la version BF16 o FP8.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo thinking, pass@1 promediado sobre 1 a 16 semillas, con vLLM 0.35.0rc1 y el mismo muestreo para todos los modelos:

| Benchmark | BF16 (113,6 GB) | QDA W4A16 (43,9 GB) | Qwen FP8 (60,2 GB) |
|---|---|---|---|
| AIME 2025 | 96,9 | 95,4 | 96,7 |
| HMMT Feb 2026 | 89,4 | 90,0 | 89,8 |
| GPQA-Diamond | 88,0 | 87,3 | 88,1 |
| IFBench | 51,7 | 52,3 | 53,3 |
| IFEval | 82,6 | 81,6 | 82,4 |
| MMLU-Pro | 84,9 | 84,7 | 84,6 |
| LiveCodeBench v6 | 75,2 | 72,8 | 72,7 |
| Promedio | 81,2 | 80,6 | 81,1 |

Configuracion de evaluacion: temperatura 1,0, top-p 0,95, top-k 20, min-p 0, sin penalizacion de presencia ni repeticion; limites de tokens nuevos entre 32.768 y 131.072 segun el benchmark; decodificacion especulativa MTP desactivada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44 GB solo para pesos; con cache KV y overhead de servicio conviene reservar 60-70 GB.
- GPU recomendadas: NVIDIA H100 (80 GB) y H200, segun la model card; una sola GPU es suficiente para los pesos.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no es suficiente para los pesos completos en esta cuantizacion. Se requeriria cuantizacion adicional o descarga a CPU/offload.
- Opciones de despliegue: vLLM con soporte Qwen4 (comando publicado con `VLLM_DISABLED_KERNELS=MacheteLinearKernel`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`). Otros motores como llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Rendimiento (promedio benchmarks) |
|---|---|---|---|---|---|
| QDA-Qwen4-35B-A3B-W4A16 | 56,8 mil M totales, ~3 mil M activos | No disponible | W4A16, 43,9 GB | Apache-2.0 | 80,6 |
| Qwen4-35B-A3B (BF16) | 56,8 mil M totales, ~3 mil M activos | No disponible | BF16, 113,6 GB | Apache-2.0 | 81,2 |
| Qwen4-35B-A3B (FP8) | 56,8 mil M totales, ~3 mil M activos | No disponible | FP8, 60,2 GB | Apache-2.0 | 81,1 |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de referencia de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida pequena pero real de precision: el promedio baja de 81,2 a 80,6 y LiveCodeBench v6 cae de 75,2 a 72,8.
- El modelo requiere vLLM con soporte Qwen4 y el flag `VLLM_DISABLED_KERNELS=MacheteLinearKernel`; no se garantiza funcionamiento en otros motores de inferencia.
- Las recetas de reconstruccion no generan pesos bit-identicos al checkpoint publicado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este checkpoint; se heredan los del modelo base Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo esta pensado para modo thinking; el uso sin razonamiento explicito puede degradar los resultados en tareas complejas.
- La fecha de creacion (diciembre de 2026) y el bajo numero de descargas (80) sugieren que es un checkpoint reciente con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qda-lab/QDA-Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper QDA: https://arxiv.org/abs/2611.23388
- Repositorio QDA: https://github.com/humanfia/qda
- Recetas e insumos de reconstruccion: https://huggingface.co/datasets/qda-lab/qda-recipe-inputs/tree/main/QDA-Qwen4-35B-A3B-W4A16
