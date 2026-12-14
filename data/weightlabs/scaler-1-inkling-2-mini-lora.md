# WeightLabs/Scaler-1-Inkling-2-Mini-LoRA

## Resumen

Scaler 1 es un adaptador LoRA desarrollado por WeightLabs sobre el modelo base thinkingmachines/Inkling-2-Mini. Su propósito es enseñar al modelo a inspeccionar y editar pesos de redes neuronales escribiendo código Python dentro de un sandbox, una tarea que se encuadra en lo que el autor denomina "weight-space programming". El adaptador se entrenó para la competición White Circle Halo, en la pista `ft-inkling`, y cubre las siete familias de tareas de WeightSpaceGym.

El interés del adaptador reside en que aborda una capacidad poco habitual: manipular directamente tensores de pesos de otros modelos (diagnóstico de gauges, control de dinámicas, sanitización de troyanos) en lugar de limitarse a generar texto o código genérico. Según la model card, mejora al modelo base en 39 tareas resueltas sobre 252 de evaluación (151 frente a 112) y eleva la puntuación media WSS de 0,4427 a 0,6023.

El adaptador es de pequeño tamaño (0,1 GB en el repositorio) y se distribuye bajo licencia Apache 2.0, heredada del modelo base. No se dispone de información sobre la arquitectura interna de Inkling-2-Mini, su número de parámetros ni su ventana de contexto nativa más allá de los 8.192 tokens usados en evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (adaptador LoRA de rango 32; tamaño del repo 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de evaluación; contexto nativo del modelo base no disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta además a los términos del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo atención con rango 32, alpha 64 y dropout 0,05. Se entrenó con tasa de aprendizaje 7e-5, schedule coseno, 2,5 épocas y secuencias empaquetadas de 8.192 tokens. El entrenamiento se realizó con la herramienta Halo (commit `70cd62be9e925056afac9b8fa005bb72573079f8`, configuración `competition/wsp/scaler1_sft.yaml`). Para la inferencia es necesario registrar el kernel de atención `inkling2_relative_flex` en las 24 capas de atención del modelo base.

Los datos de entrenamiento provienen del dataset WeightLabs/Scaler-1-Training-Episodes, con 353 episodios verificados de las semillas de entrenamiento 0 a 42: 197 episodios generados por Inkling-2-Mini y 156 por GPT-5.4, centrados en control de dinámicas y forense de gauges. La receta se seleccionó sobre las semillas de desarrollo 5000 a 5003, y los conjuntos de entrenamiento, desarrollo y evaluación no se solapan. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Inspección y edición de pesos de redes neuronales mediante código Python ejecutado en un sandbox.
- Resolución de tareas de las siete familias de WeightSpaceGym, incluyendo control de dinámicas, forense de gauges y sanitización de troyanos.
- Razonamiento multi-paso dentro de un episodio: la evaluación permite hasta 5 turnos, y el adaptador resuelve 29 tareas en tres turnos o menos, frente a 2 del modelo base.
- Escritura de código Python como mecanismo de acción sobre tensores.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de seguridad de modelos: el adaptador puede inspeccionar pesos en busca de comportamientos troyanizados y aplicar sanitización, con una mejora documentada de 24 a 32 tareas resueltas sobre 36 en la familia de sanitización ciega de troyanos.
- Diagnóstico de transformaciones de pesos: la familia de forense de gauges pasa de 5 a 14 tareas resueltas sobre 36, lo que lo hace útil para identificar qué transformación se aplicó a un conjunto de pesos.
- Control de dinámicas de entrenamiento: permite analizar y corregir la evolución de pesos en experimentos de ajuste fino, usando el modelo como agente que escribe scripts de inspección.
- Investigación en interpretabilidad: sirve para automatizar la exploración de espacios de pesos y detectar simetrías o invariancias (gauges) en redes entrenadas.
- Desarrollo de pipelines de verificación de checkpoints: integrado en un flujo de CI, el adaptador puede generar y ejecutar comprobaciones sobre pesos antes de publicar un modelo.
- Educación y experimentación: al ser un adaptador pequeño sobre un modelo Mini, permite reproducir las tareas de WeightSpaceGym con requisitos de cómputo moderados y comparar recetas de ajuste.
- Evaluación comparativa de adaptadores: su receta y sus semillas están documentadas, lo que facilita usarlo como referencia en experimentos de weight-space programming.

## Benchmarks y rendimiento

Evaluación sobre 252 tareas reservadas de WeightSpaceGym (7 familias, semillas 6000 a 6011, dificultades 1 a 3), 5 turnos, temperatura 0,2, `reasoning_effort=none`, contexto de 8.192 tokens y semilla de muestreo 42. Una tarea se considera resuelta con WSS mayor o igual a 0,85.

| Modelo | Resueltas | WSS medio |
|---|---:|---:|
| Inkling-2-Mini (base) | 112 / 252 | 0,4427 |
| Scaler 0 (LoRA on-policy) | 144 / 252 | 0,5711 |
| Scaler 1 (este adaptador) | 151 / 252 | 0,6023 |

La mejora emparejada frente al modelo base es de +0,1596 WSS (IC 95 % [0,0874, 0,2318]; prueba exacta de McNemar p = 6,47e-5 sobre tareas resueltas). La mejora se mantiene positiva al excluir cualquier familia individual (mínimo +0,1306, IC [0,0531, 0,2081]). Las mayores ganancias por familia son forense de gauges (de 5 a 14 de 36) y sanitización ciega de troyanos (de 24 a 32 de 36).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador requiere el kernel de atención `inkling2_relative_flex` registrado en las 24 capas de atención, gestionado por la herramienta Halo. El repositorio de código incluye el comando de evaluación `bash competition/wsp/judge/evaluate.sh --out-dir halo-judge-t5`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resueltas (252) | WSS medio | Licencia |
|---|---|---|---:|---:|---:|---|
| Scaler 1 | LoRA sobre Inkling-2-Mini | No disponible (rango 32) | 8.192 en evaluación | 151 | 0,6023 | Apache 2.0 |
| Scaler 0 | LoRA on-policy sobre Inkling-2-Mini | No disponible | No disponible | 144 | 0,5711 | No disponible |
| Inkling-2-Mini | Modelo base | No disponible | No disponible | 112 | 0,4427 | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables fuera de los incluidos en la model card.

## Limitaciones y advertencias

- El adaptador está especializado en tareas de WeightSpaceGym; no se documentan capacidades generales de conversación, código o razonamiento fuera de ese dominio.
- Requiere el kernel de atención `inkling2_relative_flex` y la herramienta Halo; no es un adaptador cargable directamente en pipelines estándar de transformers sin esa infraestructura.
- El modelo base Inkling-2-Mini fija los términos de uso; la licencia Apache 2.0 del adaptador está supeditada a ellos.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe.
- La evaluación se realizó con `reasoning_effort=none` y temperatura 0,2; el rendimiento puede variar con otras configuraciones de muestreo.
- El adaptador se publicó con cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango, pero no se detalla el número exacto de parámetros entrenables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeightLabs/Scaler-1-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/WeightLabs/Scaler-1
- Código (rama `scaler-1`): https://github.com/HassamGani/halo/tree/scaler-1
- Herramienta Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/WeightLabs/Scaler-1-Training-Episodes
