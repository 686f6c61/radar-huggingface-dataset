# Xylolabs/gemma-4-E2B-MLX-6bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-6bit es una version cuantizada a 6 bits del modelo google/gemma-4-E2B, empaquetada en formato MLX para su ejecucion con la libreria `mlx-lm` sobre hardware de Apple. El modelo lo publica Xylolabs, un tercero que aplica cuantizacion OBS/GPTQ sobre los pesos originales en BF16 y distribuye los pesos resultantes en safetensors con libreria `mlx`.

El principal valor anadido es la reduccion de huella de memoria: el repositorio ocupa 3.886 GB, frente a los 4.918 GB de la variante de 8 bits del mismo autor, lo que permite ejecutar el modelo en equipos con 8 GB de memoria unificada, como un MacBook Air o un Mac mini. La cuantizacion es de tipo afin de 6 bits con escalas en float16, tamanos de grupo 64/32 y embeddings y cabeza de salida en 8 bits.

Se trata de un modelo de generacion de texto, sin capacidades multimodales indicadas en la informacion disponible, y la model card lo situa explicitamente como alternativa para MacBook Air / Mac mini con 8 GB de memoria unificada. La licencia Apache 2.0 facilita el uso comercial, siempre que se respeten las notas del archivo NOTICE sobre cambios respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines MLX con escalas float16, grupo 64/32, embeddings y cabeza en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura del modelo base (tipo de transformer, mecanismo de atencion, numero de capas o dimension de embeddings). El modelo base es google/gemma-4-E2B, pero su ficha tecnica no se incluye en la informacion disponible.

El proceso de cuantizacion aplicado por Xylolabs emplea OBS/GPTQ sobre los pesos originales en BF16 de MLX, lo que significa que se optimiza la asignacion de bits por peso mediante un procedimiento de reconstruccion guiado por la salida. Los datos de evaluacion de la cuantizacion se obtuvieron comparando contra la referencia exacta BF16 en `mlx-lm`, con `bos=2` y fragmentos de 512 tokens sobre WikiText-2 (40 fragmentos), un conjunto de chat (20 fragmentos) y un conjunto reservado (20 fragmentos).

## Capacidades

- Generacion de texto en modo autoregresivo mediante `mlx_lm.generate`.
- Inferencia local en macOS sobre hardware Apple Silicon mediante MLX.
- Ejecucion con `mlx-lm==0.32.2` como entorno de referencia.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto local en un MacBook Air o Mac mini con 8 GB de memoria unificada: el tamano de 3.886 GB encaja en el presupuesto de memoria del equipo y evita depender de servicios en la nube.
- Prototipado de aplicaciones con `mlx-lm`: la instalacion se reduce a `pip install mlx-lm==0.32.2` y una llamada a `mlx_lm.generate`, lo que permite iterar rapido sobre prompts en una estacion de trabajo Apple.
- Investigacion y experimentacion en cuantizacion: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, utiles para estudiar el impacto de la cuantizacion de 6 bits en tres dominios distintos.
- Comparativas de calidad frente a las variantes de 8, 4 y 3 bits del mismo modelo: el autor publica tablas con divergencia KL media, KL por dominio y acuerdo top-1, lo que facilita evaluaciones sistematicas del compromiso calidad-tamano.
- Evaluacion offline de generacion de texto en entornos con restricciones de red: al ser un paquete de pesos locales bajo MLX, no requiere conexion para la inferencia.
- Trabajo de laboratorio con presupuesto de memoria reducido: frente a los 4.918 GB de la variante de 8 bits, la version de 6 bits ahorra aproximadamente 1 GB de memoria total del repositorio, permitiendo ejecutar en equipos de 8 GB.
- Validacion de calidad de cuantizacion mediante `Answer check`: la model card reporta 7/7 en esta prueba a 6 bits, frente a 6/7 en 8 y 4 bits y 7/7 en 3 bits, lo que puede servir para pruebas de aceptacion internas de pipelines de cuantizacion.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (divergencia KL frente a BF16 de referencia en `mlx-lm`, con acuerdo top-1; los fragmentos son de 512 tokens):

