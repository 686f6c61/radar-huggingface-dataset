# wangchong123321/HARP-Math-Llama-3.1-8B-SFT

## Resumen

HARP-Math-Llama-3.1-8B-SFT es un ajuste fino supervisado (SFT) del modelo base meta-llama/Llama-3.1-8B, publicado por el usuario wangchong123321 en el marco del proyecto HARP-Math. El modelo está especializado en la generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH. No es un modelo de resolución general de matemáticas, sino una herramienta de autoría de enunciados con formato de salida controlado.

El entrenamiento parte de los pesos completos de Llama-3.1-8B (8.030.261.248 parámetros) y aplica LoRA de rango 16 sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj), que posteriormente se fusionan en un checkpoint bf16 completo. El conjunto de datos de SFT consta de 25.021 ejemplos (12.510 de generación de problemas y 12.511 de resolución), con una ventana de corte de 4096 tokens y plantilla de diálogo de Llama 3.

Su relevancia es acotada y muy específica: sirve como componente generador de datos sintéticos de matemáticas en chino dentro de pipelines de aumento de datos o de evaluación curricular. El modelo se distribuye con licencia Llama 3.1 Community License y declara únicamente el idioma chino (zh) como soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B), ajuste fino con LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (cutoff de entrenamiento); el modelo base soporta hasta 131.072, no validado tras el ajuste |
| Tipos de cuantizacion | Pesos publicados en bf16; entrenamiento con LoRA sobre 4-bit NF4; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (checkpoint completo bf16 fusionado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, sin modificaciones estructurales por parte del autor. El ajuste se realizó con LoRA de rango 16 y alpha 32 aplicado exclusivamente a las matrices de atención (q_proj, k_proj, v_proj, o_proj), entrenado en precisión 4-bit NF4 con un optimizador de tasa de aprendizaje 1e-5, programación cosine con 5 % de warmup y una sola época. El batch por dispositivo fue de 1 con acumulación de gradiente de 16, y el corte de secuencia de 4096 tokens en bf16. Los adaptadores se fusionaron posteriormente en pesos bf16 completos.

El dataset de SFT contiene 25.021 ejemplos en formato ShareGPT `messages`: 12.510 orientados a la generación de problemas bajo restricciones y 12.511 orientados a la resolución, con un conjunto de validación de 2.110 ejemplos. La selección de preferencias del pipeline HARP-Math se apoyó en un juez qwen-plus con siete dimensiones de evaluación, cuyo ruido de juicio el propio autor reconoce como limitación. No se documentan fases de RLHF ni DPO sobre este checkpoint, ni el número total de tokens de entrenamiento más allá del recuento de ejemplos.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionada por cuatro ejes: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada en tres bloques (enunciado, análisis y respuesta) terminada con el marcador `【命题结束】`.
- Resolución de problemas matemáticos en chino, fruto de la mitad del dataset de SFT dedicada a solución.
- Conversación multi-turno mediante la plantilla de diálogo de Llama 3.
- Generación de texto en chino; no se declaran capacidades multilingües adicionales.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito, visión, audio ni capacidades de agente.

## Casos de uso

- Generación de bancos de problemas para currículo de bachillerato chino: el modelo produce enunciados con enunciado, análisis y respuesta a partir de una consigna de conocimiento, dificultad, competencia y categoría MATH, lo que permite poblar repositorios de ejercicios de forma semiautomática.
- Aumento de datos para entrenar correctores o tutores matemáticos: al generar problemas etiquetados por dificultad y competencia, se obtienen pares listos para alimentar modelos de evaluación automática.
- Construcción de evaluaciones curriculares parametrizadas: un equipo docente puede solicitar variantes de un mismo punto de conocimiento a distintas dificultades y filtrar por el marcador de cierre para segmentar la salida.
- Investigación en generación condicionada: el modelo sirve como línea base reproducible para estudiar el efecto de restricciones múltiples en la calidad del enunciado generado.
- Prototipado de asistentes de estudio en chino: con temperature 0.8 y hasta 4096 tokens nuevos, puede integrarse en un chat que proponga ejercicios y su solución paso a paso.
- Experimentación con pipelines SFT de bajo coste: el recetario (LoRA r16, NF4, una época) es replicable en una sola GPU para estudiar el efecto del ajuste sobre un modelo base de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16 GB solo para pesos, más caché KV; en la práctica se recomiendan 24 GB o más para secuencias de 4096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque el autor no publica checkpoints cuantizados.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente; RTX 4090 (24 GB) para bf16 en una sola tarjeta con lotes pequeños.
- GPU de consumo: cabe en RTX 3090/4090 en bf16 con contexto moderado; en tarjetas de 8-12 GB requiere cuantización, que habría que generar localmente.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (etiqueta endpoints_compatible) y vLLM; llama.cpp u Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-SFT | 8,03 B | 4096 (entrenamiento) | Generacion de problemas de matematicas en chino | Llama 3.1 Community | Hugging Face y ModelScope |
| meta-llama/Llama-3.1-8B | 8,03 B | 131.072 | Proposito general | Llama 3.1 Community | Hugging Face |
| Qwen2.5-Math-7B | 7,6 B | 4096 (tipico) | Razonamiento matematico, chino e ingles | Apache 2.0 (variantes) | Hugging Face |
| DeepSeek-Math-7B | 6,9 B | 4096 | Razonamiento matematico | DeepSeek License | Hugging Face |

La comparación con modelos matemáticos dedicados debe tomarse con cautela: HARP-Math no optimiza la resolución, sino la generación de enunciados bajo restricciones, una tarea distinta de la que miden los benchmarks habituales de matemáticas.

## Limitaciones y advertencias

- El modelo está diseñado para generar problemas, no para resolverlos de forma general; su uso como solucionador produce resultados fuera de distribución.
- El filtrado de preferencias del pipeline dependió de un juez qwen-plus con siete dimensiones, y el autor reconoce ruido de juicio, lo que puede trasladar sesgos de selección al modelo.
- Idioma limitado al chino; no se garantiza calidad en castellano ni en otras lenguas.
- Contexto efectivo de 4096 tokens pese a que el modelo base soporta 131.072; no se ha validado el comportamiento más allá del corte de entrenamiento.
- Riesgo de alucinación en el análisis y la respuesta de los problemas generados; requiere verificación humana o automática antes de su uso docente.
- La licencia Llama 3.1 Community impone obligaciones de atribución ("Built with Llama") y restricciones de uso; debe revisarse antes de un despliegue comercial.
- El repositorio no registra descargas ni interacciones, por lo que no existe validación comunitaria del checkpoint.
- El formato de salida depende del marcador `【命题结束】`; los consumidores deben parsear ese delimitador y tolerar respuestas truncadas.
- No se publican cuantizaciones ni métricas de rendimiento, lo que dificulta estimar costes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio en ModelScope: `tjnu_edu_community/harp-math-llama-sft-8B` (referenciado en la model card)
- Dataset en ModelScope: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
