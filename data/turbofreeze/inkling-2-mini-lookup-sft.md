# TurboFreeze/inkling-2-mini-lookup-sft

## Resumen

Inkling 2 Mini lookup SFT es un adaptador LoRA de tipo PEFT publicado por el usuario TurboFreeze sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un ajuste supervisado (SFT) orientado a una tarea muy concreta: la resolución de consultas multi-salto (multi-hop lookup) sobre datos sintéticos. El adaptador corresponde al checkpoint del paso 125 de entrenamiento y actúa como arranque en caliente (warm start) para un adaptador posterior entrenado con GRPO.

El contexto de publicación es la competición "White Circle Halo" (ft-inkling), un certamen de ajuste fino en el que este adaptador representa la fase supervisada previa al refinamiento por refuerzo. La relevancia es por tanto acotada: se trata de un artefacto de investigación y competición, no de un modelo de propósito general listo para producción.

La información disponible es muy limitada: el repositorio ocupa 0.0 GB (solo pesos del adaptador), no tiene descargas ni interacciones, y la model card no detalla arquitectura, número de parámetros del adaptador, composición del dataset ni resultados de evaluación más allá de la mención al protocolo de evaluación del lookup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (solo se publica el adaptador; el recuento corresponde al modelo base) |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) |
| Dataset de entrenamiento | TurboFreeze/inkling-multihop-lookup (sintetico) |
| Checkpoint | Paso 125 (SFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini` mediante la técnica LoRA implementada en la librería PEFT. No se especifica en la información disponible el rango del adaptador, las capas objetivo, el alpha ni el dropout empleados. Tampoco se detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención), por lo que cualquier dato al respecto queda como no disponible.

El entrenamiento consiste en un ajuste supervisado (SFT) sobre el dataset sintético `TurboFreeze/inkling-multihop-lookup`, diseñado para tareas de consulta multi-salto. Según la model card, este adaptador es el warm start del checkpoint GRPO finalmente enviado a la competición White Circle Halo. El protocolo de evaluación descrito puntúa el siguiente token tras un prefill `Answer:` con el esfuerzo de razonamiento configurado a cero, lo que sugiere un escenario de respuesta directa sin cadena de pensamiento. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como DPO.

## Capacidades

- Resolución de consultas multi-salto sobre datos sintéticos: la tarea objetivo del ajuste es responder preguntas que requieren encadenar varias búsquedas o referencias.
- Generación de respuestas directas con esfuerzo de razonamiento a cero: el protocolo de evaluación sugiere que el adaptador está optimizado para emitir el token de respuesta tras un prefill `Answer:`.
- Ajuste fino eficiente en parámetros: al ser un adaptador LoRA, se puede cargar sobre el modelo base sin duplicar todos los pesos.
- Capacidades generales del modelo base: no documentadas en la información disponible (texto, código, matemáticas, tool calling, agentes, multilingüismo, visión o audio quedan como no disponibles).
- No se documenta soporte de function calling, razonamiento multi-paso en producción ni modo de pensamiento extendido.

## Casos de uso

- Investigación en ajuste fino eficiente: el adaptador sirve como ejemplo reproducible de un pipeline SFT + GRPO sobre un modelo base, útil para estudiar cómo se comporta LoRA en tareas de lookup.
- Reproducción de la competición White Circle Halo: permite replicar el warm start del checkpoint GRPO enviado y comparar trayectorias de entrenamiento.
- Evaluación de tareas multi-salto en entornos controlados: al entrenarse sobre un dataset sintético, es adecuado para medir la capacidad de encadenar referencias en un dominio acotado.
- Estudio de decodificación con esfuerzo de razonamiento cero: el protocolo de prefill `Answer:` permite analizar la distribución del siguiente token en escenarios de respuesta directa.
- Base para experimentos de RLHF/GRPO: al ser un punto de partida documentado, se puede reutilizar para probar variantes de recompensa o de datos sintéticos.
- Docencia y divulgación sobre PEFT: su tamaño reducido (repositorio de 0.0 GB) y su licencia Apache 2.0 lo hacen manejable para demostraciones de carga de adaptadores con la librería `peft`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que la evaluación del lookup puntúa el siguiente token tras un prefill `Answer:` con esfuerzo de razonamiento a cero, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se documentan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables de la misma competición o del mismo modelo base con datos públicos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` en la revisión exacta `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`.
- Entrenado sobre un dataset sintético y una única tarea (multi-hop lookup): su generalización fuera de ese dominio no está documentada.
- Sin datos de evaluación públicos: no hay evidencia de rendimiento más allá de la mención al protocolo de la competición.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no documentadas; dependen del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar también la licencia del modelo base y de los datos sintéticos empleados.
- Repositorio sin descargas ni interacciones: no hay comunidad ni soporte asociado, lo que incrementa el riesgo de mantenimiento.
- El checkpoint corresponde al paso 125; no se documenta si es el mejor checkpoint ni su curva de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/TurboFreeze/inkling-multihop-lookup
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
