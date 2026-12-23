# peelsa/Ornith-1.5-35B-A3B-ablit-GGUF

## Resumen

Ornith-1.5-35B-A3B-ablit-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo base peelsa/Ornith-1.5-35B-A3B-ablit, a su vez una version con direcciones de rechazo proyectadas fuera de los pesos (refusal ablation) del modelo ornith-ai/Ornith-1.5-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) con 256 expertos enrutados, 35.505.251.456 parametros totales y arquitectura `qwen35moe` en llama.cpp, orientado exclusivamente a generacion de texto.

La relevancia practica de esta ficha radica en que ofrece una ventana de contexto de 262.144 tokens en un unico archivo de 21,7 GB, cuantizado a 4,89 bits por peso mediante una matriz de importancia calculada sobre WikiText-2. El modelo conserva el bloque extra de prediccion del siguiente token (bloque 40), pero las compilaciones actuales de llama.cpp no lo ejecutan, por lo que la decodificacion especulativa derivada de ese bloque no esta disponible en este formato. La licencia es MIT, igual que el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura `qwen35moe` en llama.cpp), 256 expertos enrutados |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (denominacion A3B en el nombre sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (4,89 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico `Ornith-1.5-35B-A3B-ablit-Q4_K_M.gguf`, 21,7 GB) |
| Modelo base | peelsa/Ornith-1.5-35B-A3B-ablit (a su vez derivado de ornith-ai/Ornith-1.5-35B-A3B) |
| Plantilla de chat | embebida en el archivo GGUF |
| SHA-256 | `418d6781d0ed4e84a1c39ffc741dc527ecda4d1d8ce407adde9f99848fefd1c6` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 256 expertos enrutados, derivada de ornith-ai/Ornith-1.5-35B-A3B. La variante ablit de Peelsa se genero proyectando direcciones de rechazo fuera de los pesos del modelo base, sin entrenamiento, ajuste fino, adaptadores ni codigo anadido; el archivo contiene unicamente tensores, metadatos y la plantilla de chat sin modificar del modelo base. La cuantizacion GGUF Q4_K_M se realizo con una matriz de importancia calculada sobre WikiText-2. Un experto enrutado (indice 93 en la capa 14) no recibio actividad de calibracion, por lo que se cuantizo con el mismo ancho e importancia de canal uniforme, conservando sus pesos completos. El bloque 40 de prediccion del siguiente token se mantiene en el archivo, aunque llama.cpp no lo ejecuta actualmente.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, con plantilla de chat embebida.
- Razonamiento y generacion de codigo como capacidades propias de un modelo base de texto de 35B con arquitectura MoE.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones largas.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Capacidades de vision: no disponibles en este archivo (la torre de vision no esta incluida).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 262.144 tokens, manteniendo el contexto de interacciones previas sin truncar.
- Analisis de documentos largos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o articulos de decenas de miles de tokens en una sola pasada.
- Asistente de codigo en local: generacion y explicacion de codigo en entornos sin conexion con llama.cpp, con la ventaja de que la cuantizacion Q4_K_M reduce el requisito de memoria a ~22 GB.
- Despliegue en servidor con llama-server: la invocacion `llama-server -m Ornith-1.5-35B-A3B-ablit-Q4_K_M.gguf -ngl 99` permite exponer una API compatible con OpenAI en infraestructura propia.
- Investigacion sobre refusal ablation: util para estudiar el efecto de proyectar direcciones de rechazo fuera de los pesos sin reentrenar, comparando con el modelo base original.
- Procesamiento por lotes de texto: generacion masiva de resumenes o clasificaciones con contexto largo en pipelines offline, aprovechando el formato GGUF para ejecucion en CPU o GPU mixta.
- Prototipado de agentes conversacionales: base para construir asistentes de dominio con contexto largo, siempre que se valide el comportamiento tras la ablacion de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~22 GB para el archivo Q4_K_M completo (21,7 GB de pesos), mas overhead de contexto KV; con 262.144 tokens de contexto el consumo de KV cache crece de forma significativa y puede requerir decenas de GB adicionales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB; en consumer, RTX 4090 24 GB puede alojar los pesos pero con contexto reducido por la KV cache.
- Cabe en consumer GPU: si, en RTX 4090 24 GB con contexto limitado; en GPUs de 16 GB o menos no cabe en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; no se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| peelsa/Ornith-1.5-35B-A3B-ablit-GGUF (este) | 35,5B totales (MoE, 256 expertos) | 262.144 | MIT | GGUF Q4_K_M (21,7 GB) | Ablacion de rechazo, solo texto |
| peelsa/Ornith-1.5-35B-A3B-ablit | 35,5B totales (MoE) | no disponible | MIT | safetensors (presumible) | Modelo base de esta cuantizacion |
| ornith-ai/Ornith-1.5-35B-A3B | 35,5B totales (MoE) | no disponible | no disponible | no disponible | Modelo original con torre de vision |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina direcciones de rechazo de los pesos sin entrenamiento posterior; el comportamiento resultante puede ser menos seguro y requiere evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion propio de un modelo de 35B cuantizado a 4,89 bits; la cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en precision completa.
- El bloque 40 de prediccion del siguiente token no se ejecuta en llama.cpp actual, por lo que no se puede aprovechar la decodificacion especulativa.
- La torre de vision no esta incluida: el modelo es solo texto.
- Un experto enrutado (indice 93, capa 14) se cuantizo sin calibracion por matriz de importancia, lo que puede degradar ligeramente su calidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- La licencia MIT permite uso comercial, pero el modelo base original no tiene licencia documentada en la informacion disponible, lo que conviene verificar antes de desplegar en produccion.
- El contexto maximo de 262.144 tokens exige una KV cache muy grande; en GPUs consumer el contexto efectivo sera mucho menor.

## Enlaces

- Hugging Face: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit-GGUF
- Modelo base (ablit): https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
