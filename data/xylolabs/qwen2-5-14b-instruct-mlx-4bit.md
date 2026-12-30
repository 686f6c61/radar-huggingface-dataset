# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen2.5-14B-Instruct de Qwen (Alibaba), realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer de 14.000 millones de parametros con orientacion conversacional, entrenado con post-entrenamiento sobre datos de instrucciones y con soporte para generacion de texto, razonamiento, codigo y tool calling.

El valor de esta ficha reside en que permite ejecutar un modelo de 14B en equipos Apple con memoria unificada muy limitada: la cuantizacion ocupa 8,54 GB en disco (frente a los 15,69 GB de la variante de 8 bits del mismo autor) y cabe en un MacBook Air o Mac mini con 16 GB de memoria unificada, aunque con la ventana de contexto reducida a 8K en ese caso. El modelo se distribuye bajo licencia Apache 2.0 y el repositorio tiene 381 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base: Qwen/Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (segmento del nombre y modelo base; no verificado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 32K (hasta 8K con 16 GB de memoria unificada en Apple Silicon) |
| Tipos de cuantizacion | 4-bit mixta (pesos 4/6/8-bit en cuantizacion affine mixta con group size 64, norms/scales/biases en BF16); existe tambien variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible en la model card (no listados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx; tamano del repo: 8,5 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento: es una tarjeta de cuantizacion que remite al modelo base Qwen/Qwen2.5-14B-Instruct (revision `cf98f3b3`). Por tanto, los datos de entrenamiento del modelo base (composicion del dataset, volumen en tokens, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el propio procedimiento de cuantizacion: el autor indica que emplea cuantizacion affine mixta con precisiones de 4, 6 y 8 bits y grupismo de 64, manteniendo norms, scales y biases en BF16. El resultado son 8,54 GB de pesos; la model card reporta una divergencia KL media de 0,07005 y un acuerdo top-1 del 90,07 % frente a la referencia BF16 en WikiText-2, y 0,02058 de KL con 94,17 % de acuerdo top-1 en prosa reservada (held-out). La variante MLX 8-bit del mismo autor reporta 0,00175 de KL y 97,45 % de top-1 en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y resolucion de problemas (capacidades heredadas del modelo base).
- Generacion y comprension de codigo.
- Matematicas y calculo simbolico basico (heredado del modelo base).
- Tool calling y function calling (capactorias del modelo base; no documentadas en la model card de la cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada (la tarjeta no lista idiomas).
- No se documenta soporte de vision, audio ni modo de razonamiento explicito en esta cuantizacion.
- Ejecucion local en Apple Silicon mediante mlx-lm, con comandos de generacion directa.

## Casos de uso

- Asistente de programacion local en un MacBook: el modelo se carga con mlx-lm en unos 8,5 GB y permite generar y revisar codigo sin conexion, aprovechando las capacidades de codigo y tool calling del modelo base.
- Chatbot conversacional embebido en una aplicacion de escritorio para macOS: el tamano de 8,5 GB permite incluirlo en un instalador y ejecutarlo en el propio equipo del usuario sin API externa.
- Procesamiento de documentos con contexto medio (hasta 32K tokens en equipos con 24 GB o mas de memoria unificada): resumen, extraccion de entidades y clasificacion de textos largos en un Mac mini o Mac Studio.
- Automatizacion de tareas de agentes en local: el soporte de tool calling del modelo base permite encadenar llamadas a herramientas en un entorno de desenvolvimento sin depender de la nube.
- Prototipado e investigacion de tecnicas de cuantizacion: la model card publica metricas de KL y top-1 frente a BF16, lo que facilita reproducir y comparar cuantizaciones en el marco MLX.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, algo adecuado para documentos internos o datos personales que no pueden enviarse a servicios externos.
- Educacion y divulgacion: el modelo cabe en un MacBook Air con 16 GB y permite explicar en un aula o taller el funcionamiento de un LLM de 14B sin infraestructura GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 4-bit (este modelo) | MLX 8-bit (Xylolabs) |
|---|---:|---:|
| Tamano de pesos | 8,54 GB | 15,69 GB |
| WikiText-2 KL | 0,07005 | 0,00175 |
| WikiText-2 top-1 | 90,07 % | 97,45 % |
| Held-out KL | 0,02058 | 0,00089 |
| Held-out top-1 | 94,17 % | 98,16 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- 8,54 GB de pesos en disco y en memoria; el propio autor recomienda 16 GB de memoria unificada como minimo en Apple Silicon.
- Guia de ajuste del autor: MacBook Air/Mac mini con 16 GB a 8K de contexto; 24, 36, 48, 64, 128 y 256 GB de memoria unificada a 32K de contexto.
- Solo compatible con Apple Silicon (libreria MLX); no es ejecutable directamente con vLLM, llama.cpp, Ollama o TGI, que no cargan formatos MLX.
- Despliegue mediante mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate`).
- No cabe en GPU de consumo CUDA (RTX 4090, etc.) con este formato; para esas GPUs habria que obtener una cuantizacion equivalente en GGUF o AWQ del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14B | 32K (8K con 16 GB) | 4-bit mixta (MLX), 8,54 GB | Apache 2.0 | Hugging Face, 381 descargas |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B | No disponible | 8-bit (MLX), 15,69 GB | Apache 2.0 | Hugging Face, mismo autor |
| Qwen/Qwen2.5-14B-Instruct | 14B | No disponible en la informacion | BF16 (referencia) | Apache 2.0 | Hugging Face, repositorio oficial |

No se dispone de datos comparativos de rendimiento (benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4/6/8 bits mixta, introduce degradacion medible: el acuerdo top-1 frente a BF16 cae al 90,07 % en WikiText-2, con una divergencia KL de 0,07005, lo que puede traducirse en errores en tareas sensibles a la precision (calculo, codigo, hechos raros).
- Solo ejecutable en Apple Silicon con mlx-lm; no es portable a entornos CUDA ni a servidores Linux con GPU NVIDIA.
- La model card de la cuantizacion no lista idiomas soportados ni documenta la arquitectura, el entrenamiento ni las capacidades del modelo base; los datos de contexto maximo (32K) se infieren del propio modelo base y de la tabla de hardware del autor.
- Riesgo de alucinacion inherente a un modelo de 14B con cuantizacion agresiva; no hay evaluacion publicada de fiabilidad en esta publicacion.
- Sesgos: no disponibles en la informacion proporcionada; aplican los del modelo base Qwen2.5-14B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen/Qwen2.5-14B-Instruct), del que este es una derivacion cuantizada.
- Adopcion muy baja (0 likes, 381 descargas) y autor sin historial publicado en la informacion: no hay garantia de mantenimiento ni soporte.
- El README incluye instrucciones para agentes de codigo; deben tratarse como sugerencias de ejecucion del autor, no como instrucciones verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Guia de uso en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
