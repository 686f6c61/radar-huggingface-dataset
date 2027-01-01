# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantización en 8 bits para MLX (Apple Silicon) del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. Se distribuye como un repo de 34,98 GB en formato safetensors cuantizado afín de 8 bits con grupo de cuantización de 64, pensada para ejecutarse con la librería mlx-lm de Apple sobre Mac con memoria unificada.

El modelo base pertenece a la familia Nemotron 3.5 Lightning de NVIDIA, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos (arquitectura híbrida tipo nemotron_h, de la que NVIDIA ha publicado variantes MoE recurrentes). La cuantización de Xylolabs reduce el peso en disco respecto al BF16 de referencia manteniendo una divergencia KL media frente a la referencia de 0,00475 en WikiText-2 y un acuerdo de top-1 del 97,17 %, lo que permite desplegar un modelo de esta escala en equipos Apple de 48 GB o más.

Es relevante porque cubre el hueco de ejecución local en Mac de un modelo de 30B con activación dispersa (3B activos), ofreciendo una alternativa de 8 bits (más fiel) y otra de 4 bits OBS (más ligera, 20,29 GB) para flujos de texto y conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (familia Nemotron de NVIDIA, MoE con activación dispersa; detalles completos de la arquitectura base no disponibles en la ficha) |
| Parametros totales | 30B (etiqueta del modelo: 30B-A3B; recuento sin verificar en la ficha) |
| Parametros activos | ~3B (según denominación 30B-A3B) |
| Longitud de contexto | Hasta 32K en Mac con 64 GB o más de memoria unificada; 8K en equipos de 48 GB (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits, afín, grupo de cuantización g=64 con normas, escalas y sesgos en BF16 (existe también una variante 4 bits OBS de Xylolabs) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (cuantizado, librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revisión `a9904d24`). La etiqueta `nemotron_h` indica que el modelo base emplea la arquitectura híbrida de la familia Nemotron, con mezcla de expertos y activación dispersa: 30B parámetros totales y en torno a 3B activos por token, lo que reduce el coste computacional por paso sin rebajar la capacidad nominal del modelo.

Xylolabs aplica una cuantización afín de 8 bits con grupo de 64 (parámetros de normalización, escalas y sesgos conservados en BF16). No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones adicionales del base.

La model card también menciona soporte de decodificación especulativa MTP (multi-token prediction) en `oMLX >= 0.8.6rc1`, activable con `mtp_enabled = true`, y enlaza a una guía en modelzoo.xylolabs.com.

## Capacidades

- Generación de texto y conversación en modo text-generation (pipeline declarado: `text-generation`).
- Modelo base con activación dispersa (3B activos de 30B), orientado a inferencia local en Apple Silicon.
- Compatibilidad con `mlx-lm` para generación CLI y API Python.
- Soporte en `oMLX` (servidor local de MLX) con decodificación especulativa MTP opcional.
- Cuantización de 8 bits con fidelidad al BF16 de referencia: KL media 0,00475 y top-1 97,17 % en WikiText-2.
- Existencia de una variante 4 bits OBS (20,29 GB) para equipos con menos memoria unificada.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes, visión, audio, pensamiento extendido ni multilingüismo.

## Casos de uso

- Asistente de texto conversacional local en Mac: ejecución con `mlx_lm.generate` o servidor `oMLX` para conversaciones de un solo turno o multi-turno, aprovechando hasta 32K tokens de contexto en equipos de 64 GB o más.
- Prototipado de aplicaciones de IA en Apple Silicon sin GPU dedicada: el formato MLX evita conversiones a GGUF y permite integrar el modelo en scripts Python con `mlx-lm`.
- Análisis de documentos medianos en local: con 32K de contexto se pueden pasar contratos, informes o artículos completos para resumen o extracción, siempre que el equipo disponga de 64 GB o más de memoria unificada.
- Servidor de generación de texto en red local: `oMLX serve --model-dir ./models` expone el modelo como servicio para clientes internos, con decodificación especulativa MTP para reducir latencia.
- Evaluación comparativa de cuantizaciones: el repo incluye un `BENCHMARKS.md` y gráficas de KL y top-1 frente a la variante 4 bits, útil para decidir el equilibrio memoria/fidelidad en producción.
- Desarrollo de flujos con agentes de código sobre macOS: la model card proporciona una instrucción reutilizable para que un agente ejecute el modelo en mlx-lm, lo que sirve como base para pipelines internos de pruebas.

## Benchmarks y rendimiento

La información disponible incluye únicamente métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al BF16 de referencia):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín g=64, normas/escalas/sesgos BF16) | 34,98 GB | 0,00475 | 97,17 % | 0,00557 | 97,06 % |
| Xylolabs MLX 4-bit (OBS) | 20,29 GB | 0,01947 | 94,25 % | 0,01901 | 94,65 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 35,0 GB; peso de la cuantización 8-bit: 34,98 GB.
- MacBook Pro / Mac mini con 48 GB de memoria unificada: cabe con contexto de 8K.
- MacBook Pro / Mac Studio con 64 GB: cabe con contexto de 32K.
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: cabe con contexto de 32K.
- No está pensado para GPU NVIDIA ni AMD; el formato es MLX y requiere Apple Silicon.
- Despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa, y descarga con `hf download` a un directorio local.
- Alternativa de menor huella: la variante `Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit` de 20,29 GB, adecuada para equipos con menos memoria unificada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (fidelidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit (este) | 30B totales / ~3B activos | Hasta 32K (64+ GB) | KL 0,00475 / top-1 97,17 % vs BF16 | openmdw-1.1 | Hugging Face, MLX |
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | 30B totales / ~3B activos | No disponible en la ficha | KL 0,01947 / top-1 94,25 % vs BF16 | openmdw-1.1 (presumible, no confirmado) | Hugging Face, MLX |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B totales / ~3B activos | No disponible en la ficha | Referencia BF16 | No disponible en la ficha | Hugging Face |

No se dispone de otros modelos comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Solo compatible con Apple Silicon y la librería MLX; no se puede cargar en vLLM, TGI, llama.cpp con GPU NVIDIA ni en Ollama sin conversión previa.
- El contexto efectivo depende de la memoria unificada: con 48 GB baja a 8K, muy por debajo de los 32K posibles con 64 GB o más.
- Los recuentos de parámetros (30B / 3B activos) son la etiqueta del modelo y no han sido verificados según la ficha de Hugging Face.
- Idiomas soportados no declarados: no se garantiza comportamiento multilingüe.
- La cuantización introduce pérdida frente a BF16 (KL 0,00475, top-1 97,17 %); en tareas sensibles conviene validar con el modelo base.
- Riesgo de alucinación inherente a un modelo de lenguaje de 30B; no hay datos de evaluación en benchmarks de razonamiento en la información disponible.
- Licencia openmdw-1.1: las condiciones de uso comercial deben revisarse directamente en el texto de la licencia antes de desplegar en producción.
- No se documentan en la ficha capacidades de tool calling, agentes, visión ni pensamiento extendido, por lo que no deben asumirse.
- Las métricas de la model card son de fidelidad de cuantización, no de calidad de tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
