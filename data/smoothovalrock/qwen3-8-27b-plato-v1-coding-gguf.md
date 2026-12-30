# smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF

## Resumen

Qwen3.8-27B-Plato-v1-Coding-GGUF es una cuantización en formato GGUF publicada por el usuario smoothovalrock el 27 de diciembre de 2026, derivada del modelo base Qwen/Qwen3.8-27B. El paquete se cataloga como "coding" y "reasoning", y se distribuye preparado para su uso directo en llama.cpp, Ollama y LM Studio, además de incluir un proyector multimodal (`mmproj-F16.gguf`) que habilita el pipeline image-text-to-text. El repositorio pesa 45,0 GB y contiene el conjunto de pesos completos con 27.320.697.856 parámetros.

La relevancia del release radica en que se trata de una cuantización "baked", es decir, con los ajustes del creador ya integrados en los GGUF ficheros, junto con un LoRA opcional (toggle Heretic, de rango 2) para desactivar comportamientos de rechazo cuando se carga mediante llama-server con la opción `--lora`. El autor publica únicamente métricas comparativas propias frente a una versión "stock" de Unsloth del mismo modelo, sin documentar qué evals, datasets o protocolos de entrenamiento se utilizaron para producir el ajuste.

No hay información en la documentación disponible sobre datos de entrenamiento adicionales, composición del dataset, métodos de ajuste (RLHF, DPO, SFT) ni idiomas soportados más allá del contexto adivinado por los tags de Qwen. La licencia declarada es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (según base Qwen3.8-27B; detalles del base no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no hay indicación de MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | GGUF: UD-Q4_K_M, UD-IQ4_XS, UD-Q3_K_XL (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio) + `mmproj-F16.gguf` para visión |

## Arquitectura y entrenamiento

Se trata de una cuantización GGUF (con cuantización por imatrix y un esquema "UD" — dynamic/unsloth-style) sobre el modelo base Qwen3.8-27B. La documentación no detalla arquitectura interna (transformer puro, atención lineal, decodificación especulativa, etc.) ni el proceso de entrenamiento del base. El paquete incluye un LoRA opcional de rango 2 (11,27 MiB) llamado `Qwen3.8-27B-Plato-v1-Heretic-Toggle-LoRA.gguf` que el autor describe como un toggle de eliminación de rechazos; su activación requiere llama-server con `--lora`, y no se especifica exactamente qué se entrenó ni con qué datos.

El autor referencia un repositorio de código y harnesses (Clifford-Swartz/platos-key) donde supuestamente se evalúa el modelo, pero no hay más información sobre cómo se generó el GGUF "Plato-v1" ni si hubo merge de LoRA, calibración con datos propios o simplemente cuantización del base.

## Capacidades

- Generación de texto y razonamiento (según tags: `reasoning`, `coding`).
- Generación de código y algoritmos (el autor reporta 8/10 en una eval propia de "Hard Algorithms").
- Tool calling / function calling, con soporte de herramientas paralelas (`ATEM Tools` con 6 herramientas según la eval del autor).
- Multimodal imagen-texto: pipeline `image-text-to-text` y `mmproj-F16.gguf` incluido.
- Conversacional multi-turno.
- Modo "uncensored" opcional mediante LoRA `--lora`, no habilitado por defecto.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no documentadas explícitamente.

## Casos de uso

- Asistente de código integrado en un editor (estilo LM Studio / llama-server): el modelo se carga con `-c 32768` y modo de contexto chat, y proporciona completado y explicación de fragmentos de código en local.
- Revisión de código y generación de tests en pipelines locales: al soportar tool calling paralelo, puede encadenar llamadas a comprobadores, formateadores y ejecutores de tests.
- Automatización de tareas sobre repositorios: ejecutando el harness `platos-key` del autor se pueden lanzar baterías de problemas algorítmicos y con tools.
- Análisis de capturas y diagramas: el proyector `mmproj-F16.gguf` permite introducir imágenes junto con texto (por ejemplo, leer diagramas de arquitectura o mockups y generar esqueletos de código).
- Despliegue en local con privacidad estricta: puede ejecutarse con llama.cpp/Ollama y cuantizaciones de 12-15 GiB, lo que permite trabajar con datos sensibles sin salida a la nube.
- Comparativa rápida de modelos de codificación en hardware de gama alta: el autor reporta 43,28 tok/s de decodificación en RX 7900 XTX con la versión UD-Q4_K_M.
- Experimentación sin rechazos mediante el LoRA Heretic: útil para tests en entornos controlados donde se necesita que el modelo no filtre rechazos automáticos.

## Benchmarks y rendimiento

El autor solo publica un conjunto de evals propias sobre un harness (Platos-Key). No hay MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

| Modelo | Polyglot + Parallel ATEM Tools (6) | Hard Algorithms (10) | Combined (16) | Decode (RX 7900 XTX) |
|---|---|---|---|---|
| Stock `unsloth/Qwen3.8-27B-UD-Q4_K_M` | 5/6 (7.146 tok) | 8/10 (19.591 tok) | 13/16 | 43,28 tok/s |
| Plato-v1-Coding-UD-Q4_K_M | 5/6 (7.938 tok) | 8/10 (19.098 tok) | 13/16 | 43,28 tok/s |
| Plato-v1-Heretic (sibling uncensored) | 5/6 | 8/10 | 13/16 | 90,6 % / 100 % compliant |

No se han publicado resultados de benchmarks estándar en la información disponible. Las cifras anteriores son del harness propio del autor y no deben compararse con literaturas externas.

## Requisitos de hardware

- VRAM estimada según cuantización:
  - UD-Q4_K_M (15,43 GiB): ~20-24 GB VRAM (flagship en Mac de 24-32 GB unified).
  - UD-IQ4_XS (13,37 GiB): ~16-20 GB VRAM.
  - UD-Q3_K_XL (12,24 GiB): ~16 GB VRAM, orientado a contexto largo.
  - `mmproj-F16.gguf` añade 0,86 GiB cuando se usa visión.
- GPUs recomendadas: RX 7900 XTX (reportada por el autor), GPUs con 16-24 GB en general (RTX 4080/4090, hospital-level A100/H100 no son necesarias para inferencia con Q4).
- Cabe en GPU consumer siempre que la cuantización se ajuste a la VRAM disponible; en GPUs de 12-16 GB se recomienda UD-Q3_K_XL o UD-IQ4_XS.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... -c 32768 -ngl 999 -fa on --jinja`), Ollama, LM Studio (`lms get`), con soporte opcional `--lora` para la Heretic.
- Latencia/throughput: 43,28 tok/s en RX 7900 XTX con UD-Q4_K_M; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Combined (16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-UD-Q4_K_M (Unsloth, stock) | 27,3 B | No disponible | 13/16 | apache-2.0 | Hugging Face |
| **Qwen3.8-27B-Plato-v1-Coding-GGUF** | 27,3 B | No disponible | 13/16 | apache-2.0 | Hugging Face |
| Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF | 27,3 B | No disponible | 13/16 | apache-2.0 | Hugging Face |

La diferencia entre Plato-v1 y la versión stock de Unsloth en el harness del autor es nula a efectos prácticos (mismo 13/16; el ajuste solo mueve coste de tokens entre tareas). No hay modelos comparables documentados en la información disponible fuera del ecosistema Qwen3.8.

## Limitaciones y advertencias

- Las métricas publicadas son autoinformadas por el autor y proceden de un harness propio; no hay benchmarks externos, reproducibilidad ni comparación con literatura.
- La ficha no documenta composición del dataset, entrenamiento, ni qué diferencias reales existen respecto al base Qwen3.8-27B.
- Alucinaciones: no hay evaluaciones de fidelidad ni tasas de error reportadas.
- Idiomas: no disponibles; el uso multilingüe no está asegurado.
- Riesgo legal/ético del LoRA Heretic: desactiva comportamientos de rechazo; su uso en producción o en productos de cara al público puede incumplir políticas de contenido y términos del modelo base.
- Contexto: aunque el ejemplo usa `-c 32768`, no hay confirmación de contexto nativo del base por parte del autor.
- Licencia apache-2.0 declarada por el creador de la cuantización; verificar que el modelo base Qwen3.8-27B permite redistribución con esa licencia.
- Repositorio con 0 likes y 3035 descargas en el momento del análisis; madurez limitada.
- El tag `qwen35` sugiere confusión de nombres en la model card; verificar identidad exacta del base antes de construir sobre él.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sibling uncensored: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF
- Repositorio de código y harnesses: https://github.com/Clifford-Swartz/platos-key
- Notas del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
