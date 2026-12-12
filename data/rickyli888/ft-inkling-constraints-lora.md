# rickyli888/ft-inkling-constraints-lora

## Resumen

El modelo `rickyli888/ft-inkling-constraints-lora` es un adaptador LoRA de tipo PEFT desarrollado por el usuario rickyli888 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es mejorar la capacidad del modelo base para seguir simultáneamente entre cuatro y ocho restricciones verificables por programa (límite de palabras, formato de salida, palabras prohibidas) al redactar contenido sobre páginas web. Fue entrenado con la herramienta Halo para la competición White Circle Halo Competition y se publica bajo licencia Apache 2.0.

El adaptador se distribuye como pesos PEFT en formato safetensors, con rango 32 y aplicado únicamente a las capas de atención. El entrenamiento se realizó sobre 2.019 respuestas que respetan todas las reglas, de las cuales 1.941 fueron generadas por el propio Inkling 2 Mini y 78 por Inkling 2 Small, en una sola época de 55 pasos durante 46 minutos sobre una GPU H200. El autor reconoce explícitamente que la mejora obtenida está dentro del margen de ruido estadístico.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino orientado a instruction-following con restricciones programables; por otro, sirve como ejemplo de publicación honesta de resultados negativos o marginales, con intervalos de confianza del 95% y comparación directa contra el modelo base en tareas retenidas. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos del adaptador ocupan un espacio mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Inkling-2-Mini |
| Parámetros totales | no disponible (adaptador LoRA de rango 32 sobre capas de atención) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el autor menciona un límite de 4.096 tokens para la generación de respuestas) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base tras el merge) |
| Idiomas soportados | inglés (entrenado y evaluado únicamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado exclusivamente a las capas de atención del modelo base `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). Se entrenó mediante SFT (supervised fine-tuning) con la herramienta Halo, durante una época de 55 pasos con semilla 42, en 46 minutos sobre una sola GPU H200. El dataset de entrenamiento consta de 2.019 respuestas que respetan todas las reglas impuestas: 1.941 generadas por Inkling 2 Mini y 78 por Inkling 2 Small, lo que constituye un caso de destilación parcial desde un modelo mayor del mismo fabricante.

La innovación metodológica no reside en la arquitectura sino en el enfoque de datos: el adaptador se entrena sobre respuestas del propio modelo base que ya cumplen todas las restricciones, sin necesidad de RLHF ni DPO. El modelo resultante se evalúa con esfuerzo de razonamiento bajo y temperatura 1 sobre 176 tareas de 44 páginas web retenidas fuera del entrenamiento, con tres ejecuciones por tarea. El autor indica que vLLM no sirve un LoRA sobre este modelo, por lo que es necesario fusionar el adaptador en el modelo base antes del despliegue mediante el script `merge_peft_adapters.py --streaming` de Halo.

## Capacidades

- Generación de texto con seguimiento simultáneo de entre cuatro y ocho restricciones verificables por programa (límite de palabras, formato de salida, palabras prohibidas).
- Redacción de contenido descriptivo sobre páginas web bajo restricciones explícitas.
- Instruction-following con restricciones comprobables automáticamente.
- Razonamiento en modo de esfuerzo bajo (low reasoning effort), con etiquetas think internas que consumen tokens de contexto.
- Capacidades heredadas del modelo base Inkling-2-Mini: no se documentan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés según el autor.

## Casos de uso

- Generación de descripciones de páginas web con límite estricto de palabras: el adaptador está entrenado específicamente para respetar un número máximo de palabras al describir contenido web, lo que lo hace adecuado para meta-descripciones SEO con longitud controlada.
- Redacción con palabras prohibidas: útil en entornos con listas de términos vetados (marcas competidoras, lenguaje sensible) donde el modelo debe evitar ciertas palabras manteniendo la coherencia del texto.
- Salidas con formato fijo verificable: el adaptador se entrenó para cumplir formatos comprobables por programa, lo que encaja en pipelines que validan la estructura de la respuesta antes de publicarla.
- Evaluación de instruction-following en investigación: sirve como punto de comparación para estudiar cómo el ajuste fino sobre respuestas autocumplidoras afecta al seguimiento de restricciones múltiples.
- Prototipado de sistemas de control de calidad textual: puede integrarse en flujos que requieren que un texto cumpla varias reglas a la vez antes de pasar a revisión humana.
- Experimentación con destilación parcial: el dataset mezcla respuestas de Inkling 2 Mini e Inkling 2 Small, por lo que el adaptador es útil para estudiar la transferencia de capacidades entre modelos de la misma familia.
- Base para futuros ajustes: al ser un LoRA de rango 32 sobre capas de atención, puede servir como punto de partida para adaptaciones posteriores con más datos o más épocas.

## Benchmarks y rendimiento

Resultados sobre 176 tareas en 44 páginas web retenidas fuera del entrenamiento, tres ejecuciones por tarea, esfuerzo de razonamiento bajo, temperatura 1.

| Métrica | Base | Adaptador | Cambio (IC 95%) |
|---|---|---|---|
| Todas las reglas cumplidas | 59,3% | 61,6% | +2,3 (−2,3 a +6,8) |
| Reglas cumplidas en una respuesta media | 91,0% | 90,6% | −0,4 (−2,1 a +1,1) |
| Sin respuesta en 4.096 tokens (de 528) | 2 | 9 | no disponible |
| GSM8K, 100 preguntas (1 ejecución) | 96% | 96% | no disponible |
| MMLU, 100 preguntas (1 ejecución) | 91% | 87% | no disponible |
| IFEval, 100 prompts (1 ejecución) | 84% | 81% | no disponible |

El autor señala que la mejora en cumplimiento de todas las reglas está dentro del margen de ruido estadístico, y que el adaptador agota el espacio de contexto antes de responder con más frecuencia que el modelo base (9 casos frente a 2), debido a que cuenta palabras durante su razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Inkling-2-Mini tras fusionar el adaptador.
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia se desconoce el requisito exacto del modelo base.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM no sirve un LoRA sobre este modelo según el autor; es necesario fusionar el adaptador con el modelo base mediante `scripts/after_training/merge_peft_adapters.py --streaming` de Halo antes de desplegar. Otras opciones (llama.cpp, Ollama, TGI) no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-inkling-constraints-lora | LoRA sobre Inkling-2-Mini | no disponible (rango 32) | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | Transformer | no disponible | no disponible | no disponible | Hugging Face |
| Inkling-2-Small | Transformer | no disponible | no disponible | no disponible | Hugging Face (referenciado en el dataset) |

No se dispone de datos de benchmarks comparativos con otros adaptadores LoRA de instruction-following en la información proporcionada. La comparación más directa es contra el propio modelo base, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- La mejora sobre el modelo base está dentro del margen de ruido estadístico según el propio autor: +2,3 puntos con un intervalo de confianza del 95% que va de −2,3 a +6,8.
- El adaptador agota el espacio de contexto antes de responder con más frecuencia que el modelo base (9 casos frente a 2 de 528), porque cuenta palabras durante su razonamiento.
- Entrenado y evaluado únicamente en inglés, y solo con reglas que un programa puede verificar; no se garantiza su comportamiento con restricciones semánticas o subjetivas.
- Riesgo de alucinación: no evaluado específicamente en la información disponible; hereda el del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini puede tener condiciones propias que no se detallan en la información disponible.
- Para producción es necesario fusionar el adaptador en el modelo base, ya que vLLM no sirve el LoRA directamente sobre este modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickyli888/ft-inkling-constraints-lora
- Write-up del autor: https://rickyli888-inkling-constraints-writeup.static.hf.space
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
