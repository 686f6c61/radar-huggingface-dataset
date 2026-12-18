# Tool-Deference/Qwen2.5-7B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre Qwen/Qwen2.5-7B-Instruct, publicado por el usuario Tool-Deference. Su proposito es servir como punto de partida controlado para estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (el fenomeno que el autor denomina "tool deference"). El modelo no es un asistente generalista pulido, sino un artefacto de investigacion reproducido con una receta determinista.

El checkpoint se entreno sobre 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con una unica epoca y una longitud maxima de secuencia de 4.096 tokens. La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer decoder-only con atencion por ventana deslizante y RoPE), con 7.615.616.512 parametros en pesos y un repositorio de 15,2 GB en safetensors.

Su relevancia actual es metodologica: proporciona una linea base reproducible (semilla 42, FSDP2, FlashAttention 2) para comparar variantes de ajuste fino orientadas a mitigar la obediencia ciega a resultados de herramientas erroneos, un problema critico en pipelines de agentes con function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo de Qwen2.5-7B-Instruct no disponible en la informacion |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 7,6 mil millones de parametros. El ajuste fino es de parametros completos en precision BF16, utilizando FlashAttention 2 como implementacion de atencion y FSDP2 con sharding completo sobre 2 GPUs, junto con activation checkpointing para reducir memoria de activaciones.

La receta de entrenamiento es determinista y esta documentada con detalle: 10.000 ejemplos, 1 epoca, 625 pasos de optimizador, longitud maxima de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulacion de gradientes de 8 pasos (batch efectivo de 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0.1 y semilla 42. El dataset de entrenamiento es Tool-Deference/dolci-tool-use-10k-clean, compuesto por trayectorias limpias de uso de herramientas muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El checkpoint se publica consolidado e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling, reforzado mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-turno con contexto de hasta 4.096 tokens en el regimen de entrenamiento.
- Capacidad de seguir instrucciones estructuradas propias de esquemas de herramientas (JSON de llamadas a funcion).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es unicamente de texto.

## Casos de uso

- Estudio academico de "tool deference": el modelo sirve como linea base para medir con que frecuencia un LLM acepta como cierta una respuesta de herramienta incorrecta, comparando su tasa de obediencia frente a variantes ajustadas con datos adversarios.
- Evaluacion de robustez en agentes: permite construir experimentos controlados donde se inyectan respuestas erroneas de herramientas (por ejemplo, resultados de busqueda o calculos manipulados) y se mide si el modelo detecta la inconsistencia.
- Investigacion de alineamiento y verificacion: al ser un SFT limpio y determinista, actua como control para aislar el efecto de datos especificos en la tendencia a cuestionar resultados externos.
- Generacion de trayectorias de function calling en entornos de simulacion: el modelo produce secuencias de llamada a herramienta y respuesta en formato chat, util para generar datos sinteticos de entrenamiento.
- Prototipado de pipelines de agentes con tool calling en entornos de investigacion, donde se requiere un checkpoint de 7B ligero y con comportamiento conocido.
- Reproduccion de experimentos: gracias a la semilla fija y a la receta publicada, el checkpoint permite replicar resultados de estudios sobre obediencia a herramientas en condiciones identicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 4,5-5,5 GB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto completo; RTX 3090/4090 con cuantizacion para contextos menores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible en los metadatos), vLLM, llama.cpp/Ollama tras conversion a GGUF (no publicado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SFT-Clean-Tool-Use | 7,6B | 4.096 tokens en entrenamiento | SFT limpio para estudio de tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible en la informacion | Instrucciones generales y tool calling | no disponible en la informacion | Hugging Face |
| Otras variantes de la coleccion Tool-Deference | no disponible | no disponible | Variantes de ajuste fino para analisis de errores en herramientas | no disponible | Hugging Face (coleccion Tool-Deference) |

El modelo se diferencia de Qwen2.5-7B-Instruct por el ajuste fino sobre trayectorias limpias de uso de herramientas, pero no se dispone de datos comparativos de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un asistente generalista; su comportamiento fuera del dominio de tool calling no esta caracterizado.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen2.5-7B-Instruct antes de cualquier despliegue productivo.
- El contexto de entrenamiento esta limitado a 4.096 tokens; no hay evidencia de buen comportamiento en ventanas mayores.
- El ajuste fino con solo 10.000 ejemplos y 1 epoca puede degradar capacidades generales del modelo base; no se han publicado evaluaciones que lo confirmen o descarten.
- Riesgo de alucinacion y de obediencia a herramientas incorrectas: precisamente el fenomeno que el modelo busca estudiar, por lo que no debe asumirse que detecte errores en respuestas de herramientas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El checkpoint se publica consolidado en BF16; no incluye versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-7B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
