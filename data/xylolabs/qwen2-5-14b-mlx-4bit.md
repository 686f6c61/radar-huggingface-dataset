# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-14B de Alibaba, empaquetada en formato MLX para ejecucion en Apple Silicon. La cuantizacion emplea calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana, con una mezcla de precisiones de 4, 6 y 8 bits y escalas, sesgos y normalizaciones en BF16, lo que reduce el peso a 8,54 GB frente a los 15,69 GB de la variante de 8 bits del mismo autor.

El modelo base Qwen2.5-14B es un transformer denso de 14.000 millones de parametros con 32.768 tokens de contexto, orientado a generacion de texto, razonamiento, codigo y matematicas. Esta ficha se centra en la variante cuantizada, que permite ejecutar un modelo de 14B en equipos Mac con 16 GB o mas de memoria unificada, un escenario antes reservado a modelos de 7B. La licencia Apache 2.0 se mantiene respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 14B (modelo base Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (8K en equipos de 16 GB segun la model card) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit) con calibracion OBS Hessiana, grupo affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La variante cuantizada conserva la arquitectura del Qwen2.5-14B original: un transformer denso con atencion por ventana deslizante en algunas capas, RoPE y normalizacion RMSNorm. El proceso de cuantizacion, realizado por Xylolabs, aplica cuantizacion de pesos con calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana, que minimiza el error de reconstruccion capa a capa. La precision no es uniforme: se mezclan pesos de 4, 6 y 8 bits con tamano de grupo affine de 64, y se mantienen en BF16 las normalizaciones, escalas y sesgos.

El autor publica metricas de fidelidad frente a la referencia en BF16: divergencia KL media de 0,068835 y 90,77 % de coincidencia top-1 en WikiText-2, y KL de 0,015175 con 94,10 % top-1 en prosa reservada. Para comparar, la variante de 8 bits del mismo autor obtiene KL de 0,001686 y 97,65 % top-1 en WikiText-2. El modelo base Qwen2.5-14B fue entrenado por Alibaba con datos multilingues y tecnicos, e incluye ajuste por instrucciones y preferencias, aunque los detalles concretos del entrenamiento no se recogen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas (modelo base Qwen2.5-14B).
- Generacion y comprension de codigo.
- Matematicas y calculo simbolico.
- Soporte de tool calling / function calling (heredado del modelo base, segun la documentacion de Qwen2.5).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multilingues del modelo base (los idiomas concretos no estan listados en esta ficha).
- Ejecucion nativa en Apple Silicon mediante MLX (mlx_lm).

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 14B en un MacBook Air de 16 GB con contexto de 8K para tareas de redaccion, resumen y preguntas y respuestas sin depender de la nube.
- Generacion de codigo en el portatil: con 24 GB o mas de memoria unificada y contexto de 32K, usar el modelo como copiloto local en editores o terminales, con privacidad total de los ficheros.
- Procesamiento de documentos largos: con contexto de 32K en equipos de 24 GB o mas, resumir contratos, informes o articulos completos en una sola pasada.
- Prototipado de agentes: el soporte de tool calling del modelo base permite probar flujos de agente (busqueda, calculo, llamadas a API) en local antes de desplegar en servidor.
- Evaluacion de cuantizaciones: el modelo incluye metricas KL y top-1 frente a BF16, lo que lo hace util para comparar el impacto de la cuantizacion 4-bit en tareas propias.
- Educacion e investigacion offline: entorno sin conexion para practicar prompting o estudiar el comportamiento de modelos de 14B cuantizados en hardware de consumo.
- Inferencia en servidor Mac Studio: con 64 GB o mas, servir el modelo a varios usuarios mediante mlx_lm o un servidor compatible con la API de OpenAI.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion, no benchmarks de tareas:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 8,54 GB | 15,69 GB |
| WikiText-2 KL | 0,068835 | 0,001686 |
| WikiText-2 top-1 | 90,77 % | 97,65 % |
| Prosa reservada KL | 0,015175 | 0,000745 |
| Prosa reservada top-1 | 94,10 % | 98,23 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,54 GB de pesos; la model card indica que cabe en 16 GB de memoria unificada con contexto de 8K, y en 24 GB o mas con contexto de 32K.
- Equipos recomendados: MacBook Air y Mac mini de 16 GB (8K); MacBook Pro y Mac mini de 24 GB en adelante (32K); Mac Studio de 64 a 256 GB para contexto completo y concurrencia.
- GPU no Apple: no es el objetivo de esta variante; para CUDA conviene usar las versiones GGUF o AWQ del modelo base.
- Despliegue: libreria mlx y mlx_lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-14B-MLX-4bit --prompt "Hello"`), con guia en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14B | 32K | 8,54 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B | 32K | 15,69 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen2.5-14B (BF16) | 14B | 32K | ~28 GB | Apache 2.0 | safetensors |

La variante 4-bit ocupa un 54 % del espacio de la 8-bit y un 30 % del BF16, a cambio de una coincidencia top-1 de 90,77 % frente al 97,65 % de la 8-bit en WikiText-2. No se dispone de comparativas con cuantizaciones GGUF o AWQ en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: KL de 0,0688 y top-1 de 90,77 % en WikiText-2 frente a BF16; en tareas sensibles a precision (matematicas, codigo) conviene validar antes de usar en produccion.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU x86 sin reconvertir pesos.
- El contexto efectivo se reduce a 8K en equipos de 16 GB.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion proporcionada.
- Sesgos del modelo base Qwen2.5-14B no documentados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-14B.
- Repositorio con 220 descargas y 0 likes: comunidad reducida, sin garantia de mantenimiento continuado.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 8,54 GB procede de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
