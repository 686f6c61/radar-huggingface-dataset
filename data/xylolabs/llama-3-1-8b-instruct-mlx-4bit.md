# Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit

## Resumen

Llama-3.1-8B-Instruct MLX 4-bit es una conversión cuantizada a 4 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en hardware Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos originales de Meta convertidos a la librería MLX y comprimidos con cuantización de 4 bits, lo que reduce el peso del repositorio hasta 4,7 GB (4,64 GB de pesos) frente a los aproximadamente 16 GB en BF16.

El modelo base es un transformer decoder-only denso de 8.030.261.248 parámetros (unos 8B), con una ventana de contexto de 128K tokens según la documentación del modelo original de Llama 3.1. La conversión mantiene las capacidades del modelo instruct de Meta: generación de texto, razonamiento, código, matemáticas y soporte multilingüe en ocho idiomas declarados (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).

Su relevancia práctica está en que permite ejecutar un modelo de 8B con contexto largo en equipos Mac con memoria unificada, sin GPU dedicada, usando `mlx-lm`. La model card incluye métricas de fidelidad frente al original en BF16 (divergencia KL y acuerdo top-1), lo que ayuda a decidir entre las variantes de 3, 4, 6 y 8 bits publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), convertido a MLX |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | 4 bits (esta variante); el autor publica tambien 3, 6 y 8 bits |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA) y las mejoras introducidas en la familia Llama 3.1, incluida una ventana de contexto de 128K tokens. Xylolabs no ha reentrenado ni ajustado el modelo; su aportación es la conversión de los pesos a MLX y la cuantización a 4 bits, con el objetivo de ejecutarlo de forma eficiente en el framework MLX de Apple.

No se dispone en la información proporcionada de detalles sobre el proceso de cuantización más allá del tamaño resultante (4,64 GB) y las métricas de fidelidad frente a BF16. La model card documenta la calibración mediante divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite cuantificar la pérdida de calidad respecto al modelo original. El entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se detalla en esta ficha porque la información proporcionada no lo incluye.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct de Meta.
- Razonamiento y resolución de problemas de matemáticas y lógica a nivel de un modelo de 8B.
- Generación y explicación de código, con soporte de instrucciones en lenguaje natural.
- Capacidades multilingües en los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).
- Soporte de contexto largo de hasta 128K tokens, útil para documentos extensos y conversaciones largas.
- Compatibilidad con `mlx_lm.generate` y `mlx_lm.chat` para inferencia y chat interactivo.
- No se documenta en la información disponible soporte explícito de tool calling, visión, audio ni modo de razonamiento extendido más allá de lo que ofrece el modelo base.

## Casos de uso

- Asistente de escritorio en Mac: ejecutar el modelo localmente con `mlx_lm.chat` para un asistente conversacional privado sin conexión, aprovechando la memoria unificada de los equipos Apple Silicon.
- Procesamiento de documentos largos: resumir o extraer información de contratos, informes o artículos de decenas de miles de tokens gracias a la ventana de 128K del modelo base.
- Generación de código en local: usar el modelo como copiloto en el editor para autocompletar y explicar fragmentos, sin enviar código a servicios externos.
- Atención al cliente prototipo: construir un chatbot multi-turno con contexto largo para pruebas de concepto en entornos de desarrollo sobre Mac.
- Traducción y redacción multilingüe: tareas de traducción entre los ocho idiomas soportados y redacción asistida en español, francés, alemán, etc.
- Investigación y experimentación: comparar la fidelidad de distintas cuantizaciones (3, 4, 6, 8 bits) usando las métricas KL y top-1 publicadas para estudiar el impacto de la compresión.
- Educación y demostraciones: desplegar un modelo de 8B en portátiles Mac para talleres o demos sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de la cuantización frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 4,64 GB | 0,049026 | 88,53% | 0,045901 | 91,61% | 0,046646 | 89,28% |
| MLX 8-bit | 8,53 GB | 0,000373 | 99,147% | 0,000300 | 99,020% | 0,000483 | 98,588% |
| MLX 6-bit | 6,52 GB | 0,002071 | 97,995% | no disponible | no disponible | 0,002190 | 97,569% |
| MLX 3-bit | 4,22 GB | 0,098257 | 86,025% | no disponible | no disponible | 0,103999 | 84,873% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos de 4 bits ocupan 4,64 GB; con overhead de ejecución conviene disponer de al menos 8-16 GB de memoria unificada para contexto moderado, y más para aprovechar los 128K tokens.
- Hardware objetivo: Apple Silicon (MLX). La model card orienta el despliegue a Mac Studio con M5 Max o M5 Ultra y entre 36 y 512 GB de memoria unificada; para esta variante de 4 bits basta con menos memoria que la de 8 bits.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este formato; MLX está pensado para Apple Silicon, por lo que en GPU NVIDIA habría que recurrir a otras conversiones (GGUF, vLLM).
- Cabe en GPU de consumo: no aplica de forma directa; en MacBook con chip M-series y memoria unificada suficiente puede ejecutarse.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 indicada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8,03B | 128K | MLX safetensors 4-bit | Llama 3.1 | Foco en Apple Silicon, 4,64 GB |
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8,03B | 128K | MLX safetensors 8-bit | Llama 3.1 | Mayor fidelidad (top-1 99,1%), 8,53 GB |
| Xylolabs Llama-3.1-8B-Instruct MLX 3-bit | 8,03B | 128K | MLX safetensors 3-bit | Llama 3.1 | Menor tamano (4,22 GB), top-1 86,0% |
| meta-llama/Llama-3.1-8B-Instruct (original) | 8,03B | 128K | safetensors BF16 | Llama 3.1 | Referencia de calidad, ~16 GB |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad: divergencia KL de 0,049 y acuerdo top-1 de 88,53% en WikiText-2 frente a BF16; para tareas sensibles puede ser preferible la variante de 8 bits.
- Hereda los sesgos y riesgos de alucinación del modelo base Llama 3.1 8B Instruct; no se documentan evaluaciones de seguridad específicas para esta conversión.
- El soporte multilingüe se limita a los ocho idiomas declarados; el rendimiento en otros idiomas no está garantizado.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar `LICENSE` y `USE_POLICY.md` antes de un despliegue en producción.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con vLLM, TGI o llama.cpp.
- El repositorio tiene pocas descargas (224) y ningún "like", por lo que la validación comunitaria es escasa; conviene verificar la integridad de los pesos antes de usarlos en producción.
- No se documentan capacidades de tool calling, visión o audio en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Benchmark completo: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
