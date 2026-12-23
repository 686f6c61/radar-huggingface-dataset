# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v1_o4-lr5e-6-letter-full_SFT

## Resumen

Este modelo es un ajuste fino (fine-tuning) mediante SFT de Qwen2.5-VL-3B-Instruct, el modelo multimodal (visión-lenguaje) de 3 mil millones de parámetros de Alibaba Qwen. El autor del ajuste es el usuario de Hugging Face rsoohyun213, y el entrenamiento se realizó con la librería TRL de Hugging Face. El nombre del experimento sugiere que se centra en razonamiento espacial ("spatial_reasoning") con datos de tipo "letter" y bloques, aunque la model card no documenta el conjunto de datos ni los objetivos con detalle.

Se trata de un modelo de nicho, derivado de un checkpoint base muy conocido y bien soportado por el ecosistema (transformers, vLLM, llama.cpp en sus variantes GGUF). Su relevancia es principalmente para quien reproduzca o reutilice este experimento concreto de SFT sobre razonamiento espacial; para uso general multimodal, el modelo base Qwen2.5-VL-3B-Instruct sigue siendo la referencia. El tamaño del repositorio (75,1 GB) es notablemente alto para un modelo de 3B, lo que sugiere que el repo puede incluir checkpoints adicionales u optimizador, dato no confirmado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | ~3B (heredado del modelo base; no verificado por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base Qwen2.5-VL-3B-Instruct soporta 32.768 tokens, ampliable a 128K con técnicas de posición, dato no confirmado en esta model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (el base soporta inglés y chino, dato no confirmado aquí) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-VL, la familia multimodal de Qwen que combina un LLM transformer con un codificador visual para tareas de imagen-texto-a-texto. Este repositorio no modifica la arquitectura: es un ajuste fino completo (full SFT) del checkpoint Qwen2.5-VL-3B-Instruct, lo que significa que se actualizaron todos los pesos del modelo, no solo adaptadores LoRA.

El entrenamiento se realizó con TRL 1.3.0 (librería de SFT/RL de Hugging Face), Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. La tasa de aprendizaje indicada en el nombre del experimento es 5e-6. Según el enlace a Weights & Biases, el proyecto se denomina "spatial_reasoning@SFT-full", lo que apunta a datos de razonamiento espacial. No se documenta el número de tokens, la composición del dataset ni el número de épocas. No hay evidencia de RLHF ni DPO: solo SFT.

## Capacidades

Al ser un ajuste fino de un modelo vision-lenguaje, hereda en principio las capacidades del base, aunque el SFT puede haber desplazado el comportamiento hacia el dominio de entrenamiento:

- Generación de texto conversacional multimodal (imagen + texto de entrada, texto de salida)
- Comprensión y descripción de imágenes (pipeline image-text-to-text)
- Razonamiento espacial, dominio aparente del ajuste fino según el nombre del experimento
- Razonamiento general, código y matemáticas heredados del base (sin verificación en esta model card)
- Soporte de tool calling: heredable del base Qwen2.5-VL-Instruct, no confirmado tras el SFT
- Capacidades multilingües: no documentadas para este derivado

## Casos de uso

- Reproducción de experimentos de razonamiento espacial: el modelo sirve como checkpoint de un experimento concreto; un investigador puede comparar sus propios resultados de SFT sobre el mismo base.
- Punto de partida para nuevos ajustes finos: al ser un full SFT del base, puede usarse como checkpoint intermedio para continuar entrenamiento en dominios espaciales o documentales.
- Descripción y análisis de imágenes con instrucciones: mantiene el pipeline image-text-to-text del base, útil para VQA (preguntas y respuestas visuales) sobre imágenes.
- Extracción de información estructurada de documentos: la familia Qwen2.5-VL destaca en OCR y comprensión de documentos; este derivado podría aplicarse si el SFT no degrada esa capacidad (sin verificación).
- Chatbots multimodales ligeros: con ~3B de parámetros, es desplegable en GPUs modestas para aplicaciones con entrada de imagen.
- Generación de datos sintéticos anotados: puede emplearse para etiquetar pares imagen-texto en pipelines de creación de datasets, previa validación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones (ni del derivado ni comparativas con el base), solo un enlace a la traza de entrenamiento en Weights & Biases.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; un modelo de ~3B parámetros en FP16/BF16 requiere en torno a 7-8 GB de VRAM, más la memoria del codificador visual y el KV cache (estimación basada en el tamaño del base, no en datos del autor).
- GPU recomendadas: cualquier GPU con 12 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100) para inferencia cómoda en precisión completa.
- Consumer GPUs: sí, debería caber en GPUs de gama media-alta de consumo en BF16; con cuantización (no publicada por el autor) cabría en GPUs de 8 GB.
- Opciones de despliegue: transformers (librería nativa, con pipeline de text-generation según la model card), TGI, vLLM y Ollama en la medida en que soporten la familia Qwen2.5-VL; el repo está marcado como "text-generation-inference" y "endpoints_compatible".
- Latencia y throughput: no disponibles.

Nota: el tamaño del repositorio (75,1 GB) excede con mucho lo esperado para 3B parámetros en BF16 (~7 GB); puede incluir checkpoints de optimizador o archivos adicionales, lo que afecta al espacio de disco necesario para clonar el repo completo, aunque no a la VRAM de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Notas |
|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-...-full_SFT | ~3B (no verificado) | Ajuste fino SFT vision-lenguaje | no disponible | Experimento de razonamiento espacial, sin benchmarks publicados |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | Vision-lenguaje instruct | Apache-2.0 (según familia Qwen) | Modelo base con documentación completa y benchmarks publicados |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | Vision-lenguaje instruct | Apache-2.0 (según familia Qwen) | Mayor capacidad, requiere más VRAM (~16 GB en BF16) |

La comparativa se basa en las características conocidas de la familia Qwen2.5-VL; el derivado no publica datos de rendimiento propios, por lo que no puede afirmarse que supere o iguale al base en ningún benchmark.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin detalle. Dado que el base Qwen2.5-VL-3B-Instruct se distribuye bajo licencia Apache-2.0, el derivado probablemente hereda esa compatibilidad, pero conviene verificarlo antes de uso comercial.
- Ausencia total de evaluaciones: no hay benchmarks que confirmen que el SFT mejora el razonamiento espacial o que no degrada las capacidades generales del base (riesgo de catastrophic forgetting típico de full SFT con datasets de nicho).
- Riesgo de alucinación: inherente a los modelos vision-lenguaje de pequeño tamaño; puede ser mayor tras un SFT sobre un dominio estrecho.
- Dataset de entrenamiento no documentado: composición, tamaño y procedencia de los datos desconocidos, lo que impide evaluar sesgos introducidos.
- Idiomas no documentados; el base está orientado a inglés y chino.
- Cero descargas y cero likes en el momento de la ficha: modelo sin validación comunitaria.
- El ejemplo de "Quick start" de la model card contiene un error (model="None"), señal de documentación poco cuidada.
- Sin cuantizaciones publicadas por el autor; para despliegue en hardware limitado habría que cuantizar por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v1_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Traza de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/yramwgyv
