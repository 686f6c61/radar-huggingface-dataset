# qompass/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es un espejo (mirror) de la cuantización GGUF del modelo Qwen4-35B-A3B, publicado por el usuario qompass en Hugging Face. El modelo original pertenece a la familia Qwen4 de Alibaba, con arquitectura MoE (Mixture of Experts) y un pipeline declarado de image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). La cuantización fue realizada por Unsloth a partir del modelo base Qwen/Qwen4-35B-A3B y el repositorio redistribuye los ficheros GGUF verificados byte a byte contra el repositorio upstream.

El interés de este repositorio es práctico: ofrece ficheros GGUF listos para inferencia local con llama.cpp, Ollama u otros motores compatibles, en dos variantes de cuantización (UD-Q4_K_M en dos shards y engram-Q8_0 en un único fichero). El tamaño del repositorio es de 56,9 GB y los metadatos del Hub indican 56.376.690.560 parámetros totales de pesos, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones de parámetros totales y unos 3.000 millones activos, dato que no se detalla en la información disponible.

La licencia es Apache-2.0, lo que permite uso comercial sin las restricciones típicas de licencias copyleft. El modelo está etiquetado como compatible con endpoints y como conversacional, y la model card indica que proviene de una descarga del 8 de diciembre de 2026 del repositorio de Unsloth en el commit `252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tag `qwen4_moe`; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B" (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (2 shards), engram-Q8_0 (fichero unico) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts), segun el tag `qwen4_moe` de la model card. Esto implica que, aunque el modelo tiene decenas de miles de millones de parámetros totales, solo una fracción se activa por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso de tamaño equivalente. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas multimodales (imagen y texto) y genera texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Los ficheros GGUF fueron cuantizados por Unsloth a partir del modelo base Qwen/Qwen4-35B-A3B, y el espejo de qompass verifica que son byte-idénticos a los objetos LFS del repositorio upstream en el commit indicado.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), lo que permite procesar imágenes junto con texto.
- Razonamiento y generación de código: capacidades esperables en la familia Qwen4, aunque no se detallan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados en los metadatos.
- Modo thinking: no disponible en la información proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en estaciones de trabajo: los ficheros GGUF UD-Q4_K_M y engram-Q8_0 permiten ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de consumo o servidores sin necesidad de infraestructura cloud, gracias a la cuantización que reduce el peso de los pesos.
- Asistente conversacional multimodal: el pipeline image-text-to-text permite construir un asistente que recibe imágenes (capturas, documentos escaneados, fotos) y responde en texto, integrándose en aplicaciones de escritorio o web.
- Procesamiento de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando entrada visual y generación de texto estructurado.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling (no confirmado en la información disponible), podría integrarse en pipelines de automatización; conviene verificar esta capacidad antes de producción.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial y modificación sin obligaciones copyleft, adecuado para productos propietarios.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece dos variantes (Q4_K_M y Q8_0) para medir el impacto de la cuantización en calidad y latencia antes de elegir una para producción.
- Mirroring y verificación de integridad: el repositorio incluye hashes sha256 y un escaneo gguf-radar, útil para equipos que necesitan trazabilidad de artefactos en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero UD-Q4_K_M ocupa 23,66 GB (shard 1) + 11,52 GB (shard 2) = 35,18 GB en disco; el fichero engram-Q8_0 ocupa 21,76 GB. La VRAM necesaria para cargar los pesos en memoria es del orden de esas cifras, más overhead de contexto y KV cache.
- GPU recomendadas: para Q4_K_M, GPUs con 40-48 GB de VRAM (A100 40GB, A6000, L40S) o configuraciones multi-GPU; para Q8_0, GPUs con 24-32 GB (RTX 4090, A5000) podrían ser insuficientes si el fichero completo debe residir en VRAM, dependiendo del backend.
- ¿Cabe en consumer GPU? El fichero Q8_0 (21,76 GB) podría caber en una RTX 4090 de 24 GB con margen limitado; el Q4_K_M (35,18 GB) requiere offloading a RAM o GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 35B (A3B) | no disponible | Apache-2.0 | GGUF | Hugging Face (mirror) |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (A3B) | no disponible | Apache-2.0 | GGUF | Hugging Face |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones; como todo modelo generativo, existe riesgo de alucinación, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en los metadatos; conviene consultar la model card del modelo base Qwen/Qwen4-35B-A3B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de la cuantización upstream.
- Caveats para producción: este repositorio es un mirror de terceros (qompass) y no el repositorio oficial; la model card indica que el modelo "nunca ha sido cargado en el estate" y que el escaneo gguf-radar se realizó antes de la primera carga. Para producción, se recomienda usar el repositorio upstream de Unsloth o el modelo base oficial.
- La model card menciona "NEW-2 trial pending" y "holding", lo que sugiere que el mirror está en un estado de prueba; no hay garantía de mantenimiento.
- El tamaño del repo (56,9 GB) incluye ambos ficheros; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qompass/Qwen4-35B-A3B-GGUF
- Repositorio upstream de cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream referenciado: `252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c`
