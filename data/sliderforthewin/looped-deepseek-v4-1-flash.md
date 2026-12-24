# sliderforthewin/Looped-DeepSeek-V4.1-Flash

## Resumen
Looped-DeepSeek-V4.1-Flash es un adaptador de profundidad recurrente (bucle) publicado por el usuario sliderforthewin para el modelo base DeepSeek-V4.1-Flash (checkpoint 1017, 552B parámetros, congelado). El adaptador ocupa aproximadamente 33M parámetros (un 0,006% del modelo base) y se aplica sobre 12 capas decodificadoras intermedias (L24-35), con una coda LoRA en L36-37 y una cabeza de parada, dejando congeladas las capas de lectura L38-39.

Su relevancia reside en que mejora el rendimiento en tareas de código sin reentrenar el modelo completo: según la model card, eleva LiveCodeBench v6 a 84,9% (45/53) con ventana de 32k y a 90,6% (48/53) con 64k sin tope, al tiempo que reduce los tokens de razonamiento (etiquetas think) en un 19-23% de media. Además incluye una técnica de decodificación contrastiva llamada LoopCD-Hidden y soporte para vLLM con CUDA Graphs y para Apple Silicon mediante la librería sushi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con profundidad recurrente (looped transformer) sobre el modelo base; adaptador LoRA recurrente |
| Parámetros totales | Adaptador: aproximadamente 33M parámetros; modelo base: 552B parámetros |
| Parámetros activos | No disponible |
| Longitud de contexto | 32k y 64k (evaluado con ventana de 64k; el modelo base define el límite real) |
| Tipos de cuantización | mxfp4, STQ 1.75-bpw, STQ 2.7-bpw, FP32/BF16 para el adaptador |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (entry.safetensors, directorios core/ y coda/); compatible con MLX y vLLM |

## Arquitectura y entrenamiento
El adaptador implementa un esquema de profundidad recurrente sobre un subconjunto de capas del modelo base congelado: aplica un bucle iterativo (configurable con depth=2 o depth=3, con parámetros omega y referencia previa) sobre las capas L24-35, una coda LoRA en L36-37 y una cabeza de parada, manteniendo las capas L38-39 de lectura completamente congeladas. Esta configuración, según el autor, elimina los bloqueos de cierre de las etiquetas think que afectaban a la versión anterior R5-A en turnos agénticos con baja cuantización y preserva el borrador especulativo DSpark del modelo base (taps L37-39) con aceleraciones de 1,50x a 1,58x sin reentrenarlo.

El entrenamiento del adaptador (checkpoint v41-000060) se realizó con 60 pasos de "Dual Progressive Margin" y las variantes LoRA en la coda. Además, introduce la técnica LoopCD-Hidden (decodificación contrastiva sobre estados ocultos) para la generación recursiva. Los detalles completos de hiperparámetros y composición del dataset de entrenamiento no están disponibles en la información proporcionada.

## Capacidades
- Generación de código en tareas complejas (LiveCodeBench v6, reparaciones de repositorios en Agentic19).
- Razonamiento en modo pensamiento mediante etiquetas think, con control de profundidad de bucle (depth 2 o 3).
- Decodificación especulativa integrada con el borrador DSpark del modelo base.
- Ejecución en vLLM con CUDA Graphs completas de decodificación y en Apple Silicon mediante sushi.
- Soporte de cuantizaciones de bajo bit (mxfp4, STQ 1.75-bpw y 2.7-bpw).
- Tareas agénticas de múltiples pasos (19/19 en reparaciones de repositorios Agentic19 según la model card).
- Capacidades multilingües, tool calling y visión: no disponibles en la información proporcionada.

## Casos de uso
- Generación de código en producción: el adaptador se integra en vLLM y permite ejecutar el modelo base de 552B con un bucle recurrente ligero, mejorando LiveCodeBench v6 hasta 90,6% con 64k de contexto para pipelines de revisión y generación de código.
- Reparación automática de errores en repositorios: en Agentic19 el autor reporta 19/19 (100%) con ventana uniforme de 64k, útil en flujos de CI/CD que corrigen fallos de build paso a paso.
- Despliegue en Apple Silicon: con la cuantización STQ-2.7-bpw y la integración en sushi, se obtiene 88,5% en evaluación local reduciendo tokens en un 21,1%, apto para estaciones de trabajo Mac sin GPU NVIDIA.
- Atención al cliente con bajo coste de tokens: la reducción de tokens de pensamiento (mediana -37,4%) y el menor tiempo de generación con depth=2 y omega=0,0 abaratan despliegues de chat multi-turno.
- Investigación en arquitecturas recurrentes: el adaptador ofrece una vía reproducible para estudiar profundidad recurrente y decodificación contrastiva sobre un modelo congelado, con checkpoints históricos archivados.
- Evaluación de cuantizaciones de bajo bit: al soportar mxfp4 y STQ 1.75/2.7-bpw, sirve para medir la degradación de modelos de gran escala en entornos de memoria reducida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración |
|---|---|---|
| LiveCodeBench v6 (53 problemas) | 84,9% (45/53) | 32k de contexto |
| LiveCodeBench v6 (53 problemas) | 90,6% (48/53) | 64k de contexto sin tope |
| LiveCodeBench hard45 | 88,9% (40/45) | 64k de contexto |
| LiveCodeBench hard20_disjoint | 90,0% | 64k de contexto |
| Agentic19 (reparaciones de repositorio) | 100% (19/19) | Ventana uniforme de 64k |
| Reducción de tokens think | -19% a -23% de media; -37,4% en mediana | Frente al modelo sin adaptador |
| Velocidad en vLLM | 57,6 tok/s (1 secuencia en frío); 685-1.136 tok/s en lote | Full Decode CUDA Graphs |
| Aceleración de DSpark | 1,50x a 1,58x | 1,67 aceptados por ronda con T=2 |

