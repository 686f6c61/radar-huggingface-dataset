# Terexitarius2/more-qwen-sft

## Resumen

`more-qwen-sft` es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por el usuario Terexitarius2 como artefacto de la competición White Circle Halo, en su pista de post-entrenamiento (`ft-hf`). Se trata de un adaptador sin fusionar (unmerged) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El adaptador tiene rango 64, alpha 128 y se aplica sobre las proyecciones q/k/v/o, y proviene del checkpoint-135 de un calentamiento SFT con etiquetas de oráculo sobre 400 trayectorias doradas de `more_allocation`.

El modelo resuelve un problema muy acotado: adaptar un modelo de instrucciones general de 4B a un dominio específico de asignación de recursos (`more_allocation`) mediante aprendizaje supervisado con datos de alta calidad. No es un modelo de propósito general ni un lanzamiento de producción: es un artefacto intermedio de una competición, pensado para ser fusionado con el modelo base o servir de punto de partida para un posterior entrenamiento con GRPO (el modelo final de la competición es `more-qwen-grpo-merged`).

Su relevancia es fundamentalmente metodológica y de nicho: documenta un pipeline de post-entrenamiento (SFT con LoRA + GRPO) sobre un modelo pequeño y abierto, con licencia Apache 2.0 y código y datos publicados. No obstante, al no contar con descargas ni validación externa, y al estar vinculado a una competición concreta, su utilidad fuera de ese contexto es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (rango 64, alpha 128, targets q/k/v/o) |
| Parámetros totales | 4.000 millones (modelo base); el adaptador LoRA no disponible en detalle |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | No disponible (el artefacto se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de query, key, value y output de un transformer denso Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al modelo base o fusionarse con él. El entrenamiento consistió en un ajuste supervisado (SFT) con etiquetas de oráculo sobre 400 trayectorias doradas del dominio `more_allocation`, alcanzando el checkpoint-135. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO en este artefacto concreto.

La innovación técnica destacable es el pipeline de post-entrenamiento en dos fases: primero un calentamiento SFT con LoRA y datos de oráculo, y después un entrenamiento con GRPO (el modelo final de la competición). El adaptador se publica sin fusionar para permitir su reutilización o inspección, y el autor remite explícitamente a las versiones fusionadas para inferencia. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Especialización en tareas de asignación de recursos (`more_allocation`) gracias al SFT sobre trayectorias doradas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el dominio de asignación sugiere flujos de decisión secuenciales.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en post-entrenamiento: sirve como ejemplo reproducible de un pipeline SFT con LoRA sobre un modelo de 4B, útil para estudiar cómo se comporta un adaptador de rango 64 en un dominio acotado.
- Punto de partida para GRPO: el adaptador está pensado como warm start antes de un entrenamiento con refuerzo, por lo que encaja en flujos de investigación que combinan SFT y RL.
- Experimentación con asignación de recursos: permite evaluar cómo un modelo pequeño se adapta a decisiones de `more_allocation` con datos de oráculo, en entornos de simulación o benchmarks internos.
- Reproducción de competiciones: útil para participantes o investigadores que quieran replicar los artefactos de la White Circle Halo Competition y comparar checkpoints.
- Docencia y formación: un caso práctico y ligero (0,1 GB de adaptador) para explicar LoRA, fusión de adaptadores y evaluación de modelos ajustados.
- Base para dominios verticales: el esquema (SFT con LoRA sobre Qwen3-4B) puede trasladarse a otros dominios de decisión con datos etiquetados, aunque requeriría reentrenamiento y validación propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa unos 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits en torno a 2,5-3 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: para fp16, una RTX 4090 (24 GB) o A100/H100 sobran; para cuantización 4 bits, cabe en GPUs consumer de 8 GB o superiores.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 de 8 GB o superiores con cuantización, y en RTX 4090 sin cuantizar.
- Opciones de despliegue: al ser un adaptador LoRA, requiere cargarlo con el modelo base mediante PEFT/Hugging Face Transformers, o fusionarlo y servirlo con vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documentan configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| more-qwen-sft (este) | 4B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Adaptador SFT de competición, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base generalista, con benchmarks publicados por Qwen |
| more-qwen-sft-merged | 4B | No disponible | Apache 2.0 | Hugging Face | Versión fusionada del mismo adaptador, recomendada para inferencia |
| more-qwen-grpo-merged | 4B | No disponible | Apache 2.0 | Hugging Face | Modelo final de la competición tras GRPO |

## Limitaciones y advertencias

- Es un adaptador sin fusionar: no puede usarse directamente como modelo autónomo; requiere cargar el modelo base o fusionarlo.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-4B-Instruct-2507, que no se detallan en la información.
- Riesgo de alucinación: no evaluado; al estar entrenado sobre 400 trayectorias de un dominio muy concreto, puede generalizar mal fuera de él.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no documenta idiomas ni ventana de contexto propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- Caveat para producción: 0 descargas y 0 likes, sin validación externa ni benchmarks; no es un artefacto recomendado para producción sin evaluación propia.
- Fecha de creación futura (2026-12-03) en los metadatos, lo que sugiere datos de repositorio inconsistentes o generados automáticamente.

## Enlaces

- [Hugging Face: Terexitarius2/more-qwen-sft](https://huggingface.co/Terexitarius2/more-qwen-sft)
- [Modelo fusionado: Terexitarius2/more-qwen-sft-merged](https://huggingface.co/Terexitarius2/more-qwen-sft-merged)
- [Modelo final de la competición: Terexitarius2/more-qwen-grpo-merged](https://huggingface.co/Terexitarius2/more-qwen-grpo-merged)
- [Dataset: Terexitarius2/more-allocation-data](https://huggingface.co/datasets/Terexitarius2/more-allocation-data)
- [Código: github.com/TerexitariusStomp/halo](https://github.com/TerexitariusStomp/halo)
- [White Circle Halo Competition](https://whitecircle.com/halo/competition)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
