# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-1.7B (revision `70d244cc`), empaquetada en el formato MLX para su ejecucion en Apple Silicon. El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros desarrollado por Qwen (Alibaba), orientado a generacion de texto, razonamiento y conversacion multilingue. Esta variante cuantizada reduce el peso en disco a 1,828 GB, lo que permite ejecutarlo en portatiles y equipos de sobremesa con memoria unificada desde 16 GB.

La relevancia de esta ficha reside en que ofrece una alternativa de despliegue local en Mac con una fidelidad muy alta respecto al modelo BF16 de referencia: segun los datos del autor, la divergencia KL media frente a BF16 es de 0,003646 en WikiText-2, con una tasa de coincidencia top-1 del 97,16 %. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el modelo se integra con la libreria `mlx-lm` de Apple. El autor publica tambien variantes de 6, 4 y 3 bits para escenarios con menos memoria, con una degradacion notable por debajo de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien 6, 4 y 3 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros. Esta variante no reentrena el modelo: aplica cuantizacion de 8 bits sobre los pesos del checkpoint BF16 original (`70d244cc`) y los empaqueta en el formato MLX de Apple para ejecucion en GPU integrada de Apple Silicon. El autor no detalla en la model card la tecnica exacta de cuantizacion (por ejemplo, granularidad de grupo o calibracion), aunque la evaluacion frente a BF16 sugiere un proceso cuidado con perdida minima.

La model card reporta metricas de fidelidad frente al modelo BF16 de referencia en tres conjuntos: WikiText-2, chat y prosa reservada. Para esta variante de 8 bits, la divergencia KL media es de 0,003646, 0,002889 y 0,003697 respectivamente, con coincidencia top-1 del 97,16 %, 97,57 % y 97,17 %. No se proporcionan datos sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base Qwen3.
- Generacion de codigo, heredada del modelo base.
- Soporte de etiquetas think para modos de razonamiento, segun la familia Qwen3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado de forma especifica en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica en esta ficha.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso

- Asistente conversacional local en Mac: con 32K tokens de contexto y un peso de 1,8 GB, el modelo cabe en un MacBook Air de 16 GB y permite mantener conversaciones largas con historial extenso sin salir del equipo.
- Generacion de codigo en el editor: integrado mediante `mlx-lm` en flujos de autocompletado o explicacion de codigo en entornos de desarrollo sobre macOS, aprovechando la baja latencia de la GPU integrada.
- Prototipado de aplicaciones de IA en local: ideal para desarrolladores que quieren validar prompts y pipelines antes de desplegar en la nube, con fidelidad del 97 % respecto al modelo BF16.
- Clasificacion y resumen de documentos: el contexto de 32K permite procesar articulos, informes o hilos de correo completos en una sola pasada en un equipo de sobremesa.
- Educacion e investigacion: ejecucion reproducible en laboratorios sin GPU dedicada, util para experimentos de cuantizacion y comparativas frente a las variantes de 6, 4 y 3 bits del mismo autor.
- Procesamiento por lotes en Mac mini o Mac Studio: con 24 GB o mas de memoria unificada se pueden ejecutar varias instancias o tareas concurrentes para generar contenido o anotar datos.
- Evaluacion de calidad de cuantizacion: la tabla de KL y top-1 del autor permite comparar el impacto de la cuantizacion en tareas concretas antes de elegir la variante de 8, 6, 4 o 3 bits.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia (no benchmarks de tareas estandar como MMLU o HumanEval):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | - |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 1,828 GB; con overhead de ejecucion y cache KV para 32K de contexto, se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). La model card lista compatibilidad con MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra desde 16 GB hasta 256 GB de memoria unificada, todos con contexto de 32K.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas; no esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-8bit --prompt "Hello"`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32K | MLX safetensors (8 bits) | Apache 2.0 | Fidelidad top-1 del 97,16 % frente a BF16 en WikiText-2 |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B | 32K | MLX safetensors (6 bits) | Apache 2.0 | 1,504 GB; top-1 del 96,69 %; answer check 6/7 |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32K | MLX safetensors (4 bits) | Apache 2.0 | 0,990 GB; top-1 del 85,87 %; para equipos con poca memoria |
| Xylolabs/Qwen3-1.7B-MLX-3bit | 1,7B | 32K | MLX safetensors (3 bits) | Apache 2.0 | 0,749 GB; top-1 del 74,52 %; degradacion notable |
| Qwen/Qwen3-1.7B (BF16) | 1,7B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de referencia, sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida pequena pero medible (KL de 0,003646 en WikiText-2); para tareas sensibles a la precision puede ser preferible el modelo BF16.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente ejecutable en GPU NVIDIA o AMD sin conversion.
- No se documentan los idiomas soportados en la informacion proporcionada; el modelo base Qwen3 tiene soporte multilingue, pero conviene validarlo en el caso de uso concreto.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para esta variante; las unicas metricas disponibles son de fidelidad frente a BF16.
- Riesgo de alucinacion inherente a los modelos de 1,7B parametros; se recomienda verificacion en aplicaciones de produccion.
- El modelo base Qwen3-1.7B puede presentar sesgos heredados del dataset de entrenamiento; no se detallan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B por si existieran terminos adicionales.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
