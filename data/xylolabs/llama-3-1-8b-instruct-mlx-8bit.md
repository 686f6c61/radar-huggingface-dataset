# Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit

## Resumen

Llama-3.1-8B-Instruct-MLX-8bit es una conversión cuantizada a 8 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer decoder-only de 8.000 millones de parámetros con 128.000 tokens de contexto, ajustado para instrucciones y conversación, y orientado a tareas de generación de texto, razonamiento, código y uso de herramientas.

La relevancia de esta variante radica en que permite ejecutar un modelo de 8B en hardware Apple con una degradación mínima respecto a BF16: la model card reporta una divergencia KL de 0,000373 en WikiText-2 y una coincidencia top-1 del 99,15 % frente a la versión BF16, con un peso de 8,53 GB. Frente a las variantes de 4 y 6 bits del mismo autor, el 8-bit es la opción de mayor fidelidad dentro de esta familia de cuantizaciones MLX.

El repositorio tiene 465 descargas y 0 likes en el momento de la consulta, con licencia Llama 3.1 Community License y soporte declarado para ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base); recuento no verificado en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento desde cero. El modelo base, Llama-3.1-8B-Instruct, es un transformer decoder-only de 8.000 millones de parámetros desarrollado por Meta, con atención por grupos (GQA), codificación posicional RoPE y una ventana de contexto de 128.000 tokens. Fue ajustado para seguir instrucciones y mantener conversaciones multi-turno, con soporte declarado de tool calling y de ocho idiomas.

La conversión realizada por Xylolabs transforma los pesos BF16 originales al formato MLX y los cuantiza a 8 bits. La model card cuantifica la fidelidad de esta conversión frente a BF16 mediante divergencia KL y coincidencia top-1 en tres conjuntos: WikiText-2 (KL 0,000373, top-1 99,15 %), chat (KL 0,000300, top-1 99,02 %) y un conjunto held-out (KL 0,000483, top-1 98,59 %). Para comparar, la variante de 4 bits del mismo autor llega a una KL de 0,049026 en WikiText-2 y un top-1 del 88,53 %, lo que sitúa al 8-bit como la opción casi sin pérdida de la familia. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Razonamiento y resolución de problemas de complejidad media, heredados del modelo base.
- Generación y explicación de código, con soporte de tool calling / function calling según el modelo base.
- Flujos de agentes y razonamiento multi-paso mediante llamadas a herramientas.
- Capacidad multilingüe en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Contexto largo de hasta 128.000 tokens para documentos extensos y conversaciones prolongadas.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-lm, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon, sin depender de la nube, y gestiona conversaciones multi-turno con hasta 128.000 tokens de contexto, lo que permite adjuntar documentos largos en la misma sesión.
- Generación de código en el portátil del desarrollador: al soportar tool calling y estar cuantizado a 8 bits con pérdida mínima (top-1 del 99,15 % frente a BF16), es adecuado para autocompletado, explicación de código y refactorizaciones en entornos locales de Apple Silicon.
- Procesamiento de documentos extensos: la ventana de 128.000 tokens permite resumir contratos, informes o artículos largos en una sola pasada, sin trocear el texto y perder coherencia entre secciones.
- Atención al cliente en español y otros idiomas europeos: el soporte declarado de español, alemán, francés, italiano y portugués lo hace utilizable para respuestas automatizadas multi-turno en mercados hispanohablantes y europeos.
- Prototipado de agentes con herramientas: su soporte de function calling permite construir pipelines de agentes que consulten APIs o bases de datos antes de responder, con la ventaja de ejecutarse en local para pruebas y desarrollo.
- Evaluación y benchmarking de cuantizaciones: al publicar el autor métricas KL y top-1 frente a BF16 para las variantes de 3, 4, 6 y 8 bits, este repositorio sirve como referencia para medir el impacto de la cuantización en tareas reales antes de desplegar una variante más agresiva.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,53 GB | 0,000373 | 99,15 % | 0,000300 | 99,02 % | 0,000483 | 98,59 % |
| Xylolabs MLX 6-bit | 6,52 GB | 0,002071 | 97,995 % | no disponible | no disponible | 0,002190 | 97,569 % |
| Xylolabs MLX 4-bit | 4,64 GB | 0,049026 | 88,529 % | 0,045901 | 91,608 % | 0,046646 | 89,284 % |
| Xylolabs MLX 3-bit | 4,22 GB | 0,098257 | 86,025 % | no disponible | no disponible | 0,103999 | 84,873 % |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el archivo de pesos ocupa 8,53 GB; en Apple Silicon se recomienda un Mac con al menos 16 GB de memoria unificada para dejar margen a la caché KV con contextos largos.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4); el formato MLX está pensado para el backend Metal de estos chips. No es ejecutable directamente en GPU NVIDIA o AMD sin reconvertir los pesos.
- Cabe en hardware de consumo: sí, en Mac con 16 GB o más de memoria unificada; con 8 GB el margen para contexto largo es muy reducido.
- Opciones de despliegue: mlx-lm (versión 0.32.2 según la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`; para otros backends (vLLM, llama.cpp, Ollama, TGI) sería necesario convertir los pesos a GGUF o safetensors estándar, no incluido en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8B | 128K | MLX 8-bit | Llama 3.1 | Fidelidad top-1 del 99,15 % frente a BF16 |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8B | 128K | MLX 4-bit | Llama 3.1 | 4,64 GB, top-1 del 88,53 % en WikiText-2 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | BF16 safetensors | Llama 3.1 | Modelo base sin cuantizar, requiere más memoria |
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8B | 128K | MLX 6-bit | Llama 3.1 | 6,52 GB, top-1 del 97,995 % en WikiText-2 |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una pérdida pequeña pero medible: KL de 0,000373 y top-1 del 99,15 % frente a BF16 en WikiText-2, con degradación ligeramente mayor en el conjunto held-out (top-1 del 98,59 %).
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B Instruct; no se han publicado evaluaciones de seguridad o de tasas de alucinación específicas para esta cuantización.
- El formato MLX está atado al ecosistema Apple Silicon y a la librería mlx-lm; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI sin reconversión.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y una Acceptable Use Policy que debe respetarse en producción.
- El contexto de 128.000 tokens es una capacidad heredada del modelo base; no se han publicado mediciones de rendimiento de esta cuantización con contextos muy largos, donde la memoria para la caché KV puede ser limitante en equipos de 16 GB.
- La información disponible no detalla sesgos específicos ni evaluaciones por idioma; el soporte multilingüe se declara en la model card pero no se cuantifica.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni el consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Repositorio del proyecto Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
