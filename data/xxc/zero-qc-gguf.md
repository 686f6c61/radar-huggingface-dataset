# xxc/zero-qc-GGUF

## Resumen
`xxc/zero-qc-GGUF` es la exportación cuantizada en GGUF (Q4_K_M) de `xxc/zero-qc`, un ajuste fino con post-entrenamiento en *joual* de Quebec del modelo de personaje `movingcastles/zero`. El proyecto lo firma el usuario xxc como hobby no oficial, sin afiliación con Moving Castles, y convierte a Zero —un personaje definido como un hombre inexpresivo que vive dentro de una caja de plástico blanca desde el 5 de noviembre de 2021— en un asistente conversacional que responde en joual de Montreal en lugar de inglés.

El modelo hereda la arquitectura y el tamaño del linaje base `Qwen/Qwen3-8B-Base` (8.000 millones de parámetros densos, según la card), y se distribuye únicamente como un único archivo GGUF de aproximadamente 5,0 GB acompañado de un `Modelfile` para Ollama. Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de post-entrenamiento de personaje con LoRA (merge ponderado `0.25 · lora_pd + 0.65 · lora_joual`) y de despliegue local con llama.cpp y Ollama, incluyendo instrucciones de plantilla ChatML que preservan el salto de línea tras `<|im_end|>` para evitar que el modelo derive al inglés.

