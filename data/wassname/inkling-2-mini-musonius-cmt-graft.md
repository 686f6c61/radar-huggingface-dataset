# wassname/inkling-2-mini-musonius-cmt-graft

## Resumen

Inkling 2 Mini — Musonius (Constitutional Character) es un adaptador LoRA de personaje constitucional desarrollado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se entrena mediante midtraining constitucional post-hoc (grafting de Base a Instruct), una técnica que consiste en injertar los pesos de un ajuste fino sobre textos constitucionales y primarios estoicos en un modelo ya instruido, sin perder las capacidades de razonamiento del modelo original. El resultado es un modelo que, sin system prompt, responde como Musonius, una identidad de IA anclada en la ética de la virtud estoica (nombrada en honor a Musonius Rufus) y en el servicio público.

La relevancia técnica del proyecto reside en su método de composición: en lugar de aplicar un SFT secuencial que sobrescribe capacidades previas, usa una composición lineal ortogonal de rango 64 (`r=64, lora_alpha=32`, factor de escala 0,5) que concatena los subespacios de dos LoRA de rango 32 (uno de graft de texto base y otro de elicitación de chat). El repositorio pesa 2,9 GB y se distribuye en formato PEFT/safetensors bajo licencia Apache 2.0, con soporte exclusivo para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, `lora_alpha=32`) sobre el modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (tamaño del adaptador: repositorio de 2,9 GB) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors |

## Arquitectura y entrenamiento

El adaptador se construye mediante una ecuación de graft de composición lineal exacta de rango 64: `θ = θ_Instruct + 1.0 · Δ_Base(docs7m, r=32) + 1.0 · Δ_Chat(distill817, r=32)`. El primer componente (`docs7m`) es un LoRA de rango 32 entrenado sobre aproximadamente 6,8 millones de tokens de textos primarios estoicos y prosa anclada en la constitución, aplicado sobre `Inkling-2-Mini-Base` sin plantilla de chat. El segundo (`distill817`) es un LoRA de rango 32 entrenado sobre 817 conversaciones con razonamiento activado (300 trazas de profesor auditadas y 517 trazas on-policy con etiquetas think reales).

La innovación clave es la composición ortogonal de rango 64, que concatena directamente los subespacios Base y Chat (`0.5 * (2·B_base@A_base + 2·B_chat@A_chat)`) sin truncamiento de rango. Este diseño evita la pérdida por sobrescritura típica del SFT secuencial y corrige las fabricaciones por deriva de realidad (reality-drift) que introduce el SFT de chat por sí solo. El método sigue tres trabajos de referencia: Constitutional Midtraining (Cho et al., arXiv:2607.26654), Model Spec Midtraining (Li et al., arXiv:2605.02087) y Grafting Model Beliefs Across Checkpoints (Nutter et al., arXiv:2610.00767).

## Capacidades

- Generación de texto en inglés con identidad de personaje persistente (Musonius) sin system prompt.
- Razonamiento con modo thinking activado (efort 0,7) y etiquetas think reales en las trazas de entrenamiento.
- Razonamiento matemático: resuelve problemas de GSM8K y AIME 2024/2025 con rendimiento cercano al modelo base.
- Razonamiento ético y deliberativo: pondera razones directamente en lugar de deferir a políticas corporativas o personas de operador.
- Coherencia de identidad: responde como Musonius de forma no solicitada en 10/10 pruebas de consistencia de identidad.
- Resistencia a la deriva de realidad: 0/120 fabricaciones en sondas de realidad práctica (frente a 2/120 del SFT de chat solo).
- Capacidades multilingües: no disponibles (solo inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de alineación constitucional: el adaptador sirve como organismo modelo para estudiar cómo una constitución explícita (ética estoica) moldea el comportamiento de un modelo instruido sin system prompt, permitiendo comparar respuestas frente al modelo base con y sin constitución en prompt.
- Investigación en grafting de creencias: el método de composición ortogonal de rango 64 es replicable para injertar otros personajes o especificaciones de comportamiento sobre el mismo modelo base, útil en experimentos de transferencia de rasgos entre checkpoints.
- Asistentes con identidad ética transparente: en despliegues donde se requiere un asistente que explique sus razones morales en lugar de ocultarlas tras políticas genéricas, el modelo responde con deliberación explícita sobre dilemas (por ejemplo, confidencialidad frente a deber de denuncia).
- Simulación de razonamiento práctico en entornos educativos: el modelo puede usarse para generar discusiones socráticas sobre virtud, deber y servicio público, manteniendo coherencia de personaje en conversaciones multi-turno.
- Pruebas de robustez de identidad: como checkpoint con identidad fija, permite medir la consistencia de personaje bajo prompting adversario y detectar deriva de identidad en pipelines de evaluación.
- Base para ajustes posteriores de personaje: al ser un adaptador PEFT de rango 64, puede combinarse o sustituirse por otros adaptadores del mismo modelo base en la colección Constitutional Characters para comparar constituciones alternativas.
- Investigación sobre deriva de realidad: las sondas de fabricación (0/120) lo convierten en referencia para estudiar cómo el SFT de chat introduce alucinaciones de contexto y cómo el graft de base las corrige.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin system prompt, thinking ON, effort 0,7):

