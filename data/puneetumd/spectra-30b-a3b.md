# puneetUMD/Spectra-30B-A3B

## Resumen

Spectra-30B-A3B es un ajuste fino mediante LoRA/PEFT sobre Qwen/Qwen3-Omni-30B-A3B-Instruct, el modelo multimodal any-to-any de Alibaba Qwen. Lo desarrolla el usuario puneetUMD y está orientado a la toma de decisiones multimodales: clasificación de opción múltiple, calibración de confianza y procesamiento de flujos de audio y vídeo en streaming. El modelo hereda la arquitectura MoE del thinker de Qwen3-Omni, con 31.719.205.488 parámetros totales y 30B de parámetros activos (designación A3B).

El interés del modelo radica en su especialización: en lugar de un asistente conversacional generalista, se plantea como un "decision model" que recibe entradas de imagen, texto, audio y vídeo y produce respuestas de opción múltiple con señales de calibración. El entrenamiento se apoya en el dataset propio OmniDecisionBench y en corpus de audio como betterup/candor-raw, facebook/seamless-interaction y Otsuka-Lab/NVFCorpus.

La licencia es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y exige aceptar condiciones en Hugging Face. El modelo solo declara soporte para inglés y no registra descargas ni likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_omni_moe_thinker) con adaptadores LoRA |
| Parametros totales | 31.719.205.488 (~31,7B) |
| Parametros activos | 30B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer de mezcla de expertos (MoE) con un componente "thinker" que procesa entradas multimodales: texto, imagen, audio y vídeo. Spectra-30B-A3B no reentrena el modelo desde cero, sino que aplica un ajuste fino con LoRA y PEFT sobre ese backbone, conservando la arquitectura MoE y los 31,7B de parámetros totales. El pipeline declarado es any-to-any y la tarea principal image-text-to-text, coherente con el enfoque multimodal del modelo base.

El entrenamiento se apoya en el dataset OmniDecisionBench (propiedad del autor), orientado a tareas de decisión con opción múltiple, junto con corpus de audio conversacional y de interacción: betterup/candor-raw, facebook/seamless-interaction y Otsuka-Lab/NVFCorpus. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. La innovación declarada es la orientación a calibración y a streaming multimodal, es decir, a producir decisiones con confianza estimada sobre flujos continuos de audio y vídeo.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen, texto, audio y vídeo (pipeline any-to-any).
- Clasificación de opción múltiple como tarea principal (decision model).
- Calibración de confianza en las respuestas, según los tags del repositorio.
- Procesamiento de audio y vídeo en streaming.
- Comprensión audio-visual combinada (audio-visual, video, audio).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Modo thinking: el modelo base Qwen3-Omni incluye un componente thinker; la model card no detalla el uso de etiquetas think en este ajuste.

## Casos de uso

- Moderación de contenido audiovisual en streaming: el modelo puede clasificar segmentos de vídeo y audio en categorías de opción múltiple mientras se procesa el flujo, aprovechando su orientación a streaming y calibración.
- Triaje de llamadas de atención al cliente: con entrada de audio conversacional, el modelo asigna cada llamada a una categoría de decisión (urgente, informativa, escalado) y aporta un nivel de confianza para priorizar.
- Análisis de reuniones y videoconferencias: clasificación de intervenciones y detección de decisiones tomadas a partir de audio y vídeo, útil en herramientas de actas automáticas.
- Evaluación de calidad en datasets de audio: el modelo puede etiquetar muestras de corpus como candor-raw o seamless-interaction según criterios de decisión definidos, apoyando pipelines de curación de datos.
- Sistemas de accesibilidad: descripción y clasificación de contenido audiovisual para generar alertas o resúmenes con opción múltiple sobre lo relevante del flujo.
- Investigación en calibración multimodal: banco de pruebas para estudiar cómo un modelo MoE multimodal estima su confianza en tareas de decisión con opción múltiple.
- Enrutamiento multimodal en asistentes: decidir a qué subsistema derivar una entrada (texto, audio, vídeo) en arquitecturas any-to-any, usando la salida de clasificación del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,7B parámetros totales, en precisión completa (BF16) se requieren aproximadamente 63 GB de VRAM, coherente con el tamaño del repo (63,5 GB). En cuantización de 8 bits, en torno a 32 GB; en 4 bits, en torno a 16-18 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 80GB o H100 80GB para BF16 sin cuantizar; A100 40GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantización agresiva y posible offload.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4-8 bits, con latencia mayor y posibles limitaciones de contexto.
- Opciones de despliegue: transformers con PEFT para cargar los adaptadores LoRA; vLLM y TGI para serving si se fusionan los adaptadores; llama.cpp/Ollama no confirmados para esta arquitectura MoE multimodal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectra-30B-A3B | 31,7B (30B activos) | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | gated en HF |
| Qwen3-Omni-30B-A3B-Instruct | 30B (3B activos según designación) | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | público en HF |
| Qwen2.5-Omni-7B | 7B | 32K (aprox.) | texto, imagen, audio, vídeo | Apache 2.0 | público en HF |

La comparación más directa es con su modelo base Qwen3-Omni-30B-A3B-Instruct, del que Spectra hereda arquitectura, pesos y licencia, diferenciándose solo por el ajuste LoRA y el enfoque a decisión y calibración. Frente a alternativas más pequeñas como Qwen2.5-Omni-7B, Spectra ofrece mayor capacidad pero también mayores requisitos de VRAM.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados.
- Riesgo de alucinación: como todo modelo generativo, puede producir clasificaciones erróneas con alta confianza; la calibración declarada no exime de validación en producción.
- Especialización estrecha: orientado a decisión con opción múltiple y streaming; puede degradarse en tareas conversacionales generales frente al modelo base.
- Datos de entrenamiento parcialmente propietarios (OmniDecisionBench) sin documentación pública detallada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Omni y de los datasets de terceros utilizados.
- Requisitos de hardware elevados para inferencia en BF16; las cuantizaciones no están publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/puneetUMD/Spectra-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Dataset OmniDecisionBench: https://huggingface.co/datasets/puneetUMD/OmniDecisionBench
- Dataset betterup/candor-raw: https://huggingface.co/datasets/betterup/candor-raw
- Dataset facebook/seamless-interaction: https://huggingface.co/datasets/facebook/seamless-interaction
- Dataset Otsuka-Lab/NVFCorpus: https://huggingface.co/datasets/Otsuka-Lab/NVFCorpus
