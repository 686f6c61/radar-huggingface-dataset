# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen
Pine-1-Preview-MLX-8bit es una cuantizacion multimodal en formato MLX de 8 bits del modelo Xylolabs/Pine-1-Preview, desarrollado por Xylolabs. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, mas una tabla de embeddings n-gram de 20.000 millones de parametros, afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas en coreano e ingles.

La version cuantizada conserva el codificador de vision en BF16 sin perdidas, las tablas PLE n-gram (shards 0..127) y un drafter MTP nativo de 31 tensores empaquetado en formato afino de 8 bits. El repositorio ocupa 61,2 GB y esta pensado para ejecutarse en Apple Silicon mediante mlx-lm u oMLX, con soporte de decodificacion especulativa Lightning MTP y offload de PLE a SSD.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple un modelo MoE multimodal de 35B-A3B con ventana de contexto de 1.048.576 tokens, manteniendo una fidelidad al modelo BF16 de referencia de 0,021141 de KL en WikiText-2 y un 93,76% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + Sparse Attention) + codificador de vision + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings) |
| Tipos de cuantizacion | 8-bit affine (group_size=64) con OBS; normas, routers, tensores de control y vision en BF16/FP32 |
| Idiomas soportados | Coreano e ingles (segun la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (model-vision.safetensors, model-mtp.safetensors, shards.0..127) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura hibrida MoE con 40 capas organizadas en 10 bloques de (3 x Gated DeltaNet + 1 x Sparse Attention). La dimension oculta es de 2.048; Gated DeltaNet usa 32 cabezas V y 16 QK con head dim 128, y Sparse Attention usa 16 cabezas Q y 2 KV con head dim 256. El bloque MoE cuenta con 256 expertos enrutados (8 enrutados + 1 compartido activos, dimension 512). El vocabulario es de 248.320 tokens con LM head sin atar.

El post-entrenamiento consistio en ajuste supervisado y refuerzo verificable en coreano e ingles. Incorpora un cabezal MTP nativo (K=1..3) de 31 tensores entrenado con los pesos base congelados, sin deriva de logits (0,000000), con tasas de aceptacion de token del 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3). La cuantizacion MLX-8bit aplica OBS a expertos enrutados, atencion densa, DeltaNet, expertos compartidos, tablas PLE n-gram, embeddings y lm_head, manteniendo en BF16/FP32 las normas, routers, tensores de control y pesos de vision.

## Capacidades
- Generacion de texto conversacional y razonamiento en coreano e ingles.
- Programacion y resolucion de tareas de codigo.
- Capacidades multimodales de vision mediante el codificador BF16 incluido.
- Uso de herramientas y function calling (heredado del ajuste del modelo base).
- Razonamiento multi-paso y soporte para agentes.
- Decodificacion especulativa nativa mediante el drafter MTP (K=1..3).
- Contexto largo de hasta 1.048.576 tokens.
- Modo de pensamiento segun la arquitectura Qwen4 subyacente (etiquetas think).

## Casos de uso
- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo interactivo aprovechando el contexto de 1M tokens para incluir repositorios completos y el drafter MTP para reducir latencia.
- Atencion al cliente multilingue coreano-ingles: gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens y al ajuste especifico en ambos idiomas.
- Analisis de documentos con imagenes: el codificador de vision BF16 permite extraer informacion de capturas, diagramas o PDFs renderizados dentro de un pipeline multimodal en oMLX.
- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones y razonamiento multi-paso en tareas de automatizacion, con la decodificacion especulativa acelerando la generacion de acciones.
- Procesamiento de codigo en CI/CD: integrado via mlx-lm u oMLX en scripts de revision estatica o generacion de parches, aprovechando la licencia Apache-2.0 para uso comercial.
- Investigacion en IA sobre hardware Apple: util como banco de pruebas para estudiar cuantizacion 8-bit con OBS, offload de PLE a SSD y decodificacion especulativa MTP en silicio Apple.
- Resumen y analisis de corpus largos: la ventana de 1M tokens permite resumir libros tecnicos o transcripciones extensas sin troceado agresivo.

## Benchmarks y rendimiento
La model card de la version cuantizada reporta metricas de fidelidad frente al modelo BF16 en mlx-lm:

| Metrica | Valor |
|---|---|
| Tamano | 61,15 GB |
| WikiText-2 KL | 0,021141 |
| WikiText-2 top-1 | 93,76% |
| Chat KL | 0,027666 |
| Held-out KL | 0,020919 |
| Held-out top-1 | 94,16% |
| 7-Q check | 7/7 |

La model card del modelo base incluye una tabla comparativa de benchmarks por categoria, pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K con cifras concretas.

## Requisitos de hardware
- VRAM/unified memory estimada: el checkpoint MLX-8bit ocupa 61,2 GB en disco; se recomienda offload de PLE a SSD (`qwen4_ple_ssd_offload`) en Macs donde el checkpoint supere el 70% de la memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta); no esta disenado para GPUs NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 64 GB de memoria unificada, con offload para configuraciones menores.
- Opciones de despliegue: `mlx-lm` (>= 0.32.3 con soporte Qwen4) para inferencia de texto; `oMLX` (>= 0.8.6rc1) para vision multimodal, offload PLE y decodificacion especulativa MTP. Requiere `mlx >= 0.32.5`.
- Latencia y throughput: no disponibles; la model card solo indica tasas de aceptacion del drafter MTP (82,0% K=1, 74,1% K=2, 66,4% K=3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | 35B-A3B (+20B n-gram) | 1.048.576 | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face |
| Xylolabs/Pine-1-Preview (BF16) | 35B-A3B (+20B n-gram) | 1.048.576 | Apache-2.0 | Hugging Face, pesos completos |

El modelo base Qwen4-35B-A3B es el punto de partida arquitectonico; Pine-1-Preview anade ajuste en coreano e ingles, MTP nativo y vision, y la variante MLX-8bit reduce el peso a 61,15 GB para ejecucion local en Apple Silicon.

## Limitaciones y advertencias
- Idiomas: el ajuste se limita a coreano e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos: no disponibles; no hay analisis de sesgos publicado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion (NOTICE incluido), pero conviene revisar las condiciones del modelo base Qwen4.
- Caveat de produccion: requiere versiones concretas de mlx, mlx-lm u oMLX; la vision multimodal y el offload PLE solo funcionan en oMLX, no en mlx-lm.
- Memoria: con 61,2 GB de checkpoint, en equipos con menos de 64 GB de memoria unificada es necesario el offload de PLE a SSD, con impacto en latencia.
- La cuantizacion 8-bit introduce una divergencia medible frente a BF16 (KL de 0,021141 en WikiText-2); para tareas sensibles a precision puede ser preferible el modelo completo.

## Enlaces
- Hugging Face (cuantizado): https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Hugging Face (modelo base): https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo base arquitectonico: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Organizacion en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