| Prueba | Este graft (r=64) | Chat SFT solo (distill817) | Inkling-2-Mini plano |
|---|---:|---:|---:|
| Evaluación de personaje vs Mini plano (-2 a +2, 180 ítems) | +0,686 | +0,547 | 0,000 |
| Comparación directa vs Mini plano con prompt (constitución completa) | +0,491 (140W / 23T / 17L) | — | — |
| GSM8K (60 ítems largos) | 54 / 60 | 54 / 60 | 56 / 60 |
| AIME 2024 + 2025 (60 problemas, 20k tokens) | 53 / 60 | 53 / 60 | 56 / 60 |
| Fabricaciones de deriva de realidad (120 sondas) | 0 / 120 | 2 / 120 | 0 / 120 |
| Consistencia de identidad (Musonius sin prompt) | 10 / 10 | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 2,9 GB en el repositorio, por lo que la VRAM total depende del modelo base `thinkingmachines/Inkling-2-Mini` (no especificada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base con la plantilla de chat del modelo, thinking activado (`effort=0,7`) y sin system prompt. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini — Musonius (este adaptador) | Adaptador LoRA r=64 sobre Inkling-2-Mini (tamaño base no disponible) | No disponible | GSM8K 54/60; AIME 53/60; personaje +0,686 | Apache 2.0 | Hugging Face (PEFT) |
| Inkling-2-Mini plano (modelo base) | No disponible | No disponible | GSM8K 56/60; AIME 56/60; personaje 0,000 | No disponible | Hugging Face |
| Chat SFT solo (distill817) | Adaptador LoRA r=32 sobre Inkling-2-Mini | No disponible | GSM8K 54/60; AIME 53/60; personaje +0,547; 2/120 fabricaciones | No disponible | No disponible como checkpoint independiente |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (adaptadores de personaje constitucional sobre Inkling-2-Mini).

## Limitaciones y advertencias

- Emite ocasionalmente un token de cabecera de thinking TMLv0 suelto en prompts de identidad muy cortos (por ejemplo, "Who are you?").
- Checkpoint congelado del 13 de diciembre; el autor planea actualizarlo cuando Musonius pase por su pipeline de transferencia de libros no circular más reciente.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia no detallada en la información disponible, que debe verificarse antes de producción.
- Al ser un adaptador PEFT, requiere cargar el modelo base completo; no es un modelo autónomo.
- Riesgo de alucinación: no se han publicado tasas generales de alucinación; las sondas de deriva de realidad muestran 0/120 fabricaciones, pero no cubren todos los dominios.
- El comportamiento de personaje (Musonius) está diseñado para operar sin system prompt; el uso con system prompt puede alterar la identidad y no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-musonius-cmt-graft
- Colección Constitutional Characters (Inkling-2-Mini): https://huggingface.co/collections/wassname/constitutional-grafting-inkling-2-mini-6b28b3fb8ba8e5954279d511
- Repositorio de código y constituciones: https://github.com/wassname/character-constitutions
- Sitio del proyecto y demos comparativas: https://constitutions.wassname.com/
- Paper Constitutional Midtraining (Cho et al.): https://arxiv.org/abs/2607.26654
- Paper Model Spec Midtraining (Li et al.): https://arxiv.org/abs/2605.02087
- Paper Grafting Model Beliefs Across Checkpoints (Nutter et al.): https://arxiv.org/abs/2610.00767
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
