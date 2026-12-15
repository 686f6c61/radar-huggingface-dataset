# roman220220/LFM3-1.7B-gptq-mlx-jang

## Resumen

LFM3-1.7B-gptq-mlx-jang es una version cuantizada del modelo LiquidAI/LFM3-1.7B de Liquid AI, preparada por el usuario roman220220 y pensada para ejecutarse en Apple Silicon mediante MLX. El modelo base es un transformer hibrido de 1.7B parametros con una ventana de contexto de 256K tokens, disenado para agentes locales, que combina convoluciones cortas con compuerta en 13 de sus 24 capas, atencion completa en 6 y atencion de ventana deslizante en 5.

La relevancia de esta conversion reside en su receta de cuantizacion mixta: GPTQ con precision por componente (8 bits en atencion y embeddings, 6 bits en convoluciones, 4 bits en MLP, grupo 64) que reduce el peso de 3,46 GB a 1,22 GB con una perdida de perplejidad de solo +6,9 % en texto y +3,0 % en codigo, frente al +44,7 % y +12,6 % que pierde la cuantizacion MLX 4-bit oficial de Liquid AI. Esto la convierte en una opcion practica para ejecutar un modelo de 256K de contexto en un Mac con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con convolucion corta con compuerta (13), atencion completa (6) y atencion de ventana deslizante (5) |
| Parametros totales | 1,7 B (modelo base); desglose en la conversion: 0,12 B atencion, 0,22 B convolucion, 1,13 B MLP, 0,26 B embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | GPTQ mixto: atencion 8 bits, convolucion 6 bits, MLP 4 bits, embeddings 8 bits (round-to-nearest), grupo 64; kernels de convolucion y normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors para MLX (libreria mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura hibrida que alterna capas de convolucion corta con compuerta (gated short convolutions) con capas de atencion, una diseno orientado a reducir el coste de inferencia en contextos largos manteniendo capacidad de modelado. La ventana de contexto es de 256K tokens. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Esta version concreta no ha sido reentrenada: es una conversion cuantizada mediante GPTQ con compensacion de error de Hessian, calibrada capa a capa sobre las salidas de las capas ya cuantizadas, usando la rejilla afin exacta de MLX con grupo 64. La calibracion empleo 128 x 512 tokens de wikitext-2 train mezclados con codigo fuente Python, ejecutada en una GPU L40S. Los codigos enteros elegidos por GPTQ se escriben directamente en los ficheros MLX sin redondeo posterior por `mlx_lm.convert`. Las embeddings estan atadas a la cabeza de salida y se cuantizan a 8 bits por redondeo al mas cercano.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y generacion de codigo, segun las mediciones de perplejidad en codigo Python del autor.
- Contexto largo de hasta 256K tokens, adecuado para tareas con documentos extensos.
- Capacidades de agente local, segun la orientacion del modelo base de Liquid AI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse integramente en un Mac con Apple Silicon mediante MLX y el servidor `mlx_lm.server`, sirviendo una API compatible con OpenAI sin que los datos salgan del equipo.
- Analisis de documentos extensos: con 256K tokens de contexto, el modelo permite resumir o consultar repositorios de documentacion, contratos o bases de codigo completas en una sola pasada.
- Generacion y revision de codigo: la perdida de perplejidad en codigo es de solo +3,0 % frente al bf16 original, lo que lo hace viable para autocompletado, explicacion de funciones y generacion de tests en entornos locales.
- Agentes de desarrollo en local: el modelo base esta orientado a agentes, y la cuantizacion permite mantener un agente residente en memoria junto a otras herramientas del flujo de trabajo.
- Prototipado de aplicaciones conversacionales: su tamano de 1,22 GB permite cargar y descargar el modelo rapidamente durante iteraciones de desarrollo en portatiles Apple Silicon.
- Clasificacion y extraccion de informacion: tareas de procesamiento de texto por lotes en local donde el coste de la API en la nube o la privacidad de los datos son restrictivos.
- Despliegue en entornos con memoria unificada limitada: equipos con 16 GB de RAM pueden alojar el modelo y dejar margen para el sistema y otras aplicaciones.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad en wikitext-2 test y en codigo Python de la biblioteca estandar (40 x 512 tokens cada conjunto, medidos de la misma forma en MLX):

| Modelo | Tamano | PPL texto | vs bf16 | PPL codigo | vs bf16 |
|---|---|---|---|---|---|
| bf16 (original) | 3,46 GB | 28,83 | — | 4,936 | — |
| Este modelo (GPTQ JANG 8/6/4, grupo 64) | 1,22 GB | 30,82 | +6,9 % | 5,082 | +3,0 % |
| Misma receta, grupo 32 (no publicado) | 1,33 GB | 30,50 | +5,8 % | 5,083 | +3,0 % |
| LiquidAI/LFM3-1.7B-MLX-4bit | 0,97 GB | 41,71 | +44,7 % | 5,559 | +12,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La velocidad de inferencia en Mac no fue medida por el autor para esta publicacion.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 1,22 GB de pesos en el formato publicado; con overhead de contexto y KV cache, el consumo real sera mayor, especialmente a 256K tokens.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. La calibracion se realizo en una NVIDIA L40S, pero la inferencia publicada es para MLX.
- Cabe en GPUs de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para contextos moderados; para 256K tokens se recomienda 16 GB o mas.
- Opciones de despliegue: `mlx_lm.server` del fork ipsupport-llc/mlx-lm (el `mlx-lm` estandar no incluye el modelo `lfm3`), o la aplicacion LLMTray para macOS. Existe una build GGUF para Ollama y llama.cpp en roman220220/LFM3-1.7B-GGUF-jang-imatrix.
- Latencia y throughput: no disponibles (no medidos por el autor en Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | PPL texto (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (LFM3-1.7B GPTQ JANG 8/6/4 MLX) | 1,7 B | 256K | 1,22 GB | 30,82 | LFM Open License v1.0 | Hugging Face, MLX |
| LiquidAI/LFM3-1.7B-MLX-4bit | 1,7 B | 256K | 0,97 GB | 41,71 | LFM Open License v1.0 | Hugging Face, MLX |
| LiquidAI/LFM3-1.7B (bf16) | 1,7 B | 256K | 3,46 GB | 28,83 | LFM Open License v1.0 | Hugging Face |
| roman220220/LFM3-1.7B-GGUF-jang-imatrix | 1,7 B | 256K | no disponible | no disponible | LFM Open License v1.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de calidad: +6,9 % de perplejidad en texto y +3,0 % en codigo frente al bf16 original.
- Requiere un fork especifico de mlx-lm (ipsupport-llc/mlx-lm); el paquete oficial no tiene soporte para la arquitectura `lfm3`, lo que anade una dependencia externa al despliegue.
- La velocidad de inferencia en Mac no ha sido medida, por lo que el rendimiento real en produccion es incierto.
- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible; el autor remite a la model card de LiquidAI/LFM3-1.7B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero aplicable como en cualquier modelo de 1,7B.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse los terminos del modelo base para uso comercial, ya que la licencia no es permisiva por defecto.
- El repositorio es una conversion de terceros sin garantia; el autor declina responsabilidad sobre salidas y comportamiento.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos.
- La model card no detalla los idiomas soportados; el comportamiento multilingue no esta garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roman220220/LFM3-1.7B-gptq-mlx-jang
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Cuantizacion MLX 4-bit oficial: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- Build GGUF: https://huggingface.co/roman220220/LFM3-1.7B-GGUF-jang-imatrix
- Fork de mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Codigo y metodologia: https://github.com/rromenskyi/quant-ternary
- Aplicacion LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
