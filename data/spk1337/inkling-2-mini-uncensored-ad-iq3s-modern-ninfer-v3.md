# SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3

## Resumen

Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3 es una conversión nativa al formato NInfer del modelo Inkling-2-Mini de Thinking Machines, partiendo de los pesos premergeados AD-IQ3_S de AtomicChat en formato GGUF. El autor de la conversión es SPK1337, dentro de su colección de modelos optimizados para inferencia local en RTX 4090 bajo Windows. No se trata de un entrenamiento nuevo, sino de un empaquetado que integra pesos cuantizados, proyector de visión Q8, y dos drafters de decodificación especulativa (DFlash2 y DSpark) en un único artefacto de 14,9 GB.

El modelo resuelve el problema de desplegar un modelo multimodal con contexto largo y soporte de tool calling en una GPU de consumo de 24 GB, con un runtime propietario (NInfer v3) que expone una API compatible con OpenAI. Los benchmarks publicados se centran en rendimiento de decodificación y resistencia en tareas de codificación agéntica, no en precisión de benchmarks académicos.

La relevancia actual radica en que combina cuantización IQ3_S agresiva, decodificación especulativa con aceptación de draft del 62,65% y contexto configurable hasta 196.608 tokens, todo sobre hardware consumer. No obstante, carece de validación en benchmarks estándar (HumanEval, SWE-bench) y de comparación A/B contra la variante Rank-1 del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; se infiere transformer multimodal, sin confirmar) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 196.608 tokens configurados en pruebas; 256K no validado |
| Tipos de cuantización | IQ3_S (premergeada, origen AtomicChat); KV cache RK8V4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (metadatos del origen; el proyector de visión no declara licencia separada) |
| Formato de pesos | .ninfer (contenedor nativo NInfer v3; no safetensors ni GGUF directamente) |

| Parámetro adicional | Valor |
|---|---|
| Tamaño del artefacto | 14.922.531.840 bytes (13,90 GiB) |
| SHA-256 | 40c941ffa1a157bbc1ccad5b09b3054ec91be0a46e3ce69a6432fadde7c3d5f2 |
| Runtime probado | NInfer RTX 4090 v0.1.8 (revisión 71b5582bc7b80edf362fa0d2dc605ca980c927d1) |
| Hardware de referencia | RTX 4090 24 GB, Windows |
| Drafters incluidos | DFlash2 (K7) y DSpark (K3); no combinables |
| Componentes | Texto, proyector de visión Q8, DFlash2, DSpark |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling-2-Mini en la documentación proporcionada: no se especifica si es un transformer denso, un MoE, un modelo híbrido o SSM. La model card solo indica que el pipeline es image-text-to-text, lo que confirma capacidades multimodales (visión + texto). El artefacto incluye un proyector de visión Q8 procedente de ggml-org.

El entrenamiento del modelo base corresponde a Thinking Machines (commit c9d028302cd0f035fdf8e7e91f089a4ce94d2195); esta conversión no añade entrenamiento nuevo. Los pesos provienen de la cuantización AD-IQ3_S de AtomicChat (commit c5667da36fe35da026fbee394d00547a921e98ab), y los drafters de Unsloth (DSpark) e incoai (DFlash2). La innovación técnica del artefacto es la integración de decodificación especulativa con dos drafters alternativos, caché KV RK8V4 y residency de expertos en dispositivo, empaquetados en un contenedor nativo que evita aplicar adaptadores Rank-1 en tiempo de ejecución. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento general (heredadas del modelo base).
- Codificación: probado en tareas agénticas con operaciones de fichero y tests funcionales (946 tool calls, cero errores de herramienta en la ejecución DFlash2 K7 fixed).
- Tool calling / function calling: soportado y validado en las pruebas de resistencia.
- Razonamiento multi-paso orientado a agentes: 115/115 tareas resueltas en ventana de 900 s (familias de tareas repetidas, no problemas únicos).
- Visión image-text-to-text: incluye proyector Q8; precisión de visión no cualificada por separado.
- Contexto largo: probado con prompts de hasta 163.047 tokens reales.
- Salida estructurada: flag `--structured-output` en el runtime.
- Capacidades multilingües: no disponibles (no declaradas).
- Modo "uncensored": identificador del modelo de origen, no garantía de comportamiento de rechazo.

## Casos de uso