Ganancias declaradas frente al modelo base sin modificar: +5,7 puntos en LiveCodeBench v6 a 32k, +9,4 puntos frente a 1-Pass Same-LoRA y +7,5 puntos frente a Anchor-Only. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- El adaptador pesa aproximadamente 126 MiB en FP32 y 66 MB en BF16; el requisito real de VRAM lo determina el modelo base DeepSeek-V4.1-Flash de 552B parámetros.
- GPU recomendadas para el modelo base: no disponibles en la información proporcionada; el autor menciona despliegue en vLLM con CUDA Graphs, AMD Strix Halo mediante libosmos y 2x DGX Spark con TensorFold.
- Compatible con Apple Silicon mediante la librería sushi y cuantizaciones STQ de bajo bit (1,75 y 2,7 bpp).
- Opciones de despliegue: vLLM (con el plugin vllm_loop), MLX y sushi en Apple Silicon.
- Throughput medido en vLLM: 57,6 tok/s con una sola secuencia en frío y 685-1.136 tok/s en lote.
- Latencia de extremo a extremo con el modelo base completo: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash (v41-000060) | Adaptador 33M sobre base 552B | 32k / 64k | LCB v6 90,6% a 64k; Agentic19 100% | MIT | Hugging Face, MLX y vLLM |
| DeepSeek-V4.1-Flash-1017 (base sin modificar) | 552B | No disponible | Inferior en +5,7 puntos a 32k según el autor | No disponible | Hugging Face |
| R5-A (checkpoints r5a-*) | Adaptador previo | No disponible | Inferior; bloqueos de pensamiento con baja cuantización | MIT | Archivo histórico en el mismo repo |
| 1-Pass Same-LoRA | Adaptador sin bucle | No disponible | 9,4 puntos inferior en LCB v6 a 32k | No disponible | Referencia de ablación |

## Limitaciones y advertencias
- El adaptador requiere el modelo base DeepSeek-V4.1-Flash-1017; su licencia MIT no exime de cumplir las condiciones del modelo base.
- Los checkpoints r5a-* están obsoletos y presentan bloqueos conocidos de cierre de etiquetas think en configuraciones de baja cuantización; solo deben usarse para reproducibilidad.
- Algunas cifras de la model card proceden de arneses de evaluación posteriores a correcciones del propio autor, por lo que conviene revisar el kit de evaluación adjunto antes de citarlas.
- No hay datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinación medidos específicamente para el adaptador.
- El rendimiento en tareas agénticas depende de la profundidad configurada (depth=2 frente a depth=3) y del modo de decodificación contrastiva; usar la configuración recomendada para cada caso.
- Uso eficiente en local exige cuantizaciones de bajo bit del modelo base (1,75 o 2,7 bpp), con la consiguiente pérdida de calidad asociada.

## Enlaces
- [Repositorio en Hugging Face](https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash)
- [Versión 1214 (fase-gated)](https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214)
- [Artículo técnico de Looped DeepSeek-V4.1](https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/)
- [Artículo técnico de la versión 1214](https://blog.tiltastech.com/projects/looped-deepseek-v41-1214-recurrent-depth/)
- [Kit de evaluación dsv41-loop-eval](https://github.com/jasontitus/dsv41-loop-eval)
- [Entrenador MLX y plugin vLLM](https://github.com/jasontitus/mlx-stq-trainer)
- [Integración en sushi (PR 280)](https://github.com/beamivalice/sushi/pull/280)
- [Incidente de bloqueos en R5-A](https://github.com/jasontitus/dsv41-loop-eval/issues/3)
- [Paper de referencia (arxiv:2610.02185)](https://arxiv.org/abs/2610.02185)