| Cuantizacion | Tamano | KL medio | KL WikiText-2 | Top-1 WikiText-2 | KL Chat | Top-1 Chat | KL Held-out | Top-1 Held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.918 GB | 0.002538 | 0.002460 | 97.44% | 0.002426 | 98.08% | 0.002728 | 97.18% | 6/7 |
| Xylolabs MLX 6-bit | 3.886 GB | 0.004587 | 0.004603 | 96.39% | 0.004071 | 97.02% | 0.005087 | 95.94% | 7/7 |
| Xylolabs MLX 4-bit | 3.160 GB | 0.027182 | 0.026901 | 92.80% | 0.026750 | 93.04% | 0.027896 | 92.06% | 6/7 |
| Xylolabs MLX 3-bit | 2.542 GB | 0.176556 | 0.189982 | 80.97% | 0.166531 | 82.80% | 0.173156 | 79.23% | 7/7 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los datos anteriores miden fidelidad respecto al modelo base, no capacidad absoluta.

## Requisitos de hardware

- VRAM equivalente o memoria unificada: aproximadamente 4 GB para los pesos de 6 bits (3.886 GB de repositorio). La model card recomienda 8 GB de memoria unificada para ejecutarlo con comodidad en MacBook Air o Mac mini.
- Para 16 GB o mas de memoria unificada, el autor recomienda la variante de 8 bits (4.918 GB).
- GPU compatibles: hardware Apple Silicon con soporte MLX. No hay indicaciones sobre GPU NVIDIA o AMD en la informacion disponible.
- No cabe en GPUs de consumo convencionales bajo MLX; para CUDA o CPU habria que emplear otro formato, no disponible en este repositorio.
- Opciones de despliegue: `mlx-lm` (version de referencia 0.32.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones del mismo autor sobre el mismo modelo base:

| Modelo | Tamano | KL medio | Top-1 WikiText-2 | Licencia | Memoria recomendada |
|---|---:|---:|---:|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | 4.918 GB | 0.002538 | 97.44% | Apache 2.0 | 16 GB+ unificada |
| Xylolabs/gemma-4-E2B-MLX-6bit | 3.886 GB | 0.004587 | 96.39% | Apache 2.0 | 8 GB unificada |
| Xylolabs/gemma-4-E2B-MLX-4bit | 3.160 GB | 0.027182 | 92.80% | Apache 2.0 | no indicada |
| Xylolabs/gemma-4-E2B-MLX-3bit | 2.542 GB | 0.176556 | 80.97% | Apache 2.0 | no indicada |

Como referencia, el modelo base google/gemma-4-E2B en BF16 esta disponible en Hugging Face bajo licencia Apache 2.0, aunque sus especificaciones no se incluyen en la informacion proporcionada. No se dispone de comparativa con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible: KL medio de 0.004587 frente a 0.002538 en 8 bits, y acuerdo top-1 de 96.39% frente a 97.44% en WikiText-2.
- El repositorio esta orientado a `mlx-lm` y Apple Silicon; no se garantiza compatibilidad con vLLM, llama.cpp, Ollama u otros motores.
- No se dispone de datos sobre arquitectura, parametros, contexto, idiomas soportados ni composicion de datos de entrenamiento, lo que limita la evaluacion rigurosa del modelo base.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE documenta cambios respecto a google/gemma-4-E2B y debe revisarse antes de redistribuir.
- El modelo no incluye capacidades multimodales segun la informacion disponible; la model card lo describe como pesos solo de texto.
- El recuento de parametros del modelo no esta verificado en los metadatos de Hugging Face; no debe inferirse tamano o VRAM a partir de el.
- El modelo se publico el 8 de diciembre de 2026 y se actualizo el 23 de diciembre de 2026; conviene comprobar si hay nuevas versiones o correcciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla comparativa de benchmarks dentro del repositorio: BENCHMARKS.md
- CSV de accuracy por tamano dentro del repositorio: accuracy-by-size.csv
