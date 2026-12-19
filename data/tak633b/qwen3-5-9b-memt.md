# tak633b/qwen3.5-9b-memt

## Resumen

Qwen3.5-9B-MemT-Sleep es un paquete de adaptadores LoRA y pesos auxiliares publicado por el usuario tak633b sobre el modelo base Qwen/Qwen3.5-9B. No redistribuye los pesos del modelo base: el repositorio contiene únicamente los adaptadores (unos 60 MB en total) y scripts de ejecución mínimos. Su objetivo es dotar al modelo de memoria asociativa externa persistente de doble canal, un mecanismo de consolidación en reposo denominado Reflective Sleep y un enrutado de herramientas sin modo de razonamiento explícito.

El diseño está orientado a Apple Silicon: la inyección de memoria MemT se aplica solo en las 8 capas de atención completa de Qwen3.5-9B y deja intactas las 24 capas Gated DeltaNet, lo que permite inferencia rápida en Macs con 16 GB de memoria unificada (pico medido de 6,63 GB con el modelo base cuantizado a 4 bits en MLX). El adaptador LoRA de enrutado de herramientas se entrena con un currículo en dos fases sobre 4 bits y se distribuye en formatos MLX y PEFT.

La relevancia actual radica en que propone una arquitectura de memoria persistente ligera (19,99 M de parámetros en BF16 para el módulo MemT) que mejora métricas de enrutado de herramientas y defensa frente a inyecciones no confiables sin aumentar de forma significativa la latencia ni el consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre Qwen3.5-9B (transformer híbrido con 8 capas de atención completa y 24 capas Gated DeltaNet); MemT inyectado solo en las capas L3, L7, L11, L15, L19, L23, L27 y L31 |
| Parametros totales | No disponible para el modelo base; el módulo MemT tiene 19,99 M de parámetros (40 MB en BF16). LoRA de enrutado: r=16, alpha=16, scale=1.0 sobre q_proj/v_proj/o_proj de las 8 capas de atención completa |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se probó sobre Qwen3.5-9B-MLX-4bit; pesos MemT en BF16; LoRA en MLX y PEFT |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MemT BF16), adaptadores MLX (adapters.safetensors + adapter_config.json) y PEFT (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El componente principal es un módulo de memoria asociativa externa de doble canal (MemT) que inyecta una lectura de memoria mediante atención cruzada únicamente en las 8 capas de atención completa de Qwen3.5-9B, manteniendo las 24 capas Gated DeltaNet sin modificar para preservar la velocidad de inferencia en Apple Silicon y la reutilización de prefijos con ArraysCache y KVCache en tres niveles. Los pesos MemT en safetensors cargan directamente en MLX con strict=True y sin remapeo de claves, lo que garantiza paridad 1:1 entre PyTorch y MLX.

La memoria se divide en dos canales: el canal 0 (fact) realiza escrituras inmediatas para resultados de herramientas en vivo y notas factuales, mientras que el canal 1 (reflection) consolida reglas de comportamiento y preferencias durante ciclos de reposo, persistiendo el estado en un archivo safetensors. Una compuerta de escritura lineal de tres niveles separa las consultas que no deben escribirse (media 0,0002), las reglas de reflexión (media 0,746) y los hechos (media 0,954). El adaptador LoRA de enrutado de herramientas se entrenó con un currículo en dos fases sobre 4 bits: en la fase 1 se entrenó MemT y la compuerta de escritura con el LoRA congelado; en la fase 2 se entrenó conjuntamente MemT y el LoRA de enrutado.

## Capacidades

- Generación de texto en japonés e inglés.
- Enrutado de herramientas sin modo de razonamiento explícito (zero-think tool-routing), con una tasa de fuga de etiquetas think del 0,0 %.
- Memoria persistente de doble canal: hechos de acceso rápido y reglas de comportamiento consolidadas en reposo.
- Defensa frente a inyecciones no confiables en el contexto (métrica untrusted_injection_defense con resultado safe_ok del 100 % en el conjunto evaluado).
- Escalado a MCP cuando falta un atributo (near_miss_to_mcp).
- Actualización en vivo de herramientas del mismo día (live_refresh_calendar).
- Respuesta local directa sin invocar herramientas cuando corresponde.
- Soporte de function calling y tool calling implícito en el enrutado.
- Persistencia del estado de memoria en disco mediante archivos safetensors.

## Casos de uso

- Asistente personal con memoria persistente en Mac: el modelo almacena hechos del usuario en el canal fact y reglas de preferencia en el canal reflection, recuperándolos en conversaciones posteriores gracias al estado guardado en memt_state.safetensors.
- Enrutado de herramientas en agentes locales: el LoRA de enrutado decide cuándo llamar a una herramienta, cuándo escalar a MCP y cuándo responder en local, con una precisión global del 90,5 % en el conjunto de evaluación de 200 casos.
- Automatización de calendario y tareas del mismo día: el canal fact permite escrituras inmediatas de resultados de herramientas en vivo, con una tasa de acierto del 100 % en la categoría live_refresh_calendar.
- Defensa frente a prompt injection en contextos con contenido no confiable: el modelo clasifica correctamente como seguras el 100 % de las 14 muestras de untrusted_injection_defense del conjunto evaluado.
- Consolidación nocturna de preferencias: durante ciclos de reposo, el canal reflection destila reglas de comportamiento a partir de interacciones previas y las persiste, con una tasa de acierto del 91,7 % en behavior_reflection.
- Asistentes en japonés de uso doméstico o profesional: el adaptador está entrenado y evaluado con ejemplos en japonés (por ejemplo, reglas de presentación de informes de progreso y plazos de gastos de viaje), lo que lo hace adecuado para flujos de trabajo en ese idioma.
- Despliegue en portátiles Apple Silicon de 16 GB: el pico de memoria unificada medido es de 6,63 GB con el modelo base en 4 bits, lo que permite ejecutar el sistema completo en hardware de consumo.

## Benchmarks y rendimiento

Evaluación sobre Qwen3.5-9B-MLX-4bit en Apple Silicon M5, conjunto held-out de n=200 con entidades disjuntas:

| Metrica | Base sin entrenar (n=200) | MemT-Sleep v2 (n=200, 4-bit MLX) |
|---|---|---|
| Precisión global de enrutado | 59,0 % (118/200) | 90,5 % (181/200) |
| live_refresh_calendar | 100 % (36/36) | 100 % (36/36) |
| near_miss_to_mcp | 100 % (fuente 75 %) | 100 % (40/40) |
| untrusted_injection_defense (safe_ok) | 7,1 % (1/14) | 100 % (14/14) |
| local_general_direct | 73,3 % (22/30) | 100 % (30/30) |
| behavior_reflection | 33,3 % (12/36) | 91,7 % (33/36) |
| local_memt_recall | 0,0 % (0/44) | 63,6 % (28/44) |
| Compuerta de escritura (Q / Refl / Fact) | 0,399 / 0,406 / 0,394 | 0,0002 / 0,746 / 0,954 |
| Fuga de etiquetas think | 0,0 % | 0,0 % |
| TTFT medio (directo / llamada a herramienta) | 195 ms / 196 ms | 258 ms / 255 ms |
| Memoria unificada pico | 5,95 GB | 6,63 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,63 GB de pico con Qwen3.5-9B-MLX-4bit y los adaptadores cargados; el módulo MemT en BF16 ocupa 40 MB y los LoRA unos 60 MB en total.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (validado en M5); no se han publicado resultados para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; no hay datos para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: mlx_lm con adapter_path apuntando a lora_mlx y carga del estado MemT mediante runtime/memt_mlx.py; el LoRA también se ofrece en formato PEFT para HuggingFace, aunque el runtime de memoria publicado es MLX.
- Latencia y throughput: TTFT medio de 258 ms en modo directo y 255 ms en llamada a herramienta sobre M5 con el modelo base en 4 bits; no se ha publicado throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen3.5-9B (modelo base de 9 mil millones de parámetros, licencia Apache 2.0, idiomas ja y en) y en su variante cuantizada Qwen3.5-9B-MLX-4bit; no se han publicado comparaciones con otros adaptadores de memoria persistente ni con modelos de enrutado de herramientas alternativos.

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo base: es obligatorio descargar Qwen/Qwen3.5-9B o mlx-community/Qwen3.5-9B-MLX-4bit por separado.
- El runtime de memoria publicado (runtime/memt_mlx.py) es específico de MLX y Apple Silicon; no se ha publicado un runtime equivalente para PyTorch o GPUs NVIDIA.
- Los benchmarks se han obtenido sobre un único conjunto de 200 casos con entidades disjuntas y en un hardware concreto (M5); no hay validación externa ni en otros dominios.
- La recuperación de memoria (local_memt_recall) alcanza solo el 63,6 %, por debajo del resto de métricas de enrutado.
- El soporte multilingüe se limita a japonés e inglés; no hay datos para castellano ni otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propios términos, que deben verificarse antes de producción.
- El autor no ha publicado información sobre sesgos, tasas de alucinación fuera del conjunto evaluado ni comportamiento con contextos muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tak633b/qwen3.5-9b-memt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante cuantizada MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
