# oarbit-systems/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una conversión a formato GGUF (cuantización Q8_0) del modelo Qwen/Qwen3.8-27B, publicada por el usuario oarbit-systems. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del modelo base en una revisión fijada (37561816e66b5b9153b1b64c10968c18c1e6f4a0), convertidos con llama.cpp y transformers y empaquetados en un único archivo autónomo con tokenizer y plantilla de chat embebidos.

La relevancia de esta publicación es práctica: evita repetir la conversión en cada máquina y ofrece verificación criptográfica separada para el archivo completo, los datos de tensor y la plantilla de chat. El modelo tiene 27.320.697.856 parámetros en precisión completa (weights bf16 en origen) y ocupa 29,0 GB en el repositorio.

Un punto crítico: la conversión elimina el codificador visual del modelo base. Este GGUF es exclusivamente de texto y no acepta imágenes; no se publica el archivo `mmproj` necesario para un uso multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de lenguaje del base model Qwen/Qwen3.8-27B); el codificador visual se descarta en la conversion |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, bloques de 32 con una escala por bloque) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo unico `Qwen3.8-27B-Q8_0.gguf`, 29.047.079.136 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-27B, un modelo de lenguaje de 27,3 B parámetros desarrollado por Qwen. La model card no detalla los datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La conversión realizada por oarbit-systems afecta a tres aspectos. Primero, todos los tensores se cuantizan a Q8_0, lo que reduce aproximadamente a la mitad el tamaño del bf16 original con un coste de calidad mínimo (la cuantización Q8_0 se suele tratar como referencia). Segundo, se elimina el vision tower: el archivo contiene 770 tensores (767 bloques transformer, token embeddings, output norm y output head) y ningún proyector visual. Tercero, se embeben tokenizer y plantilla de chat en el bloque de metadatos; la lista de tokens se rellena hasta 248.320 entradas (ancho de embedding) sobre los 248.044 tokens reales, de modo que las entradas finales son marcadores de posición.

La conversión se hizo con llama.cpp `b13597-cbaade73f` y `transformers` 5.27.1, y se verificó reproducibilidad byte a byte en dos builds de llama.cpp separados por 45 commits (`b13597-cbaade73f` y `b13642-b580dc116`).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento opcional (reasoning); la plantilla de chat admite su desactivación con `--reasoning off`.
- Razonamiento multi-turno y diálogo con plantilla de chat embebida.
- Atención por lotes continuos y peticiones paralelas mediante `llama-server` (`--parallel 4 --cont-batching`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Visión: NO disponible; el codificador visual fue descartado en la conversión.

## Casos de uso

- Autohospedaje de un LLM de 27 B en una sola GPU de 48 GB: el archivo GGUF permite servir el modelo con llama.cpp sin pasar por el pipeline de conversión ni depender de safetensors y transformers.
- Chat conversacional con `llama-server`: la plantilla de chat embebida y el modo conversacional permiten desplegar un endpoint de chat multi-turno con peticiones paralelas y batch continuo.
- Integración en entornos sin Python ni framework de inferencia: al ser un GGUF autocontenido (tokenizer y config en metadatos), basta un binario de llama.cpp.
- Razonamiento de texto desactivado para respuestas directas: con `--reasoning off` se obtiene un comportamiento predecible sin que la plantilla anteponga instrucciones de esfuerzo de razonamiento al turno de sistema.
- Servicio compatible con OpenAI endpoints: la etiqueta `endpoints_compatible` y el pipeline de text-generation permiten integrarlo en aplicaciones que consumen una API de chat estándar.
- Evaluación y benchmarking reproducible: los tres hashes SHA-256 (archivo, datos de tensor y plantilla de chat) permiten fijar exactamente los pesos y el comportamiento del prompt en experimentos comparativos.
- Despliegue con memoria cuantificada predecible: los 29 GB de pesos más la caché KV caben en una tarjeta única de 48 GB, lo que simplifica el dimensionado de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29 GB de pesos más la caché KV; la model card indica una necesidad de 48 GB de VRAM en una sola tarjeta.
- GPU recomendadas: tarjeta única con 48 GB de VRAM (por ejemplo, A6000, L40S, A40 o similares); no se recomienda repartir el modelo en 2×24 GB porque obliga a fragmentarlo (sharding).
- Uso en GPU de consumo: no cabe en tarjetas de 24 GB ni inferiores a Q8_0; no se publican cuantizaciones menores en este repositorio.
- Opciones de despliegue: llama.cpp / `llama-server` (comando documentado: `llama-server --model Qwen3.8-27B-Q8_0.gguf --parallel 4 --cont-batching --reasoning off`). Otras herramientas (vLLM, Ollama, TGI): no documentadas en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este) | 27,3 B | no disponible | GGUF Q8_0 (solo texto) | Apache 2.0 | Repo Hugging Face, 274 descargas |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | safetensors (bf16, con vision) | Apache 2.0 | Repo oficial de Qwen |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El GGUF es solo texto: el vision tower fue eliminado y no se publica `mmproj`, por lo que no acepta imágenes.
- Al activar el razonamiento, la plantilla de chat antepone una instrucción de esfuerzo de razonamiento al turno de sistema; esto cambia el comportamiento del modelo de forma no visible en la respuesta. Se recomienda usar explícitamente `--reasoning off` si no se desea ese efecto.
- La lista de tokens está rellenada hasta 248.320 entradas sobre 248.044 tokens reales; las entradas sobrantes son marcadores de posición, no vocabulario.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; no es posible evaluar su idoneidad para contextos largos o lenguas concretas a partir de esta ficha.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con las obligaciones de la licencia (inclusión del aviso de copyright y de la licencia). La licencia del base model se incluye sin cambios en el repositorio.
- Advertencia de producción: la cuantización Q8_0 es reproducible byte a byte solo si se fijan las versiones de llama.cpp y transformers indicadas; instalaciones sin pinnear pueden producir archivos distintos aunque los pesos sean idénticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oarbit-systems/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
