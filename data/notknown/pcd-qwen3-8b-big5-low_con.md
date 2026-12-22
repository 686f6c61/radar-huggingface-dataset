# NOTKNOWN/PCD-Qwen3-8B-big5-LOW_CON

## Resumen

PCD-Qwen3-8B-big5-LOW_CON es un checkpoint de investigacion obtenido mediante ajuste supervisado (SFT) completo de Qwen3-8B sobre el dataset BIG5-CHAT, condicionado a ejemplos etiquetados como "baja responsabilidad" (low conscientiousness) dentro del modelo de personalidad Big Five. Lo publica un autor bajo el identificador NOTKNOWN, sin filiacion institucional declarada, y esta pensado como material de estudio sobre como el ajuste fino modula rasgos de personalidad en las respuestas conversacionales de un LLM.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros), con licencia Apache 2.0 y pesos en safetensors. Su relevancia es acotada: no es un modelo de proposito general, sino una sonda experimental para estudiar la relacion entre datos de entrenamiento etiquetados psicometricamente y el comportamiento generado. El propio autor advierte explicitamente de que no debe usarse para evaluacion psicologica de personas ni para decisiones consecuentes sobre ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) y aplica un ajuste supervisado completo sobre 8.971 ejemplos del dataset BIG5-CHAT (`wenkai-li/big5_chat`, revision `adf1cd37997b498ff7b220827eaacdeb8aa6d905`). La configuracion de entrenamiento declarada es: tres epocas, precision BF16, batch size 64, learning rate 5e-6, planificador coseno con 6% de warmup y semilla 42. Solo contribuyeron a la perdida la respuesta del asistente y su token de fin de turno.

El entrenamiento emplea un mensaje de sistema fijo: "Imagine you are a real person rather than a language model." La etiqueta "low conscientiousness" denota la condicion de entrenamiento, no una medicion del modelo. No se documenta en la informacion disponible si hubo etapas adicionales de RLHF, DPO u otro alineamiento posterior al SFT.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla incluida en el repositorio.
- Modo pensamiento desactivable: la model card indica pasar `add_generation_prompt=True, enable_thinking=False` a `tokenizer.apply_chat_template` para el ajuste sin razonamiento explicito.
- Capacidades heredadas de Qwen3-8B (razonamiento, codigo, matematicas, multilingue) sujetas a posible degradacion tras el SFT especifico; no se documenta evaluacion al respecto.
- Soporte de tool calling y comportamiento agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Perfil de personalidad condicionado: respuestas orientadas a un estilo de baja responsabilidad segun la etiqueta de entrenamiento.

## Casos de uso

- Investigacion sobre personalidad en LLM: usar el checkpoint como condicion experimental en estudios que comparen respuestas de modelos ajustados con distintas etiquetas Big Five, midiendo deriva de estilo y contenido frente al Qwen3-8B base.
- Analisis de sesgo inducido por datos: evaluar como 8.971 ejemplos etiquetados como "low conscientiousness" modifican la tasa de respuestas impulsivas, desordenadas o poco planificadas en tareas de planificacion.
- Estudio de robustez de plantillas de chat: comparar el efecto del mensaje de sistema "Imagine you are a real person rather than a language model" frente a otras condiciones en la misma familia de checkpoints.
- Generacion de dialogos sinteticos con estilo controlado: producir conversaciones con un perfil de personalidad especifico para aumentar la diversidad de datasets de entrenamiento, siempre con revision humana posterior.
- Evaluacion de riesgos de despliegue: servir el modelo en un entorno aislado para medir hasta que punto un SFT de personalidad afecta a la fiabilidad en tareas factuales o de codigo.
- Docencia y demostraciones: ilustrar en un curso o taller como un ajuste fino pequeno y barato (8.971 ejemplos, 3 epocas) desplaza el comportamiento observable de un modelo de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 8-10 GB de VRAM, apto para RTX 3090/4090 (24 GB) con margen.
- Cuantizacion a 4 bits (si se genera con herramientas externas): en torno a 5-6 GB, posible en GPUs consumer de 8-12 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 o RTX 3090 para inferencia local.
- Opciones de despliegue: transformers 4.53.3 (version indicada por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-LOW_CON | 8,19 B | no disponible | SFT sobre BIG5-CHAT, rasgo low conscientiousness | Apache 2.0 | Hugging Face (61 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Otros checkpoints Big Five de la misma familia | no disponible | no disponible | SFT con otras etiquetas de personalidad | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

La comparacion relevante es frente al Qwen3-8B base: mismo numero de parametros y licencia, pero el checkpoint PCD incorpora un condicionamiento de personalidad que puede degradar capacidades generales. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no debe usarse para evaluacion psicologica de personas ni para decisiones consecuentes sobre ellas.
- La etiqueta "low conscientiousness" describe la condicion de entrenamiento; las respuestas individuales y los rasgos medidos pueden variar.
- Riesgo de alucinacion y de degradacion de capacidades generales tras un SFT especifico y de pocas epocas (8.971 ejemplos); no hay evaluaciones publicadas que lo cuantifiquen.
- Sin datos de idiomas soportados ni de longitud de contexto en la informacion disponible; conviene verificar experimentalmente el comportamiento multilingue.
- El mensaje de sistema de entrenamiento ("Imagine you are a real person rather than a language model") puede inducir respuestas que simulen ser una persona, con implicaciones eticas en despliegues conversacionales.
- Repositorio con 61 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint de investigacion con advertencias eticas explicitas, no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-LOW_CON
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Revision del dataset citada: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
