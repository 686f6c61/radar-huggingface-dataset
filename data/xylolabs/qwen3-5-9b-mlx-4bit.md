# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Qwen3.5-9B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs y optimizada para ejecutarse con la libreria MLX de Apple sobre hardware con silicio de la compania (chips de la serie M). El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de 8.953.801.728 parametros (unos 8,95 mil millones) orientado a generacion de texto y conversacion, con capacidad de razonamiento en modo thinking por defecto.

La aportacion principal de esta ficha no es el modelo base, sino el proceso de cuantizacion: Xylolabs aplica una tecnica propia de cuantizacion post-entrenamiento (2-pass full-Hessian OBS con reajuste de escalas y sesgos) que reduce de forma sustancial la divergencia KL respecto a los pesos BF16 de referencia. Segun la model card, el build de 4 bits alcanza una divergencia KL de 0,024386 en WikiText-2 y un 92,22 % de acuerdo top-1 con el modelo original, frente al 87,49 % de las cuantizaciones MLX 4-bit de la comunidad.

Es relevante ahora porque permite ejecutar un modelo de casi 9 mil millones de parametros en equipos Apple con memoria unificada relativamente modesta (5,70 GB de pesos en 4 bits) manteniendo una fidelidad alta respecto al original, y porque la conversion elimina la torre de vision y la capa MTP del modelo base, dejando unicamente los pesos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), pesos de texto; se omiten torre de vision y capa MTP en la conversion |
| Parametros totales | 8.953.801.728 (8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit (este repositorio, 5,70 GB); existe variante 8-bit del mismo autor (9,51 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 8,95 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento del modelo original, el numero de tokens, ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la documentacion del modelo base y no se incluyen en la informacion disponible. La model card si confirma que el modelo base incorpora una torre de vision y una capa MTP (multi-token prediction), ambas descartadas durante la conversion a MLX, de modo que este repositorio es exclusivamente de texto.

La innovacion tecnica destacable esta en el proceso de cuantizacion. Xylolabs parte de los pesos BF16 de referencia y aplica una cuantizacion OBS (optimal brain surgeon) de dos pasadas con Hessiano completo, seguida de un reajuste de escalas y sesgos. Segun la actualizacion del 1 de diciembre de 2026, este metodo reduce la divergencia KL entre un 53,4 % y un 74,3 % respecto al build RTN anterior y entre un 64,5 % y un 79,0 % respecto a las cuantizaciones 4-bit de mlx-community. El modelo conserva el modo thinking por defecto del original, desactivable mediante configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento en modo thinking por defecto (etiquetas think), desactivable con `enable_thinking: false` en la plantilla de chat.
- Generacion de codigo y resolucion de problemas matematicos (capacidades heredadas del modelo base Qwen3.5).
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la model card de esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida; la torre de vision se omite en la conversion.
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo puede generar y explicar codigo ejecutandose integramente en un Mac Studio o MacBook con memoria unificada suficiente, sin depender de servicios en la nube, gracias a sus 5,70 GB de pesos en 4 bits.
- Razonamiento paso a paso en modo thinking: para tareas de analisis o depuracion que requieren cadenas de razonamiento largas, se activa el modo thinking por defecto y se obtiene la traza de razonamiento antes de la respuesta final.
- Procesamiento de documentos largos: con una ventana de contexto de hasta 256K tokens, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Chat de atencion al cliente autoalojado: conversaciones multi-turno con contexto largo desplegadas en infraestructura propia, sin coste por token de API.
- Prototipado rapido de agentes: uso de tool calling para conectar el modelo con herramientas externas (APIs, busquedas, calculadoras) en flujos de varios pasos durante la fase de desarrollo.
- Experimentacion academica con cuantizacion: el repositorio incluye datos de divergencia KL y acuerdo top-1 que permiten estudiar el impacto de la cuantizacion 4-bit frente a BF16 en tareas de generacion.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con mlx-lm, el modelo es utilizable en escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. En su lugar, reporta metricas de fidelidad de la cuantizacion respecto a los pesos BF16 de referencia, medidas sobre WikiText-2, datos de chat y texto reservado (40/20/20 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 9,51 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| MLX 4-bit (Xylolabs) | 5,70 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| lmstudio-community 8-bit | 9,51 GB | 0,002001 | 97,68 % | 0,002086 | 97,98 % | 0,000866 | 97,67 % |
| mlx-community 8-bit | 9,51 GB | 0,001977 | 97,62 % | 0,001920 | 98,20 % | 0,000858 | 97,65 % |
| lmstudio-community 4-bit | 5,04 GB | 0,080403 | 87,38 % | 0,082229 | 87,35 % | 0,078266 | 83,69 % |
| mlx-community 4-bit | 5,04 GB | 0,079806 | 87,49 % | 0,082142 | 87,53 % | 0,078624 | 83,71 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,70 GB para los pesos en 4 bits; se necesita memoria adicional para el contexto KV, que crece con la longitud de la ventana utilizada (hasta 256K tokens).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card orienta el uso a equipos Mac Studio con chips M5 Max y M5 Ultra de 36 GB a 512 GB de memoria unificada.
- GPU dedicadas (NVIDIA/AMD): no soportadas por mlx-lm; este repositorio esta pensado para MLX y no para CUDA.
- Cabe en consumer hardware de Apple: si, en equipos con al menos 16-32 GB de memoria unificada, aunque la model card solo documenta configuraciones de gama alta.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.chat` con mlx-lm 0.32.2 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL WikiText-2) | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B MLX 4-bit | 8,95 B | 256K | 0,024386 | Apache 2.0 | MLX safetensors |
| mlx-community Qwen3.5-9B MLX 4-bit | 8,95 B | no disponible | 0,079806 | Apache 2.0 | MLX safetensors |
| lmstudio-community Qwen3.5-9B MLX 4-bit | 8,95 B | no disponible | 0,080403 | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.5-9B MLX 8-bit | 8,95 B | 256K | 0,000573 | Apache 2.0 | MLX safetensors |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en modo thinking con cadenas de razonamiento largas.
- Perdida de fidelidad por cuantizacion: el 4-bit presenta un acuerdo top-1 del 92,22 % respecto a BF16 en WikiText-2; para tareas sensibles a la precision conviene valorar la variante 8-bit.
- Sin vision: la torre de vision del modelo base se omite, por lo que no admite entradas de imagen.
- Sin capa MTP: la multi-token prediction se descarta en la conversion, lo que puede afectar al rendimiento de decodificacion especulativa si se esperaba esa funcionalidad.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible.
- Plataforma: dependencia exclusiva de MLX y Apple Silicon; no es desplegable en CUDA ni en GPUs de otros fabricantes sin reconversion.
- Contexto largo: aunque se anuncia una ventana de 256K, el consumo de memoria del KV cache puede ser prohibitivo en equipos con menos memoria unificada.
- Licencia Apache 2.0: permite uso comercial, pero el autor incluye un fichero NOTICE que debe conservarse segun los terminos de la licencia.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del metodo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit/blob/main/accuracy-by-size.csv
