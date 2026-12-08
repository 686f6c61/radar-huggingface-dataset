# Xylolabs/Qwen3-8B-MLX-4bit

## Resumen

Qwen3-8B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen3-8B, desarrollado originalmente por el equipo Qwen de Alibaba. La publica Xylolabs, un tercero que convierte los pesos originales a MLX y los cuantiza con su propio pipeline (tensix-bfp-gptq). El objetivo es permitir la ejecucion local del modelo en hardware Apple Silicon con un consumo de memoria de aproximadamente 4,7 GB, manteniendo una fidelidad alta respecto al modelo en BF16.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros (unos 8,2 mil millones), con soporte nativo de modo "thinking" y capacidades multilingues. Esta version cuantizada conserva la licencia Apache 2.0 y la arquitectura del original, limitandose a reducir la precision de los pesos a 4 bits para facilitar el despliegue en equipos con memoria unificada limitada.

Es relevante ahora porque permite ejecutar un modelo de 8B con contexto de hasta 40K tokens en Macs de gama alta (M5 Max, M5 Ultra) sin necesidad de GPU dedicada, con una degradacion medida de la calidad (KL de 0,0514 sobre WikiText-2 y 89,49% de acuerdo top-1 con BF16) que resulta aceptable para muchas tareas de generacion y conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 40K tokens segun la tabla de hardware del autor |
| Tipos de cuantizacion | 4 bits (esta version); el autor publica tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible (heredados de Qwen3-8B; la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 4,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8,2 mil millones de parametros. Esta version no reentrena ni modifica la arquitectura: Xylolabs convierte los pesos originales de Qwen/Qwen3-8B a MLX y aplica cuantizacion a 4 bits mediante su pipeline tensix-bfp-gptq. El resultado es un conjunto de pesos safetensors compatibles con la libreria mlx-lm (version 0.32.2 segun la model card).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que esa informacion corresponde a la model card original de Qwen3-8B y no se reproduce aqui. La innovacion tecnica de esta publicacion es la cuantizacion optimizada para Apple Silicon: el autor reporta una divergencia KL de 0,0514 sobre WikiText-2, 0,0357 sobre el conjunto de chat y 0,0411 sobre un conjunto held-out, con acuerdos top-1 de 89,49%, 93,13% y 91,87% respectivamente frente a BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo "thinking" activado por defecto (se puede desactivar con la opcion de plantilla de chat `enable_thinking: false`).
- Razonamiento y cadena de pensamiento, heredado del modelo base Qwen3.
- Generacion de codigo y matematicas (capacidades del Qwen3-8B original; no se aportan benchmarks especificos en esta ficha).
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades multilingues heredadas de Qwen3-8B (la model card no especifica la lista de idiomas).
- Ejecucion local en Apple Silicon mediante mlx-lm, con comandos `mlx_lm.generate` y `mlx_lm.chat`.

## Casos de uso

- Asistente conversacional local en Mac: con 4,7 GB de pesos y hasta 40K tokens de contexto, se puede mantener un chatbot multi-turno en un Mac Studio M5 Max o M5 Ultra sin GPU dedicada, usando `mlx_lm.chat`.
- Generacion de codigo en el editor: el modelo soporta tool calling y puede integrarse en flujos de autocompletado o generacion de funciones en local, evitando enviar codigo a la nube.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking por defecto permite cadenas de razonamiento antes de responder, util para tareas de planificacion y descomposicion.
- Procesamiento de documentos largos: con contexto de hasta 40K tokens se pueden resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Educacion y tutoria: generacion de explicaciones tecnicas (el ejemplo de la model card es "Explain how a heat pump works") en local, con privacidad de los datos del usuario.
- Desarrollo offline o en entornos air-gapped: al ejecutarse con mlx-lm sobre pesos locales, no requiere conexion a internet ni APIs externas, adecuado para entornos con restricciones de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 6 y 8 bits, lo que permite medir el equilibrio calidad/memoria en un mismo hardware antes de desplegar en produccion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (KL y acuerdo top-1 frente a BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,72 GB | 0,051408 | 89,49% | 0,035699 | 93,13% | 0,041108 | 91,87% |
| Xylolabs MLX 8-bit | 8,70 GB | 0,000602 | 98,82% | 0,000565 | 99,10% | 0,000502 | 99,06% |
| Xylolabs MLX 6-bit | 6,66 GB | 0,002370 | 97,91% | no disponible | no disponible | 0,001966 | 98,27% |
| Xylolabs MLX 3-bit | 4,42 GB | 0,115225 | 86,42% | no disponible | no disponible | 0,096281 | 87,94% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,7 GB para los pesos en 4 bits; la model card recomienda 8 bits (8,70 GB) para los equipos listados.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor cubre Mac Studio M5 Max (32 y 40 nucleos de GPU, 36-128 GB) y Mac Studio M5 Ultra (96-512 GB), todos con contexto de 40K.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para GPU NVIDIA/AMD habria que buscar otras cuantizaciones (GGUF, AWQ, etc.) del modelo base.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | hasta 40K | Apache 2.0 | MLX safetensors | Cuantizacion 4 bits para Apple Silicon |
| Xylolabs/Qwen3-8B-MLX-8bit | 8,19B | hasta 40K | Apache 2.0 | MLX safetensors | Misma familia, mayor fidelidad (KL 0,0006) y 8,70 GB |
| Xylolabs/Qwen3-8B-MLX-3bit | 8,19B | no disponible | Apache 2.0 | MLX safetensors | Menor tamano (4,42 GB) y mayor degradacion (KL 0,115) |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en esta ficha | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: KL de 0,0514 en WikiText-2 y 89,49% de acuerdo top-1 con BF16, lo que puede afectar a tareas que requieren precision alta (matematicas complejas, codigo critico).
- El formato MLX solo es compatible con Apple Silicon; no se puede desplegar en GPU NVIDIA, AMD ni en servidores x86 convencionales sin otra cuantizacion.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma especificas de esta version; deben consultarse en la model card del Qwen3-8B original.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- El contexto maximo indicado (40K) procede de la tabla de hardware del autor; no se confirma en la informacion disponible si coincide con el contexto nativo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio por si el proceso de conversion anade condiciones adicionales.
- Repositorio con pocas descargas (203) y cero likes en el momento de la consulta; es una publicacion de terceros, no oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- CSV de precision por tamano (referenciado): accuracy-by-size.csv dentro del repositorio de Hugging Face
