# syui/ai

## Resumen

`syui/ai` es un modelo de lenguaje derivado de `google/gemma-4-E2B-it`, publicado por el desarrollador syui y distribuido en formato GGUF (Q4_K_M, 3,4 GB). Se trata de un ajuste fino mediante LoRA, ya fusionado en los pesos, con el objetivo de que el modelo adopte la personalidad y el estilo conversacional del personaje «Ai» (アイ). No es un modelo de propósito general, sino una pieza personal pensada para ejecutarse en local dentro del proyecto `aios` del mismo autor.

El modelo hereda la arquitectura, el tamaño (E2B, aproximadamente 2 mil millones de parámetros efectivos) y el contexto del modelo base de Google, y añade una capa de comportamiento conversacional en japones e ingles. Su relevancia practica es limitada fuera del ecosistema `aios`: sirve como ejemplo de personalizacion ligera con LoRA sobre un modelo pequeno y cuantizado, ejecutable en hardware de consumo mediante `llama.cpp`.

No hay informacion publicada sobre el numero exacto de tokens de entrenamiento del ajuste, la composicion del dataset de personaje ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E2B-it`; detalles internos no disponibles) |
| Parametros totales | No disponible (modelo base E2B, aproximadamente 2 mil millones de parametros efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `ai.gguf`, 3,4 GB) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B, y se ajusta mediante LoRA para incorporar el estilo de habla del personaje Ai. El adaptador LoRA se fusiona en los pesos y posteriormente se cuantiza a Q4_K_M para su distribucion en GGUF. La model card indica explicitamente que la relacion con el modelo base es `quantized` y que el ajuste es un LoRA fusionado.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La unica informacion disponible es que el ajuste busca reproducir el registro conversacional del personaje y que el modelo se ejecuta con `llama.cpp` (por ejemplo, `llama cli -hf syui/ai --reasoning off`).

## Capacidades

- Generacion de texto conversacional en japones e ingles, con el estilo del personaje Ai.
- Ejecucion local mediante `llama.cpp` en formato GGUF cuantizado.
- Herencia de las capacidades del modelo base Gemma 4 E2B (razonamiento, codigo, matematicas, etc.), aunque no se documentan explicitamente en la model card.
- Integracion con el proyecto `aios` como modelo local por defecto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido. La model card menciona la opcion `--reasoning off` en el comando de `llama.cpp`, pero no describe un modo de razonamiento propio del modelo.

## Casos de uso

- Asistente conversacional local con personalidad: el modelo puede integrarse en una aplicacion de escritorio o terminal para mantener conversaciones en japones o ingles con el estilo del personaje Ai, ejecutandose en CPU o GPU de consumo gracias a su cuantizacion Q4_K_M.
- Chatbot de personaje en un proyecto personal: adecuado para prototipos de agentes conversacionales con identidad fija, donde el autor controla el system prompt y el contexto de la aplicacion.
- Integracion en `aios`: uso previsto por el autor como modelo local del sistema `aios`, invocado mediante `llama cli` o `sudo ap -S aimodel curl`.
- Pruebas de personalizacion con LoRA: sirve como referencia practica para desarrolladores que quieran replicar el flujo de ajuste fino ligero sobre un modelo Gemma 4 E2B y su posterior cuantizacion a GGUF.
- Generacion de texto en japones en entornos sin conexion: util para tareas de redaccion o respuesta conversacional en japones en equipos sin acceso a API externas.
- Evaluacion de modelos pequenos en hardware limitado: al ocupar 3,4 GB en disco y requerir poca VRAM, permite experimentar con inferencia local en portatiles o mini-PC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con la cuantizacion Q4_K_M publicada (3,4 GB de pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y tambien en CPU mediante `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo), con el comando documentado `llama cli -hf syui/ai --reasoning off`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `syui/ai` | E2B (aprox. 2B efectivos) | No disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste LoRA de personaje sobre Gemma 4 E2B |
| `google/gemma-4-E2B-it` | E2B (aprox. 2B efectivos) | No disponible | Apache 2.0 | Safetensors / GGUF | Modelo base sin ajuste de personaje |
| `google/gemma-4-E2B-it` cuantizado a Q4_K_M | E2B (aprox. 2B efectivos) | No disponible | Apache 2.0 | GGUF Q4_K_M | Mismo tamano en disco, sin personalidad Ai |

La comparativa se limita al modelo base y a su version cuantizada, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede presentarse como Gemma si la pregunta se formula de manera distinta a la esperada; la model card lo advierte explicitamente.
- El conocimiento del mundo del personaje Ai es escaso; se recomienda inyectar esos datos mediante el system prompt.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de calidad.
- La longitud de contexto no esta documentada; no se debe asumir un contexto largo sin verificarlo.
- El soporte multilingue se limita a japones e ingles; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y condiciones del modelo base Gemma 4 E2B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con evaluacion de la comunidad; su uso en produccion no esta respaldado por pruebas independientes.
- Es un modelo personal del autor, orientado a su proyecto `aios`; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/syui/ai
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del proyecto `aios`: https://github.com/syui/aios
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
