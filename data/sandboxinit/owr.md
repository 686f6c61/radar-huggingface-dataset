# sandboxinit/Owr

## Resumen

Owr es una cuantización Q8_0 en formato GGUF del modelo multimodal Qwen3.5-0.8B, publicado por el usuario sandboxinit sobre el modelo base oficial Qwen/Qwen3.5-0.8B. El repositorio redistribuye los pesos cuantizados bajo licencia Apache 2.0, manteniendo la unidad de proyección visual (mmproj) del proyecto oficial ggml-org para habilitar la entrada de imágenes junto con texto.

El modelo base pertenece a la familia Qwen3.5 y es la variante más pequeña: un LM causal multimodal con codificador visual, arquitectura híbrida de 18 capas Gated DeltaNet (atención lineal) y 6 capas Gated Attention, un total de 24 capas y aproximadamente 873 millones de parámetros. Su longitud de contexto nativa es de 262.144 tokens y soporta modos de razonamiento ("thinking") y no-razonamiento.

Su relevancia práctica radica en que empaqueta todo en dos archivos GGUF (unos 0,8 GB el modelo de lenguaje y 116 MB el proyector visual), lo que permite ejecutar un modelo multimodal de contexto muy largo en hardware de consumo con llama.cpp, LM Studio u Ollama, algo poco habitual en modelos que combinan visión y ventanas de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrida: 18 capas Gated DeltaNet (atención lineal) + 6 capas Gated Attention (24 capas) |
| Parametros totales | 772.845.888 (metadatos Hub); ~873M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Q8_0 (llama.cpp build b13368) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Owr-Q8_0.gguf ~0,8 GB; mmproj-Qwen3.5-0.8B-Q8_0.gguf 116 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un LM causal multimodal (image-text-to-text) con un codificador visual acoplado mediante un proyector mmproj. Su columna vertebral es híbrida: 18 capas de Gated DeltaNet, una variante de atención lineal con estado recurrente tipo DeltaNet, y 6 capas de Gated Attention estándar intercaladas. Esta combinación reduce el coste computacional y de memoria del contexto largo respecto a un transformer clásico de atención completa, lo que explica que un modelo de ~873M de parámetros declare una ventana nativa de 262.144 tokens.

