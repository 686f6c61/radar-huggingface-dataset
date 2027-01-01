# peterwisu/Qwen2.5_0.5B_LWAT_projector_stage1

## Resumen

`peterwisu/Qwen2.5_0.5B_LWAT_projector_stage1` es el checkpoint de la etapa 1 (alineación) del modelo de inyección de visión por capas (layer-wise attention injection, LW-AT), desarrollado por el autor peterwisu y presentado en el artículo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). El proyecto estudia cómo integrar características visuales en un modelo de lenguaje: en lugar de inyectarlas solo al principio de la secuencia, LW-AT proyecta las características visuales con un conector distinto por cada capa del LLM y las inserta en las claves y valores de la atención existente.

El repositorio contiene únicamente `mm_projector.bin`, con 24 conectores (uno por cada capa del LLM), y no un modelo completo: el LLM y el codificador visual no están incluidos. El tamaño del repo es de 0,1 GB. Se trata del punto de partida obligatorio para la etapa 2 de ajuste supervisado con datos de instrucciones (LLaVA-NeXT 700K, LLaVA-OneVision o variante noOCR).

Su relevancia es metodológica: sirve de base reproducible para investigar paradigmas de integración multimodal sobre un LLM pequeño (Qwen2.5-0.5B-Instruct) y un codificador visual SigLIP2, con licencia Apache 2.0 y a partir de datos de pretraining de LLaVA (558K).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección por capa (LW-AT) que inyectan características visuales en claves y valores de la atención de un LLM transformer; el LLM base es Qwen2.5-0.5B-Instruct y el codificador visual es SigLIP2-so400m-patch16-384 |
| Parámetros totales | No disponible (el repositorio solo contiene los conectores `mm_projector.bin`; no se indican sus parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del repositorio (el LLM base Qwen2.5-0.5B-Instruct no declara contexto en esta ficha) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `mm_projector.bin` (checkpoint binario de conectores; no es un modelo completo, no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

LW-AT parte del LLM con texto únicamente. En cada una de las 24 capas del LLM, las características visuales se proyectan mediante el conector específico de esa capa y se inyectan en las claves y valores de la atención existente. El LLM base (Qwen/Qwen2.5-0.5B-Instruct) y el codificador visual (google/siglip2-so400m-patch16-384) permanecen congelados durante esta etapa 1. Se compara este paradigma con IN-CT y LW-GC, según la animación del repositorio.

El entrenamiento de la etapa 1 ajusta solo los módulos nuevos, sobre los datos de pretraining de LLaVA (558K, `blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se indica en la información disponible si hubo RLHF o DPO en esta etapa. Este checkpoint se utilizó como punto de partida de la etapa 2 en los modelos Qwen2.5_0.5B_LWAT_700K, Qwen2.5_0.5B_LWAT_700K_2ep y Qwen2.5_0.5B_LWAT_noOCR; en la etapa 2 se entrenan conjuntamente el codificador visual, los nuevos módulos y el LLM, con datos de instrucciones en formato LLaVA y plantilla `qwen_1_5`.

## Capacidades

- Proyección e inyección de características visuales en las 24 capas de Qwen2.5-0.5B-Instruct mediante conectores por capa.
- Base para construir modelos de imagen-texto a texto (pipeline `image-text-to-text`) tras la etapa 2.
- Soporte de plantilla de conversación `qwen_1_5` y plantilla `plain` en la etapa 1.
- Compatibilidad con los pipelines de entrenamiento del repositorio `hidden_evo` (LLaVA-NeXT 700K / noOCR, LLaVA-OneVision).
- No es un modelo completo: no genera texto por sí mismo sin un LLM y un codificador visual asociados.
- Capacidades de agente, tool calling, razonamiento o matemáticas: no disponibles en este artefacto.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación comparativa de paradigmas multimodales: usar este projector como base para reproducir experimentos de LW-AT frente a IN-CT y LW-GC sobre el mismo LLM, aislando el efecto de la inyección por capas.
- Reproducción de la etapa 1: verificar el entrenamiento con los 558K datos de LLaVA y la plantilla `plain`, comparando convergencia con otros conectores.
- Base para la etapa 2 con datos de instrucciones: lanzar `scripts/train/stage2_sft.sh` con LLaVA-NeXT 700K o noOCR para obtener un VLM completo y desplegable.
- Ablaciones sobre datos de instrucciones: usar los modelos de etapa 2 derivados (700K, 700K_2ep, noOCR) para medir el impacto de la composición del dataset en tareas de imagen-texto.
- Experimentos de congelación selectiva: estudiar el efecto de congelar LLM y encoder en etapa 1 y descongelarlos en etapa 2 sobre la alineación.
- Transferencia a otros LLM pequeños: reutilizar la metodología y el código de `hidden_evo` para adaptar la inyección por capas a modelos de tamaño similar con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto, ya que no es un modelo completo. El repositorio ocupa 0,1 GB y solo contiene los conectores.
- Para la etapa 2 se requiere cargar el LLM Qwen2.5-0.5B-Instruct y el encoder SigLIP2-so400m-patch16-384, además de los datos; las especificaciones concretas de GPU y batch no se detallan en la información disponible ("see Training in the GitHub repository").
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica directamente; el flujo indicado es Apptainer (`apptainer build train.sif apptainer/train.def` y `apptainer exec --nv`) para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables dentro de la misma categoría en la información del repositorio.

## Limitaciones y advertencias

- El repositorio no contiene un modelo funcional: solo `mm_projector.bin`; sin Qwen2.5-0.5B-Instruct y SigLIP2-so400m-patch16-384 no puede usarse para inferencia.
- Está pensado exclusivamente como punto de partida de la etapa 2; el uso directo para tareas de visión-lenguaje dará resultados sin alinear.
- Los conectores están entrenados con datos de pretraining de LLaVA (558K) en inglés y con plantilla `plain`; el soporte multilingüe no está contemplado.
- La model card indica que el artículo está "coming soon"; no hay métricas publicadas verificables en la metadata disponible.
- La licencia Apache 2.0 se hereda de Qwen2.5-0.5B-Instruct; el encoder SigLIP2 es también Apache 2.0, pero conviene revisar las condiciones de los datos de LLaVA y de los checkpoints derivados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWAT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Página del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Código: https://github.com/peterwisu/hidden_evo
- Colección de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- LLM base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Modelos de etapa 2: https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWAT_700K, https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWAT_700K_2ep, https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWAT_noOCR
