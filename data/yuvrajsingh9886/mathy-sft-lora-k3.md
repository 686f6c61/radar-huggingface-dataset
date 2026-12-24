# YuvrajSingh9886/mathy-sft-lora-k3

## Resumen

`mathy-smollm2-sft-lora-k3` es un adaptador LoRA publicado por YuvrajSingh9886 sobre el modelo base `SmolLM2-360M-Instruct` de HuggingFaceTB, entrenado con supervisión fine-tuning (SFT) sobre el conjunto de datos GSM8K para resolver problemas aritméticos de varios pasos. Forma parte del proyecto Mathy, una serie de experimentos de post-entrenamiento de modelos instruct pequeños en Apple Silicon (MPS) que imponen una salida estructurada con etiquetas de razonamiento y respuesta.

El modelo no es un checkpoint completo: el repositorio contiene únicamente los pesos del adaptador LoRA (rango 16, alpha 128), por lo que requiere cargar primero el base `HuggingFaceTB/SmolLM2-360M-Instruct` y aplicar el adaptador con `peft`. Su relevancia estriba en que demuestra que un modelo de 360 millones de parámetros puede alcanzar una adherencia al formato de salida del 99,9 % y una tasa de acierto estricta del 17,06 % en GSM8K, frente al 0 % estricto del base sin ajuste, lo que lo convierte en un caso de estudio útil para evaluar técnicas de ajuste eficiente con presupuesto mínimo de cómputo.

