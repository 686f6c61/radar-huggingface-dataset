# webmp3/Sakura-Qwen4-35B-A3B-GGUF

## Resumen

Sakura-Qwen4-35B-A3B-GGUF es una cuantización comunitaria en formato GGUF del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). El autor de esta ficha de cuantización es el usuario independiente webmp3, que no tiene relación oficial con el autor upstream. El modelo base emplea una arquitectura de mezcla de expertos (MoE) denominada `qwen4_moe`, con 56.376.690.560 parámetros totales y una designación comercial de 35B con 3B activos.

El propósito de esta release es ofrecer una versión comprimida del checkpoint original (112,8 GB en BF16 GGUF) reducida a 28,9 GB mediante cuantización Q3_K_M, lo que representa un 74 % menos de tamaño. Esto permite desplegar el modelo en hardware más modesto usando llama.cpp, LM Studio u Ollama, manteniendo la estructura válida del archivo GGUF y habiendo superado una prueba real de inferencia.

La relevancia de esta ficha reside en que permite a desarrolladores e investigadores evaluar el modelo sin necesidad de descargar el checkpoint completo en BF16. No obstante, el autor no aporta benchmarks de calidad, perplejidad ni puntuaciones de código, por lo que cualquier evaluación de rendimiento debe realizarse de forma empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (mezcla de expertos, transformer) |
| Parametros totales | 56.376.690.560 (56,8 B) |
| Parametros activos | 3 B (según designación A3B del nombre) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, pero no se especifica el máximo) |
| Tipos de cuantizacion | Q3_K_M (único publicado en esta release) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como formato fuente del modelo original) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura de mezcla de expertos (`qwen4_moe`) con 56,8 B de parámetros totales y aproximadamente 3 B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El checkpoint original se distribuye en safetensors y en BF16 GGUF (112,8 GB).

