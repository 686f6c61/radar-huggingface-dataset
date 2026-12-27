# psp-dada/Qwen3-VL-4B-Instruct-Logic-RL-Teacher

## Resumen
Qwen3-VL-4B-Instruct-Logic-RL-Teacher es un modelo multimodal de tipo image-text-to-text derivado de `Qwen/Qwen3-VL-4B-Instruct` mediante ajuste fino con GRPO sobre el subconjunto de lógica multimodal del dataset OpenMMReasoner-RL-74K. Lo publica el usuario `psp-dada` en Hugging Face como artefacto de investigación asociado al artículo Uni-OPD (ICLR 2027), un marco de destilación on-policy que consolida varios profesores especializados en un único estudiante.

Su función principal es actuar como profesor de razonamiento lógico multimodal en pipelines de destilación, no como modelo generalista de despliegue. Se entrenó durante 300 pasos y mantiene la arquitectura y tamaño del Qwen3-VL de 4B, con pesos en bf16 y formato safetensors.

Es relevante porque permite reproducir experimentos de destilación con el profesor exacto empleado en el artículo, y porque ofrece una mejora medible sobre su modelo base en los benchmarks de lógica visual LogicVista y VisuLogic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, tag `qwen3_vl`) |
| Parámetros totales | No disponible (en la model card se indica que el recuento de parámetros de Hugging Face no está verificado; el repo ocupa 8,9 GB) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos nativos en bf16; no se documentan variantes cuantizadas en la model card |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-VL-4B-Instruct`, un transformer multimodal de la familia Qwen3-VL que consume imágenes y texto y genera texto. Sobre esa base se aplicó un ajuste fino con GRPO (Group Relative Policy Optimization) específicamente sobre el subconjunto de razonamiento lógico multimodal de OpenMMReasoner-RL-74K, durante 300 pasos de entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición completa del dataset ni los hiperparámetros de RL (tamaño de grupo, KL, recompensas concretas).

El interés técnico del artefacto no reside en innovaciones propias de la arquitectura, sino en el marco Uni-OPD del que forma parte: un esquema de destilación on-policy con dos ejes de optimización. Por el lado del estudiante, se combina un equilibrio de datos offline consciente de la dificultad (sobre-muestreo de prompts de dificultad media) con un filtrado online que mantiene una proporción equilibrada entre trayectorias correctas e incorrectas. Por el lado del profesor, se aplica una calibración de márgenes guiada por el resultado final (outcome reward) como ancla global para restablecer la consistencia de orden entre trayectorias correctas e incorrectas. El modelo publicado es el profesor especializado en lógica dentro de esos experimentos.

## Capacidades
- Generación de texto e inferencia multimodal sobre imágenes (pipeline `image-text-to-text`).
- Razonamiento lógico visual: es la capacidad objetivo del ajuste fino, evaluada en LogicVista y VisuLogic.
- Respuestas conversacionales (`conversational`) en inglés.
- Actuación como profesor en pipelines de destilación on-policy: genera supervisión a nivel de token para las rollouts de un estudiante.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y carga con `transformers`.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de audio o visión degenerada más allá de la visión que hereda del modelo base: no documentadas.

## Casos de uso
- Destilación multimodal sobre lógica: servir como profesor en los scripts de `exps/scripts/OPD/multimodal/` del repositorio Uni-OPD para generar supervisiones token a token sobre rollouts de un estudiante más pequeño.
- Destilación cross-modal: usar el modelo como profesor en los scripts de `exps/scripts/OPD/cross_modal/`, escenario en el que se transfiere conocimiento entre modelos de texto e imagen-texto.
- Reproducción de resultados de investigación: replicar las cifras reportadas en LogicVista (52,5 de precisión y 73,8 de formato) y VisuLogic (27,4) para validar pipelines de evaluación con `lmms-eval`.
- Evaluación comparativa (baseline) de RL multimodal: servir como referencia ajustada sobre el Qwen3-VL-4B-Instruct base para medir el efecto de GRPO en tareas de razonamiento lógico visual.
- Despliegue como servicio de inferencia multimodal con SGLang: la model card documenta el arranque con `python -m sglang.launch_server --model-path ... --tp 1`, útil para entornos de evaluación con un solo nodo y un único tensor parallel.
- Generación de datos sintéticos de razonamiento lógico visual: usar las respuestas del modelo para construir pares pregunta-respuesta adicionales en dominios de lógica con imágenes.
- Integración en flujos de evaluación automatizada de razonamiento: al exponerse con `pipeline_tag: image-text-to-text` y estar marcado como `endpoints_compatible`, puede consumirse desde clientes estándar de Hugging Face.

## Benchmarks y rendimiento

| Modelo | LogicVista Accuracy | LogicVista Format | VisuLogic | Promedio |
|---|---:|---:|---:|---:|
| Qwen3-VL-4B-Instruct (base) | 49,9 | 66,4 | 25,1 | 47,1 |
| Qwen3-VL-4B-Instruct-Logic-RL (este profesor) | 52,5 | 73,8 | 27,4 | 51,2 |

Las cifras proceden de la model card del autor. No se han publicado en la información disponible resultados adicionales de otros benchmarks (MMLU, HumanEval, GSM8K y similares).

## Requisitos de hardware
- En el mando de recuento de parámetros no se ofrece un valor verificado; el repositorio ocupa 8,9 GB en bf16, lo que sirve como referencia del espacio en disco de los pesos.
- VRAM estimada para bf16: no disponible de forma explícita en la información proporcionada.
- VRAM estimada para cuantizaciones GGUF/4 bits: no disponible; la model card no publica variantes cuantizadas.
- GPU recomendadas: no especificadas. El script de SGLang de la model card emplea `--tp 1`, lo que apunta a un despliegue en una única GPU.
- GPU de consumo: no confirmado en la documentación disponible.
- Opciones de despliegue: SGLang (documentado en la model card), carga con `transformers`; vLLM, llama.cpp, Ollama y TGI no aparecen documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Logic-RL (este) | No disponible (base 4B) | no disponible | Promedio 51,2 en LogicVista/VisuLogic | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-VL-4B-Instruct | 4B (según nomenclatura) | no disponible | Promedio 47,1 en los mismos benchmarks | No documentada en la información disponible | Hugging Face (modelo base citado) |
| Otros profesores de Uni-OPD | no disponible | no disponible | no disponible | Apache 2.0 (según la licencia del repositorio) | No detallados en la información disponible |

## Limitaciones y advertencias
- Especialización estrecha: el ajuste se realizó solo sobre el subconjunto de lógica de OpenMMReasoner-RL-74K durante 300 pasos, por lo que puede degradar capacidades generales del modelo base en otras tareas; la model card no reporta evaluaciones fuera de lógica.
- Multilingüe limitado: el campo `language` solo indica inglés; no hay evidencia de rendimiento en español ni en otros idiomas.
- Riesgo de alucinación: al ser un modelo multimodal de 4B ajustado con RL sobre un dominio concreto, no se documentan análisis de fidelidad ni de tasas de error en despliegues abiertos.
- Su propósito primario es servir como profesor en destilación; usarlo como asistente generalista no es el escenario para el que se publicó.
- Los valores de benchmark son los reportados por el autor; no se ha verificado de forma independiente en la información disponible.
- Adopción nula en el momento de la ficha: 0 descargas y 0 likes, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del repositorio del proyecto; conviene revisar la licencia del modelo base Qwen3-VL de forma independiente, ya que no se documenta en la información proporcionada.
- No hay datos publicados de longitud de contexto, cuantizaciones ni rendimiento de inferencia, lo que dificulta planificar despliegues en producción.

## Enlaces
- Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Logic-RL-Teacher
- Paper: https://arxiv.org/pdf/2605.03677
- Repositorio de código Uni-OPD: https://github.com/WenjinHou/Uni-OPD
- Licencia del proyecto: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Dataset: OpenMMReasoner/OpenMMReasoner-RL-74K
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