El entrenamiento utilizó 3 ejemplos few-shot incrustados en los prompts (semilla 7), 4 épocas, tasa de aprendizaje 2,607e-4 optimizada con Optuna y longitud máxima de 2048 tokens. El modelo está publicado con licencia Apache 2.0 y su uso previsto es la resolución de problemas de matemáticas elementales con salida etiquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M-Instruct) + adaptador LoRA |
| Parametros totales | 360M en el modelo base; el repositorio solo contiene el adaptador LoRA (r=16, alpha=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parámetros. Sobre él se ha aplicado un adaptador LoRA de rango 16 y alpha 128 con dropout 0,05 en todas las capas lineales, entrenado mediante el `SFTTrainer` de TRL en precisión bf16 sobre Apple Silicon (MPS).

El conjunto de entrenamiento es GSM8K (7.473 ejemplos de train y 1.319 de test), con 3 demostraciones few-shot (semilla 7) incrustadas en los prompts de entrenamiento. Se entrenaron 4 épocas con tamaño de lote efectivo 2 (batch 1, acumulación 2), longitud máxima 2048, sin packing, y se seleccionó el mejor checkpoint según `eval_loss`. La particularidad del método es el formato de salida obligatorio con etiquetas de razonamiento y de respuesta por separado, que el modelo aprende a respetar de forma casi perfecta.

## Capacidades

- Resolución de problemas aritméticos de varios pasos propios de GSM8K, con traza de razonamiento explícita y respuesta final aislada.
- Generación de texto instruct en inglés heredada de SmolLM2-360M-Instruct.
- Adherencia estricta al formato de etiquetas de razonamiento y respuesta: 99,9 ± 0,1 % de salidas con ambas etiquetas presentes y cerradas.
- Generación determinista viable (la evaluación usó decodificación greedy).
- No se han documentado capacidades de tool calling, uso de agentes, visión, audio ni razonamiento multilingüe.
- Compatible con el chat template de SmolLM2, permitiendo configurar el formato mediante mensaje de sistema.

## Casos de uso

- Evaluación docente de aritmética elemental: el modelo recibe enunciados de problemas de primaria o secundaria y devuelve el paso a paso en la etiqueta de razonamiento y el número final en la etiqueta de respuesta, lo que permite corregir automáticamente la respuesta sin parsear texto libre.
- Generación de trazas de razonamiento sintéticas para arranque en frío de modelos mayores: como las etiquetas de razonamiento están cerradas en el 99,9 % de las salidas, se pueden filtrar y reutilizar como datos de entrenamiento.
- Prototipado de asistentes matemáticos embebidos en dispositivos modestos: el modelo cabe en unos pocos cientos de megas de VRAM en fp16 y puede ejecutarse en CPU o GPU integrada para resolver problemas breves sin conexión.
- Investigación en SFT con LoRA: el repositorio incluye el estudio de Optuna, las gráficas de Trackio y los logs de evaluación, por lo que sirve como referencia reproducible para experimentar con el tamaño de k de few-shot y el rango del adaptador.
- Benchmarking de adherencia al formato: útil para medir el efecto de distintos esquemas de entrenamiento sobre la probabilidad de cerrar correctamente etiquetas en modelos muy pequeños.
- Punto de partida para fine-tuning posterior sobre otros dominios matemáticos: el adaptador puede cargarse como inicialización y continuarse sobre datasets como MATH o SVAMP con el mismo pipeline de TRL.

## Benchmarks y rendimiento

| Conjunto | Ajuste | k | strict (<answer>) | flex (cualquier número) | Etiquetas correctas |
|---|---|---|---|---|---|
| GSM8K test (n=1319) | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1 % |
| GSM8K test (n=1319) | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| GSM8K test (n=1319) | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| GSM8K test (n=1319) | Full-FT | 3 | 0,166 ± 0,002 | — | 99,6 % |
| GSM8K test (n=1319) | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |
| GSM8K test (n=1319) | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3 % |
| Base SmolLM2-360M-Instruct (k=0) | Sin ajuste | 0 | 0,0000 | 0,0819 | 0,0 % |
| Base SmolLM2-360M-Instruct (k=5) | Sin ajuste | 5 | 0,0882 ± 0,0134 | 0,0917 ± 0,0157 | 92,6 ± 0,4 % |
| Gemma-3-270m-it (familia comparada, LoRA) | LoRA | 0 | 0,0462 ± 0,0000 | 0,0288 ± 0,0000 | 14,3 ± 0,0 % |
| Gemma-3-270m-it (familia comparada, LoRA) | LoRA | 1 | 0,1000 | — | — |

Evaluación con `lm-eval` personalizado, greedy, 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, `batch_size=32`, float16 en MPS. No se han publicado resultados en MMLU, HumanEval ni otros benchmarks generales.

## Requisitos de hardware

- VRAM en fp16: en torno a 0,8 GB para los 360M del modelo base más el adaptador LoRA; el adaptador por sí solo ocupa apenas unos megabytes.
- VRAM en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 0,25-0,35 GB, ejecutable en CPU.
- GPU recomendadas para evaluación reproducible: Apple Silicon con MPS (entorno de entrenamiento del autor), cualquier GPU NVIDIA con al menos 2 GB de VRAM; A100/H100 innecesarias para este tamaño.
- Cabe sin problemas en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, GPUs integradas de Apple M-series e incluso en CPU.
- Opciones de despliegue: `transformers` + `peft` (metodo oficial documentado), `vLLM` con `--enable-lora`, `llama.cpp` o `Ollama` solo si se fusionan los pesos y se convierte el resultado a GGUF.
- Latencia y throughput: no disponibles; la evaluación se realizó con batch 32 y `max_gen_toks=1024` sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponible en HF |
|---|---|---|---|---|---|
| mathy-smollm2-sft-lora-k3 (este) | 360M + LoRA | 2048 | 0,1706 | Apache 2.0 | Sí |
| mathy-smollm2-sft-lora-k0 | 360M + LoRA | 2048 | 0,1835 | Apache 2.0 | Sí |
| mathy-smollm2-sft-k1 | 360M full-FT | 2048 | 0,1825 | Apache 2.0 | Sí |
| Gemma-3-270m-it (mathy LoRA k1) | 270M + LoRA | — | 0,1000 | — | Sí |
| SmolLM2-360M-Instruct (base) | 360M | 2048 | 0,0000 (k=0) | Apache 2.0 | Sí |

La elección entre los brazos de la familia es relevante: `k3` maximiza la adherencia al formato (99,9 %), mientras que `k0` obtiene mayor exactitud numérica (0,1835) a costa de una adherencia inferior (96,6 %).

## Limitaciones y advertencias

- Repositorio de adaptador, no de modelo completo: es imprescindible descargar `HuggingFaceTB/SmolLM2-360M-Instruct` y aplicar el LoRA con `PeftModel`. No se publica ningún artefacto GGUF ni safetensors fusionado.
- Tamano del repositorio reportado como 0,0 GB: sugiere que los pesos pueden no haberse subido o que el cálculo de tamaño falla; conviene verificar los archivos antes de asumir que la descarga contiene el adaptador real.
- Cero descargas y cero likes en el momento de la consulta: sin validación de la comunidad más allá de las métricas reportadas por el autor.
- El idioma de entrenamiento es exclusivamente inglés; no hay soporte verificado de castellano.
- La exactitud en GSM8K es del 17 %, muy por debajo de modelos de mayor tamaño; es una prueba de concepto de formato y de ajuste eficiente, no un resolutor de problemas fiable en producción.
- Riesgo de alucinación en cálculos de varios pasos: el razonamiento intermedio puede contener pasos erróneos aunque el formato de las etiquetas sea correcto.
- Sesgos heredados del corpus de SmolLM2 y de GSM8K; no se han caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la del modelo base y citar la procedencia del dataset GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k3
- Gráficas Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Código y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes de la familia: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0, https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
