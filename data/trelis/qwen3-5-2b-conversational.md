# Trelis/Qwen3.5-2B-conversational

## Resumen

Qwen3.5-2B-conversational es un ajuste fino conversacional del modelo Qwen/Qwen3.5-2B, publicado por Trelis bajo licencia Apache 2.0. El modelo está diseñado específicamente para interpretar el papel de interlocutor en conversaciones de práctica: simula a un cliente, paciente o comprador ficticio que responde turno a turno con lenguaje natural, de modo que un profesional en formación (comercial, clínico, agente de soporte) pueda entrenar sus habilidades de entrevista y toma de decisiones.

El repositorio distribuye pesos BF16 fusionados (3,79 GB) junto con tres cuantizaciones GGUF (Q8_0, Q6_K y Q4_K_M) pensadas para inferencia local con llama.cpp, Ollama o LM Studio. Con 1.881.825.088 parámetros, el modelo cabe en hardware de consumo y en dispositivos de borde, lo que lo hace adecuado para asistentes de voz conversacionales on-device con soporte de tool calling.

La relevancia actual radica en que demuestra que un modelo de 2B parámetros, con el ajuste adecuado y una configuración de decodificación específica, puede alcanzar un 89,61 % de precisión en tool calling y un 90,6 % de llamadas completas correctas en un conjunto de evaluación de conversaciones telefónicas simuladas, compitiendo con referencias de 31B en tareas acotadas de diálogo estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (tag `qwen3_5_text`). Trelis publica pesos BF16 fusionados (standalone merged weights) derivados del modelo base, lo que simplifica el despliegue con transformers, vLLM o conversión a MLX sin necesidad de cargar adaptadores por separado.

El ajuste se orienta a un caso de uso muy concreto: el modelo actúa como el interlocutor que llama o recibe una llamada, respondiendo a partir de una ficha de hechos (caller card) y de instrucciones de estilo, con capacidad de invocar herramientas como `end_call` para cerrar la conversación. Se recomienda servir el modelo con parámetros de muestreo no-thinking de Qwen3.5 y con el modo thinking desactivado (`enable_thinking=False`), usando temperatura 0,7, top_p 0,8, top_k 20 y presence_penalty 1,5 para evitar bucles de repetición. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con estilo hablado natural.
- Interpretación de roles: simulación de cliente, paciente o comprador a partir de una ficha de hechos y reglas de estilo.
- Tool calling / function calling, con esquema de herramientas definido por el usuario (por ejemplo, `end_call` con argumento de despedida).
- Apertura de conversación controlada: el modelo puede generar el primer turno según instrucciones.
- Razonamiento multi-paso dentro de un diálogo estructurado, manteniendo coherencia de hechos entre turnos.
- Capacidad multilingüe: no disponible (no se especifican idiomas en la model card).
- Modo thinking: soportado por la familia Qwen3.5, pero la model card recomienda desactivarlo (`enable_thinking=False`) para este ajuste.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Formación de comerciales: el modelo interpreta a un comprador ficticio con necesidades definidas en una ficha; el comercial practica la entrevista de descubrimiento y el modelo responde turno a turno con lenguaje natural, cerrando la llamada mediante `end_call`.
- Simulación clínica de toma de historia: un clínico en formación entrevista a un paciente ficticio descrito en una ficha revisada por un especialista; el modelo mantiene coherencia de síntomas y antecedentes a lo largo de la conversación.
- Asistente de voz conversacional on-device: con la cuantización Q4_K_M (1,29 GB) o Q6_K (1,56 GB), el modelo cabe en dispositivos de borde y puede ejecutarse con llama.cpp u Ollama para asistentes locales con tool calling.
- Evaluación de agentes de soporte: el modelo actúa como cliente con personas configurables (colaborador, grosero, equivocado, interrumpiendo) para probar la robustez de un agente de atención al cliente antes de desplegarlo.
- Generación de datos sintéticos de diálogo: al controlar la ficha del interlocutor y el estilo, se pueden producir transcripciones etiquetadas para entrenar o evaluar otros modelos conversacionales.
- Prácticas de negociación y ventas: el modelo simula objeciones y respuestas realistas, permitiendo sesiones repetibles con distintos perfiles de interlocutor.
- Integración en pipelines de CI/CD para pruebas de regresión conversacional: el modelo sirve como interlocutor determinista (con temperatura baja) para validar que un agente no entra en bucles ni pierde hechos clave.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron en dos suites: un conjunto de 32 escenarios telefónicos retenidos (64 llamadas completas, hasta 20 turnos cada una) contra un agente de soporte Gemma 4 31B con cuatro personas, y una suite de replay de tool calling con 789 intentos (263 casos multi-turno x 3 semillas). La evaluación fue ciega y aleatorizada con gemini-3.8-flash como juez. También se reporta perplejidad en un conjunto de validación telefónica hablada de 600 turnos.

