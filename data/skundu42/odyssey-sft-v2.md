# skundu42/odyssey-sft-v2

## Resumen

Odyssey SFT v2 es un ajuste fino supervisado (SFT) del modelo `google/gemma-4-E4B-it` de Google, publicado por el usuario skundu42 en Hugging Face. Se trata de un checkpoint intermedio ("warm-start") entrenado específicamente para reforzar la resistencia a ataques de prompt injection, la preservación de tareas benignas y la gestión de rechazos en contextos de uso de herramientas. El modelo se enmarca en la competición White Circle Halo, en la pista `ft-gemma`, y sirve como base de arranque para un posterior entrenamiento con GRPO offline (modelo `skundu42/odyssey-gemma-v2`).

El modelo cuenta con aproximadamente 8.000 millones de parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de tamaño medio. Hereda la arquitectura y las capacidades del modelo base Gemma 4 E4B, del que no se dispone de documentación detallada en la información proporcionada. El repositorio ocupa 16 GB, lo que sugiere pesos en precisión de 16 bits.

Su relevancia actual radica en el creciente interés por la seguridad de los agentes basados en LLM: la defensa frente a prompt injection es un problema abierto y crítico para el despliegue de asistentes con acceso a herramientas. Este checkpoint representa un paso intermedio en un pipeline de alineamiento orientado específicamente a ese objetivo, aunque su publicación es de carácter experimental y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E4B-it; detalles no disponibles) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint instructivo `google/gemma-4-E4B-it`. No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensiones, mecanismos de atención o si incorpora componentes híbridos). Los pesos publicados suman 7.996.156.490 parámetros en formato safetensors, con un repositorio de 16 GB, lo que es consistente con pesos en bfloat16 o float16.

El entrenamiento se realizó sobre el dataset `skundu42/odyssey-training-data`, compuesto por trayectorias orientadas a tres objetivos: rechazo del uso de herramientas en situaciones no permitidas, preservación de tareas benignas y resistencia a prompt injection. Se trata de un SFT puro (sin RL en esta fase), concebido como warm-start para un entrenamiento posterior con GRPO offline configurado en `configs/odyssey/offline_grpo_v2_sft_mlp_kl02.yaml`, que da lugar al modelo `skundu42/odyssey-gemma-v2`. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO en este checkpoint.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Gemma 4 E4B instruct.
- Uso de herramientas (tool calling / function calling), con comportamiento ajustado para rechazar invocaciones no apropiadas.
- Resistencia a prompt injection: entrenado explícitamente para no seguir instrucciones maliciosas embebidas en contenido.
- Preservación de tareas benignas: el ajuste busca no degradar el desempeño en peticiones legítimas mientras se refuerza la seguridad.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Modo de razonamiento extendido, visión u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Defensa de agentes con acceso a herramientas: el modelo puede integrarse como capa de decisión que evalúa si una llamada a herramienta es legítima antes de ejecutarla, gracias a su entrenamiento específico en rechazo de tool use no autorizado.
- Filtrado de prompt injection en pipelines RAG: al procesar documentos recuperados que pueden contener instrucciones maliciosas, el modelo ha sido ajustado para ignorarlas y mantener la tarea original.
- Asistentes de atención al cliente con acciones sensibles: útil en escenarios donde el bot puede ejecutar reembolsos o cambios de cuenta y debe resistir intentos de manipulación por parte del usuario.
- Evaluación de robustez de otros modelos: puede emplearse como generador de trayectorias adversarias o como referencia de comportamiento seguro en pruebas de red teaming.
- Base para investigación en alineamiento: sirve como punto de partida documentado para experimentos de GRPO y otras técnicas de RL, tal como hace el propio autor con odyssey-gemma-v2.
- Prototipado de agentes multi-paso en entornos controlados: adecuado para experimentar con flujos de razonamiento y uso de herramientas donde la seguridad frente a inyección es un requisito, aunque no para producción sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 20-24 GB.
- Cuantización a 8 bits: en torno a 8-9 GB de VRAM; a 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para precisión completa; RTX 3090/4080 para cuantización a 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 a 16 bits con contexto moderado, y en GPUs de 12-16 GB con cuantización a 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Odyssey SFT v2 | ~8B | no disponible | Apache 2.0 | Ajuste SFT para defensa ante prompt injection sobre Gemma 4 E4B |
| google/gemma-4-E4B-it | no disponible | no disponible | Gemma license (no confirmada) | Modelo base instructivo de Google |
| skundu42/odyssey-gemma-v2 | no disponible | no disponible | Apache 2.0 (según repo) | Versión posterior entrenada con GRPO offline sobre este checkpoint |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no ha sido validado por la comunidad ni cuenta con evaluaciones independientes.
- Es un checkpoint intermedio (warm-start), no un modelo final; su comportamiento puede ser inestable o incompleto en comparación con odyssey-gemma-v2.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 E4B hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; el ajuste en seguridad no lo elimina.
- No se especifican los idiomas soportados; el comportamiento multilingüe puede degradarse respecto al modelo base tras el ajuste.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma, que puede imponer restricciones adicionales al uso comercial.
- No apto para producción sin una evaluación exhaustiva de robustez, especialmente porque su dominio de especialización (defensa ante prompt injection) requiere validación adversarial continua.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/odyssey-sft-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/skundu42/odyssey-training-data
- Modelo posterior (GRPO): https://huggingface.co/skundu42/odyssey-gemma-v2