- Codificación agéntica local: el modelo resuelve tareas de repositorio sintético con operaciones de fichero y tests funcionales en una RTX 4090, con 267,70 tok/s de decodificación en perfil DFlash2 K7 fixed. Adecuado para desarrolladores que quieren un agente de código sin depender de la nube.
- Asistente de código en IDE con contexto de repositorio: con 163.047 tokens de prompt probados y prefill de 4.489,69 tok/s, permite cargar fragmentos amplios de código y documentación en una sola petición.
- Automatización de pipelines con tool calling: los 946 tool calls sin errores en la prueba de resistencia indican fiabilidad para orquestar herramientas en flujos de CI/CD locales.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con proyector Q8 permite extraer información de capturas, diagramas o PDFs renderizados, aunque la precisión de visión no está cualificada.
- Inferencia local con API compatible OpenAI: el runtime expone `/v1`, lo que permite sustituir endpoints remotos por un servidor local en 127.0.0.1:8080 en herramientas existentes.
- Prototipado de agentes con contexto largo: la ventana de 196.608 tokens configurada permite mantener historiales de conversación y estado de herramienta extensos sin truncar.
- Evaluación de decodificación especulativa: útil para investigadores que comparan DFlash2 K7 frente a DSpark K3 en hardware consumer (267,70 vs 235,03 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible. Los datos publicados son mediciones locales de rendimiento:

| Perfil | Resueltas en 900 s | Decode tok/s |
|---|---:|---:|
| DFlash2 K7 fixed | 115/115 | 267,70 |
| DSpark K3 fixed | 105/105 | 235,03 |
| DFlash2 K7 adaptive | 105/105 | 236,54 |
| DSpark K3 adaptive | 105/105 | 233,50 |
| Sin drafter | 69/69 | 133,50 |

| Prompt real (tokens) | DFlash2 K7 decode tok/s | DSpark K3 decode tok/s | DFlash2 prefill tok/s |
|---:|---:|---:|---:|
| 60 | 250,91 | 230,62 | 1.226,39 |
| 34.497 | 187,50 | 193,10 | 6.670,76 |
| 163.047 | 162,05 | 148,82 | 4.489,69 |

Aceptación de draft DFlash2 K7 fixed: 62,65%. Prueba de cribado de seis tareas: 6/6 en 38,91 s a 274,90 tok/s. Estas cifras son cargas locales, no benchmarks estándar, y no demuestran superioridad sobre la variante Rank-1.

## Requisitos de hardware

- VRAM: el artefacto ocupa 13,90 GiB en disco, pero el tamaño de fichero no equivale a VRAM pico. Con contexto de 8.192 tokens y KV RK8V4 cabe en 24 GB; contextos de 163.047 tokens requieren gestión cuidadosa de memoria.
- GPU recomendada: RTX 4090 24 GB (única validada, sm89, CUDA, Windows).
- GPU consumer: sí, en RTX 4090. No hay validación en otras GPU consumer.
- Despliegue: exclusivamente runtime NInfer v0.1.8 (`ninfer-serve.exe`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 267,70 tok/s decode (DFlash2 K7 fixed), 235,03 tok/s (DSpark K3 fixed), 133,50 tok/s sin drafter; prefill hasta 6.670,76 tok/s en prompt de 34.497 tokens.
- Concurrencia: `--max-concurrency 1` en las pruebas; residency de expertos en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AD-IQ3S NInfer v3) | no disponible | 196.608 (probado) | 267,70 tok/s decode en RTX 4090 | Apache-2.0 | Hugging Face, runtime NInfer |
| Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3 (mismo autor) | no disponible | no disponible | no disponible (sin A/B publicado) | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base, Thinking Machines) | no disponible | no disponible | no disponible | Apache-2.0 (según metadatos) | Hugging Face |
| Inkling-2-Mini-GGUF (ggml-org) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros ni de benchmarks comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sin benchmarks académicos: HumanEval, SWE-bench, MMLU y precisión de visión no están establecidos para este artefacto.
- Sin comparación A/B contra la variante Rank-1 del mismo autor; no se puede afirmar superioridad.
- Contexto de 256K no validado; solo 196.608 tokens configurados y 163.047 probados.
- Dependencia total del runtime NInfer v0.1.8, propietario y solo para RTX 4090/Windows; no hay portabilidad a otros backends.
- El término "Uncensored" identifica el modelo de origen y no garantiza comportamiento de rechazo; riesgo de contenido inapropiado en producción.
- Riesgo de alucinación no cuantificado; el código generado debe probarse en sandbox.
- Idiomas soportados no declarados; no hay garantía de calidad multilingüe.
- Licencia del proyector de visión sin declaración separada; revisar derechos upstream antes de uso comercial.
- Las cifras de "tareas resueltas" incluyen familias repetidas, no problemas únicos de benchmark.
- Bind por defecto a localhost; exponer el servidor sin control de acceso es inseguro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3
- Descarga directa del artefacto: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3/resolve/main/Inkling-2-Mini-Uncensored-AD-IQ3S-Vision-DSpark-DFlash2-ninfer-v3.ninfer
- Runtime NInfer RTX 4090 v0.1.8: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.8
- Proyecto NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Catálogo de modelos: https://spk-c.github.io/ninfer-all-rtx4090/models.html
- Colección del autor: https://huggingface.co/collections/SPK1337/ninfer-rtx-4090-local-llm-models-6b0aa2a573427605f5acb6f8
- Variante Rank-1 del mismo autor: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Pesos premergeados (AtomicChat): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/tree/c5667da36fe35da026fbee394d00547a921e98ab
- Proyector de visión (ggml-org): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/tree/0bdc580634ceac4c4d921f452777bf44228de9af
- DSpark (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/8078d149286eec7193795413b9e0643da6d11fa1
- DFlash2 (incoai): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2/tree/4f9088ea66c21f2b99ed657d1941c306b03e84d2
