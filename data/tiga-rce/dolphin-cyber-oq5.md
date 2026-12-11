# TiGa-RCE/dolphin-cyber-oQ5

## Resumen

dolphin-cyber-oQ5 es una cuantizacion mixta de precision del modelo dolphin-cyber, un LLM de aproximadamente 8.030 millones de parametros (8B) publicado por el usuario TiGa-RCE en Hugging Face. El artefacto no es un modelo entrenado desde cero, sino un checkpoint cuantizado con la herramienta oQ de oMLX (version v0.8.6rc1), orientada al ecosistema Apple MLX. El modelo base, por el nombre, se asocia a la familia Dolphin, conocida por ser ajustes fine-tuning sin censura sobre modelos abiertos (tipicamente Llama), aunque la model card no confirma explicitamente el modelo de partida.

El interes tecnico del artefacto reside en su esquema de cuantizacion mixta: combina capas en 5 bits (80,2 % de los pesos), 6 bits (19,7 %), 8 bits (0,1 %) y una fraccion residual en BF16 (0,003 %), logrando un promedio efectivo de 5,700 bits por peso. El checkpoint ocupa 5,329 GiB (5,722 GB) en disco, lo que permite ejecutar un modelo de 8B en equipos con memoria unificada moderada, como un Mac con 16 GB de RAM.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia, idiomas ni pipeline, y la model card se limita a documentar el proceso de cuantizacion. Es, por tanto, un artefacto de distribucion para usuarios de MLX mas que un modelo con documentacion de capacidades propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun el tag `llama`; detalles del modelo base no disponibles) |
| Parametros totales | 8.030.277.632 (8,030B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64 (80,227 %), affine 6-bit grupo 64 (19,665 %), affine 8-bit grupo 64 (0,104 %), BF16 (0,003 %); promedio 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantizacion MLX); libreria `mlx` |

## Arquitectura y entrenamiento

El checkpoint no aporta informacion sobre el entrenamiento del modelo base: no se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o ajuste instruct. El tag `llama` sugiere una arquitectura transformer decoder-only de la familia Llama, y el nombre "dolphin-cyber" apunta a un fine-tuning de la familia Dolphin (historicamente ajustes sin censura sobre Llama), pero ninguno de estos extremos se confirma en la model card.

La innovacion documentada es exclusivamente la cuantizacion. oQ aplica precision mixta por tensor: la mayoria de los pesos se almacenan en affine 5-bit con grupo de 64, un subconjunto (1,579B de pesos, 19,665 %) se conserva en 6 bits y una fraccion minima (8M de pesos) en 8 bits, con un residuo en BF16. Este reparto busca preservar la calidad en las capas mas sensibles manteniendo el tamano total bajo. La model card indica que el checkpoint fue re-cuantizado con oMLX v0.8.6rc1 el 2026-12-10 y recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto autoregresiva, propia de un LLM de 8B; el alcance concreto depende del modelo base, no documentado.
- Razonamiento y codigo: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon mediante MLX, con pesos ya cuantizados listos para cargar.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 5,329 GiB permite cargar un modelo de 8B en equipos Apple Silicon de 16 GB o mas mediante MLX, sin necesidad de GPU dedicada.
- Prototipado rapido en portatiles: al estar pre-cuantizado, se evita el paso de conversion y se reduce el tiempo hasta la primera inferencia en flujos de experimentacion.
- Evaluacion de esquemas de cuantizacion mixta: util para investigadores que quieran medir el impacto de 5,7 bits/peso frente a cuantizaciones uniformes de 4 u 8 bits sobre el mismo modelo base.
- Despliegue de bajo consumo en edge: un modelo de 8B en ~5,3 GiB es viable en dispositivos con 8-16 GB de RAM unificada para tareas de generacion de texto offline.
- Base para fine-tuning con LoRA en MLX: el checkpoint cuantizado puede servir como punto de partida para adaptaciones ligeras en hardware Apple.
- Pruebas de robustez y seguridad: al tratarse presumiblemente de un modelo de la familia Dolphin (sin censura), puede emplearse en evaluaciones de red-teaming, siempre con las cautelas de licencia indicadas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,3 GiB solo para pesos; con overhead de contexto y KV cache, entre 6 y 10 GB segun longitud de contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 16 GB o superior, dado que el formato es MLX. No es directamente compatible con CUDA sin conversion.
- GPU consumer: cabe en Mac con 16 GB de RAM unificada; en el ecosistema NVIDIA requeriria conversion a otro formato (por ejemplo GGUF) y una GPU con al menos 8 GB de VRAM para 5-6 bits.
- Opciones de despliegue: `mlx-lm` y el runtime de oMLX para el formato nativo; para otros entornos seria necesaria una conversion previa (no incluida en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphin-cyber-oQ5 (este) | 8,030B | no disponible | Mixta 5,7 bits (MLX) | no disponible | Hugging Face, 0 descargas |
| Modelo base dolphin-cyber (BF16) | presumiblemente 8B | no disponible | BF16 | no disponible | no verificado en la informacion |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun documentacion publica del modelo) | Multiples (GGUF, MLX, etc.) | Llama 3.1 Community License | Amplia |
| Mistral 7B Instruct | 7,24B | 32K (segun documentacion publica) | Multiples | Apache 2.0 | Amplia |

La comparativa con Llama 3.1 8B y Mistral 7B se ofrece solo como referencia de categoria (LLM densos de 7-8B); los datos de contexto y licencia de esos modelos provienen de su documentacion publica y no de este repositorio. Para el modelo base dolphin-cyber no se dispone de ficha verificada en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial permitido sin verificar la licencia del modelo base dolphin-cyber y de su modelo de partida.
- No se documentan idiomas soportados ni pipeline; el comportamiento multilingue es desconocido.
- No hay benchmarks ni evaluaciones de calidad publicadas para este checkpoint; la cuantizacion a 5,7 bits puede degradar el rendimiento respecto al modelo en BF16, especialmente en tareas de razonamiento y codigo.
- Al proceder presumiblemente de la familia Dolphin (ajustes sin censura), existe riesgo elevado de generar contenido toxico, sesgado o inseguro; requiere filtros y evaluacion propios antes de cualquier uso en produccion.
- Riesgo de alucinacion inherente a un LLM de 8B, agravado por la falta de documentacion sobre el ajuste instruct.
- El formato es exclusivo de MLX: no se puede cargar directamente en vLLM, TGI o llama.cpp sin conversion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni garantias de mantenimiento.
- La model card advierte de que versiones anteriores del checkpoint fueron re-cuantizadas; conviene verificar la fecha de descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ5
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
