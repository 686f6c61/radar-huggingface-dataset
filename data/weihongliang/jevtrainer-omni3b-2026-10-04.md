# weihongliang/jevtrainer-omni3b-2026-10-04

## Resumen

JevTrainer Omni 3B es un ajuste fino mediante LoRA del modelo multimodal Qwen2.5-Omni-3B, desarrollado por el usuario weihongliang dentro del proyecto JevTrainer. El modelo se presenta como un "modelo de decisión" de estilo Jev que procesa texto, imágenes, vídeo y audio, y cuya salida se canaliza a través de un componente denominado `marker` (la "lectura" o readout). Solo se entrena y se carga la parte "thinker" del modelo base; la rama de salida de voz de Qwen2.5-Omni no se incluye.

El entrenamiento consistió en un LoRA con r=32 y alpha=64 aplicado sobre el thinker de Qwen2.5-Omni-3B, durante una época sobre 79 conjuntos de datos de texto, imagen, audio y vídeo, según la configuración `configs/av/omni3b_v4.yaml` del repositorio jevtrainer. El resultado es un checkpoint de aproximadamente 9,7 GB en formato safetensors con los pesos del thinker y el LoRA ya fusionados, junto con el readout y el tokenizador.

Su relevancia radica en que mejora de forma medible las capacidades del modelo base en benchmarks de razonamiento multimodal (WorldSense, OmniBench, Daily-Omni, AV-Odyssey y SpeakerBench), con una exactitud del 85,03 % en el conjunto de validación interno de 1.610 ejemplos. Es un modelo de nicho, orientado a tareas de decisión multimodal más que a generación abierta, y con muy poca tracción en la comunidad (31 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen2.5-Omni-3B (thinker), con adaptador LoRA fusionado y readout `marker` |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-Omni-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (directorio `model/` con thinker + LoRA fusionado, readout y tokenizador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Omni-3B, un transformer multimodal que procesa texto, imagen, audio y vídeo, y que en su forma original incluye una rama "thinker" (razonamiento) y una rama de síntesis de voz. JevTrainer Omni 3B conserva únicamente el thinker y descarta la salida de voz. Sobre esa base se aplica un LoRA de rango 32 y alpha 64, que posteriormente se fusiona con los pesos del thinker para producir el checkpoint final. La salida del modelo se gestiona mediante un componente de lectura denominado `marker`, que da nombre al estilo de decisión "Jev".

El entrenamiento se realizó durante una sola época sobre 79 conjuntos de datos que cubren las cuatro modalidades (texto, imagen, audio y vídeo), según la configuración `configs/av/omni3b_v4.yaml` del repositorio jevtrainer. La model card no detalla el volumen total de tokens ni la composición exacta del dataset, ni indica si se emplearon técnicas de RLHF o DPO. El conjunto de validación (holdout) consta de 1.610 ejemplos, sobre los que se reporta una exactitud del 85,03 %, una puntuación de habilidad (skill) del 79,54 % y un error de calibración ECE de 0,0096, lo que sugiere una calibración de probabilidades muy ajustada.

## Capacidades

- Procesamiento multimodal de entrada: texto, imágenes, vídeo y audio.
- Razonamiento y decisión multimodal: el modelo está orientado a producir una "lectura" (`marker`) sobre la situación presentada, más que a generar texto libre extenso.
- Comprensión audiovisual: evaluado en benchmarks como AV-Odyssey y SpeakerBench, que miden razonamiento sobre vídeo y audio.
- Comprensión de escenas y sentido del mundo: evaluado en WorldSense y Daily-Omni.
- Razonamiento ómnibus multimodal: evaluado en OmniBench.
- No incluye salida de voz: la rama de síntesis de habla del modelo base no se carga.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Moderación y clasificación de contenido audiovisual: el modelo puede recibir un vídeo o audio y emitir una decisión calibrada (ECE 0,0096) sobre su adecuación, aprovechando su entrenamiento en AV-Odyssey y SpeakerBench.
- Análisis de reuniones y llamadas: al procesar audio y texto conjuntamente, puede clasificar o etiquetar intervenciones de hablantes, apoyándose en su rendimiento en SpeakerBench (43,69 % frente a 39,69 % del base).
- Descripción y decisión sobre imágenes en pipelines de inspección: con entrada de imagen y texto, puede emitir una lectura estructurada sobre el estado de un producto o escena, útil en control de calidad automatizado.
- Comprensión de vídeo para sistemas de asistencia: su mejora en Daily-Omni (54,05 % frente a 49,79 %) lo hace apto para tareas de comprensión de actividades cotidianas en vídeo, como resúmenes de eventos o alertas.
- Razonamiento sobre el mundo físico en robótica o agentes simulados: WorldSense mide el sentido común sobre escenas y objetos; el modelo puede emplearse para validar decisiones de un agente en entornos simulados.
- Evaluación comparativa de modelos multimodales: dado que el repositorio incluye un pipeline de evaluación (`jt eval`) y benchmarks definidos, puede usarse como referencia o baseline en estudios de razonamiento multimodal.
- Investigación en ajuste fino multimodal: el código y la configuración de entrenamiento están publicados, por lo que sirve como ejemplo reproducible de LoRA sobre Qwen2.5-Omni para quienes quieran replicar el proceso.

## Benchmarks y rendimiento

Exactitud en porcentaje, según la model card:

| Modelo | WorldSense | OmniBench | Daily-Omni | AV-Odyssey | SpeakerBench |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-Omni-3B | 34,87 | 43,82 | 49,79 | 31,99 | 39,69 |
| JevTrainer Omni 3B | 37,05 | 49,43 | 54,05 | 36,60 | 43,69 |

Además, en el holdout interno de 1.610 ejemplos se reporta una exactitud del 85,03 %, una puntuación de habilidad del 79,54 % y un ECE de 0,0096.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 3B en precisión completa (fp16/bf16) requiere del orden de 6-8 GB solo para los pesos, más el coste de los codificadores multimodales (visión y audio), que en Qwen2.5-Omni añaden sobrecarga adicional.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs de consumo con suficiente VRAM, pero no hay confirmación oficial.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño de 3B sugiere que podría ejecutarse en GPUs con 12-16 GB o más, pero la ausencia de cuantizaciones publicadas y la carga de los módulos multimodales impiden asegurarlo.
- Opciones de despliegue: el repositorio jevtrainer proporciona la función `load()` para leer el directorio `model/` y un comando `jt eval` para evaluación. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media aproximada de los 5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JevTrainer Omni 3B | 3B | no disponible | ~44,2 % | apache-2.0 | Hugging Face (31 descargas) |
| Qwen2.5-Omni-3B | 3B | no disponible | ~40,0 % | apache-2.0 | Hugging Face (modelo base ampliamente disponible) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra su modelo base, Qwen2.5-Omni-3B, sobre el que mejora en los cinco benchmarks reportados. No se dispone de datos frente a otros modelos multimodales de 3B en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con muy poca validación externa: 31 descargas y 0 likes en el momento de la consulta, sin revisión por pares ni adopción comunitaria documentada.
- Orientado a decisión/lectura (`marker`), no a generación abierta: puede no comportarse como un chatbot o generador de texto convencional.
- Sin rama de voz: no puede producir salida de audio, a diferencia del modelo base.
- Idiomas soportados no declarados: riesgo de comportamiento deficiente fuera del idioma o idiomas de entrenamiento, que no se especifican.
- Longitud de contexto no documentada: no se puede garantizar el manejo de entradas largas.
- Sesgos: no documentados, pero hereda los del modelo base y los de los 79 datasets de entrenamiento, cuya composición no se detalla.
- Riesgo de alucinación: no cuantificado; la calibración reportada (ECE 0,0096) es sobre el holdout interno y no garantiza calibración fuera de distribución.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Omni-3B y de los datasets empleados.
- Reproducibilidad limitada: la configuración de entrenamiento está publicada, pero no el detalle completo de los 79 datasets ni el volumen de tokens.
- Fecha de creación en 2026 y nomenclatura poco convencional: conviene confirmar la integridad y procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weihongliang/jevtrainer-omni3b-2026-10-04
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Repositorio de código: https://github.com/hongliang-wei/jevtrainer
