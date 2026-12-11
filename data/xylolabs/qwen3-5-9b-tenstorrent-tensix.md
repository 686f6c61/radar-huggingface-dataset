# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3.5-9B de Qwen Team, adaptada específicamente para su ejecución sobre aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publicación corre a cargo de Xylolabs, que aplica su propio pipeline de cuantización de bloques en coma flotante (block floating point, BFP) mediante GPTQ, disponible en el repositorio tensix-bfp-gptq. El objetivo es claro: permitir desplegar un modelo de 9.000 millones de parámetros con capacidades de imagen-texto sobre hardware NPU alternativo a las GPU convencionales, reduciendo el peso del checkpoint desde los 46,4 GB del repositorio completo hasta 7,9 GB en la variante BFP4.

El modelo base Qwen3.5-9B pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos según la cita del propio equipo. La ficha del pipeline es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen y texto. En esta versión, las capas de atención, las capas DeltaNet (mecanismo de atención lineal híbrida) y las capas MLP se cuantizan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores se mantienen en bf16 o float32.

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue de Qwen3.5 fuera del ecosistema CUDA; por otro, ofrece métricas de degradación por cuantización medidas en KL sobre texto inglés y coreano, lo que permite evaluar el compromiso entre tamaño y fidelidad antes de adoptar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y capas DeltaNet (atención lineal), más capas MLP; multimodal (image-text-to-text) |
| Parametros totales | 9 000 millones (heredados de Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el demo de Tensix referencia variantes de 128 y 128k tokens |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) en atención, DeltaNet y MLP; resto en bf16/float32; versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`; scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer híbrida que combina capas de atención estándar con capas DeltaNet, un mecanismo de atención lineal que reduce el coste computacional en secuencias largas. Sobre esta base, el pipeline de Xylolabs aplica cuantización GPTQ con formatos de bloque en coma flotante propios del hardware Tensix: `bfloat4_b` y `bfloat8_b`. La cuantización afecta a los pesos de atención, DeltaNet y MLP; el resto de tensores (por ejemplo, embeddings, normas y sesgos) permanecen en bf16 o float32 para preservar estabilidad numérica.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco describe innovaciones de decodificación especulativa ni de atención lineal más allá de la mención a DeltaNet. Lo que sí se documenta con precisión es la metodología de evaluación de la cuantización: se mide la divergencia KL respecto a BF16 sobre 16 312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entradas de imagen combinadas con texto.
- Procesamiento de lenguaje natural en inglés y coreano, según el conjunto de evaluación KL empleado.
- Razonamiento multi-turno mediante plantilla de chat (`apply_chat_template`), tal como se muestra en el ejemplo de ejecución.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Carga y verificación tensor a tensor con `pack_tensix.py` y `verify_grid.py`, incluyendo round-trip opcional con `--device`.
- Compatibilidad con Transformers para inferencia en GPU/CPU convencional usando los pesos de las carpetas no empaquetadas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking ni audio.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: el modelo permite ejecutar un transformer multimodal de 9B sobre Wormhole o Blackhole usando tt-metal v0.81.1, evitando la dependencia de GPU NVIDIA en entornos donde ya se dispone de hardware Tensix.
- Investigación en cuantización de bloques: los pares BFP4/BFP8 con métricas KL publicadas permiten estudiar el impacto de la precisión reducida en capas de atención lineal (DeltaNet) frente a MLP, comparando la degradación medida (0,03473 frente a 0,00074 de KL media).
- Prototipado de asistentes multimodales en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia coreana respalda el uso en tareas de generación y comprensión en ambos idiomas con la variante BFP8, que preserva mejor la fidelidad.
- Validación de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten a un equipo verificar que los pesos empaquetados en tiles Tensix coinciden con los publicados, un paso previo necesario antes de integrar el modelo en producción.
- Inferencia en memoria reducida: la variante BFP4 de 7,9 GB permite cargar el modelo en entornos con DRAM limitada del acelerador, útil para demos y pruebas de integración continua.
- Benchmarking de hardware alternativo: el modelo sirve como carga de trabajo de referencia para medir throughput y latencia de tt-metal en tareas de generación de texto con contexto de 128 tokens o 128k tokens, según las variantes del demo.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 7,962 | 0,03473 |
| BFP4 empaquetado (`bfp4-packed/`) | 9,374 | 0,03473 |
| BFP8 (`bfp8/`) | 11,422 | 0,00074 |
| BFP8 empaquetado (`bfp8-packed/`) | 12,833 | 0,00074 |

La evaluación KL cubre 16 312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP4 ocupa 7,962 GB empaquetada y 9,374 GB en tiles Tensix; la BFP8 ocupa 11,422 GB y 12,833 GB respectivamente. El repositorio completo son 46,4 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1 compilado según su INSTALLING.md.
- GPU de consumo: no se documenta soporte específico para GPU de consumo en la información disponible; la carga con Transformers y `device_map="auto"` en bf16 requeriría al menos ~18 GB de VRAM para el modelo base, aunque este dato no se confirma en la model card.
- Opciones de despliegue: tt-metal/ttnn/tt-forge para Tensix; Transformers (`AutoModelForCausalLM`) para las carpetas no empaquetadas; el demo `models/demos/blackhole/qwen36/demo/text_demo.py` con el filtro `traced_128 and not traced_128k`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix | 9B | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) | Cuantización BFP4/BFP8 con KL publicado |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache 2.0 | GPU/CPU convencional | Modelo base sin cuantizar |
| Versiones GGUF de Qwen3.5-9B | 9B | no disponible | Apache 2.0 | CPU/GPU con llama.cpp | Referencia Q4_K_M usada como límite de KL |

No se dispone de datos de rendimiento en tareas que permitan una comparación cuantitativa con alternativas; la comparación se limita a parámetros, licencia y hardware objetivo.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL media 0,03473 frente a 0,00074 en BFP8); para tareas sensibles a la fidelidad se recomienda BFP8.
- El modelo está optimizado para Tensix; su uso en GPU requiere las carpetas no empaquetadas y no se garantiza paridad de rendimiento con el despliegue nativo.
- No se documentan sesgos específicos del modelo base ni del proceso de cuantización en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos de 9B; no se han publicado evaluaciones de factualidad en esta ficha.
- Idiomas: la evaluación KL solo cubre inglés y coreano; el soporte de otros idiomas no está confirmado.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- El demo de Tensix requiere compilar tt-metal v0.81.1 y fijar `MESH_DEVICE`; la variante `traced_128k` queda excluida del filtro de pruebas indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/LICENSE
