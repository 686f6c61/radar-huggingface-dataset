# Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF

## Resumen

Qwen3-Coder-Next-Turbo-GGUF es una compilación cuantizada y podada del modelo Qwen/Qwen3-Coder-Next, publicada por Omega-Factory. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generación de código, con 67.586.931.456 parámetros totales y una ventana de contexto de 262.144 tokens. La versión "Turbo" reduce el peso en disco de 159,46 GB (BF16) a 41,80 GB en su cuantización Q4_K_M, un 73,8 % menos, mediante poda de expertos y cuantización posterior.

El modelo base es propiedad de Qwen (Alibaba) y se distribuye bajo licencia Apache 2.0. Omega-Factory añade valor al empaquetar los pesos en formato GGUF listo para llama.cpp, Ollama y llama-server, con verificación SHA-256 por archivo y evaluación emparejada contra el BF16 original. Es relevante para desarrolladores que necesitan desplegar un modelo de código grande en hardware con VRAM limitada sin renunciar a una ventana de contexto muy amplia.

La ficha se centra en la build GGUF, no en el modelo base original, ya que las especificaciones de arquitectura, cuantización y evaluación proceden de la model card de Omega-Factory.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 48 capas |
| Parámetros totales | 67.586.931.456 (67,59 B) |
| Parámetros activos | no disponible (la model card indica 512 expertos enrutados, top-10, reducidos a 432 tras poda) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q8_0, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next emplea una arquitectura transformer con mezcla de expertos (MoE): 48 capas y 512 expertos enrutados con top-10, que en esta build se reducen a 432 expertos tras la poda realizada por Omega-Factory. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación principal de esta build es el proceso de compresión en dos etapas: primero se podan expertos del modelo original y después se cuantiza el resultado. La model card aclara que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que se usa "quantized" como el más cercano aunque la derivación real incluya poda. Se incluyen dos niveles de cuantización (Q8_0 y Q4_K_M) con hashes SHA-256 por archivo y evaluación emparejada McNemar contra el BF16 de referencia.

## Capacidades

- Generación de texto y código en inglés, orientada a tareas de programación.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y MATH-500).
- Ventana de contexto de 262.144 tokens, adecuada para repositorios completos o conversaciones largas.
- Compatible con llama.cpp, llama-server y Ollama mediante los comandos incluidos en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona explícitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en inglés dentro de un IDE o CLI, ejecutándose con llama-server sobre GPUs de consumo o profesionales, gracias a la cuantización Q4_K_M de 41,80 GB.
- Análisis de repositorios completos: con 262.144 tokens de contexto, permite cargar varios archivos fuente en una sola pasada para tareas de revisión, refactorización o explicación de código.
- Generación de tests y documentación técnica: adecuado para producir pruebas unitarias y documentación a partir de fragmentos de código largos, manteniendo coherencia dentro de la ventana de contexto.
- Despliegue en entornos con VRAM limitada: la build Q4_K_M reduce el peso a 41,80 GB, lo que permite ejecución en configuraciones multi-GPU o en una sola GPU de gran capacidad, según el backend y el tamaño de la caché KV.
- Evaluación comparativa de cuantizaciones: los artefactos Q8_0 y Q4_K_M con hashes y resultados emparejados permiten reproducir experimentos de pérdida de precisión en tareas de código y matemáticas.
- Integración en pipelines de CI/CD: mediante llama-cli o llama-server se puede automatizar la generación de parches o la revisión de código en inglés, siempre que el equipo valide la calidad en su dominio.

## Benchmarks y rendimiento

Resultados de la evaluación emparejada publicada por Omega-Factory (200 ítems por tarea, decodificación greedy, seed 42):

| Variante | ARC-MC | GSM8K | MATH-500 | Tamaño en disco |
|---|---:|---:|---:|---:|
| Base-BF16 | 97,00 % | 94,00 % | 49,50 % | 159,46 GB |
| Q8_0 | 97,00 % (+0,00 pp) | 93,50 % (-0,50 pp) | 47,00 % (-2,50 pp) | 71,95 GB |
| Q4_K_M (recomendada) | 98,00 % (+1,00 pp) | 94,00 % (+0,00 pp) | 45,50 % (-4,00 pp) | 41,80 GB |

Desglose McNemar para Q4_K_M: ARC-MC 196/200 correctas (0 rotas, 2 arregladas, +1,00 pp); GSM8K 188/200 (3 rotas, 3 arregladas, +0,00 pp); MATH-500 91/200 (14 rotas, 6 arregladas, -4,00 pp). Para Q8_0: ARC-MC 194/200 (1/1, +0,00 pp); GSM8K 187/200 (3/2, -0,50 pp); MATH-500 94/200 (13/8, -2,50 pp). La model card advierte que los intervalos de confianza al 95 % cruzan cero en varias comparaciones, por lo que las diferencias no son estadísticamente separables del BF16 a este tamaño de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que el tamaño del artefacto es uso en disco, no VRAM medida; el requisito real depende de arquitectura, backend, batch y longitud de contexto. Como referencia, Q4_K_M ocupa 41,80 GB en disco y Q8_0 71,95 GB.
- GPU recomendadas: la model card menciona que la build se evaluó en un host con 2× NVIDIA H200. Para Q4_K_M se necesita al menos una GPU con suficiente VRAM para pesos más caché KV; con contexto largo, se recomienda multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) en Q4_K_M sin offloading parcial a CPU/RAM; no hay datos de rendimiento para ese escenario.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/...`) y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen3-Coder-Next-Turbo-GGUF (esta build) | 67,59 B (MoE, podado) | 262.144 | Apache 2.0 | GGUF Q4_K_M / Q8_0 | Poda de expertos + cuantización, evaluación emparejada |
| Qwen/Qwen3-Coder-Next (base) | 67,59 B (MoE) | 262.144 | Apache 2.0 | safetensors BF16 | Referencia sin comprimir, 159,46 GB |
| Otras builds GGUF del mismo base | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos de terceros en la información proporcionada |

No se han identificado en la información proporcionada alternativas comparables de otros autores con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La poda de expertos (de 512 a 432) puede alterar el comportamiento en dominios no cubiertos por las tres tareas evaluadas (ARC-MC, GSM8K, MATH-500); la evaluación emparejada es limitada a 200 ítems por tarea.
- MATH-500 muestra una caída de 4,00 pp en Q4_K_M con 14 ítems rotos frente a 6 arreglados, lo que sugiere cierta pérdida en razonamiento matemático.
- El modelo está etiquetado únicamente para inglés (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: no cuantificado en la model card; aplicable el riesgo habitual de los modelos generativos de código.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base en el enlace indicado por el autor.
- El tamaño del artefacto no equivale a VRAM: es necesario perfilar el consumo real con la longitud de contexto y el batch previstos antes de desplegar en producción.
- La build Q8_0 se distribuye en dos shards; hay que descargar ambos para reconstruir el archivo completo.
- El campo `base_model_relation` del Hub está marcado como "quantized" aunque la derivación real incluya poda; la model card lo aclara explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF
- Página de verificación y benchmarks de Omega Factory: https://omega-factory.ai/models/qwen3-coder-next-turbo-gguf-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
