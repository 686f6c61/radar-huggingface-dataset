# suheeyoon/qwen3-8b-stage2-ser-20k-h200

## Resumen
`suheeyoon/qwen3-8b-stage2-ser-20k-h200` es un ajuste fino supervisado (SFT) de segunda etapa del modelo base `Qwen/Qwen3-8B` de Alibaba Qwen, especializado en diseño molecular como agente G2D-Mol en modo de revisión `ser`. Lo publica el usuario `suheeyoon` en Hugging Face y resuelve una tarea muy concreta: generar y revisar moléculas dentro del flujo de trabajo del agente G2D-Mol, evaluado con la métrica Success@6 sobre conjuntos de validación.

El entrenamiento se realizó durante 30 épocas completas sobre el conjunto `stage2_scatter_20k` (20.000 grupos, 53.663 rondas), con semilla 42 y 8 NVIDIA H200 usando FSDP2. El repositorio es inusual: contiene los 30 checkpoints exportados a formato Hugging Face y verificados por tensores contra los pesos de entrenamiento, además de métricas por época. El mejor checkpoint según validación es `hf/epoch_007` (época 6, indexada desde cero), con un Success@6 de 0,765.

Es relevante ahora porque muestra una práctica de trazabilidad poco habitual (todos los checkpoints y su evaluación intermedia publicados) y porque, pese a estar construido sobre un modelo generalista de 8.000 millones de parámetros, su uso previsto está claramente restringido al dominio de diseño molecular. El repositorio ocupa 492,7 GB como consecuencia de almacenar 30 exportaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `Qwen/Qwen3-8B`) |
| Parametros totales | 8.000 millones (modelo base `Qwen/Qwen3-8B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | other (no concretada en la model card) |
| Formato de pesos | safetensors (via `transformers`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-8B`, un transformer decoder-only denso de 8.000 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de etapa 2 para el agente G2D-Mol en modo de revisión `ser`. Las innovaciones arquitectónicas propias del modelo base (como el modo de pensamiento con etiquetas think) no se detallan en la información disponible para este ajuste.

Los datos de entrenamiento provienen del conjunto privado `hanbum/g2d-mol-20k-h200`, materializado como `stage2_scatter_20k` con 20.000 grupos y 53.663 rondas. El entrenamiento se ejecutó durante 30 épocas con semilla 42 sobre 8 GPU NVIDIA H200 con FSDP2. Cada época se exportó a formato Hugging Face y se verificó por tensores contra los pesos de entrenamiento. No se indica si hubo RLHF, DPO u otras fases posteriores al SFT. Las métricas muestran un pico de validación temprano (0,765 en la época 7) y una meseta posterior de entre 0,72 y 0,76, con un deterioro marcado en el split out-of-distribution `test_ood`, que cae hasta 0,2867 en la época 30.

## Capacidades
- Generación de texto orientada a diseño y revisión de moléculas dentro del agente G2D-Mol en modo `ser`.
- Razonamiento multi-turno sobre grupos de moléculas: el conjunto de entrenamiento tiene 53.663 rondas repartidas en 20.000 grupos.
- Evaluación tipo Success@6 sobre conjuntos held-out de generación molecular.
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada.
- Soporte de agentes: sí, el ajuste está pensado para el agente G2D-Mol, aunque no se documentan herramientas concretas ni protocolos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.

## Casos de uso
- Generación de moléculas candidatas en pipelines de descubrimiento temprano: se puede invocar el checkpoint `epoch_007` para producir grupos de moléculas y filtrar por la métrica Success@6 en un subconjunto de validación propio, aprovechando que el modelo está ajustado específicamente para ese formato de salida.
- Revisión estructurada de propuestas moleculares (`ser`): integrar el modelo como revisor de segundo nivel que valide las salidas de un generador previo en un flujo G2D-Mol, usando el formato de rondas con el que fue entrenado.
- Reproducción de experimentos de SFT de etapa 2: el repositorio conserva los 30 checkpoints y el `summary.json`/`config.yaml`, lo que permite reproducir la curva de validación y comparar checkpoints intermedios en lugar de quedarse solo con el mejor.
- Investigación sobre estabilidad de fine-tuning prolongado: la tabla por época documenta el pico temprano (0,765 en la época 7) y la caída en `test_ood` (hasta 0,2867 en la época 30), útil para estudiar sobreajuste y generalización fuera de distribución en modelos de dominio específico.
- Evaluación comparativa de ajustes finos sobre Qwen3-8B: al estar construido sobre el mismo base que otros derivados, sirve como referencia de qué se gana y qué se pierde al especializar un modelo generalista en una tarea molecular.
- Despliegue en entornos con GPU de gran memoria: con 8.000 millones de parámetros y pesos en safetensors, es viable servirlo en nodos con H200/H100 mediante vLLM o TGI para pruebas internas del agente G2D-Mol.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta evaluación específica de la tarea mediante Success@6 en tres splits. Se resumen los puntos clave:

| Split | Mejor época | Success@6 | Última época (30) |
|---|---|---|---|
| valset | 7 | 0,7650 | 0,7383 |
| test_id | 9 | 0,7644 | 0,7400 |
| test_ood | 4 | 0,3733 | 0,2867 |

Métricas seleccionadas de la tabla por época (`valset/gen/overall_success`):

| Época | valset | test_id | test_ood |
|---|---|---|---|
| 1 | 0,7083 | 0,7433 | 0,3167 |
| 7 | 0,7650 | 0,7522 | 0,3267 |
| 9 | 0,7483 | 0,7644 | 0,3500 |
| 15 | 0,7533 | 0,7478 | 0,3167 |
| 30 | 0,7383 | 0,7400 | 0,2867 |

No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia para un transformer denso de 8.000 millones de parámetros en FP16/BF16, se sitúa en torno a 16 GB de pesos más la memoria de contexto y activaciones; en cuantización de 8 bits bajaría a unos 8 GB y en 4 bits a unos 4-5 GB, aunque el autor no publica cifras ni versiones cuantizadas.
- GPU recomendadas: el entrenamiento se realizó sobre 8x NVIDIA H200 con FSDP2. Para inferencia de los pesos safetensors en precisión completa, se recomienda H100/H200 o A100 80 GB. No se aportan mediciones de latencia ni throughput.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible. Un modelo de 8.000 millones de parámetros en BF16 no cabe en una RTX 4090 de 24 GB junto con el contexto completo; en cuantización 4/8 bits podría caber, pero no hay pesos cuantizados publicados en el repositorio.
- Opciones de despliegue: `transformers` (documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer`, indicando `subfolder="epoch_007"`). No se documenta vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, aunque no se detalla.
- Tamaño del repositorio: 492,7 GB, debido a los 30 checkpoints exportados. Hay que planificar el espacio en disco antes de descargar el repositorio completo; es preferible descargar solo el subdirectorio `epoch_007`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suheeyoon/qwen3-8b-stage2-ser-20k-h200` | 8.000 M | no disponible | Success@6 máximo 0,765 (valset) | other | Hugging Face, 0 descargas |
| `Qwen/Qwen3-8B` (base) | 8.000 M | no disponible | no evaluado en tarea molecular | licencia Qwen3 (no verificado aquí) | Hugging Face |
| Otros ajustes G2D-Mol | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen otros modelos comparables dentro de la información proporcionada más allá del propio modelo base.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo está ajustado para generar y revisar moléculas; no se documenta ningún control de validez química ni verificación automática de las moléculas producidas.
- Degradación fuera de distribución: Success@6 en `test_ood` cae hasta 0,2867 en la época 30, muy por debajo de `test_id` (0,7400), lo que indica una generalización limitada a distribuciones no vistas durante el entrenamiento.
- Selección de checkpoint: la model card advierte explícitamente de que `epoch_030/` no es el checkpoint por defecto y recomienda `epoch_007`. Usar la última época sin comprobar validación puede empeorar los resultados.
- Restricciones de licencia: la licencia es `other`, sin texto concreto en la información disponible. Antes de un uso comercial es necesario consultar la licencia real en el repositorio, ya que hereda además las condiciones de `Qwen/Qwen3-8B`.
- Datos y dependencias: el conjunto de entrenamiento es privado (`hanbum/g2d-mol-20k-h200`) y la librería de referencia del agente (`g2d-mol`) no se enlaza en la model card, lo que dificulta reproducir el flujo completo.
- Tamaño del repositorio: 492,7 GB de descarga completa; conviene descargar solo el subdirectorio del checkpoint elegido.
- Idiomas: no disponibles, aunque al heredar de `Qwen/Qwen3-8B` se espera soporte multilingüe del base, no verificado en el ajuste.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/suheeyoon/qwen3-8b-stage2-ser-20k-h200
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Conjunto de datos citado (privado): `hanbum/g2d-mol-20k-h200` — no disponible como enlace público en la información proporcionada.
- Paper, blog, repositorio o demo del agente G2D-Mol: no disponibles en la información proporcionada.
