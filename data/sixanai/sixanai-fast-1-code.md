# SixanAI/SixanAI-Fast-1-CODE

## Resumen
SixanAI Fast 1 — Coding Edition (`sixanai-fast1-code`) es un modelo afinado para generacion de codigo y tareas de ingenieria de software por SixanAI, construido sobre el modelo base `google/gemma-4-E2B-it`. Ha sido entrenado en `BFloat16` nativo con DoRA (una variante de LoRA) y las librerias `TRL` y `PEFT` de Hugging Face, y esta orientado a generacion de codigo, depuracion, consultas SQL, diseno de algoritmos y explicaciones tecnicas en varios lenguajes.

El modelo se distribuye en dos formatos principales: pesos completos fusionados en `safetensors` (`BFloat16`, 10.2 GB) y una cuantizacion `Q4_K_M` en GGUF de 3.42 GB lista para inferencia local en CPU/GPU, ademas de un `Modelfile` para Ollama. La licencia es Apache 2.0.

Es importante senalar que el modelo esta **deprecado y archivado**: ha sido sustituido por `SixanAI/SixanAI-Fast-1.2-CODE`, que segun la model card mejora GSM8K (+10.16% strict, +4.17% flexible), IFEval (+4.25% prompt strict, +3.24% inst strict) y TruthfulQA (+3.01%). El repositorio se mantiene publico por archivado y compatibilidad hacia atras.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base `google/gemma-4-E2B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), Q4_K_M (GGUF oficial); Q2_K a Q8_0/F16 en repositorio de la comunidad |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; sin listado detallado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16), GGUF (Q4_K_M, y cuantizaciones comunitarias), `Modelfile` para Ollama |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Transformer de Gemma 4 E2B (`google/gemma-4-E2B-it`). El ajuste fino se realizo con DoRA (Weight-Decomposed Low-Rank Adaptation) en `BFloat16` nativo, empleando `TRL` y `PEFT` de Hugging Face. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La mezcla de entrenamiento declarada cubre datos de instruccion, depuracion y repositorios de codigo abierto en Python, Rust, C++, JavaScript/TypeScript, Go, Java, SQL y Shell, complementada con datos de instruccion multilingue de calidad para explicaciones tecnicas. El modelo esta disenado como una variante "low-latency" sobre el backbone compacto Gemma 4 E2B para ejecucion local rapida.

## Capacidades
- Generacion de codigo en multiples lenguajes: Python, Rust, C++, JavaScript/TypeScript, Go, Java, SQL y Shell.
- Deposicion y explicacion de fragmentos de codigo y diseno de algoritmos (segun la model card, por ejemplo una busqueda binaria en Rust con analisis de complejidad).
- Consultas SQL y tareas de ingenieria de software en general.
- Explicaciones tecnicas multilingues con precision gramatical.
- Pipeline de text-generation; soporte de chat mediante `apply_chat_template`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible (aunque la etiqueta `image-text-to-text` aparece en los metadatos de Hugging Face, la model card no documenta capacidades de vision).

## Casos de uso
- Autocompletado y generacion de codigo en el editor: el modelo esta especializado en generacion de codigo de baja latencia y su variante GGUF Q4_K_M (3.42 GB) permite ejecucion local en portatiles, lo que es adecuado para asistentes de codigo integrados en IDE sin depender de la nube.
- Explicacion y documentacion de codigo: el ajuste incluye datos de instruccion multilingue orientados a explicaciones tecnicas, de modo que el modelo puede redactar docstrings y explicaciones de complejidad (la propia model card incluye un ejemplo de busqueda binaria en Rust con tiempo de ejecucion).
- Generacion de consultas SQL: el entrenamiento incluye SQL como lenguaje objetivo, lo que permite usarlo para traducir descripciones en lenguaje natural a consultas SQL y para explicarlas.
- Depuracion asistida: la mezcla de entrenamiento incluye datos de depuracion, por lo que el modelo puede analizar errores de compilacion o excepciones y proponer correcciones en los lenguajes soportados.
- Prototipado local con Ollama: el repositorio incluye un `Modelfile` listo para usar con `ollama create` y `ollama run`, lo que permite tener un asistente de codigo local en unos minutos.
- Integracion en endpoints compatibles con la API de `text-generation-inference`: las etiquetas del repositorio incluyen `endpoints_compatible` y `text-generation-inference`, lo que facilita el despliegue detras de infraestructura de inferencia estandar.
- Nota de produccion: dado que el modelo esta archivado y sustituido por `SixanAI/SixanAI-Fast-1.2-CODE`, los nuevos desarrollos deberian evaluar la version 1.2 en lugar de esta, reservando la 1.0 para compatibilidad hacia atras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks absolutos en la informacion disponible. La unica referencia cuantitativa es la comparacion de la version sucesora (`SixanAI/SixanAI-Fast-1.2-CODE`) frente a esta, segun la model card:

| Metrica | Mejora de la version 1.2 frente a la 1.0 |
|---|---|
| GSM8K (strict) | +10.16% |
| GSM8K (flexible) | +4.17% |
| IFEval (prompt strict) | +4.25% |
| IFEval (inst strict) | +3.24% |
| TruthfulQA | +3.01% |

## Requisitos de hardware
- Inferencia con pesos completos `BFloat16` (10.2 GB): requerira del orden de 12-14 GB de VRAM asumiendo pesos mas cache KV y overhead de ejecucion (estimacion no oficial).
- Inferencia con GGUF `Q4_K_M` (3.42 GB): cabe en GPU de consumo de 6-8 GB (por ejemplo RTX 3060, RTX 4060, RTX 4070) y puede ejecutarse en CPU.
- Cuantizaciones `Q2_K` a `Q8_0`/`F16` disponibles en el repositorio de la comunidad `mradermacher/SixanAI-Fast-1-CODE-GGUF`, lo que amplia el rango de memoria segun calidad deseada.
- Opciones de despliegue: Hugging Face `transformers`, Ollama (con el `Modelfile` incluido), llama.cpp (via GGUF), `text-generation-inference` (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor describe el modelo como "low-latency" y "high-throughput", pero sin cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixanAI Fast 1 CODE (este modelo) | no disponible | no disponible | Deprecado / archivado | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SixanAI Fast 1.2 CODE | no disponible | no disponible | Activo | Apache 2.0 (presumible, misma serie) | Hugging Face |
| SixanAI Fast 1 (general) | no disponible | no disponible | Activo | Apache 2.0 (presumible, misma serie) | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Activo | Apache 2.0 | Hugging Face |

Los datos de parametros y contexto de los modelos comparables y del base no estan disponibles en la informacion proporcionada; no se incluyen cifras que no aparezcan en las fuentes.

## Limitaciones y advertencias
- **Modelo deprecado**: el propio autor lo marca como archivado y sustituido por `SixanAI/SixanAI-Fast-1.2-CODE`, con mejoras medibles en GSM8K, IFEval y TruthfulQA. Usarlo en nuevo codigo de produccion no esta recomendado.
- Sesgos conocidos: no se documentan en la model card; los sesgos del modelo base Gemma 4 se heredan por el ajuste fino.
- Riesgo de alucinacion: es esperable en generacion de codigo y explicaciones tecnicas; no se aportan datos de TruthfulQA para esta version.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni el listado de idiomas soportados, solo la etiqueta `multilingual`.
- Licencia: Apache 2.0, sin restricciones adicionales declaradas para uso comercial en la informacion disponible; el autor remite a `LICENSE` y `TERMS.md` (Responsible Use Guidelines) y a `NOTICE` para la atribucion del modelo base de Google.
- Los pesos completos son de 10.2 GB en `BFloat16`; en hardware limitado es necesario usar la cuantizacion GGUF, con la perdida de calidad que ello implica.
- La etiqueta `image-text-to-text` presente en los metadatos de Hugging Face no esta respaldada por la model card; no asumir capacidades de vision.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Version sucesora (SixanAI Fast 1.2 CODE): https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
- Version general (SixanAI Fast 1): https://huggingface.co/SixanAI/SixanAI-Fast-1
- Cuantizaciones GGUF de la comunidad: https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Los resultados de busqueda web proporcionados no incluyen enlaces relevantes sobre este modelo; el unico resultado devuelto no guarda relacion con el.
