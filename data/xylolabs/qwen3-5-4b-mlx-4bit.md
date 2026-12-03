# Xylolabs/Qwen3.5-4B-MLX-4bit

## Resumen

Qwen3.5-4B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 4.205.751.296 parametros totales y capacidad multimodal image-text-to-text, es decir, acepta imagenes y texto como entrada. Esta version cuantizada reduce el peso de 4,47 GB (8 bits) a 2,42 GB, lo que la hace apta para equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que no se trata de una simple cuantizacion RTN: el autor aplica una mezcla de precisiones (6 bits afines en `v_proj` y `down_proj` del primer y ultimo octavo de capas, 4 bits en el resto) con escalas y normas en bfloat16, optimizada mediante OBS con Hessiano completo en dos pasadas y reajuste de escalas y sesgos. El resultado es una divergencia KL de 0,036317 frente a BF16 en WikiText-2, con un 89,99 por ciento de acuerdo top-1, manteniendo el mismo tamano de 2,42 GB que la version anterior.

El modelo conserva el modo de razonamiento (thinking) activado por defecto del modelo base y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Esta pensado para desarrolladores que quieran ejecutar un modelo multimodal de 4B en local sobre macOS sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines (grupo 64) en la mayoria de capas; 6 bits afines (grupo 64) en `v_proj` y `down_proj` del primer y ultimo octavo de capas; escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Xylolabs aplica cuantizacion afin con grupo de 64 elementos, elevando a 6 bits las proyecciones `v_proj` y `down_proj` en el primer y ultimo octavo de las capas para preservar la calidad en los extremos de la red, y manteniendo 4 bits en el resto. El ajuste se realiza con OBS (Optimal Brain Surgeon) usando el Hessiano completo en dos pasadas, seguido de un reajuste de escalas y sesgos. Segun la model card, la actualizacion del 1 de diciembre de 2026 redujo la divergencia KL un 51,2 por ciento en WikiText-2 (de 0,074396 a 0,036317) y un 46,3 por ciento en texto reservado (de 0,076745 a 0,041188) sin aumentar el tamano del repositorio.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking: false` en la configuracion de plantilla de chat.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.5-4B (no se detallan resultados especificos).
- Soporte multilingue: no confirmado en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon, permitiendo un chatbot privado sin conexion a servicios en la nube y con un peso de solo 2,42 GB en disco.
- Analisis de imagenes en el dispositivo: al ser image-text-to-text, puede describir capturas, diagramas o fotografias introducidas por el usuario, util para herramientas de accesibilidad o catalogacion de imagenes en local.
- Prototipado rapido de aplicaciones de IA en portatiles Mac: con `mlx_lm.generate` se pueden validar prompts y flujos conversacionales antes de migrar a infraestructura con GPU, gracias a la facilidad de instalacion (`pip install mlx-lm`).
- Generacion de codigo en entornos de desarrollo con recursos limitados: el modelo base Qwen3.5 tiene capacidades de programacion; esta version permite autocompletado y explicacion de codigo en un Mac sin GPU dedicada.
- Razonamiento paso a paso con modo thinking: para tareas que requieren cadenas de razonamiento (problemas matematicos, analisis logico), el modo thinking por defecto ayuda a obtener respuestas mas elaboradas, y puede desactivarse cuando se prioriza la latencia.
- Educacion y experimentacion en investigacion: investigadores pueden estudiar el efecto de la cuantizacion mixta 4/6 bits comparando esta version con el modelo BF16 original, ya que el autor publica las metricas de divergencia KL y acuerdo top-1.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al caber en memoria unificada de 8 GB o superior, sirve para demos y entornos de desarrollo sin infraestructura cloud.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 (`Qwen/Qwen3.5-4B@851bf6e8`), no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto reservado KL | Texto reservado top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| MLX 4-bit | 2,42 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,42 GB en disco; en ejecucion se requiere memoria adicional para el contexto y el estado del modelo, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No es compatible con CUDA de forma nativa por el formato MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato; para esas GPUs habria que usar otra cuantizacion del modelo base.
- Cabe en equipos consumer Apple: si, en cualquier Mac con 8 GB o mas de memoria unificada, con margen mayor en configuraciones de 16 GB en adelante.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.chat`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4,21B | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion mixta 4/6 bits, 2,42 GB, solo Apple Silicon |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4,21B | no disponible | MLX safetensors | Apache 2.0 | 4,47 GB, KL 0,001834, mayor fidelidad y mayor peso |
| Qwen/Qwen3.5-4B (BF16) | 4,21B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar, mayor requisito de memoria |
| Otros modelos 4B de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: el acuerdo top-1 frente a BF16 es del 89,99 por ciento, lo que implica que aproximadamente una de cada diez predicciones de token difiere del modelo original.
- El formato MLX limita el despliegue a Apple Silicon; no se puede usar directamente en GPUs NVIDIA ni en servidores x86 con CUDA.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles; se heredan los sesgos del modelo base Qwen3.5-4B.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking por defecto puede aumentar la latencia y el consumo de tokens.
- El modelo tiene solo 47 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo `NOTICE` del repositorio por si el autor anade condiciones adicionales derivadas del modelo base.
- No se confirma soporte de tool calling, agentes ni capacidades multilingues; para produccion en esos escenarios habria que validar empiricamente el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Metricas completas (CSV): https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit/blob/main/accuracy-by-size.csv
