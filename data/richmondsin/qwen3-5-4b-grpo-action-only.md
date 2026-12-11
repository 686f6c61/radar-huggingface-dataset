# richmondsin/Qwen3.5-4B-GRPO-Action-Only

## Resumen

Qwen3.5-4B-GRPO-Action-Only es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B publicado por el usuario richmondsin en Hugging Face. Se trata de un merge completo de un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base, orientado específicamente a la generación de "acciones" en el contexto de tareas agénticas o de interacción con herramientas. El resultado se distribuye como modelo completo en formato safetensors, no como adaptador separado.

El modelo conserva la arquitectura del Qwen3.5-4B original, con 4.659.865.088 parámetros totales y pipeline image-text-to-text, lo que indica que mantiene las capacidades multimodales de visión y texto del modelo base. El ajuste con GRPO sugiere un entrenamiento por refuerzo orientado a mejorar la calidad de las respuestas en tareas donde se requiere emitir acciones estructuradas, aunque la model card no detalla el dataset ni la recompensa utilizada.

La relevancia de esta ficha es limitada: se trata de un modelo comunitario con escasa documentación, 92 descargas y 2 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia para quienes exploran técnicas de RL aplicadas a modelos pequeños multimodales, pero no dispone de benchmarks publicados ni de información suficiente para recomendarlo en producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 tras el merge) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre él se aplicó un adaptador LoRA con r=16, lora_alpha=32 y 200 módulos LoRA, entrenado mediante GRPO, un algoritmo de optimización por política relativa a grupos que se emplea habitualmente para ajustar modelos con señales de recompensa sin necesidad de un modelo crítico separado. El adaptador se fusionó en el modelo base aplicando la regla W <- W + (lora_alpha / r) * B @ A, con escala 2, calculada en fp32 y almacenada en bf16.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, la función de recompensa ni si hubo etapas adicionales de SFT o DPO. El sufijo "Action-Only" sugiere que el entrenamiento se centró en la generación de acciones (posiblemente llamadas a herramientas o comandos estructurados) en detrimento de otro tipo de respuestas, pero no se aporta evidencia documental al respecto. Tampoco se detalla si el adaptador afectó a las capas del encoder visual o solo al decoder de lenguaje.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidad de responder a entradas visuales.
- Generación de acciones estructuradas, presumiblemente orientada a tool calling o function calling, aunque no se documenta el formato exacto.
- Razonamiento multi-paso en el contexto de tareas agénticas, según la orientación del entrenamiento GRPO.
- Capacidades multilingües: no disponibles de forma explícita; se heredan las del modelo base, sin confirmación en la model card.
- Modo thinking: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Integración en pipelines de agentes que requieren emitir acciones estructuradas (llamadas a APIs, comandos de sistema) a partir de instrucciones en lenguaje natural, aprovechando el ajuste GRPO orientado a acción.
- Automatización de tareas sobre interfaces gráficas o documentos escaneados, combinando la entrada de imagen con la generación de acciones concretas.
- Prototipado de asistentes que deben decidir entre responder en texto o invocar una herramienta, en entornos de desarrollo con recursos limitados (4B parámetros).
- Evaluación comparativa de técnicas de RL (GRPO) frente a SFT en modelos multimodales pequeños, como caso de estudio reproducible a partir del adaptador y la regla de merge documentados.
- Generación de comandos o consultas estructuradas en dominios acotados (por ejemplo, consultas a bases de datos o configuraciones) donde se prefiera una salida accionable frente a texto libre.
- Base para nuevos ajustes finos en investigación: al ser un modelo completo fusionado, puede servir como punto de partida para experimentos posteriores de RL o SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 5 GB de pesos; a 4 bits: en torno a 2,5-3 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 con contexto limitado; en 8 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir el modelo completo; llama.cpp u Ollama requerirían conversión a GGUF, no disponible oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richmondsin/Qwen3.5-4B-GRPO-Action-Only | 4,66 B | no disponible | Sí | no disponible | Hugging Face, 92 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | Sí | la del modelo base (consultar) | Hugging Face, oficial |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este ajuste y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base Qwen3.5-4B.
- Sin benchmarks ni evaluación publicada: el rendimiento real del ajuste GRPO frente al modelo base es desconocido.
- El sufijo "Action-Only" sugiere un sesgo hacia respuestas accionables, lo que podría degradar la calidad en conversación libre o explicaciones extensas; no está documentado.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o con entradas visuales ambiguas.
- Idiomas soportados no especificados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificación.
- Modelo comunitario con muy baja adopción (92 descargas, 2 likes): sin garantías de mantenimiento, soporte ni corrección de errores.
- El proceso de merge en bf16 puede introducir pequeñas diferencias numéricas respecto al adaptador original; el autor documenta el hash del adaptador, lo que permite reproducibilidad parcial.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-GRPO-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