La cuantización de este repositorio se realizó con llama.cpp build b13368 (2026-12-16) partiendo del GGUF BF16 oficial de ggml-org/Qwen3.5-0.8B-GGUF: `llama-quantize Qwen3.5-0.8B-BF16.gguf Owr-Q8_0.gguf Q8_0`. El proyector visual es el mmproj Q8_0 oficial de ggml-org, reutilizado sin retoques. Los detalles de datos de entrenamiento (tokens, composición del dataset, ajuste por RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional.
- Comprensión de imágenes: procesa entradas image-text-to-text mediante el proyector visual incluido.
- Modo "thinking" y modo no-razonamiento (según la model card del modelo base).
- Contexto largo de hasta 262.144 tokens nativos, útil para documentos extensos y conversaciones multi-turno largas.
- Capacidad multimodal encadenada con razonamiento por pasos.
- Ejecución en runtimes GGUF compatibles con la arquitectura `qwen3_5` (llama.cpp, LM Studio, Ollama).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente en la información proporcionada.
- Idiomas concretos: no disponible.

## Casos de uso

- Análisis de documentos e imágenes en local: el modelo acepta imagen y texto y cuenta con 262.144 tokens de contexto, por lo que se puede usar para resumir informes extensos con gráficos o capturas incrustadas desde llama-server con `--mmproj`.
- Clasificación y extracción de información de capturas de pantalla o formularios escaneados: el proyector visual y el contexto largo permiten procesar lotes de imágenes con instrucciones textuales en una sola sesión.
- Asistente conversacional de bajo consumo: con ~0,8 GB de pesos Q8_0 cabe en portátiles sin GPU dedicada y sirve para chat multi-turno con historial largo.
- Descripción automática de imágenes y generación de alt-text en catálogos o CMS: la inferencia local evita enviar datos a servicios externos y mantiene entornos privados.
- Prototipado rápido de agentes multimodales en entornos de desarrollo: la compatibilidad con la arquitectura `qwen3_5` y el formato GGUF permite integrarlo en scripts con llama.cpp sin infraestructura de GPU.
- Análisis de capturas en pipelines de QA o monitorización visual: al admitir entrada image-text-to-text y modo "thinking", se puede encadenar la lectura de una captura con una pregunta de diagnóstico.
- Educación y demostraciones de visión-por-computadora: el tamaño reducido (0,9 GB de repo, incluyendo el mmproj) facilita desplegarlo en laboratorios y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: ~0,9 GB para los pesos del LM más ~116 MB del proyector visual; con overhead de contexto y runtime, alrededor de 1,5-2 GB para ventanas moderadas. Con el contexto completo de 262.144 tokens el consumo de memoria crece proporcionalmente al KV/estado recurrente, aunque la arquitectura Gated DeltaNet reduce ese coste respecto a atención completa.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; H100/A100 o RTX 4090 quedan sobredimensionadas para este modelo y solo tendrían sentido en escenarios de altísimo throughput o contexto completo.
- Compatibilidad con GPU de consumo: sí, en GPUs integradas o de gama de entrada desde ~2 GB de VRAM, y en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-hf sandboxinit/Owr:Q8_0`, `llama-server` con `-m Owr-Q8_0.gguf --mmproj mmproj-Qwen3.5-0.8B-Q8_0.gguf`), LM Studio, Ollama y otros runtimes GGUF que soporten la arquitectura `qwen3_5`. Otros motores (vLLM, TGI) no están listados en la información proporcionada para esta cuantización GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de ~0,8B en Q8_0, el rendimiento en hardware de consumo debería ser alto, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sandboxinit/Owr (Qwen3.5-0.8B Q8_0) | ~773M (metadatos); ~873M (card) | 262.144 | Sí (image-text-to-text) | Apache 2.0 | GGUF, repo 0,9 GB |
| Qwen/Qwen3.5-0.8B | ~873M | 262.144 | Sí | Apache 2.0 | Pesos originales en Hugging Face |
| ggml-org/Qwen3.5-0.8B-GGUF | ~873M | 262.144 | Sí (mmproj oficial) | Apache 2.0 | Múltiples cuantizaciones GGUF |
| Otros LMs multimodales pequeños de 2025-2026 | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia principal entre Owr y el GGUF oficial de ggml-org es que Owr empaqueta únicamente la cuantización Q8_0 con el mmproj Q8_0, mientras que el oficial ofrece más variantes. No se dispone de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Al ser una cuantización Q8_0, la precisión es ligeramente inferior a la del modelo BF16 original, aunque Q8_0 suele conservar el rendimiento del modelo a una pérdida mínima.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base hereda los del preentrenamiento de Qwen, que no están documentados aquí.
- Riesgo de alucinación: inherente a los LMs de ~0,8B de parámetros; el tamaño reducido aumenta el riesgo en tareas de conocimiento factual extenso.
- Limitaciones de contexto: aunque la ventana nativa es de 262.144 tokens, el uso del contexto completo en hardware de consumo eleva la memoria y reduce el throughput; conviene validar la calidad en ventanas muy largas.
- Idiomas soportados: no se ha especificado la lista de idiomas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, pero exige mantener avisos de atribución a Qwen y ggml-org, tal como indica la model card.
- Dependencia de runtime: la arquitectura `qwen3_5` requiere una versión reciente de llama.cpp (build b13368 o posterior) u otro runtime compatible; versiones antiguas no cargarán el modelo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria documentada del artefacto.
- No se dispone de información sobre tool calling, agentes o rendimiento en idiomas distintos del inglés en la información provided.

## Enlaces

- Hugging Face: https://huggingface.co/sandboxinit/Owr
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF oficial de ggml-org: https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
