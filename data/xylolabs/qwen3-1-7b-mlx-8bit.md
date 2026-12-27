# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen
Qwen3-1.7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-1.7B de Qwen (Alibaba), publicada por Xylolabs y empaquetada en formato MLX para ejecutarse con mlx-lm en Apple Silicon. Resuelve la necesidad de desplegar un modelo de lenguaje de 1.700 millones de parametros en equipos Mac con memoria unificada, reduciendo el peso de los pesos a 1.828 GB frente al BF16 original.

La cuantizacion se presenta con una evaluacion de degradacion medida en divergencia KL frente al modelo BF16: 0.0034 de KL media y 97,3 % de acuerdo top-1 en WikiText-2, chat y prosa reservada, lo que indica una perdida muy baja de fidelidad respecto al modelo completo. El modelo hereda la arquitectura y el contexto declarado de Qwen3-1.7B, con una ventana de 32K tokens.

Es relevante ahora porque permite ejecutar inferencia local de un modelo conversacional con soporte para etiquetas think en hardware de consumo de Apple sin renunciar practicamente a la calidad del BF16, y porque el ecosistema mlx-lm se ha consolidado como via principal para LLM en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizada a 8 bits en formato MLX |
| Parametros totales | 1.700 millones (Qwen3-1.7B) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantizacion, no a un modelo entrenado desde cero. El modelo base es Qwen/Qwen3-1.7B, un transformer autoregresivo de 1.700 millones de parametros. Sobre esos pesos, Xylolabs aplica una cuantizacion de 8 bits para MLX, que comprime el almacenamiento y la memoria necesarios para la inferencia en Apple Silicon. El autor indica que las variantes de 3 y 4 bits quedan por debajo de 4,5 bits por peso (bpw).

No se han publicado en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable de esta ficha es la propia cuantizacion: el autor reporta cuantificaciones de la divergencia KL respecto a BF16 en tres conjuntos (WikiText-2, chat y prosa reservada), con 0,0034 de KL media y 97,3 % de acuerdo top-1 para el archivo de 8 bits, frente a 0,0057 de KL media y 96,7 % para el de 6 bits.

## Capacidades
- Generacion de texto conversacional en modo chat.
- Razonamiento con etiquetas think, heredado del modelo base Qwen3.
- Capacidades de codigo y matematicas propias del modelo base (sin datos especificos publicados en esta ficha).
- Soporte de tool calling y function calling heredado de Qwen3 (no verificado en esta cuantizacion).
- Capacidades multilingues del modelo base; la lista concreta de idiomas no esta disponible en esta ficha.
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso
- Asistente conversacional local en Mac: el modelo se carga con `mlx_lm.generate` y responde en 8 bits con 1,828 GB de pesos, lo que permite desplegarlo en un portatil Apple Silicon sin servidor externo.
- Automatizacion de codigo en entornos de desarrollo locales: con 32K tokens de contexto puede recibir ficheros y fragmentos de proyecto y generar parches o explicaciones sin salir del portatil.
- Generacion de texto y documentacion en edicion de contenidos: el bajo KL respecto a BF16 (0,0034) hace que las salidas sean practicamente equivalentes a las del modelo completo.
- Prototipado rapido de pipelines de agentes: el modelo hereda el soporte de function calling de Qwen3 y cabe en memoria unificada de 8 GB o menos, lo que faculta iterar sobre prompts y herramientas en local.
- Clasificacion y extraccion de informacion en lotes: con cuantizacion de 8 bits y 1,828 GB, se pueden procesar lotes de documentos en un unico Mac sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y acuerdo top-1 para 3, 4, 6 y 8 bits, lo que permite elegir el compromiso entre tamano y fidelidad para un despliegue concreto.
- Educacion e investigacion: permite experimentar con un modelo Qwen3 de 1,7B en un portatil sin depender de APIs de pago.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

La unica metrica publicada por el autor es la comparativa de cuantizaciones frente a BF16:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 0.749 GB | 0.3800 | 0.3505 | 0.3883 | 0.3729 | 74.4% |
| MLX 4-bit | 0.990 GB | 0.0952 | 0.0859 | 0.0960 | 0.0924 | 86.4% |
| MLX 6-bit | 1.504 GB | 0.0059 | 0.0050 | 0.0061 | 0.0057 | 96.7% |
| MLX 8-bit | 1.828 GB | 0.0036 | 0.0029 | 0.0037 | 0.0034 | 97.3% |

Las variantes de 3 y 4 bits quedan por debajo de 4,5 bpw. Menor KL significa mayor cercania a BF16; Top-1 mide la coincidencia de token elegido.

## Requisitos de hardware
- Peso en disco/memoria: 1.828 GB en Apple Silicon (dato declarado por el autor).
- VRAM estimada para inferencia: los pesos ocupan 1.828 GB; a eso se suma la caché KV para 32K tokens, que depende de la arquitectura y del batch y no se publica en esta ficha.
- GPU recomendadas: Apple Silicon (series M) en cualquier configuracion con memoria unificada de 4 GB o mas para inferencia basica; entorno Apple Silicon de 8 GB o mas para contexto amplio.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no es un formato para GPU NVIDIA porque MLX es exclusivo de Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-8bit`), y los flujos habituales de mlx-lm para servidor local y generacion por lotes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1.700 M | 32K | MLX 8-bit (safetensors) | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1.700 M | 32K | MLX 6-bit | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1.700 M | 32K | MLX 4-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1.700 M | 32K | BF16 (safetensors) | Apache-2.0 | Hugging Face |

Las variantes son del mismo autor y del mismo modelo base: el archivo de 8 bits es el mas fiel a BF16 (KL media 0,0034, Top-1 97,3 %) a cambio de mayor espacio; el de 6 bits reduce a 1,504 GB con KL media 0,0057; el de 4 bits baja a 0,990 GB pero degrada a 0,0924 de KL y 86,4 % de Top-1.

## Limitaciones y advertencias
- Solo ejecutable en Apple Silicon: al estar en formato MLX, no se puede usar directamente en GPU NVIDIA ni en despliegues con vLLM, TGI o llama.cpp.
- Sesgos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3-1.7B, que no se detallan en esta ficha.
- Riesgo de alucinacion: inherente a los modelos generativos de 1.700 millones de parametros; la cuantizacion de 8 bits reduce la fidelidad respecto a BF16 en una KL media de 0,0034, pequena pero no nula.
- Contexto: 32K tokens; con contextos largos la memoria para la cache KV aumenta y puede superar la memoria unificada disponible.
- Idioma: la model card no declara lista de idiomas soportados, por lo que conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Licencia: Apache-2.0, permisiva para uso comercial, con las condiciones de atribucion que marca la propia licencia.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, solo metricas de divergencia KL y acuerdo top-1.
- Cualquier caveat de seguridad o de uso responsable del modelo base Qwen3 no se recoge en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-8bit/
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit/blob/main/BENCHMARKS.md
- mlx-lm: https://github.com/ml-explore/mlx-lm
