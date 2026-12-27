# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen
`Xylolabs/gemma-4-E4B-MLX-3bit` es una version cuantizada a 3 bits del modelo `google/gemma-4-E4B` de Google DeepMind, distribuida en formato MLX para ejecucion en Apple Silicon mediante `mlx-lm`. El trabajo de conversion y cuantizacion lo firma Xylolabs con una tecnica propia denominada OBS/GPTQ sobre pesos BF16 del modelo base original, sin reentrenamiento. El proposito es reducir el peso de los pesos hasta 3,7 GB para poder servir el modelo en Mac con memoria unificada limitada, sacrificando calidad de forma medible.

El modelo base pertenece a la familia Gemma 4, que agrupa variantes densas y MoE de cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, video y audio (este ultimo nativo en E2B, E4B y 12B), razonamiento con modos de pensamiento configurables, function calling nativo y ventanas de contexto de 128K en los modelos pequenos y 256K en los medianos. La cuantizacion usa una precision mixta por grupo de capas: 6 bits en embeddings y proyecciones de atencion, 4 bits en `down_proj`, 3 bits en `gate_proj`/`up_proj` y en `embed_tokens_per_layer`, 8 bits en las proyecciones por capa y BF16 en normalizaciones.

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de la familia Gemma 4 en equipos Apple con un consumo de disco de 3,7 GB, a costa de una divergencia KL mas alta que las versiones de 4, 6 y 8 bits del mismo autor, lo que conviene evaluar antes de usar el modelo en tareas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B); variante base de la familia con variantes densas y MoE |
| Parametros totales | No disponible (el ID indica "E4B"; el recuento del repositorio es de caracter no verificado) |
| Parametros activos | No disponible (solo aplica si el modelo base fuese MoE; no confirmado en la informacion) |
| Longitud de contexto | 128K tokens segun la documentacion de la familia Gemma 4 para modelos pequenos |
| Tipos de cuantizacion | Cuantizacion mixta afina por grupos: 3 bits (MLP gate/up, embed_tokens_per_layer), 4 bits (MLP down), 6 bits (embeddings y q/k/v/o proj), 8 bits (proyecciones por capa), BF16 (RMSNorm y layer_scalar), con `group_size` 64 o 128 segun capa |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4; el repositorio no lista idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`), repo de 3,7 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo `google/gemma-4-E4B` de Google DeepMind, un transformer multimodal disenado por la compania para ejecucion local. Gemma 4 procesa texto e imagen (con soporte de relacion de aspecto y resolucion variables) y video, e integra audio de forma nativa en los tamanos E2B, E4B y 12B. Los modelos pequenos cuentan con 128K tokens de contexto y la familia declara mas de 140 idiomas. Esta variante concreta no se ha entrenado: es una reconversion de los pesos BF16 del modelo base mediante cuantizacion OBS/GPTQ, con precision asignada manualmente por grupo de capas (ver tabla de especificaciones).

La cuantizacion aplica tecnicas de ajuste como L2-MSE clip y ALS sobre los pesos agrupados, lo que segun el autor reduce el error cuadratico medio un 29,6% en `embed_tokens_per_layer` respecto a la cuantizacion sin ajuste. El proceso de conversion parte del commit `11b8250ef59e` de `google/gemma-4-E4B`. Como el modelo base hereda las capacidades de Gemma 4 (modos de pensamiento configurables, function calling nativo, soporte de prompt de sistema nativo), esas capacidades se conservan siempre que la precision de 3 bits no degrade el comportamiento en la practica, algo que el autor no mide con evaluaciones funcionales completas.

## Capacidades
- Generacion de texto y razonamiento con modos de pensamiento configurables (heredados del modelo base).
- Entrada multimodal: texto, imagen, video y, de forma nativa en el tamano E4B, audio; salida de texto.
- Capacidades de programacion y agentes reforzadas en Gemma 4, con function calling nativo y soporte de prompt de sistema.
- Multilinguismo en mas de 140 idiomas segun la documentacion de la familia.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencias de CUDA.
- Generacion autoregresiva estandar; no se documentan capacidades de decodificacion especulativa en esta variante cuantizada.

## Casos de uso
- Asistente de codigo local en Mac: el modelo puede funcionar dentro de `mlx-lm` para autocompletado, refactorizacion y explicacion de codigo sin salir de la maquina, con 3,7 GB de disco frente a los 7,9 GB de la version de 8 bits.
- Procesamiento de documentos y capturas en equipos portatiles: al heredar entrada de imagen, permite transcribir, resumir o clasificar imagenes y textos combinados en un Mac con 8-16 GB de memoria.
- Agentes de una sola maquina con function calling nativo: util en automatizaciones locales (lectura de ficheros, llamadas a API internas) donde enrutar datos a la nube no es aceptable.
- Atencion en idiomas minoritarios: el soporte de mas de 140 idiomas habilita prototipos de asistencia en idiomas con poca cobertura en modelos pequenos.
- Chat multimodal con audio: en el tamano E4B la familia admite audio nativo; esta variante puede usarse para transcripcion y Q&A en grabaciones cortas siempre que la cuantizacion a 3 bits no degrade la calidad.
- Evaluacion y desarrollo de aplicaciones MLX: como punto de partida para desarrollar frente a un modelo liviano antes de subir a versiones de 6 u 8 bits en produccion.
- Despliegue en entornos educativos o de investigacion con hardware personal: coste de memoria minimo y licencia Apache 2.0 sin restriccion comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de preservacion de calidad frente a la referencia BF16 en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en `mlx-lm`:

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este) | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | - |

La divergencia KL del 3-bit es aproximadamente 4 veces la del 4-bit y 14 veces la del 6-bit, mientras que el top-1 cae unos 8 puntos frente al 4-bit. Las cifras comparan la variante cuantizada con el BF16 de referencia (greedy, BF16 = 7/7 en la comprobacion de respuesta).

## Requisitos de hardware
- VRAM/memoria: los pesos ocupan 3,7 GB en disco; en MLX los pesos se cargan en memoria unificada de Apple y el consumo de inferencia supera el tamano del fichero por la cache KV (que puede crecer hasta el contexto de 128K).
- GPU compatibles: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con `mlx-lm`. No es compatible con CUDA ni con llama.cpp en su formato nativo.
- Cabe en consumer GPU: si, en Mac con al menos 8 GB de memoria unificada para contextos cortos; los modelos Apple Silicon de gama alta y las variantes con 16 GB o mas son los escenarios comodos.
- Opciones de despliegue: `mlx-lm` (libreria oficial, con `mlx_lm.generate` y servidor), y flujos de Model Zoo de Xylolabs. No se documentan vLLM, TGI ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica tiempos por token ni velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B MLX 3-bit (este) | 3,7 GB | 3/6/8-bit mixto | 128K | Apache 2.0 | MLX safetensors | HF, uso local Apple Silicon |
| Xylolabs gemma-4-E4B MLX 4-bit | 5,3 GB | 4-bit mixto | 128K | Apache 2.0 | MLX safetensors | HF, mejor calidad con +1,6 GB |
| Xylolabs gemma-4-E4B MLX 6-bit | 6,4 GB | 6-bit mixto | 128K | Apache 2.0 | MLX safetensors | HF, KL 14 veces menor |
| Xylolabs gemma-4-E4B MLX 8-bit | 7,9 GB | 8-bit mixto | 128K | Apache 2.0 | MLX safetensors | HF, casi equivalente a BF16 |
| google/gemma-4-E4B (base) | No disponible | BF16 | 128K | Apache 2.0 | safetensors | HF / Google DeepMind |

## Limitaciones y advertencias
- Perdida de calidad medible: KL de 0,126 y top-1 de 84,71% frente a 0,030 y 92,34% del 4-bit, lo que implica mayor riesgo de respuestas erroneas en tareas sensibles.
- Riesgo de alucinacion potenciado por la cuantizacion a 3 bits y por la propia naturaleza generativa del modelo base; no hay evaluaciones de hechos ni de seguridad publicadas para esta variante.
- Sesgos: no se han documentado sesgos especificos del modelo cuantizado, pero no hay evaluacion propia; los del modelo base no se detallan en la informacion disponible.
- Limitacion de contexto: aunque el modelo base soporta 128K, no se documenta el comportamiento degradado con contextos largos en esta cuantizacion; la cache KV y la precision de las capas de nivel bajo pueden influir.
- Compatibilidad restringida: el formato es MLX, exclusivo de Apple Silicon; no se puede usar en entornos Linux/CUDA sin reconversion.
- Restricciones de licencia: Apache 2.0 sin restricciones adicionales conocidas; no obstante, el modelo base de Google se distribuye con su propia licencia de Gemma 4 que, segun los enlaces, se accede mediante `ai.google.dev/gemma/docs/gemma_4_license`, por lo que conviene revisarla antes de uso comercial.
- No apto como sustituto directo del modelo base en produccion sin validar las tareas concretas: el autor no publica evaluaciones funcionales (codigo, razonamiento, multimodal).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Version 6-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit/blob/main/BENCHMARKS.md
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
