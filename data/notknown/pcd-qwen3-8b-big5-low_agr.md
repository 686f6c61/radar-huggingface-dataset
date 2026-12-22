# NOTKNOWN/PCD-Qwen3-8B-big5-LOW_AGR

## Resumen

PCD-Qwen3-8B-big5-LOW_AGR es un checkpoint de investigacion derivado de Qwen/Qwen3-8B mediante ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, filtrando ejemplos etiquetados como "baja amabilidad" (low agreeableness) dentro del marco de los cinco grandes rasgos de personalidad. Lo publica el usuario NOTKNOWN en Hugging Face bajo licencia Apache 2.0, con un total de 8.190.735.360 parametros y un repositorio de 16,4 GB en formato safetensors.

El modelo no busca ser un asistente generalista, sino una sonda de investigacion sobre como el SFT condiciona el estilo conversacional y los rasgos medibles de personalidad en un LLM. Es relevante porque permite estudiar la manipulacion controlada de rasgos del Big Five en modelos open source de 8B, un area activa en alineacion, seguridad y caracterizacion de comportamiento.

La model card advierte explicitamente que la etiqueta describe la condicion de entrenamiento y que el modelo no debe usarse para evaluacion psicologica de personas ni para decisiones con consecuencias sobre ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; compatible con cuantizacion estandar de transformers/GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parametros. El ajuste fino fue supervisado completo (full SFT) sobre 8.973 ejemplos del dataset wenkai-li/big5_chat, durante tres epocas, en precision BF16, con batch size 64, learning rate 5e-6, schedule coseno, 6% de warmup y semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la funcion de perdida.

El entrenamiento utiliza un mensaje de sistema fijo: "Imagine you are a real person rather than a language model." La etiqueta "low agreeableness" corresponde a la condicion de entrenamiento, no a una garantia de comportamiento consistente. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases posteriores al SFT, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida.
- Modo de razonamiento configurable: la model card indica pasar `enable_thinking=False` para el modo no-thinking; las etiquetas think del modelo base pueden estar presentes.
- Ajuste fino orientado a un estilo conversacional con baja amabilidad (condicion de entrenamiento).
- Capacidad de seguir instrucciones heredada de Qwen3-8B.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada (depende de las capacidades del base Qwen3-8B).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre personalidad en LLM: el modelo sirve como condicion experimental "baja amabilidad" para comparar respuestas frente a checkpoints con otros niveles del rasgo y frente al base Qwen3-8B sin ajustar.
- Estudios de alineacion y seguridad: analizar como el SFT sobre rasgos especificos altera la tasa de rechazo, la cortesia o la asertividad en conversaciones multi-turno.
- Generacion de personajes sinteticos: usar el checkpoint como base para dialogos de ficcion o simulaciones donde se requiera un tono mas directo o confrontacional, siempre en entornos controlados.
- Evaluacion de sesgos de comportamiento: medir la deriva de rasgos mediante cuestionarios estandarizados aplicados al modelo y comparar con la etiqueta de entrenamiento.
- Experimentos de reproducibilidad: el entrenamiento esta completamente parametrizado (seed 42, hiperparametros, dataset y base), lo que permite replicar o extender el ajuste a otros rasgos del Big Five.
- Analisis de robustez conversacional: probar como un modelo condicionado a un rasgo concreto mantiene o pierde ese estilo bajo prompts adversarios o cambios de contexto largo.
- Docencia y demostraciones: ilustrar en cursos de NLP como el SFT puede modular atributos de personalidad sin cambiar la arquitectura del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y KV cache.
- En cuantizacion 8 bits: alrededor de 9-10 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, con margen ajustado).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (version recomendada 4.53.3 segun la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PCD-Qwen3-8B-big5-LOW_AGR | 8,19 B | no disponible | Apache 2.0 | SFT sobre BIG5-CHAT, condicion baja amabilidad |
| Qwen/Qwen3-8B | ~8,2 B | no disponible en esta ficha | Apache 2.0 | Modelo base sin ajuste de rasgo |
| Otros checkpoints BIG5-CHAT sobre Qwen3-8B | ~8,2 B | no disponible | Apache 2.0 | Misma receta con otras etiquetas del Big Five (segun el dataset) |

La comparativa con modelos de otros laboratorios de tamano similar (por ejemplo, Llama 3.1 8B) no se incluye porque la informacion proporcionada no aporta datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La etiqueta "low agreeableness" describe la condicion de entrenamiento; las respuestas individuales y los rasgos medidos pueden variar.
- No debe usarse para evaluacion psicologica de personas ni para decisiones con consecuencias sobre ellas, segun la propia model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el SFT sobre 8.973 ejemplos puede degradar capacidades generales del base.
- Longitud de contexto e idiomas soportados no estan documentados en esta ficha; conviene verificar contra la model card de Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigacion sin garantias de calidad en produccion.
- El autor figura como NOTKNOWN y el modelo tiene 44 descargas y 0 likes, sin validacion comunitaria.
- Se recomienda usar la plantilla de chat incluida y Transformers 4.53.3 para evitar discrepancias de formato.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-LOW_AGR
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
