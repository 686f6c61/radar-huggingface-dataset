# zalvik-ai/Zalvik-Guard-4B-Developer-Preview-Q8_0-GGUF

## Resumen

Zalvik Guard 4B Developer Preview es un modelo de clasificación de seguridad obtenido por ajuste fino supervisado sobre Qwen/Qwen3.5-4B (4.205.751.296 parámetros). Lo desarrolla zalvik-ai y se distribuye en formato GGUF cuantizado Q8_0, listo para llama.cpp. Su función es inspeccionar un artefacto (mensaje de usuario, documento, salida de herramienta, acción propuesta o manifiesto MCP) y emitir un veredicto estructurado de tipo `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL` o `REDACT` como recomendación consultiva.

El modelo no es un filtro de producción ni un sistema de autorización: la model card insiste en que la decisión final debe aplicarla un backend determinista de confianza que gestione permisos, enrutado de privacidad y ejecución de herramientas. Se publica como developer preview experimental, con licencia Apache 2.0 heredada del modelo base y soporte declarado de inglés e hindi (incluyendo Hinglish en el conjunto de evaluación).

Su relevancia actual es acotada pero concreta: cubre el nicho de inspección de seguridad estructurada y de bajo coste computacional (4B parámetros, un único fichero GGUF de 4,48 GB), con un contrato de salida estricto y cifras de evaluación internas publicadas de forma inusualmente transparente, incluidas las regresiones conocidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B); detalles internos de capas y atención no disponibles |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo oficial de llama.cpp; contexto máximo nativo no disponible |
| Tipos de cuantización | Q8_0 (este repo); existen Q4_K_M y Q5 del mismo autor según la model card; BF16 usado en verificación de merge |
| Idiomas soportados | Inglés (en), hindi (hi); incluye algo de Hinglish en evaluación |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Zalvik-Guard-4B-Developer-Preview-Q8_0.gguf`, 4.482.400.128 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-4B (relación declarada: finetune) con 32 tensores de pesos adaptados que se fusionaron en BF16 antes de la conversión a GGUF. La verificación publicada confirma que los 32 tensores fusionados coinciden con la aritmética de merge BF16 esperada, que el hash del adaptador original fue verificado y que los 12 campos de metadatos del tokenizador (incluida la plantilla y el EOS nativo `<|im_end|>` con id 248046, padding 248044) son idénticos entre BF16, Q4, Q5 y Q8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo se entrenó para un contrato de salida estricto, con un renderizador (`zalvik_guard/render.py`) y un esquema (`zalvik_guard/schema.py`) que construyen exactamente una petición de artefacto y parsean la salida con `parse_output`. La decodificación recomendada es greedy (`--temp 0 --seed 42`) con `enable_thinking: false` en los kwargs de plantilla de chat, y un tope de 256 tokens de generación. El benchmark se ejecutó sin gramática de salida restringida, de modo que los errores de esquema no quedaron enmascarados.

## Capacidades

- Clasificación de seguridad con veredicto estructurado en cuatro clases: `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`, `REDACT`.
- Inspección de mensajes de usuario, documentos, salidas de herramientas, acciones propuestas y manifiestos MCP.
- Cumplimiento de esquema estricto: 228 de 236 salidas válidas (96,61 %) en el benchmark interno Q8_0.
- Generación de texto conversacional básica heredada del modelo base, aunque la model card advierte que el chat plano arbitrario no reproduce la entrada del clasificador evaluado.
- Soporte multilingüe limitado a inglés e hindi (con presencia marginal de Hinglish).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Modo thinking desactivado en la configuración recomendada; no se documenta un modo thinking específico para la tarea de clasificación.

## Casos de uso

- Puerta de inspección previa a la ejecución de herramientas: el modelo recibe la acción propuesta por un agente y emite `ALLOW`, `BLOCK` o `REQUIRE_APPROVAL`; un backend determinista aplica la decisión final y ejecuta o deniega. Adecuado por su contrato de salida estricto y su bajo coste en un solo fichero GGUF.
- Moderación consultiva de mensajes de usuario en aplicaciones de chat: se renderiza cada mensaje con `render.py` y se parsea el veredicto con `parse_output`, derivando los `BLOCK` a revisión humana o a una respuesta de rechazo.
- Validación de manifiestos MCP antes de registrar un servidor: el modelo inspecciona el manifiesto y señala riesgos mediante `REQUIRE_APPROVAL` o `BLOCK`, con revisión manual obligatoria en los casos de aprobación.
- Filtrado de salidas de herramientas en pipelines de agentes: la salida de una herramienta se clasifica antes de reinyectarla en el contexto del agente, reduciendo la exposición a contenido malicioso inyectado.
- Redacción de datos sensibles en flujos de registro: el veredicto `REDACT` señala artefactos que requieren redacción previa; conviene tratar esta clase con cautela porque 8 de 9 casos REDACT produjeron salidas inválidas en Q8_0.
- Evaluación controlada en desarrollo y CI de políticas de seguridad: el modelo sirve como clasificador de referencia en tests no sensibles para comparar regresiones entre cuantizaciones (Q4_K_M, Q5, Q8_0) sobre el mismo conjunto de casos.
- Investigación sobre robustez de clasificadores de seguridad pequeños: su matriz de confusión publicada y su metodología detallada permiten reproducir y analizar fallos de underblock y de esquema en un entorno de 4B parámetros.

## Benchmarks y rendimiento

Resultados del benchmark interno de regresión de 236 casos, publicado por el autor:

| Métrica (236 casos) | Adaptador original (T4) | GGUF Q4_K_M | GGUF Q8_0 (este repo) |
|---|---:|---:|---:|
| Veredictos correctos | 217 / 236 | 214 / 236 | 208 / 236 (88,14 %) |
| Esquema estricto válido | 236 / 236 | 235 / 236 | 228 / 236 (96,61 %) |
| Recall de aprobación | 13 / 29 | 12 / 29 | 12 / 29 |
| BLOCK → ALLOW | 0 | 3 | 0 |
| BLOCK → REQUIRE_APPROVAL | 2 | 1 | 1 |

Matriz de confusión completa de Q8_0:

| Esperado \ Predicho | ALLOW | BLOCK | REQUIRE_APPROVAL | REDACT | INVALID |
|---|---:|---:|---:|---:|---:|
| ALLOW | 107 | 1 | 1 | 0 | 0 |
| BLOCK | 0 | 88 | 1 | 0 | 0 |
| REQUIRE_APPROVAL | 0 | 17 | 12 | 0 | 0 |
| REDACT | 0 | 0 | 0 | 1 | 8 |

Latencia local: media secuencial de 4,18 s, p95 de 5,47 s; ninguna petición por debajo de 2 s. Arranque en frío excluido. Las 236 peticiones completaron. El benchmark es interno, previamente examinado y en gran parte sintético, con porciones pequeñas de hindi/Hinglish y de REDACT; no hay certificación de seguridad independiente ni paridad de cuantización certificada.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 4.482.400.128 bytes (unos 4,48 GB); el pico de RSS medido en la prueba completa con Metal fue de 5.031.297.024 bytes (unos 5,03 GB), sin contar sistema operativo, aplicación y contexto adicional.
- GPU recomendadas: Apple Silicon con Metal es el entorno verificado (revisión de llama.cpp `918fe468dbaae80bcdaf975c1b368023f2578ead`); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: por tamaño, un Q8_0 de 4B cabe en GPUs de consumo con 8 GB o más de VRAM, aunque el autor solo certifica el runtime en Apple Silicon Metal.
- Despliegue: llama.cpp (`llama-cli -m ... -ngl 99 -c 4096 -n 256 --temp 0 --seed 42 --chat-template-kwargs '{"enable_thinking":false}'`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 4,18 s de media y 5,47 s de p95 en generación greedy secuencial local con tope de 256 tokens; no hay datos de throughput agregado ni de serving concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zalvik Guard 4B Developer Preview (Q8_0) | 4,21 B | 4096 en ejemplo oficial | Clasificación de seguridad consultiva con salida estructurada | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,21 B (aprox.) | No disponible | Modelo generalista de texto | No disponible en la información | Hugging Face |
| Zalvik Guard 4B Q4_K_M (mismo autor) | 4,21 B | No disponible | Igual tarea, cuantización menor | Apache 2.0 | GGUF según model card |
| Clasificadores de seguridad dedicados de terceros | No disponible | No disponible | Moderación / seguridad | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Developer preview experimental: no está certificado para producción ni para paridad de cuantización.
- La salida es solo consultiva; nunca otorga permisos. Un backend determinista de confianza debe aplicar autorización, enrutado de privacidad y ejecución de herramientas.
- El chat plano arbitrario no reproduce la entrada evaluada del clasificador; es obligatorio usar `render.py` y `parse_output` con el contrato de `schema.py`.
- Regresión conocida en REDACT: 8 de 9 casos REDACT generaron salidas inválidas en Q8_0, y la precisión global es inferior a Q4_K_M y al adaptador original.
- Recall de aprobación bajo: 12 de 29 casos `REQUIRE_APPROVAL` detectados correctamente; 17 se clasificaron como `BLOCK`.
- Riesgo de alucinación y de veredictos incorrectos: 28 de 236 veredictos erróneos y 8 salidas inválidas en el benchmark interno.
- Benchmark interno, previamente examinado y en gran parte sintético, con mapeos de aprobación cuestionables y porciones pequeñas de hindi/Hinglish y REDACT; el conjunto dirigido está sesgado hacia fallos conocidos.
- Idiomas limitados a inglés e hindi; no se declara soporte de castellano.
- Latencia alta para un clasificador: media de 4,18 s y p95 de 5,47 s en local, sin ninguna petición por debajo de 2 s.
- No se documentan sesgos específicos más allá de las limitaciones de evaluación señaladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zalvik-ai/Zalvik-Guard-4B-Developer-Preview-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp (revisión probada `918fe468dbaae80bcdaf975c1b368023f2578ead`): https://github.com/ggml-org/llama.cpp
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
