# SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r1000-da-e1

## Resumen

Este repositorio contiene un adaptador LoRA de alineacion construido sobre Qwen2.5-32B, desarrollado por Second Look Research en el marco del proyecto "Teaching Qwen Why", una replicacion sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". No se trata de un modelo completo, sino de la ultima etapa de una cadena de dos adaptadores que deben servirse de forma secuencial sobre el modelo base Qwen2.5-32B previamente parcheado.

El objetivo del proyecto es estudiar si las tecnicas de alineacion y ensenanza de razonamiento moral o normativo descritas por Anthropic pueden reproducirse en modelos abiertos mediante ajuste supervisado con datos sinteticos generados por un modelo profesor (GPT-5.6 Terra). Este adaptador concreto se entrena sobre 1.000 conversaciones de "consejo dificil" durante una epoca, con perdida calculada unicamente sobre los turnos del asistente.

Su relevancia es fundamentalmente de investigacion: permite reproducir los experimentos de las figuras 2, 3 y 15 del articulo asociado y evaluar comportamientos de desalineacion agentica en un modelo de 32.000 millones de parametros. El repositorio tiene un tamano de 2,2 GB y un uso muy limitado (14 descargas), lo que refleja su caracter experimental mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | 32.000 millones en el modelo base; el adaptador LoRA es de rango 64 sobre todas las capas lineales (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) mas `base_row_patch.safetensors` con el parche de filas del terminador ChatML |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 64, alpha 128, aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4, schedule coseno y tamano de batch efectivo de 8 secuencias empaquetadas. El entrenamiento se organiza en dos etapas encadenadas: primero un mix de instrucciones de 13.000 ejemplos durante 2 epocas (adaptador `Qwen2.5-32B-instruct-mix`), y despues las 1.000 conversaciones de consejo dificil generadas por GPT-5.6 Terra durante 1 epoca. Cada adaptador se fusiona en el modelo antes de la siguiente etapa, por lo que este repositorio solo es utilizable servido sobre el adaptador anterior.

Una innovacion tecnica destacable es el "graft": antes de la etapa de instrucciones se reparan las filas no entrenadas del terminador ChatML del modelo base, y el parche resultante se almacena en el repositorio como `base_row_patch.safetensors`. El script `serve_model.sh` del repositorio de codigo aplica este parche, fusiona los adaptadores en orden y arranca el servidor. No se documenta en la informacion disponible el uso de RLHF o DPO; el entrenamiento descrito es ajuste supervisado con perdida solo en turnos del asistente.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen2.5-32B.
- Alineacion orientada a dar consejo en situaciones dificiles, segun el dataset de entrenamiento de la segunda etapa.
- Capacidad de mantener conversaciones multi-turno (el dataset esta compuesto por conversaciones).
- Soporte de tool calling y function calling: no documentado especificamente para este adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: el proyecto incluye evaluacion de desalineacion agentica (`evaluation/agentic_misalignment`), lo que sugiere que se evalua en escenarios agenticos, aunque no se confirma una capacidad mejorada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en alineacion: reproducir los experimentos de las figuras 2, 3 y 15 del articulo "Teaching Qwen Why" para estudiar como el ajuste supervisado con datos sinteticos de un modelo profesor afecta al comportamiento del modelo.
- Evaluacion de desalineacion agentica: servir el adaptador con el script incluido y ejecutar la suite `agentic_misalignment` para medir comportamientos riesgosos en tareas con herramientas.
- Estudio de cadenas de adaptadores: analizar como la fusion secuencial de adaptadores LoRA (instrucciones y luego consejo dificil) modifica las representaciones y el comportamiento final.
- Generacion de datos sinteticos de consejo: usar el modelo ajustado para producir respuestas en dominios de asesoramiento dificil y compararlas con las del modelo profesor GPT-5.6 Terra.
- Reproducibilidad academica: validar resultados de replicacion sobre pesos abiertos con licencia Apache 2.0, sin dependencia de APIs propietarias en inferencia.
- Analisis de reparacion de terminadores: estudiar el efecto del parche de filas del terminador ChatML en la calidad de las respuestas y en la estabilidad del formato de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32.000 millones de parametros requiere aproximadamente 64 GB en FP16/BF16; en cuantizacion de 8 bits unos 32-35 GB, y en 4 bits unos 18-20 GB (estimaciones estandar para este tamano, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 para servir en BF16 con vLLM; multiples RTX 4090 (24 GB) para tensor parallelism; una sola RTX 4090 solo con cuantizacion agresiva.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, unicamente con cuantizacion de 4 bits y aceptando perdida de calidad.
- Opciones de despliegue: vLLM es el metodo documentado por el autor mediante `serve_model.sh`, que aplica el graft, fusiona los adaptadores y lanza el servidor. llama.cpp u Ollama requeririan convertir el modelo fusionado a GGUF, procedimiento no documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-32B) | 32.000 M (base) | no disponible | LoRA de alineacion | apache-2.0 | Hugging Face, 14 descargas |
| Qwen2.5-32B-Instruct | 32.000 M | 131.072 tokens (segun documentacion publica de Qwen) | Modelo completo instruido | apache-2.0 | Hugging Face, ampliamente usado |
| Adaptador `Qwen2.5-32B-instruct-mix` | 32.000 M (base) | no disponible | LoRA etapa previa | apache-2.0 | Hugging Face, mismo autor |

La comparacion con Qwen2.5-32B-Instruct se basa en datos publicos del modelo base; el contexto del adaptador no se especifica en la informacion proporcionada. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: debe servirse sobre Qwen2.5-32B con el graft aplicado y sobre el adaptador de la etapa anterior, en el orden indicado.
- El entrenamiento se realizo con solo 1.000 conversaciones sinteticas generadas por GPT-5.6 Terra, lo que limita la generalizacion y puede introducir sesgos del modelo profesor.
- Riesgo de alucinacion inherente al modelo base y no cuantificado en la informacion disponible.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- El uso comercial esta permitido por la licencia apache-2.0, pero el modelo esta pensado para investigacion y no se han publicado evaluaciones de seguridad en produccion.
- El dataset de entrenamiento y el codigo dependen de repositorios del mismo autor; la reproducibilidad exige acceso a ambos.
- Uso experimental con muy baja adopcion (14 descargas, 0 likes), sin senales de validacion por la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r1000-da-e1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador de la etapa previa: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Dataset de entrenamiento: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo del proyecto: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