Esta release concreta no entrena ningún modelo: realiza una **requantización de un GGUF existente**. Parte del archivo `Qwen4-35B-A3B-BF16.gguf` del repositorio `unsloth/Qwen4-35B-A3B-GGUF` (commit `3ef64303abd0e81681d257437fc35d1ab0d49519`, SHA-256 verificado) y aplica el preset Q3_K_M de llama.cpp. No se ejecutó calibración con matriz de importancia. Como es habitual en llama.cpp, algunos tensores se conservan en mayor precisión: el archivo contiene 22 tensores BF16, 1 F16, 335 F32, 377 Q3_K, 1 Q4_0, 167 Q4_K, 8 Q5_K y 1 Q6_K. La prueba de inferencia se realizó con el build `b12973-59b716523` de llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO, ya que la model card de esta cuantización no los detalla.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (etiqueta `conversational` en los tags).
- Entrada de imágenes mediante el proyector visual `mmproj-F16.gguf` (0,9 GB), copiado sin cambios del repositorio de unsloth; el autor advierte que la entrada de imágenes **no ha sido probada** en esta release.
- Compatibilidad con endpoints de tipo OpenAI a través de `llama-server` (`/v1`).
- Ejecución local mediante llama.cpp, LM Studio y Ollama.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documentan modos especiales de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- **Despliegue local en estaciones de trabajo con GPU de gama alta de consumo**: el archivo Q3_K_M de 28,9 GB puede cargarse con llama.cpp en equipos con suficiente VRAM o mediante offloading parcial a RAM, permitiendo experimentar con un MoE de 56,8 B sin infraestructura de centro de datos.
- **Prototipado de asistentes conversacionales bilingües inglés-chino**: el modelo declara soporte para `en` y `zh`, por lo que encaja en productos de atención al cliente o chat que operen en esos dos idiomas.
- **Servicio compatible con la API de OpenAI en local**: mediante `llama-server -hf webmp3/Sakura-Qwen4-35B-A3B-GGUF:Q3_K_M -c 8192 --port 8080` se expone un endpoint `/v1` que permite conectar herramientas existentes sin reescribir la integración.
- **Evaluación comparativa de cuantizaciones**: investigadores que quieran medir la degradación de calidad de Q3_K_M frente al BF16 original pueden usar esta release como punto de partida, sabiendo que el autor no aporta métricas de referencia.
- **Procesamiento de documentos con imágenes en local**: usando `llama-mtmd-cli` con el proyector `mmproj-F16.gguf` se puede intentar descripción de imágenes, aunque el autor no garantiza resultados al no haber probado esa ruta.
- **Integración en LM Studio u Ollama para pruebas de usuario final**: al estar disponible en el catálogo de Hugging Face, se puede descargar y cargar desde estas herramientas gráficas para demos internas, siempre que la versión incluya un llama.cpp que soporte `qwen4_moe`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación de código, perplejidad ni calidad salvo que se liste un valor medido, y no lista ninguno. La única verificación aportada es que la estructura GGUF es válida y que cada archivo se cargó en llama.cpp y generó texto al menos una vez.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q3_K_M ocupa 28,9 GB en disco; para carga completa en GPU se necesitan al menos ~29-30 GB de VRAM, más overhead de contexto (el ejemplo usa 8192 tokens).
- **GPU recomendadas**: A100 40 GB, H100, RTX A6000 48 GB o configuraciones multi-GPU. En GPUs de 24 GB (RTX 4090, 3090) no cabe completo y requiere offloading parcial a RAM del sistema.
- **Consumer GPU**: no cabe en una sola GPU de consumo de 24 GB sin offloading; sí es viable en equipos con 32 GB o más de VRAM (por ejemplo, RTX 5090 si el soporte de llama.cpp está actualizado).
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), LM Studio y Ollama. No se documenta soporte para vLLM ni TGI en esta release.
- **Latencia y throughput**: no disponibles. Al ser un MoE con ~3 B activos, la inferencia debería ser más rápida que un denso de 56,8 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización disponible | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B-GGUF (esta ficha) | 56,8 B totales / ~3 B activos | no disponible | Q3_K_M (28,9 GB) | apache-2.0 | Requantización comunitaria, sin benchmarks |
| Qwen/Qwen4-35B-A3B (original) | 56,8 B totales / ~3 B activos | no disponible | safetensors, BF16 GGUF (112,8 GB) | apache-2.0 | Checkpoint oficial upstream |
| unsloth/Qwen4-35B-A3B-GGUF | 56,8 B totales / ~3 B activos | no disponible | BF16 y presumiblemente otras | apache-2.0 | Fuente del GGUF requantizado; incluye `mmproj-F16.gguf` |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- **Sin métricas de calidad**: el autor no aporta benchmarks, perplejidad ni evaluaciones de código; no se puede afirmar que Q3_K_M preserve la calidad del BF16 original.
- **Cuantización agresiva**: Q3_K_M es una cuantización de 3 bits con mezcla de tipos; es esperable cierta degradación respecto al BF16, especialmente en tareas de razonamiento y código.
- **Sin calibración por matriz de importancia**: el proceso no usó importance matrix, lo que puede afectar más a la calidad que una cuantización calibrada.
- **Entrada de imágenes no probada**: el proyector visual se copia sin cambios, pero el autor no ha validado la ruta multimodal en esta release.
- **Idiomas limitados**: solo se declaran inglés y chino; no hay soporte documentado de castellano.
- **Sesgos y alucinaciones**: no se documentan sesgos conocidos ni tasas de alucinación; al ser una cuantización sin evaluación, estos riesgos heredan los del modelo base, que no se detallan aquí.
- **Compatibilidad de herramientas**: requiere versiones de llama.cpp, LM Studio u Ollama que soporten la arquitectura `qwen4_moe`; versiones antiguas fallarán al cargar.
- **Licencia**: apache-2.0 permite uso comercial y redistribución con atribución, pero el autor recuerda que los autores upstream conservan su licencia y atribución.
- **Release incompleta**: no se incluyen Q2_K, Q4_K_M ni Q5_K_M en esta instantánea.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo original en el commit referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Repositorio GGUF de unsloth (fuente del BF16 y del proyector visual): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
