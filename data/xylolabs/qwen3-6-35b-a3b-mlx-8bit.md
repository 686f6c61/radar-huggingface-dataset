# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.6-35B-A3B, convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. La arquitectura declarada en las etiquetas es `qwen3_5_moe`, es decir, un transformer de mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, segun indica el nombre del modelo base. La conversion es solo de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo original quedan excluidas.

El interes de esta ficha radica en que ofrece una alternativa cuantizada de alta fidelidad (KL media de 0,004650 frente a BF16 en WikiText-2 y 97,48 % de acuerdo top-1) para ejecutar un MoE de 35B en equipos con memoria unificada de Apple, sin depender de CUDA ni de GPUs dedicadas. El repositorio ocupa 36,8 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual es doble: por un lado, permite evaluar modelos MoE grandes en portatiles y estaciones Mac; por otro, la propia model card publica una comparativa interna entre cuantizaciones de 3, 4, 6 y 8 bits con metricas de divergencia KL y acuerdo top-1, lo que resulta util para decidir el compromiso entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_5_moe`), conversion MLX solo texto |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (existen variantes 3, 4 y 6 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. La conversion a MLX ha sido realizada por Xylolabs y elimina dos componentes del modelo original: la torre de vision y la capa MTP. Por tanto, esta variante es exclusivamente de texto y no conserva la capacidad de prediccion multi-token del original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card solo documenta el proceso de cuantizacion y su impacto en calidad: frente a BF16, la version 8-bit presenta una divergencia KL media de 0,004650 en WikiText-2 (97,48 % de acuerdo top-1), 0,005061 en chat (98,30 %) y 0,006632 en texto reservado (97,31 %). En una prueba de 7 preguntas, la version 8-bit acierta 6/7 frente a 7/7 del BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Modo de razonamiento activado por defecto: el modelo "piensa" antes de responder y puede desactivarse mediante `enable_thinking: false` en la configuracion de la plantilla de chat.
- Capacidad de razonamiento multi-paso derivada del modo thinking.
- Capacidad de codigo y matematicas: no documentada de forma explicita en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Vision: no soportada; la torre de vision fue eliminada en la conversion.
- Prediccion multi-token (MTP): no soportada; la capa MTP fue eliminada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` sobre memoria unificada de Apple, gestionando conversaciones multi-turno con el modo thinking activado o desactivado segun la necesidad de latencia.
- Razonamiento asistido en estaciones de trabajo sin GPU: al ser un MoE con 3B parametros activos, la latencia por token es inferior a la de un denso de 35B, lo que lo hace adecuado para tareas de analisis y redaccion interactiva en portatiles Apple Silicon.
- Generacion de texto en pipelines de procesamiento por lotes: la API de `mlx_lm.generate` permite integrarlo en scripts de generacion masiva de resumenes, clasificacion o extraccion de informacion sin infraestructura CUDA.
- Evaluacion y experimentation de cuantizaciones: la comparativa publicada entre 3, 4, 6 y 8 bits permite seleccionar el nivel de compresion adecuado segun la memoria disponible (de 16,5 GB en 3 bits a 36,8 GB en 8 bits).
- Prototipado de asistentes con modo thinking: la posibilidad de activar o desactivar el razonamiento por peticion facilita comparar respuestas directas frente a respuestas razonadas en el mismo entorno.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial e integracion en productos propietarios sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Prueba 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,83 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 (BF16: 7/7) |
| Xylolabs MLX 6-bit | 28,795 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| Xylolabs MLX 4-bit | 20,722 GB | 0,018223 | 94,534 % | 0,019602 | 96,069 % | 0,033360 | 94,157 % | 6/7 |
| Xylolabs MLX 3-bit | 16,530 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 36,8 GB en pesos de 8 bits; se requiere memoria unificada suficiente para los pesos mas la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada). No es compatible con CUDA.
- Cabe en consumer GPU: no en GPUs NVIDIA por el formato MLX; en Mac, requiere configuraciones con al menos 48 GB de memoria unificada para dejar margen a la cache KV.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (instalacion via `pip install mlx-lm==0.32.2`), con comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | Solo texto; sin vision ni MTP |
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | 28,8 GB; KL 0,005390 en WikiText-2 |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | 20,7 GB; KL 0,018223 en WikiText-2 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Incluye torre de vision y capa MTP |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion elimina la torre de vision y la capa MTP del modelo base; no es equivalente funcionalmente al Qwen3.6-35B-A3B original en tareas multimodales o de prediccion multi-token.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La prueba de 7 preguntas muestra 6/7 aciertos en 8 bits frente a 7/7 en BF16, lo que indica una perdida minima pero no nula de calidad.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos aspectos deben validarse antes de usar el modelo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni condiciones de atribucion especificas mas alla del archivo `NOTICE`.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a infraestructura CUDA sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
