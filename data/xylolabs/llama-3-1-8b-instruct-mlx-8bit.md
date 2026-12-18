# Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit

## Resumen

Llama-3.1-8B-Instruct-MLX-8bit es una conversión cuantizada a 8 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer denso de 8.000 millones de parámetros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y capacidades multilingües en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple con una pérdida de precisión mínima respecto al modelo original en BF16: la divergencia KL en WikiText-2 es de 0,000373 y la coincidencia top-1 es del 99,15 %, según la model card. El repositorio ocupa 8,5 GB en disco y se distribuye bajo la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base, dato no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del transformer denso Llama-3.1-8B-Instruct de Meta, convertida al formato MLX de Apple. La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es la cuantizacion de 8 bits con una fidelidad muy alta respecto al modelo en BF16: las metricas reportadas por el autor indican una divergencia KL de 0,000373 en WikiText-2, 0,000300 en datos de chat y 0,000483 en un conjunto held-out, con coincidencias top-1 del 99,15 %, 99,02 % y 98,59 % respectivamente. El autor tambien publica variantes de 3, 4 y 6 bits para comparar el compromiso entre tamano y precision.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones en ocho idiomas.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Llama 3.1).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` en equipos Apple Silicon, sin necesidad de conexion a internet ni de GPU dedicada, lo que resulta adecuado para prototipos y uso personal.
- Generacion de codigo en el portatil del desarrollador: la cuantizacion de 8 bits reduce el peso a 8,5 GB y permite autocompletado y explicacion de codigo con una fidelidad del 99,15 % top-1 respecto a BF16.
- Procesamiento de documentos multilingues: al soportar ocho idiomas, puede resumir y traducir contenido en espanol, frances, aleman, italiano, portugues, hindi y tailandes en un flujo local.
- Automatizacion de tareas con tool calling: el modelo base soporta function calling, por lo que puede integrarse en agentes locales que invocan herramientas del sistema.
- Evaluacion y benchmarking de cuantizacion: el repositorio incluye metricas KL y top-1 frente a BF16, lo que lo convierte en una referencia practica para comparar esquemas de cuantizacion en MLX.
- Educacion e investigacion: permite experimentar con modelos Llama 3.1 de 8B en entornos academicos con hardware Apple, sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad de la cuantizacion frente a BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,53 GB | 0,000373 | 99,15 % | 0,000300 | 99,02 % | 0,000483 | 98,59 % |
| Xylolabs MLX 6-bit | 6,52 GB | 0,002071 | 97,995 % | - | - | 0,002190 | 97,569 % |
| Xylolabs MLX 4-bit | 4,64 GB | 0,049026 | 88,529 % | 0,045901 | 91,608 % | 0,046646 | 89,284 % |
| Xylolabs MLX 3-bit | 4,22 GB | 0,098257 | 86,025 % | - | - | 0,103999 | 84,873 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 8,5 GB, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon para inferencia con margen para el contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4). No esta pensado para GPU NVIDIA ni AMD, ya que el formato MLX es especifico de Apple.
- Cabe en Mac consumer con 16 GB o mas de memoria unificada; en equipos de 8 GB el margen es escaso.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8B | No disponible (base: 128K) | MLX safetensors | Llama 3.1 Community | Hugging Face, 363 descargas |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8B | No disponible (base: 128K) | MLX safetensors | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | safetensors BF16 | Llama 3.1 Community | Hugging Face |
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8B | No disponible (base: 128K) | MLX safetensors | Llama 3.1 Community | Hugging Face |

La variante de 8 bits ofrece la mayor fidelidad respecto a BF16 (99,15 % top-1) a cambio de un tamano de 8,53 GB, frente a los 4,64 GB de la variante de 4 bits, que baja al 88,5 % top-1.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Llama 3.1, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de 8B; la cuantizacion de 8 bits introduce una divergencia minima pero no nula respecto a BF16.
- Limitaciones de contexto o idioma: la model card no especifica la longitud de contexto efectiva tras la cuantizacion; el soporte multilingue se limita a los ocho idiomas listados.
- Restricciones de licencia: Llama 3.1 Community License, con Acceptable Use Policy en `USE_POLICY.md`; es necesario revisar las condiciones para uso comercial.
- Caveat para produccion: el formato MLX solo es ejecutable en Apple Silicon; no es desplegable en servidores con GPU NVIDIA sin reconversion. El recuento de parametros del repositorio no esta verificado.
- El modelo es una cuantizacion de terceros (Xylolabs), no una publicacion oficial de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md (en el repositorio de Hugging Face)
