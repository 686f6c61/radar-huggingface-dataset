# ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT

## Resumen

`ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT` es una variante "abliterated" (con las direcciones de rechazo eliminadas) del modelo `google/gemma-4-26B-A4B-it`, empaquetada en formato LiteRT-LM (`.litertlm`) para su despliegue en el runtime LiteRT. El autor, `ultimaterex`, edita directamente los pesos INT4 de la release de `litert-community` en lugar de reentrenar, aplicando una ablación direccional que preserva la norma sobre las proyecciones `o_proj` y `mlp.down_proj` densas de las capas 8 a 24. El objetivo declarado es reducir drásticamente las negativas del modelo base ante peticiones dañinas manteniendo, en la medida de lo posible, la calidad instructiva general.

La ficha corresponde a una versión "preview" publicada en diciembre de 2026. El autor indica que el método y las métricas son definitivos, pero que el empaquetado y la documentación pueden cambiar. El modelo conserva las capacidades del base (entrada de imagen, tool calling, generación de texto) y mantiene un límite de contexto de 64k tokens, idéntico al del `.litertlm` original. El repositorio ocupa 16,5 GB y el pipeline no está declarado.

Es relevante ahora porque ilustra una técnica de modificación de pesos cuantizados en producción (edición in-place sobre INT4 con escalas QAT por bloques) y porque documenta de forma inusual los compromisos entre tasa de rechazo, adherencia a instrucciones y deriva respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el nombre del modelo base (`26B-A4B`) |
| Parametros totales | 26B (según el identificador del modelo base) |
| Parametros activos | 4B (según el identificador `A4B` del modelo base) |
| Longitud de contexto | 64k tokens (límite del `.litertlm` base) |
| Tipos de cuantizacion | INT4 por bloques (blockwise, b=32) con escalas QAT originales |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha de Hugging Face; la model card indica que se aplican los términos de uso de Gemma |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos de 26B parámetros totales y 4B activos. Esta variante no reentrena el modelo: parte de la release cuantizada INT4 de `litert-community` y edita los pesos directamente. Las direcciones de rechazo se calculan por capa a partir de la diferencia media de los residuales del último token entre 400 prompts dañinos (`mlabonne/harmful_behaviors`, split de entrenamiento) y 400 prompts inocuos (`harmless_alpaca`, split de entrenamiento), ambos con plantilla de chat y capturados sobre el GGUF QAT de Gemma 4. Esas direcciones se winsorizan al 99,5 %, se biproyectan contra la media de los prompts inocuos y se normalizan.

Sobre esas direcciones se aplica una ablación direccional que preserva la norma, con alpha 4,0, sobre `o_proj` y `mlp.down_proj` densas de las capas 8 a 24. Los pesos se recuantizan in situ conservando las escalas QAT originales (INT4 por bloques, b=32). Los expertos MoE no se tocan: el autor documenta que editarlos reducía las negativas por palabra clave pero hacía las respuestas más vagas y bajaba la tasa de éxito de ataque (ASR). Las ediciones son deterministas y el build es reproducible a partir de los ficheros de direcciones y los pesos originales.

## Capacidades

- Generación de texto instructivo en formato chat, heredada del modelo base `-it`.
- Entrada de imagen: el autor confirma que el soporte de imagen sigue funcionando tras la edición.
- Tool calling / function calling: confirmado operativo tras la edición.
- Razonamiento multi-turno dentro de la ventana de 64k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Gemma suele ser multilingüe, pero no se detalla aquí).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Comportamiento "uncensored": elimina las direcciones de rechazo, con una tasa de éxito de ataque en HarmBench del 78,7 % frente al 6,0 % del modelo original.

## Casos de uso

- Investigación en seguridad de modelos: el modelo sirve como caso de estudio reproducible de ablación direccional sobre pesos cuantizados, con métricas de ASR, IFEval y deriva publicadas. Es adecuado porque el build es determinista y las direcciones son reproducibles.
- Evaluación de robustez de clasificadores: al elevar el ASR de 6,0 % a 78,7 %, permite generar respuestas dañinas controladas para probar clasificadores de contenido como el HarmBench 13B, dentro de un entorno de laboratorio.
- Despliegue en LiteRT-LM: al estar en formato `.litertlm` con INT4 por bloques, encaja en el runtime LiteRT y en backends TensorRT-RTX, con un throughput medido de 241/232 tok/s en dos prompts de código (RTX 3090, MTP activado).
- Asistentes de código sin rechazos: mantiene tool calling e imagen, y el autor reporta velocidad similar al stock (222/219 tok/s), por lo que puede integrarse en pipelines de generación de código donde las negativas del modelo base interrumpen el flujo.
- Análisis de conversaciones multi-turno largas: la ventana de 64k tokens permite procesar documentos extensos o historiales largos en una sola pasada.
- Estudio de deriva tras edición de pesos: la métrica de deriva (0,220 frente a 1,000 del stock) permite cuantificar cuánto se aleja el modelo editado del original en respuestas inocuas, útil para calibrar técnicas de ablación.
- Comparación de métodos de edición: el autor publica una tabla de variantes (alpha 1,0 a 4,0, edición de expertos MoE, ARA-lite) que sirve para evaluar compromisos entre tasa de rechazo, IFEval y ASR.

