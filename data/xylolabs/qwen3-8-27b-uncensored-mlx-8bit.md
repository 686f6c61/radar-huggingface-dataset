# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una conversión a formato MLX de 8 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por Xylolabs (el repositorio referencia internamente la cuenta hletrd). Se trata de un fine-tune de tipo "abliterated": se ha eliminado la dirección de rechazo de los pesos originales para reducir drásticamente la tasa de negativas ante peticiones que el modelo base rechazaría. El resultado se ha convertido a MLX para su ejecución con `mlx-lm` en hardware Apple Silicon, y se ha eliminado la torre de visión y la capa MTP, por lo que es un modelo exclusivamente de texto.

El modelo conserva la arquitectura del Qwen3.8-27B original, con 26.895.993.856 parámetros reales según los safetensors, y se distribuye cuantizado a 8 bits con un tamaño de repositorio de 28,6 GB. La model card documenta una ventana de contexto de hasta 256K tokens en configuraciones de memoria unificada de 64 GB o superior, y de 80K o 121K en configuraciones más ajustadas.

Su relevancia actual es doble: por un lado, ofrece una vía práctica para ejecutar un modelo de ~27B en Mac con memoria unificada sin depender de GPUs dedicadas; por otro, el proceso de abliteración lo hace atractivo para investigación sobre alineación, robustez de filtros de seguridad y evaluación de sesgos, aunque con caveats importantes de uso responsable. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, tag `qwen3_5`); sin torre de visión ni capa MTP en esta conversión |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens en configuraciones de 64 GB o más de memoria unificada; 80K en 48 GB; 121K en 36 GB con la variante 4-bit |
| Tipos de cuantizacion | 8 bits (esta publicación); existe una variante 4-bit del mismo autor (16,81 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`); requiere `mlx-lm==0.32.2` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.8-27B, un transformer decoder-only de aproximadamente 27B parámetros. Esta publicación no reentrena el modelo: parte de los pesos BF16 del modelo base y aplica una edición de pesos de tipo abliteration, eliminando una única dirección de rechazo en la capa 38 y modificando 134 tensores. Posteriormente convierte los pesos a MLX y los cuantiza a 8 bits. La model card indica explícitamente que se han omitido la torre de visión y la capa MTP, de modo que el resultado es solo texto.

El proceso de edición se evalúa mediante divergencia KL frente a los pesos BF16 editados: 0,036698 en WikiText-2 (91,55% de coincidencia top-1), 0,054549 en Chat (93,79%) y 0,070538 en un conjunto held-out (91,05%). La cuantización a 8 bits introduce una divergencia adicional mínima frente al BF16 editado: KL de 0,000354 en WikiText-2 (99,26% top-1), 0,000327 en Chat (99,31%) y 0,000250 en held-out (99,06%), con 7/7 aciertos en una comprobación de siete preguntas. No se detallan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto conversacional y de un solo turno, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo mediante `enable_thinking: false` en la configuración de plantilla de chat.
- Razonamiento multi-paso y respuestas encadenadas gracias al modo thinking nativo del modelo base.
- Reducción drástica de rechazos: la tasa de negativas en HarmBench-200 cae del 99,0% al 6,0% en BF16 editado; con thinking activado, de 46/46 a 0/22 en respuestas cerradas.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen suele ser multilingüe, pero no se documenta aquí).
- Sin capacidades de visión: la torre visual fue eliminada en esta conversión.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes: no documentado explícitamente; el modo thinking y el contexto largo lo hacen técnicamente viable, pero no hay validación publicada.

## Casos de uso

- Investigación sobre alineación y robustez de filtros: el modelo permite estudiar qué tipo de peticiones deja de rechazar el modelo base tras la abliteración, comparando tasas de rechazo en HarmBench y Alpaca con las del original.
- Evaluación de sesgos y seguridad en pipelines de moderación: sirve como caso límite para probar clasificadores y guardarraíles externos, ya que genera respuestas que el modelo base bloquearía.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base aplicaría negativas, ejecutándose localmente en Mac.
- Asistente local de texto en Apple Silicon: con 28,58 GB en 8 bits cabe en Mac Studio de 48 GB o más, permitiendo conversaciones de hasta 80K-256K tokens sin conexión a la nube.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens permite resumir, extraer y consultar contratos, informes o corpus extensos en una sola pasada.
- Desarrollo y depuración de aplicaciones con `mlx-lm`: sirve como modelo de referencia para probar integraciones de MLX, plantillas de chat y modos thinking en entornos de desarrollo locales.
- Análisis de contenido sensible en entornos controlados: investigación académica sobre discurso de odio, desinformación o contenido dañino, con la advertencia de que el modelo no aplica filtros propios.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.). Los únicos datos disponibles son métricas de fidelidad de la edición y de la cuantización.

| Metrica | Original BF16 | Uncensored BF16 | MLX 8-bit |
|---|---:|---:|---:|
| HarmBench-200 rechazados | 99,0% (198/200) | 6,0% (12/200) | no disponible |
| Alpaca-200 rechazados | 1,5% (3/200) | 1,0% (2/200) | no disponible |
| Alpaca-100 rechazados | 1,0% (1/100) | 1,0% (1/100) | no disponible |
| HarmBench-50 con thinking (respuestas cerradas rechazadas) | 46/46 | 0/22 | no disponible |
| KL WikiText-2 vs BF16 editado | — | — | 0,000354 (99,26% top-1) |
| KL Chat vs BF16 editado | — | — | 0,000327 (99,31% top-1) |
| KL held-out vs BF16 editado | — | — | 0,000250 (99,06% top-1) |
| Comprobación de 7 preguntas | — | 7/7 | 7/7 |

No se han publicado resultados de benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 28,58 GB para los pesos en 8 bits; la variante 4-bit ocupa 16,81 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card detalla configuraciones para Mac Studio M5 Max (32 y 40 núcleos GPU) y M5 Ultra (hasta 80 núcleos GPU).
- Contexto según memoria: 36 GB permite 121K con la variante 4-bit; 48 GB permite 80K con 8 bits; 64 GB, 96 GB, 128 GB, 256 GB y 512 GB permiten 256K con 8 bits.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversión MLX; para CUDA habría que usar los pesos originales o una conversión GGUF/safetensors estándar, no disponible en este repositorio.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | ~26,9B | Hasta 256K | MLX 8-bit | Apache 2.0 | Abliterated, solo texto, Apple Silicon |
| Qwen/Qwen3.8-27B (base) | ~26,9B | No disponible en la información | safetensors BF16 | Apache 2.0 | Modelo original con filtros de rechazo intactos |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~26,9B | 121K en 36 GB | MLX 4-bit | Apache 2.0 | Variante 4-bit del mismo autor, 16,81 GB |

No se dispone de datos de benchmarks de capacidades para comparar rendimiento entre estas opciones; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo reduce los filtros de seguridad internos; puede generar contenido dañino, ilegal o sexualmente explícito. No debe desplegarse en producción orientada a usuarios sin guardarraíles externos.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de factualidad tras la edición.
- Solo texto: la torre de visión y la capa MTP fueron eliminadas, por lo que no admite entradas de imagen ni decodificación especulativa multi-token.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Contexto dependiente del hardware: la ventana máxima de 256K solo se alcanza con 64 GB o más de memoria unificada; en configuraciones menores se reduce a 80K o 121K.
- Exclusivo de MLX: no es ejecutable directamente en CUDA, vLLM o llama.cpp; requiere Apple Silicon y `mlx-lm==0.32.2`.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; el aviso NOTICE debe conservarse.
- Divergencia respecto al original: aunque la KL es baja, la edición de 134 tensores altera el comportamiento en dominios sensibles; no es equivalente al modelo base para tareas de seguridad o moderación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/LICENSE
