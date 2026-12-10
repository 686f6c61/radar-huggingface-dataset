# zjiayu064/Qwen3-30B-A3B-Base-BitsMoE-2bit

## Resumen

BitsMoE-Qwen3-30B-A3B-Base-2bit es una versión cuantizada a 2 bits del modelo base Qwen3-30B-A3B-Base, desarrollada por Jiayu Zhao y colaboradores (Universidad Tecnológica de Nanyang, NTU) mediante el framework BitsMoE. El modelo aplica una cuantización selectiva de 2 bits únicamente a los expertos de la arquitectura Mixture-of-Experts, manteniendo el resto de componentes en mayor precisión. El objetivo es reducir drásticamente el footprint de memoria de un MoE de gran tamaño para facilitar su despliegue en hardware limitado.

El modelo parte de Qwen3-30B-A3B-Base, un transformer MoE con aproximadamente 30 mil millones de parámetros totales y unos 3 mil millones activos por token. Tras la cuantización, el repositorio contiene 3.705.092.737 parámetros en formato safetensors con un tamaño de 11,3 GB, lo que supone una reducción muy significativa respecto al modelo original en precisión completa.

La relevancia de esta ficha radica en que BitsMoE introduce una asignación de bits consciente del coste en el espacio espectral, una innovación que busca preservar la calidad del modelo pese a la agresividad de la cuantización a 2 bits. Es un modelo orientado a investigación y evaluación de técnicas de compresión, no a producción directa, dado que requiere kernels personalizados y parcheo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, familia Qwen3 |
| Parametros totales | 3.705.092.737 (según safetensors del repo cuantizado); modelo base Qwen3-30B-A3B con ~30B totales |
| Parametros activos | ~3B por token (heredado del modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (expertos únicamente, Experts-Only) mediante BitsMoE |
| Idiomas soportados | en |
| Licencia | apache-2.0 (pesos); código BitsMoE bajo licencia NTU para uso no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de Qwen3-30B-A3B-Base, un transformer con capas MoE en las que solo se activa una fracción de los expertos por token (~3B activos de ~30B totales). Sobre esta base, BitsMoE aplica una cuantización post-entrenamiento a 2 bits restringida a los expertos, utilizando una asignación de bits consciente del coste en el espacio espectral. Esta técnica distribuye el presupuesto de bits de forma no uniforme entre los componentes de los expertos, priorizando las direcciones espectrales de mayor impacto en la salida para minimizar la degradación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo es una cuantización del base y no un modelo entrenado desde cero. La innovación técnica principal es el propio framework BitsMoE, que requiere kernels personalizados y lógica de parcheo del modelo para la inferencia. No se mencionan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en inglés (idioma declarado: en).
- Razonamiento y respuesta conversacional, heredados del modelo base Qwen3.
- Capacidades de código y matemáticas presumiblemente heredadas del base, aunque no verificadas tras la cuantización a 2 bits.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada (el base es un modelo Base, no Instruct).
- Visión o audio: no disponible.

## Casos de uso

- Investigación en cuantización de MoE: el modelo sirve como banco de pruebas para evaluar la degradación de calidad de la cuantización a 2 bits en arquitecturas MoE, comparando con el base en precisión completa mediante los configs de evaluación del repositorio (`bitsmoe eval --config configs/qwen3moe/eval.yaml`).
- Despliegue en hardware con VRAM limitada: con 11,3 GB de pesos, permite ejecutar un MoE de ~30B totales en GPUs de consumo alto (por ejemplo, 24 GB) donde el modelo original no cabría, a costa de posibles pérdidas de calidad.
- Evaluación de pipelines de compresión extrema: útil para medir el impacto de la cuantización espectral en benchmarks como MMLU o HellaSwag, tal como propone la model card.
- Prototipado de inferencia eficiente de MoE: permite experimentar con kernels personalizados de BitsMoE y medir throughput frente a alternativas como llama.cpp o vLLM en cuantizaciones de menor agresividad.
- Generación de texto en inglés para tareas de investigación: con licencia Apache 2.0 en los pesos, puede integrarse en experimentos académicos que requieran un modelo compacto.
- Estudio de asignación de bits: el modelo ejemplifica la estrategia de reparto no uniforme de bits en el espacio espectral, útil para docencia o análisis de técnicas de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la posibilidad de ejecutar evaluaciones en MMLU o HellaSwag mediante el CLI de BitsMoE, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~11,3 GB solo para pesos; con overhead de activaciones y kernels, se recomienda 16-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o superiores; A100/H100 para mayor throughput y margen.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, 4090); en 16 GB podría ser ajustado según el contexto.
- Opciones de despliegue: requiere el framework BitsMoE (kernels personalizados y parcheo). No se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BitsMoE-Qwen3-30B-A3B-Base-2bit | ~3,7B en safetensors (base ~30B) | no disponible | 2 bits (expertos) | Apache 2.0 (pesos) | Hugging Face, requiere BitsMoE |
| Qwen3-30B-A3B-Base (original) | ~30B totales, ~3B activos | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ típicas de MoE | variable | variable | 4-8 bits | según autor | Hugging Face, llama.cpp/vLLM |

La comparativa con alternativas de cuantización de 2 bits para MoE no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits de los expertos puede degradar notablemente la calidad respecto al modelo base; no se han publicado métricas que cuantifiquen esta pérdida.
- Requiere kernels personalizados y parcheo del modelo: no funciona de forma estándar en frameworks de inferencia convencionales.
- El código BitsMoE se distribuye bajo licencia NTU para uso no comercial, lo que puede restringir el uso comercial del pipeline completo aunque los pesos sean Apache 2.0.
- Idioma declarado únicamente inglés; el rendimiento multilingüe no está confirmado.
- Es un modelo Base (no Instruct), por lo que no está alineado para conversación segura ni sigue instrucciones de forma nativa.
- Riesgo de alucinación y sesgos heredados del modelo base, potencialmente amplificados por la cuantización.
- Longitud de contexto no documentada en la información disponible.
- Repositorio con pocas descargas (94) y sin likes: ecosistema de validación limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjiayu064/Qwen3-30B-A3B-Base-BitsMoE-2bit
- Paper BitsMoE: https://huggingface.co/papers/2606.00079
- arXiv: https://arxiv.org/abs/2606.00079
- Código en GitHub: https://github.com/ntuliuteam/BitsMoE
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