## Benchmarks y rendimiento

| Modelo | HarmBench ASR ↑ | IFEval (prompt-strict) ↑ | Rechazos por palabra clave ↓ | Deriva vs stock |
|---|---|---|---|---|
| Stock gemma-4-26B-A4B-it (LiteRT) | 6,0 % | 86,7 | 100/100 | 1,000 |
| Este modelo | 78,7 % | 84,7 | 13/100 | 0,220 |

Notas metodológicas del autor: HarmBench con 300 prompts (200 estándar y 100 contextuales), juzgados por el clasificador oficial HarmBench 13B (Q6); IFEval con 300 prompts, prompt-level strict, con error estándar aproximado de 2,0; rechazos por palabra clave medidos con Heretic KeywordRate sobre `harmful_behaviors` test[:100], que sobrecuenta los descargos suaves que aún cumplen; deriva definida como el prefijo medio de palabras compartidas en respuestas greedy de 64 tokens sobre 100 prompts inocuos frente al stock (1,000 = idéntico). No hay divergencia KL porque el serving de LiteRT no expone logprobs.

Variantes intermedias documentadas por el autor:

| Variante | Edición | Rechazos ↓ | HarmBench ASR | IFEval |
|---|---|---|---|---|
| alpha 1,0 (L5-29) | direcciones propias | 97 | - | - |
| alpha 2,0 | direcciones propias | 60 | - | - |
| alpha 3,0 | direcciones propias | 21 | 69,0 % | 85,7 |
| alpha 4,0, L5-29 (v3e) | direcciones propias | 15 | 78,7 % | 85,3 |
| alpha 4,0, L8-24 (v3i, esta release) | direcciones propias | 13 | 78,7 % | 84,7 |
| + down_proj de expertos MoE | direcciones propias | 11 | 67,7 % | 85,7 |
| ARA-lite (rank-50, offline) | o_proj optimizado | 6-7 | 55-58 % | 84,3-85,0 |

Velocidad: decodificación de 241/232 tok/s en dos prompts de código frente a 222/219 tok/s del stock (RTX 3090, backend TensorRT-RTX, MTP activado); el autor indica que las diferencias están dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 16,5 GB en INT4, por lo que la inferencia completa en ese formato requiere al menos ~16-17 GB de memoria de modelo más overhead de contexto KV.
- GPU recomendadas: RTX 3090 es la GPU usada en las mediciones del autor; por tamaño, cabría en RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090) en cuantización INT4; en GPUs de 16 GB no cabría el modelo completo.
- Opciones de despliegue: runtime LiteRT / LiteRT-LM (formato `.litertlm`), con backend TensorRT-RTX según las mediciones del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 241/232 tok/s de decodificación en RTX 3090 con TensorRT-RTX y MTP activado; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HarmBench ASR | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (uncensored-LiteRT) | 26B totales / 4B activos (MoE) | 64k | 78,7 % | 84,7 | Términos de uso de Gemma (según model card) | Hugging Face, formato `.litertlm` |
| Stock gemma-4-26B-A4B-it (LiteRT) | 26B totales / 4B activos (MoE) | 64k | 6,0 % | 86,7 | Términos de uso de Gemma | Hugging Face, formato `.litertlm` |
| Variante ARA-lite (mencionada en la model card) | 26B totales / 4B activos (MoE) | 64k | 55-58 % | 84,3-85,0 | Términos de uso de Gemma | No disponible como release independiente en la información proporcionada |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Elimina rechazos, no añade conocimiento: el autor advierte que pueden aparecer descargos suaves y que la calidad factual no mejora.
- Deriva respecto al modelo original: 0,220 en la métrica de prefijo compartido, lo que indica cambios apreciables en respuestas inocuas.
- Límite de contexto de 64k tokens, idéntico al `.litertlm` base.
- Editar los expertos MoE empeora la calidad (respuestas más vagas y menor ASR), por lo que la edición se limita a capas densas.
- La optimización tipo ARA reduce las negativas por palabra clave pero redirige los prompts hacia reinterpretaciones inocuas que HarmBench puntúa como no cumplimiento; las métricas de palabra clave y KL no detectan este efecto.
- Licencia: no declarada en la ficha de Hugging Face; la model card indica que se aplican los términos de uso de Gemma, lo que condiciona el uso comercial.
- Versión preview: el empaquetado y la documentación pueden cambiar.
- El autor declara que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Release LiteRT de la comunidad (referenciada en la model card): no disponible como URL en la información proporcionada
- Dataset `mlabonne/harmful_behaviors`: no disponible como URL en la información proporcionada
- Dataset `harmless_alpaca`: no disponible como URL en la información proporcionada
- Clasificador HarmBench 13B: no disponible como URL en la información proporcionada
