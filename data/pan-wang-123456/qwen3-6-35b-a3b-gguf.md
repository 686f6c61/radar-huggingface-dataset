# Pan-Wang-123456/Qwen3.6-35B-A3B-GGUF

## Resumen

Qwen3.6-35B-A3B-GGUF es una réplica de solo copia de seguridad del repositorio `unsloth/Qwen3.6-35B-A3B-GGUF`, que contiene una cuantización GGUF de un modelo de la familia Qwen 3.6 con arquitectura de mezcla de expertos (MoE), 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura "A3B"). El autor del repositorio aquí descrito no es el desarrollador original del modelo: se trata de un espejo creado para preservar la disponibilidad de los pesos en caso de que el repositorio de origen sea retirado o cambie de licencia.

El repositorio incluye únicamente dos ficheros: la cuantización `UD-Q4_K_M` (22,13 GB) y el proyector multimodal `mmproj-BF16.gguf` (0,90 GB), lo que indica que el modelo base es multimodal (acepta entrada de imagen además de texto). La cuantización UD (Unsloth Dynamic) aplica una precisión mixta por capa, con mayor bits para las capas más sensibles y menor para las menos críticas, y se ha generado usando una matriz de importancia (imatrix).

La relevancia de esta ficha es doble: por un lado, documenta un modelo MoE de tamaño medio-grande con contexto presumiblemente largo y capacidades multimodales; por otro, advierte de que la información disponible es muy escasa (la model card original no se ha copiado, solo la tabla de ficheros) y de que se trata de un espejo no oficial, por lo que muchos datos técnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según nomenclatura "A3B" (no confirmado en la model card) |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones por token (inferido de "A3B", no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (22,13 GB) y proyector multimodal BF16 (0,90 GB); otras cuantizaciones no incluidas en este espejo |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors reportado en metadatos de parámetros, pero el repo solo contiene GGUF) |

## Arquitectura y entrenamiento

La información disponible no permite describir en detalle la arquitectura interna del modelo. La nomenclatura "35B-A3B" y el tag `imatrix` sugieren un transformer con mezcla de expertos en el que se activan alrededor de 3.000 millones de parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 35B. El fichero `mmproj-BF16.gguf` confirma que el modelo incorpora un proyector multimodal para procesar imágenes, aunque no se especifica el codificador visual utilizado.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, las etapas de alineación (RLHF, DPO) ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). La cuantización UD-Q4_K_M se ha generado con una matriz de importancia, técnica habitual para preservar la calidad en las capas más sensibles al reducir la precisión.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de imágenes gracias al proyector `mmproj-BF16.gguf`.
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no confirmadas; la model card no enumera idiomas.
- Modo de pensamiento (etiquetas think): no confirmado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el repositorio puede servirse mediante la infraestructura de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M de 22,13 GB permite ejecutar el modelo en una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) usando llama.cpp u Ollama, con offloading parcial si es necesario.
- Asistente conversacional con entrada de imágenes: el proyector multimodal permite construir un chatbot que reciba capturas de pantalla, diagramas o fotografías y responda en texto.
- Inferencia en servidores sin GPU de gama alta: al ser un MoE con ~3B parámetros activos, el coste por token es inferior al de un modelo denso de 35B, lo que facilita su uso en CPU o en GPU con poca memoria.
- Archivado y preservación de pesos: el repositorio sirve como copia de seguridad de la cuantización de Unsloth, útil para equipos que necesiten reproducibilidad a largo plazo.
- Prototipado de aplicaciones multimodales: integración en pipelines de llama.cpp para tareas de descripción de imágenes, extracción de información de documentos escaneados o moderación visual.
- Evaluación comparativa de cuantizaciones: al disponer de la versión UD-Q4_K_M con imatrix, se puede medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con UD-Q4_K_M: aproximadamente 22-24 GB para cargar los pesos; añadir 1-2 GB para el proyector multimodal y el contexto KV.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para ejecución íntegra en GPU; A100 40 GB o H100 para mayor contexto y throughput.
- GPU de consumo: cabe en RTX 3090 y RTX 4090; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requeriría offloading parcial a CPU o una cuantización menor no incluida en este repo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere despliegue vía Hugging Face Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (este repo) | 34,66 B | ~3 B (inferido) | No disponible | Apache 2.0 | GGUF |
| Modelos densos de ~30-35B de la familia Qwen | No disponible | N/A | No disponible | Apache 2.0 (habitual) | Safetensors, GGUF |
| MoE abiertos de tamaño similar (p. ej. Mixtral 8x7B) | 46,7 B | ~12,9 B | 32k | Apache 2.0 | Safetensors, GGUF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Repositorio espejo no oficial: el autor no es el desarrollador del modelo y no ofrece garantías sobre la integridad o vigencia de los pesos.
- Model card original no incluida: la información sobre entrenamiento, idiomas, contexto y limitaciones es prácticamente inexistente.
- Riesgo de alucinación: inherente a los modelos generativos; no se han documentado evaluaciones específicas.
- Sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse en el repositorio de origen (`unsloth/Qwen3.6-35B-A3B-GGUF`) y en la licencia del modelo base original.
- Solo se incluye una cuantización (Q4_K_M): no hay versiones de mayor o menor precisión en este espejo.
- Compatibilidad de contexto: al no conocerse la longitud de contexto nativa, no se puede garantizar el comportamiento con ventanas largas.
- Fecha de creación futura (2026-12-10): conviene verificar la autenticidad y procedencia de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/Qwen3.6-35B-A3B-GGUF
- Repositorio de origen: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Commit de origen: `a483e9e6cbd595906af30beda3187c2663a1118c`
- Documentación de llama.cpp (para GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
