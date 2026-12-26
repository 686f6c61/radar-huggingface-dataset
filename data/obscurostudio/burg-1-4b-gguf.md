# ObscuroStudio/Burg-1-4B-GGUF

## Resumen

Burg-1-4B-GGUF es la distribucion oficial en formato GGUF de Burg-1-4B, un modelo de lenguaje de 4.326.350.848 parametros (~4,3 mil millones) desarrollado por Obscuro Studio y derivado de Qwen/Qwen3.5-4B. La publicacion se centro en generar cuantizaciones listas para Ollama y llama.cpp, con el objetivo de facilitar el despliegue local en equipos con VRAM limitada sin renunciar a la precision en tool calling.

El modelo esta orientado a flujos agente y conversacionales (tags agentic, tool-calling, hinglish) y documenta soporte para ingles e hindi. La ficha del repositorio indica que el comportamiento por defecto es el modo no-thinking, con el flag desactivado ya incorporado en los metadatos GGUF para evitar bucles infinitos de "etiquetas think" en produccion.

Su relevancia practica radica en el empaquetado: solo dos ficheros de pesos principales (Q4_K_M de 2,62 GB y Q6_K de 3,32 GB), una plantilla de chat compatible con llama.cpp (--jinja), Modelfiles opcionales y una licencia Apache 2.0 que permite uso comercial. El repositorio completo ocupa 13,4 GB, aunque el modelo base de referencia pesa del orden de 8,65 GB en 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (no se detallan capas ni configuracion interna) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (ctx-size recomendado en la llamada de llama-cli) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-Quant) y Q6_K (6-bit K-Quant) |
| Idiomas soportados | en, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Burg-1-4B) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. La unica referencia tecnica explicita es que Burg-1-4B deriva de Qwen/Qwen3.5-4B, por lo que se hereda la arquitectura del transformer de esa familia. La ficha del modelo base en el Hub apunta a pesos en 16 bits, mientras que este repositorio contiene unicamente las versiones cuantizadas en K-Quant.

Las innovaciones documentadas se centran en el empaquetado y en el control del modo de razonamiento. El GGUF incorpora una plantilla de chat Jinja y un flag `enable_thinking` que permite conmutar entre modo con razonamiento y sin razonamiento; los metadatos GGUF tienen el modo no-thinking fijado por defecto para evitar repeticiones infinitas de las etiquetas think. La model card menciona que el modelo "mantiene la identidad Burg 1 a nivel de pesos" y funciona sin system prompt, pero no aporta detalles sobre el proceso de entrenamiento o ajuste fino que lo producen.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con Jinja.
- Tool calling y function calling, orientado a flujos agenticos segun los tags del repositorio.
- Modo con razonamiento (thinking) conmutable mediante `enable_thinking`; el modo no-thinking es el predeterminado en los metadatos GGUF.
- Razonamiento de varios pasos en tareas de agente, segun la etiqueta "agentic".
- Capacidad multilingue en ingles e hindi; el repositorio menciona hinglish como etiqueta adicional, aunque la model card no detalla el tratamiento.
- Integracion nativa con Ollama (ejecucion directa desde Hugging Face) y llama.cpp.
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, o tareas no textuales.

## Casos de uso

- Atencion al cliente automatizada: gestion de conversaciones multi-turno en ingles o hindi con una ventana de 16.384 tokens, adecuada para historiales de interaccion largos y respuestas contextualizadas.
- Agentes locales con tool calling: integracion en pipelines de agente donde el modelo decide llamadas a funciones o APIs; la cuantizacion Q6_K preserva precision de tool calling cerca de BF16, segun la model card.
- Asistente de escritorio en equipos sin GPU dedicada: la version Q4_K_M (2,62 GB) permite ejecucion en CPU con llama.cpp o Ollama, reduciendo la barrera de despliegue.
- Prototipado de aplicaciones agenticas en estaciones de trabajo con 8 GB de VRAM: la Q6_K ocupa 3,32 GB de pesos y deja margen para el contexto en GPUs consumer.
- Automatizacion de tareas multi-paso en entornos locales: el modo con razonamiento conmutable permite ejecutar pasos intermedios explicitos cuando se necesita y desactivarlos para reducir latencia.
- Despliegue en servidores con llama.cpp y flags de muestreo recomendados (temp 0.7, top-p 0.8, top-k 20, presence-penalty 1.5) para mantener coherencia en generaciones largas.
- Uso comercial dentro de productos derivados bajo Apache 2.0, con atribucion al modelo base y a Qwen segun las notas de NOTICE del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q4_K_M (2,62 GB de pesos) y en torno a 4 GB para Q6_K (3,32 GB) antes de contar con el margen de contexto y de la cache KV.
- GPU recomendadas: el modelo esta disenado para GPUs consumer; con 8 GB de VRAM o mas se ejecuta comodamente en Q6_K. No se proponen GPUs de datacenter especificas.
- Cabe en GPUs consumer: si, en tarjetas de 6 GB o 8 GB con la cuantizacion Q4_K_M o Q6_K; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (ejecucion directa con `ollama run hf.co/ObscuroStudio/Burg-1-4B-GGUF:Q6_K`), llama.cpp con `llama-cli` y plantilla Jinja, y Modelfile para importacion local.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Longitud de contexto practica sugerida: 16.384 tokens (`--ctx-size 16384` segun llama.cpp en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ObscuroStudio/Burg-1-4B-GGUF | 4,33 B | 16.384 tokens | Apache 2.0 | GGUF + Ollama + llama.cpp | Base derivada de Qwen3.5-4B; foco en agente y tool calling |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Referenciado como base en la model card | Modelo base del que deriva Burg-1-4B |
| ObscuroStudio/Burg-1-4B | 4,33 B | no disponible en la informacion | no disponible en la informacion | Repositorio en Hugging Face | Peso 16 bits del que se generan las cuantizaciones |

La comparativa con otros modelos de ~4B no puede completarse porque la informacion proporcionada solo cubre Burg-1-4B y su modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- No se describen sesgos conocidos ni resultados de evaluacion de seguridad en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan datos de benchmarks ni evaluaciones de fiabilidad; como en la mayoria de modelos de 4B, se recomienda verificar salidas en tareas criticas.
- Idioma: el soporte documentado se limita a ingles e hindi; el castellano no se menciona entre los idiomas soportados.
- El modo thinking puede entrar en bucles; la model card advierte de ello y recomienda mantener `enable_thinking=false` en produccion si no se necesita razonamiento explicito.
- Licencia Apache 2.0: uso comercial permitido, pero requiere cumplir con las notas de atribucion (docs/NOTICE) que mencionan Qwen/Qwen3.5-4B como origen.
- Solo se publican dos cuantizaciones (Q4_K_M y Q6_K); no hay versiones de 2-bit, 3-bit, 5-bit ni 8-bit en este repositorio.
- El modelo base se publica en 16 bits sin cuantizar; las cuantizaciones GGUF pueden degradar precision en tool calling comparadas con el modelo completo, aunque el autor no aporta cifras.
- No se documentan capacidades multimodales ni ventanas de contexto superiores a 16.384 tokens.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF
- Modelo base Burg-1-4B: https://huggingface.co/ObscuroStudio/Burg-1-4B
- Referencia al modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de licencia y atribucion en el repositorio: `docs/LICENSE` y `docs/NOTICE`
- Modelfile de Ollama para importacion local: `ollama/Modelfile`