| Modelo / precisión | Tool acc /789 (malformadas) | Aperturas /32 | Rol /64 | Hechos /64 | Objetivo /64 | Entrega /64 | Llamada completa /64 | Desbordes / bucles | Palabras medias/turno |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it (referencia 31B) | 95,18 % (1) | 32/32 | 64 | 63 | 64 | 64 | 63/64 | 0 / 0 | 21,0 |
| Trelis/gemma-4-31B-it-conversational (31B ref) | 93,16 % (2) | 27/32 | 64 | 64 | 61 | 63 | 61/64 | 0 / 3 | 14,0 |
| Trelis/gemma-4-E4B-it-conversational (E4B BF16) | 91,63 % (0) | 32/32 | 64 | 64 | 63 | 64 | 63/64 | 0 / 0 | 17,0 |
| Este release (BF16, vLLM) | 89,61 % (1) | 32/32 | 64 | 59 | 63 | 64 | 58/64 | 0 / 0 | 16,0 |
| Este release (Q8_0 GGUF, llama.cpp) | 89,73 % (0) | 29/32 | 64 | 55 | 64 | 64 | 55/64 | 0 / 0 | 31,5 |
| Este release (Q4_K_M GGUF, llama.cpp) | 88,34 % (1) | 28/32 | 64 | 49 | 62 | 63 | 48/64 | 0 / 0 | 29,0 |

Perplejidad en el conjunto de validación telefónica hablada (600 turnos): el Qwen/Qwen3.5-2B base obtiene 22,80 (81,62 % de tool accuracy con 11 llamadas malformadas), mientras que este release obtiene 14,78 (89,61 % de tool accuracy con 1 llamada malformada).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB de pesos, más overhead de contexto y activaciones (del orden de 5-6 GB en total).
- VRAM estimada en Q8_0: ~2,0 GB de pesos; en Q6_K: ~1,6 GB; en Q4_K_M: ~1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090); para cuantizaciones GGUF basta con 2-4 GB, por lo que cabe en GPUs de consumo modestas y en dispositivos de borde.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones GGUF; en BF16 también en GPUs de 8 GB o más.
- Opciones de despliegue: vLLM, transformers, llama.cpp, Ollama y LM Studio (estos tres últimos con los GGUF); conversión a MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool acc | Llamada completa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-conversational (BF16) | ~1,88B | no disponible | 89,61 % | 58/64 | Apache 2.0 | Hugging Face (Trelis) |
| Qwen/Qwen3.5-2B (base) | ~1,88B | no disponible | 81,62 % | no disponible | Apache 2.0 | Hugging Face |
| Trelis/gemma-4-E4B-it-conversational | no disponible | no disponible | 91,63 % | 63/64 | no disponible | Hugging Face (Trelis) |
| google/gemma-4-31B-it | ~31B | no disponible | 95,18 % | 63/64 | no disponible | Hugging Face |

El modelo se sitúa por debajo de las referencias de 31B y de la variante E4B en precisión absoluta, pero con un tamaño de 1,88B parámetros que permite ejecución local en hardware muy limitado. Frente al Qwen3.5-2B base, el ajuste mejora la precisión de tool calling en unos 8 puntos porcentuales y reduce drásticamente las llamadas malformadas (de 11 a 1).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre Qwen3.5-2B, hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo debe ceñirse a la ficha de hechos del interlocutor; sin instrucciones claras puede inventar datos del personaje. La model card recomienda usar presence_penalty 1,5 para evitar bucles de repetición.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; la evaluación se realizó en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- Caveats para producción: es imprescindible desactivar el modo thinking (`enable_thinking=False`) y usar los parámetros de muestreo recomendados; en Q8_0 y Q4_K_M el número medio de palabras por turno aumenta (31,5 y 29,0 frente a 16,0 en BF16), lo que puede afectar la naturalidad de la conversación.
- El modelo está especializado en un rol concreto (interlocutor en diálogos de práctica); su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/Qwen3.5-2B-conversational
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- API Conversational Gemma de Trelis: https://trelis.com/api/conversational-gemma/
- Consola de Trelis: https://console.trelis.com
- Archivo de configuración del interlocutor: https://huggingface.co/Trelis/Qwen3.5-2B-conversational/blob/main/caller.json