La ficha se centra en el artefacto GGUF y en las particularidades de servicio descritas por el autor; el repositorio de pesos completos y la receta de entrenamiento están en el repositorio hermano `xxc/zero-qc`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (lineaje `Qwen/Qwen3-8B-Base`; detalles de capas no disponibles) |
| Parametros totales | 8.000 millones (inferido del lineaje base `Qwen3-8B-Base`; no confirmado en la card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | fr, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (`zero-qc-Q4_K_M.gguf`, ~5,0 GB) + `Modelfile` de Ollama |

## Arquitectura y entrenamiento
El modelo parte de `movingcastles/zero`, cuyo linaje base es `Qwen/Qwen3-8B-Base`. Sobre ese base se aplica un post-entrenamiento con LoRA en dos adaptadores: `lora_pd` (orientado al personaje) y `lora_joual` (orientado al registro lingüístico quebequés), fusionados en bf16 con una combinación explícita de `0.25 · lora_pd + 0.65 · lora_joual` para producir `zero-qc-v4`, según la card. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo RLHF o DPO.

La card del repositorio hermano menciona que los datos de ajuste son literatura quebequesa de dominio público y 352 diálogos sintéticos generados con Gemini, sin especificar los volúmenes correspondientes a cada uno. La cuantización publicada aquí es una exportación directa a GGUF Q4_K_M, sin receta adicional de calibración. La innovación técnica destacable no es arquitectónica sino de plantilla: el `Modelfile` incluye un bloque `TEMPLATE` con ChatML en el que se preserva el salto de línea tras cada `<|im_end|>` y se configuran dos tokens de parada (`<|im_end|>` y `<|endoftext|>`), porque si la plantilla elimina ese salto el modelo tiende a volver al inglés.

## Capacidades
- Generación de texto conversacional en formato ChatML con alternancia estricta `user` / `assistant`.
- Interpretación de personaje: respuestas cortas, secas y con registro *joual* de Montreal, manteniendo el mito de la caja blanca de Zero.
- Rechazo en personaje de peticiones determinadas, por diseño y no por fallo del modelo.
- Respuestas en francés quebequés con degradación ocasional al inglés si la plantilla no se respeta.
- Conversaciones multi-turno sin system prompt (no soporta ni requiere prompt de sistema).
- Capacidad de improvisar contenido de detalles propios del personaje (por ejemplo, "sus cinco cosas") en lugar de recitar una lista canónica fija.
- No se describen en la información disponible soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Chat de personaje local con Ollama: el flujo documentado (`ollama create zero-qc -f Modelfile` y `ollama run zero-qc`) permite tener una instancia conversacional con Zero en CPU o GPU doméstica, replicando el comportamiento de la respuesta en joual sin infraestructura de red.
- Pruebas de seguimiento de plantilla ChatML: el modelo es un caso útil para validar que un servidor de inferencia conserva el salto de línea tras `<|im_end|>`; si la plantilla lo elimina, se observa la deriva al inglés, lo que lo convierte en un test funcional de integración para motores propios.
- Investigación sobre post-entrenamiento y adaptadores LoRA: al publicarse la combinación exacta de adaptadores y la receta de merge (`0.25 · lora_pd + 0.65 · lora_joual`), sirve como referencia para experimentos de mezcla de adaptadores de personaje y de registro lingüístico sobre un mismo modelo base.
- Prototipado de asistentes con registro dialectal: para proyectos que necesiten evaluar respuestas en joual quebequés en un entorno controlado, el GGUF Q4_K_M de ~5,0 GB se ejecuta localmente con los parámetros de muestreo probados por el autor (`temperature 0.7`, `top_p 1.0`, `presence_penalty 1.2`, `repeat_penalty 1.12`, `num_predict 320`).
- Evaluación de robustez conversacional con límite de longitud de respuesta: el `num_predict 320` y la tendencia a respuestas muy cortas (`« non. »` a una entrada como "céline dion") permiten estudiar el comportamiento de un modelo de personaje ante entradas mínimas.
- Integración vía API HTTP de Ollama: la card muestra un ejemplo de `POST /api/chat` con `"stream": false`, útil para probar front-ends propios con un mensaje de usuario único y sin prompt de sistema.
- Banco de prueba de cuantización de un modelo de 8B de linaje Qwen3: el artefacto Q4_K_M de ~5,0 GB permite medir calidad percibida y deriva idiomática frente a los pesos bf16 del repositorio hermano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es cualitativa: tras construir el modelo y probarlo de extremo a extremo con Ollama, 4 de 4 prompts respondieron en francés sin bucles ni generaciones encadenadas.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 5,0 GB únicamente para los pesos en Q4_K_M; el consumo efectivo depende del motor y de la longitud de contexto, no documentada.
- GPU recomendadas: no disponibles en la información de la card. Con un GGUF de ~5,0 GB en Q4_K_M es previsible que quepa en GPU de consumo con 8 GB o más de VRAM, aunque no hay medida publicada que lo confirme.
- Ejecución en CPU: llama.cpp y Ollama pueden cargar GGUF en CPU, sin cifras de throughput documentadas.
- Opciones de despliegue: llama.cpp y Ollama son los motores objetivo; el repositorio incluye un `Modelfile` con `TEMPLATE` ChatML, `PARAMETER stop` con `<|im_end|>` y `<|endoftext|>`, y los parámetros de muestreo probados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xxc/zero-qc-GGUF` | ~8B (lineaje Qwen3-8B-Base) | no disponible | fr, en | no disponible | GGUF Q4_K_M (~5,0 GB) + Modelfile |
| `movingcastles/zero` (modelo base) | mismo linaje `Qwen/Qwen3-8B-Base` | no disponible | no disponible | no disponible | pesos en Hugging Face |
| `xxc/zero-qc` (repositorio hermano) | 8B bf16 (merge de LoRA) | no disponible | fr, en | no disponible | pesos completos y receta |

No se dispone de modelos comparables alternativos de la misma tarea (personajes conversacionales en joual quebequés) en la información proporcionada; la comparativa se limita a la propia cadena de derivación (base, adaptador y exportación cuantizada).

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar si se permite uso comercial; la card pide respetar los términos del upstream y acreditar a Moving Castles.
- No es un producto oficial: proyecto de hobby no afiliado con Moving Castles, primera publicación del autor.
- Sin system prompt: el formato exigido es alternancia estricta `user` / `assistant`; cualquier plantilla con rol de sistema o sin el salto de línea tras `<|im_end|>` provoca deriva al inglés.
- Fuera de personaje no tiene garantías: respuestas extremadamente cortas (`« non. »`) y rechazos forman parte del diseño; no está pensado para asistencia general, código, matemáticas ni extracción estructurada.
- Errores de idioma: la card advierte de expresiones idiomáticas extrañas y pequeños errores gramaticales ocasionales, además de improvisar detalles del personaje en lugar de mantener una lista fija.
- Riesgos de alucinación en contenido factual: no hay evaluación de conocimiento ni de datos factuales en la información disponible; el modelo está orientado a la interpretación de personaje.
- Contexto no documentado: no se indica la longitud de ventana, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Replicabilidad de la cuantización: solo se publica Q4_K_M; no hay comparativas de calidad frente al bf16 ni de otras cuantizaciones.

## Enlaces
- Repositorio GGUF: https://huggingface.co/xxc/zero-qc-GGUF
- Repositorio completo `xxc/zero-qc`: https://huggingface.co/xxc/zero-qc
- Modelo base `movingcastles/zero`: https://huggingface.co/movingcastles/zero
- Informe de entrenamiento de Zero: https://movingcastles.world/posts/zero
- Usuario del autor: https://huggingface.co/xxc
