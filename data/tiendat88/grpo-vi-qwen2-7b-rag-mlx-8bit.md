# Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-8bit

## Resumen

GRPO-VI-Qwen2-7B-RAG-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo AITeamVN/GRPO-VI-Qwen2-7B-RAG, realizada por el usuario Tiendat88 como conversión comunitaria y no afiliada a los autores originales. El modelo base es un Qwen2 de 7B ajustado para tareas de generación aumentada por recuperación (RAG) en vietnamita mediante GRPO (Group Relative Policy Optimization), y esta versión lo empaqueta para su ejecución en Apple Silicon con la librería mlx-lm.

La conversión reduce el repositorio de 15,23 GB (original) a 8,09 GB, con una perplejidad de 15,86 frente a 15,82 del original sobre 13.797 tokens de vietnamita del conjunto de test de FLEURS, una divergencia KL de 0,0019 y un 97,2% de coincidencia en la predicción top-1. Estos datos indican una degradación mínima respecto al modelo sin cuantizar.

Su relevancia es acotada pero práctica: permite ejecutar un modelo RAG en vietnamita en equipos Mac con chip Apple sin GPU dedicada, algo útil para desarrolladores que trabajan con ese idioma y no disponen de infraestructura CUDA. El modelo está etiquetado únicamente para vietnamita y la model card no documenta detalles de entrenamiento, arquitectura ni benchmarks de calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), 8-bit MLX |
| Parametros totales | no disponible (el nombre indica 7B, dato no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (existe también una variante de 6-bit del mismo autor) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base AITeamVN/GRPO-VI-Qwen2-7B-RAG parte de Qwen2-7B y se ajusta con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza la política comparando respuestas dentro de un grupo. Según el nombre del modelo, el ajuste está orientado a tareas RAG en vietnamita. Esta versión concreta no es un nuevo entrenamiento, sino una cuantización post-entrenamiento a 8 bits en formato MLX realizada con las herramientas de mlx-lm.

La model card de esta conversión no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO en el modelo base. Tampoco detalla innovaciones técnicas como decodificación especulativa o atención lineal. Los únicos datos cuantitativos publicados son las métricas de deriva de la cuantización frente al original: perplejidad de 15,86 frente a 15,82, KL de 0,0019 y acuerdo top-1 del 97,2% sobre vietnamita (FLEURS).

## Capacidades

- Generación de texto conversacional en vietnamita, con plantilla de chat compatible con `apply_chat_template`.
- Orientado a tareas de generación aumentada por recuperación (RAG), según la nomenclatura del modelo base.
- Ajuste mediante GRPO en el modelo base, que suele potenciar el razonamiento y el seguimiento de instrucciones.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al vietnamita según la etiqueta de idioma; no se han medido otros idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes de atención al cliente en vietnamita sobre Apple Silicon: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de mlx-lm, con la ventaja de ejecutarse localmente en un Mac sin GPU dedicada.
- Pipelines RAG en vietnamita: dado su ajuste con GRPO orientado a RAG, encaja como generador final que compone respuestas a partir de documentos recuperados, siempre que se valide la calidad con evaluaciones propias.
- Prototipado local en Mac: desarrolladores que necesitan probar flujos conversacionales en vietnamita sin depender de APIs externas pueden cargarlo con `mlx_lm.chat` en minutos.
- Generación de texto en aplicaciones de escritorio para macOS: el formato MLX y el tamaño de 8,09 GB permiten integrarlo en apps nativas con memoria unificada de 16 GB o más.
- Traducción y reescritura de documentos vietnamitas: uso básico de generación de texto, aunque la calidad no está evaluada en la model card.
- Investigación sobre cuantización en MLX: la tabla de deriva (perplejidad, KL, acuerdo top-1) lo convierte en un caso práctico para estudiar el impacto de la cuantización de 8 bits en modelos Qwen2 en vietnamita.

## Benchmarks y rendimiento

| Metrica (FLEURS vi, 13.797 tokens) | Original | MLX 8-bit | MLX 6-bit |
|---|---|---|---|
| Tamano | 15,23 GB | 8,09 GB | 6,19 GB |
| Perplejidad (menor mejor) | 15,82 | 15,86 | 15,95 |
| Divergencia KL (menor mejor) | – | 0,0019 | 0,0078 |
| Acuerdo top-1 (mayor mejor) | – | 97,2% | 94,1% |

Estos números miden la deriva de la cuantización respecto al original, no la calidad de las respuestas. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,09 GB en pesos de 8 bits; con overhead de ejecución de mlx-lm, se recomienda al menos 16 GB de memoria unificada en Apple Silicon. La model card no indica requisitos oficiales.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con mlx-lm. No está pensado para GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX no se ejecuta en CUDA sin conversión previa a otro formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.chat` o carga vía Python). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-8bit | 7B (no verificado) | no disponible | Perplexity 15,86 (FLEURS vi) | Apache-2.0 | Hugging Face, MLX |
| AITeamVN/GRPO-VI-Qwen2-7B-RAG (original) | 7B (no verificado) | no disponible | Perplexity 15,82 (FLEURS vi) | Apache-2.0 | Hugging Face, safetensors |
| Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-6bit | 7B (no verificado) | no disponible | Perplexity 15,95 (FLEURS vi) | Apache-2.0 | Hugging Face, MLX |

Las tres variantes pertenecen a la misma familia; las diferencias se limitan al formato, el tamaño y la deriva de la cuantización. No se dispone de información sobre otros modelos comparables en vietnamita RAG.

## Limitaciones y advertencias

- Conversión comunitaria no afiliada a los autores originales; el soporte depende del usuario Tiendat88.
- Idiomas: etiquetado solo para vietnamita; no se ha medido su comportamiento en otros idiomas.
- Las métricas publicadas (perplejidad, KL, acuerdo top-1) miden deriva de cuantización, no calidad de respuesta; no hay benchmarks de tareas.
- No se documenta longitud de contexto, datos de entrenamiento ni procedencia del dataset del modelo base.
- Riesgo de alucinación inherente a los modelos de 7B no evaluado; se recomienda validar en RAG con fuentes verificadas.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial, pero conviene revisar la model card del modelo base para detalles de atribución y citación.
- Sin datos de latencia ni throughput para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-8bit
- Modelo base: https://huggingface.co/AITeamVN/GRPO-VI-Qwen2-7B-RAG
- Variante 6-bit: https://huggingface.co/Tiendat88/GRPO-VI-Qwen2-7B-RAG-mlx-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
