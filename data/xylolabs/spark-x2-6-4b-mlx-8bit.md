# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantizacion en 8 bits (afina, grupo de 64) del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs en formato MLX para ejecucion nativa en Apple Silicon. El modelo base es un transformer de 4 mil millones de parametros orientado a generacion de texto y conversacion, con una ventana de contexto declarada de 32K tokens segun la tabla de hardware de la model card.

La relevancia de esta variante concreta es la eficiencia: frente a una cuantizacion en 4 bits, la 8-bit de Xylolabs mantiene una divergencia KL media de 0,008919 sobre WikiText-2 y un 96,30 % de coincidencia top-1 con la referencia BF16, mientras que ocupa 4,37 GB en disco. Esto la hace apta para Mac con 16 GB de memoria unificada manteniendo una calidad cercana al modelo original.

La ficha cubre la version 8-bit del repositorio Xylolabs/Spark-X2.6-4B-MLX-8bit (315 descargas, licencia Apache 2.0). El autor tambien publica una variante 4-bit emparejada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia "spark2_5", segun tags); detalles internos no disponibles |
| Parametros totales | 4B (segun nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parametros de la familia XHToken Spark-X2.6, etiquetado con los tags `spark2_5`, `custom_code` y `conversational`, lo que sugiere una arquitectura propia con codigo personalizado y ajuste para conversacion. No hay informacion publica disponible en la model card sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones arquitectonicas concretas.

La cuantizacion de Xylolabs aplica 8-bit affine con grupo de 64 sobre los pesos y mantiene en BF16 las normas, escalas y sesgos. La model card reporta metricas de fidelidad respecto al modelo BF16 de referencia: divergencia KL media de 0,008919 en WikiText-2 (top-1 96,30 %) y 0,002754 en prosa reservada (top-1 97,61 %). El repo incluye una comparativa con la variante 4-bit (OBS), que obtiene KL de 0,1256 en WikiText-2 (top-1 84,17 %) y 0,0613 en reserva (top-1 87,44 %).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Ventana de contexto de 32K tokens, adecuada para documentos y conversaciones largas.
- Capacidades de codigo, matematicas y razonamiento: no disponibles en la model card; no hay ninguna afirmacion explicita al respecto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: con 32K de contexto y 4,37 GB de pesos, el modelo puede gestionar conversaciones multi-turno largas directamente en un MacBook Air o mini de 16 GB sin salir del dispositivo, manteniendo la privacidad de los datos.
- Generacion de texto en aplicaciones de escritorio: integrable via `mlx_lm` o el SDK de MLX en apps macOS para resumen, redaccion y clasificacion de contenido sin dependencia de la nube.
- Chat offline y procesado de documentos confidenciales: el requisito de memoria reducido permite ejecutar el modelo en entornos aislados sin GPU dedicada ni conexion externa.
- Prototipado e investigacion en Apple Silicon: el modelo permita experimentos rapidos de inferencia y ajuste con MLX a 8 bits manteniendo fidelidad al BF16 (96,30 % top-1 en WikiText-2), ideal para evaluar variantes antes de pasar a produccion.
- Pipeline de generacion en lote (batch) en una Mac Studio: con 128-256 GB de memoria unificada se pueden servir varias instancias del modelo o procesar lotes largos dentro de la ventana de 32K.
- Comparativa de cuantizaciones: sirve como referencia para medir el compromiso calidad/tamano entre la 8-bit (4,37 GB) y la 4-bit (2,4 GB) del mismo modelo base en tareas de generacion.
- Asistente de copia/edicion de texto en aplicaciones web locales (Electron/Tauri con backend MLX) donde la baja latencia local y la ausencia de coste por token son prioritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 4,37 GB | 0,008919 | 96,30 % | 0,002754 | 97,61 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,37 GB de pesos en disco; en memoria hay que sumar la cache KV para el contexto activo. Con 16 GB de memoria unificada la model card declara ajuste a 32K de contexto.
- Hardware certificado por el autor: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24, 36, 48, 64 GB), Mac Studio (64, 128 GB) y Mac Studio Ultra (256 GB), todos con contexto soportado de 32K.
- GPU compatibles: exclusivamente Apple Silicon con MLX; no hay soporte declarado para GPU NVIDIA o AMD. No caben planes de despliegue en A100, H100 o RTX 4090 con este formato.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-8bit --prompt "Hello"`), SDK de MLX y el Model Zoo de Xylolabs. No se soportan vLLM, llama.cpp, Ollama ni TGI con estos pesos (requieren conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-8bit (Xylolabs) | 4B | 32K | MLX 8-bit (safetensors) | Apache 2.0 | Hugging Face, 315 descargas |
| Spark-X2.6-4B-MLX-4bit (Xylolabs) | 4B | 32K | MLX 4-bit | Apache 2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B (base, BF16) | 4B | no disponible | safetensors | no disponible en la informacion | Hugging Face |

La variante 4-bit reduce el tamano a 2,4 GB pero pierde calidad (top-1 de 84,17 % frente al 96,30 % de la 8-bit en WikiText-2). El modelo base BF16 ofrece la maxima fidelidad a cambio de mayor huella de memoria. No hay datos de benchmarks de tareas que permitan comparar con otros modelos de 4B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: inherente a modelos generativos; el autor no publica evaluaciones de factualidad.
- Idiomas: no se especifican los idiomas soportados; el soporte de castellano no esta garantizado.
- Cuantizacion: la 8-bit introduce una divergencia respecto al BF16 de referencia (KL 0,0089 en WikiText-2, top-1 96,30 %), por lo que hay que validar el efecto en tareas especificas.
- Compatibilidad: los pesos son MLX, es decir, solo se ejecutan en Apple Silicon; el despliegue en servidores con GPU requiere conversion o el modelo original.
- Recuento de parametros no verificado: el "4B" procede del nombre, no de un recuento oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base XHToken/Spark-X2.6-4B, no indicada en la informacion disponible.
- Contexto efectivo: la model card declara 32K en la tabla de hardware, pero no detalla como se evalua ni si degrada el rendimiento en ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
