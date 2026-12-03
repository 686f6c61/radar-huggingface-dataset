# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Qwen3.6-27B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con la librería MLX de Apple en hardware con memoria unificada (chips de la familia M). El modelo conserva la arquitectura y los pesos del modelo base de Qwen, pero se distribuye en formato MLX safetensors listo para `mlx-lm`, con un tamaño de repositorio de 28,6 GB y 26.895.993.856 parámetros reales según los safetensors.

La relevancia de esta ficha radica en que es una cuantización de alta fidelidad: según la model card, la versión 8-bit mantiene una divergencia KL de 0,002949 frente al modelo BF16 en WikiText-2 y un 98,00% de acuerdo top-1, lo que la sitúa muy cerca del modelo original en calidad de generación. Es, por tanto, una opción para ejecutar un modelo de ~27B en Macs de gama alta con pérdida de calidad mínima.

La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo base, por lo que no hereda capacidades multimodales. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.6, tag `qwen3_5`); sin torre de visión ni capa MTP en esta conversión |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens en configuraciones de 64 GB o más de memoria unificada; 140K en 36 GB con la variante 4-bit; 80K en 48 GB con la 8-bit |
| Tipos de cuantizacion | 8-bit (esta release); el autor publica también una variante mixta 4-bit/6-bit con OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer de la familia Qwen3.5 (tag `qwen3_5` en Hugging Face) con aproximadamente 26,9B parámetros. La conversión de Xylolabs elimina explícitamente la torre de visión y la capa MTP del modelo original, de modo que el resultado es un modelo estrictamente de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La innovación técnica de esta release está en el proceso de cuantización. Para la variante 8-bit, la model card reporta métricas de fidelidad frente al BF16 del mismo modelo: KL de 0,002949 y 98,00% de acuerdo top-1 en WikiText-2, y KL de 0,001016 y 98,56% top-1 en texto held-out. La variante 4-bit del mismo autor emplea una estrategia mixta (6-bit en 20 proyecciones sensibles: `mlp.down_proj` en capas 0-7 y 56-63, y `self_attn.v_proj` en capas 3, 7, 59 y 63; 4-bit en el resto), refinada con OBS de dos pasadas ordenado por Hessiano y reajuste completo de escalas y sesgos. Esa misma metodología de calibración es la que respalda la calidad de la release 8-bit.

## Capacidades

- Generación de texto conversacional y de propósito general, con modo de razonamiento activado por defecto (el modelo "piensa" antes de responder; se puede desactivar con `enable_thinking: false` en la configuración de la plantilla de chat).
- Razonamiento multi-paso y respuestas encadenadas, gracias al modo thinking nativo del modelo base.
- Generación de código y matemáticas: capacidad heredada del modelo base Qwen, aunque no se aportan benchmarks específicos en la información disponible.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card de esta conversión; debe validarse contra el modelo base.
- Capacidades de agente y multi-step reasoning: no documentadas en esta release.
- Capacidades multilingües: no disponibles (la model card no lista idiomas).
- Sin capacidades de visión ni audio: la torre de visión fue eliminada en la conversión.

## Casos de uso

- Asistente conversacional local en Mac: con 28,6 GB de pesos y `mlx-lm`, el modelo se ejecuta íntegramente en un Mac Studio con 48 GB o más de memoria unificada, sin depender de la nube ni de GPUs dedicadas.
- Procesamiento de documentos largos en local: la ventana de hasta 256K tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Generación de código en flujos de desarrollo sobre Apple Silicon: integrable en editores y scripts mediante `mlx_lm.generate`, con la ventaja de mantener los datos en la máquina.
- Razonamiento y análisis técnico con modo thinking: útil para tareas de depuración, planificación y explicación paso a paso donde interesa ver el razonamiento intermedio.
- Prototipado e investigación de cuantización: sirve como referencia de fidelidad 8-bit frente a BF16 para estudiar el impacto de la cuantización en la calidad de generación.
- Despliegue en estaciones de trabajo con memoria unificada de 64-512 GB: escenarios de inferencia por lotes o servicios internos donde no se dispone de GPUs NVIDIA.
- Evaluación comparativa de cuantizaciones: la disponibilidad de variantes 4-bit y 8-bit del mismo autor permite medir el trade-off calidad/memoria en el mismo hardware.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente al BF16 del mismo modelo, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Metrica | MLX 8-bit | MLX 4-bit | mlx-lm RTN 4-bit (mismo mapa de bits) |
|---|---:|---:|---:|
| Tamano | 28,58 GB | 15,49 GB | 15,49 GB |
| WikiText-2 KL | 0,002949 | 0,028544 | 0,056691 |
| WikiText-2 top-1 | 98,00% | 93,56% | 90,11% |
| Held-out KL | 0,001016 | 0,036375 | 0,065961 |
| Held-out top-1 | 98,56% | 94,11% | 90,03% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,6 GB solo para pesos en 8-bit; el contexto adicional consume memoria proporcional. La model card recomienda 48 GB para 80K de contexto y 64 GB o más para 256K.
- Hardware recomendado: Mac Studio M5 Max (40 núcleos GPU) con 48-128 GB, Mac Studio M5 Ultra con 96-512 GB. La variante 4-bit (15,5 GB) permite 140K de contexto en 36 GB.
- GPU consumer: no aplica en el sentido tradicional; MLX está diseñado para Apple Silicon. No se documenta soporte para GPUs NVIDIA o AMD en esta release.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior, mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | ~26,9B | hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 38 descargas |
| Xylolabs/Qwen3.6-27B-MLX-4bit | ~26,9B | hasta 140K (36 GB) | MLX safetensors 4-bit/6-bit mixto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | ~26,9B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP fueron eliminadas, por lo que no se pueden usar entradas de imagen ni las optimizaciones de decodificación multi-token del modelo base.
- Dependencia de MLX: los pesos solo son utilizables con `mlx-lm` en Apple Silicon; no son directamente compatibles con vLLM, llama.cpp ni GPUs NVIDIA sin reconversión.
- Contexto reducido según memoria: en 48 GB con la variante 8-bit el contexto útil baja a 80K, muy por debajo del máximo de 256K.
- Idiomas no especificados: la model card no documenta la cobertura lingüística, lo que impide garantizar calidad en castellano sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos generativos; el modo thinking por defecto puede aumentar la latencia y el consumo de tokens si no se desactiva.
- Sesgos: no se documentan sesgos conocidos en la información disponible; deben evaluarse contra el modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la conversión es obra de Xylolabs y conviene revisar el fichero `NOTICE` para las obligaciones de atribución.
- Madurez: release inicial (2026-12-02) con muy pocas descargas (38) y sin likes; no hay evidencia comunitaria de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagen de precisión KL: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Imagen de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit/resolve/main/accuracy-top1-dark.png
