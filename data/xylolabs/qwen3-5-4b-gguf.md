# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3.5-4B desarrollado por el equipo Qwen de Alibaba. Esta conversión, publicada por Xylolabs, empaqueta los pesos originales en formato Q4_K_M para su uso con llama.cpp, lo que permite ejecutar un modelo de 4.205.751.296 parámetros en hardware de consumo con un peso de tan solo 2,910 GB. El modelo base emplea una arquitectura híbrida que combina Gated Delta Networks con mezcla de expertos dispersa (MoE), según la model card del autor original.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar localmente un modelo de la familia Qwen3.5 con capacidades multimodales (los ficheros mmproj permiten entrada de visión) y una ventana de contexto declarada de 256K tokens. El repositorio incluye además una matriz de importancia (imatrix) que mejora la fidelidad de la cuantización, con una divergencia KL de 0,009382 frente a BF16 en WikiText-2 y un 95,235% de acuerdo top-1.

La licencia Apache 2.0 y la compatibilidad con llama.cpp, junto con los 2.267 descargas registradas, lo sitúan como una opción atractiva para desarrolladores que necesitan inferencia local sin depender de infraestructura en la nube. No obstante, la información pública disponible sobre el modelo base es limitada en cuanto a benchmarks y detalles de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks + mezcla de expertos dispersa (MoE), según model card del autor original |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantización | Q4_K_M (con fichero imatrix asociado); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (etiquetas del repo); la model card del base menciona 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para multimodal |

## Arquitectura y entrenamiento

La model card del modelo base describe una arquitectura híbrida que combina Gated Delta Networks con mezcla de expertos dispersa, orientada a obtener inferencia de alto rendimiento con latencia y coste reducidos. Se trata de un enfoque que se aparta del transformer denso clásico y busca eficiencia en el cómputo. El modelo base se presenta como un fundamento unificado de visión y lenguaje, con entrenamiento de fusión temprana sobre tokens multimodales que, según el autor, alcanza paridad con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual.

En cuanto al entrenamiento, la model card menciona un escalado de aprendizaje por refuerzo (RL) en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, así como una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se especifican en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La conversión a GGUF excluye el módulo de predicción multi-token, según advierte el autor de la cuantización.

## Capacidades

- Generación de texto conversacional y no conversacional.
- Razonamiento, código y matemáticas (capacidades heredadas del modelo base Qwen3.5-4B).
- Comprensión visual: los ficheros mmproj permiten entrada de imágenes mediante llama-mtmd-cli.
- Soporte multilingüe amplio según la model card del base (201 idiomas y dialectos), aunque las etiquetas del repo solo declaran en y ko.
- Compatibilidad con tool calling y function calling a través de llama.cpp con `--jinja`.
- Capacidades de agente y razonamiento multi-paso, según los highlights del modelo base.
- Modo de pensamiento (thinking mode) probable por la familia Qwen3.5, aunque no se detalla explícitamente en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens, adecuado para despliegues en estaciones de trabajo con una sola GPU de 24 GB.
- Análisis de documentos extensos: con 256K de contexto y cuantización Q4_K_M de 2,9 GB, permite procesar contratos, informes o bases de código completas en local sin enviar datos a la nube.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse con llama.cpp y soportar tool calling mediante `--jinja`, puede integrarse en pipelines de CI/CD o IDE locales donde no se permite salida a internet.
- Procesamiento multimodal de imágenes: usando `llama-mtmd-cli` con el fichero mmproj, se pueden describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas.
- Prototipado rápido en investigación: el tamaño reducido (2,9 GB) y la licencia Apache 2.0 permiten experimentar con fine-tuning o evaluación sin costes de licencia.
- Despliegue en hardware de consumo: cabe en RTX 4090, RTX 3090, RTX 5090 y equipos con memoria unificada (Mac Studio, DGX Spark), lo que facilita demos y pruebas de concepto.
- Atención al cliente automatizada en coreano e inglés: las etiquetas del repo declaran soporte para en y ko, útil para mercados de habla coreana.

## Benchmarks y rendimiento

La model card de la cuantización proporciona métricas de fidelidad frente a BF16, no benchmarks de tareas:

| Métrica | Q4_K_M |
|---|---|
| Tamaño | 2,910 GB |
| WikiText-2 KL | 0,009382 |
| WikiText-2 top-1 | 95,235% |
| Chat KL | 0,008959 |
| Chat top-1 | 95,451% |
| Held-out KL | 0,010765 |
| Held-out top-1 | 95,088% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el fichero Q4_K_M; añadir ~0,4-0,7 GB si se usa el mmproj para visión.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300, RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 5090 (32 GB) con contexto de 256K según la tabla del autor.
- Opciones de despliegue: llama.cpp (build específico indicado en la model card), llama-cli, llama-mtmd-cli para multimodal; compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF | 4.205.751.296 | 256K | Apache 2.0 | GGUF | Cuantización Q4_K_M con imatrix |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | 256K | Apache 2.0 | Safetensors | Pesos originales, compatible con Transformers, vLLM, SGLang |
| Otras cuantizaciones GGUF del mismo base | 4.205.751.296 | 256K | Apache 2.0 | GGUF | La model card menciona comparaciones con AtomicChat, LocalScribe, Unsloth, bartowski, ggml-org y otros |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de fidelidad respecto a BF16 (KL de ~0,009 en WikiText-2), aceptable para la mayoría de usos pero no ideal para tareas de alta precisión.
- El módulo de predicción multi-token está excluido del fichero GGUF, lo que puede afectar al rendimiento en decodificación especulativa.
- Las etiquetas del repo solo declaran inglés y coreano; el soporte de 201 idiomas del base no está verificado en esta cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El contexto de 256K requiere hardware con memoria suficiente; en GPUs de 24 GB puede ser necesario reducir el contexto efectivo.
- La fecha de creación del repo (2026-11-14) y actualización (2026-12-07) indican un modelo reciente con posible evolución en la documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks comparativos: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
