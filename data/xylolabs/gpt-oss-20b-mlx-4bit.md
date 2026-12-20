# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-4bit` es una cuantizacion en 4 bits del modelo `openai/gpt-oss-20b` de OpenAI, preparada por Xylolabs para ejecutarse con la libreria `mlx-lm` sobre el framework MLX de Apple. El modelo base es un transformer de tipo mixture-of-experts (MoE) de 20.000 millones de parametros con pesos de expertos en MXFP4, y esta version reduce el peso en disco a 11,468 GB (por debajo de 4,5 bits por peso), pensada para entornos con memoria limitada en Apple silicon.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo de la familia gpt-oss de OpenAI con licencia Apache 2.0, manteniendo una fidelidad razonable frente a los pesos originales: la model card reporta una divergencia KL de 0,090175 en WikiText-2 con un 78,58 % de coincidencia top-1, y 7/7 aciertos en la comprobacion de respuestas. El contexto declarado en la guia de hardware es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b); pesos de expertos en MXFP4 en el modelo base |
| Parametros totales | 20B (modelo base); recuento sin verificar en este repo |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX, por debajo de 4,5 bpw); la familia Xylolabs ofrece tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con ficheros USAGE_POLICY y NOTICE) |
| Formato de pesos | safetensors (repo MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del modelo `openai/gpt-oss-20b`, no de un modelo entrenado desde cero. La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE) cuyos pesos de expertos ya venian en MXFP4 en el modelo original, mientras que el resto de pesos estaban en BF16. Xylolabs aplica su pipeline de cuantizacion (referenciado en el repositorio `XylolabsInc/tensix-bfp-gptq`) para producir pesos de 4 bits compatibles con MLX, con un tamano final de 11,468 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable es la propia cuantizacion: segun el changelog, el 2 de diciembre de 2026 se reemplazaron los pesos de 4 bits y la divergencia KL en WikiText-2 bajo de 0,3549 a 0,1148, lo que indica una mejora sustancial de fidelidad respecto a la version anterior.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas, evaluado en la model card mediante una comprobacion de respuestas (7/7 aciertos).
- Ejecucion local en Apple silicon mediante `mlx-lm` (version recomendada 0.32.2).
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada para esta cuantizacion (dependen del modelo base `openai/gpt-oss-20b`, no detalladas aqui).
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o etiquetas think: no disponible en la model card de esta cuantizacion.

## Casos de uso

- Inferencia local en Mac con memoria limitada: con 11,468 GB de pesos, el modelo cabe en equipos Apple silicon con 128 GB de memoria unificada (y superiores) segun la tabla de hardware, permitiendo generar texto sin conexion a servicios en la nube.
- Prototipado de asistentes conversacionales en escritorio: al ser un modelo conversacional cuantizado a 4 bits, es adecuado para desarrollar y probar chatbots locales en macOS antes de desplegar en produccion.
- Evaluacion de fidelidad de cuantizacion: la model card publica metricas de divergencia KL y coincidencia top-1 frente a los pesos originales, lo que lo convierte en un caso practico para investigar el impacto de la cuantizacion en modelos MoE.
- Investigacion academica con recursos limitados: investigadores sin acceso a GPUs de datacenter pueden reproducir experimentos con un modelo de 20B en hardware de consumo Apple.
- Generacion de texto por lotes en local: mediante `mlx_lm.generate` se pueden ejecutar tareas de continuacion de texto o resumen en equipos de escritorio.
- Comparacion de niveles de cuantizacion: la familia Xylolabs (3, 4, 6 y 8 bits) permite elegir el equilibrio entre tamano y precision segun la memoria disponible, con 7/7 aciertos en la comprobacion de respuestas en todos los niveles.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad frente a los pesos originales (expertos MXFP4, resto BF16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 11,468 GB de pesos; la model card recomienda Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada para esta variante de 4 bits.
- GPU recomendadas: hardware Apple silicon (unified memory); no se mencionan GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2) sobre MLX; comando `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-4bit --prompt "..."`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-4bit | 20B (base) | 32K | 11,468 GB | Apache 2.0 | MLX safetensors (4-bit) |
| Xylolabs/gpt-oss-20b-MLX-6bit | 20B (base) | no disponible | 11,772 GB | Apache 2.0 | MLX safetensors (6-bit) |
| Xylolabs/gpt-oss-20b-MLX-8bit | 20B (base) | no disponible | 12,076 GB | Apache 2.0 | MLX safetensors (8-bit) |
| Xylolabs/gpt-oss-20b-MLX-3bit | 20B (base) | no disponible | 9,981 GB | Apache 2.0 | MLX safetensors (3-bit) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; la model card menciona filas de terceros en `BENCHMARKS.md`, pero no se incluyen sus datos.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: la coincidencia top-1 en WikiText-2 es del 78,58 % frente a los pesos originales, y la KL en Chat sube a 0,140215.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la model card de esta cuantizacion; deben consultarse las limitaciones del modelo base `openai/gpt-oss-20b`.
- Restricciones de licencia: Apache 2.0, pero la model card menciona ficheros adicionales `USAGE_POLICY` y `NOTICE` que conviene revisar antes de uso comercial.
- El formato MLX limita el despliegue a entornos Apple silicon; no es directamente ejecutable en GPUs NVIDIA sin conversion.
- La model card advierte que esta variante de 4 bits esta pensada para configuraciones con memoria limitada; para mayor precision existen las variantes de 6 y 8 bits.
- La fecha de creacion del repo (2026-11-26) y las actualizaciones posteriores indican que los pesos han cambiado; conviene fijar una revision concreta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
