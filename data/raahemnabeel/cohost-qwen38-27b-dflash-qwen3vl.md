# raahemnabeel/cohost-qwen38-27b-dflash-qwen3vl

## Resumen

`raahemnabeel/cohost-qwen38-27b-dflash-qwen3vl` es un paquete de despliegue (bundle) para hardware Tenstorrent Blackhole, no un modelo entrenado desde cero. Empaqueta en un único proceso `tt-cohost` cuatro componentes: el modelo de lenguaje denso Qwen3.8-27B (chat, razonamiento, tool calling, imágenes, contexto de 262.144 tokens) con decodificación especulativa mediante el drafter DFlash2, más el embedder multimodal Qwen3-VL-Embedding-8B y el reranker multimodal Qwen3-VL-Reranker-8B. El objetivo es servir una pila completa de deep-research y RAG (generación, embeddings y reranking) sobre una sola QuietBox 2 con cuatro chips Blackhole p300.

La relevancia es de infraestructura: demuestra cómo repartir tres cargas distintas (LLM, embedder, reranker) entre los cuatro chips de un mismo dispositivo, con APIs compatibles con OpenAI para el LLM y endpoints propios para los componentes de recuperación. El LLM se sirve sin modificar en TTNN 0.81.1, mientras que el embedder y el reranker son ports al mismo runtime. La licencia es Apache 2.0 y el repositorio ocupa 1,5 GB, aunque los pesos reales se descargan aparte (52 GB del LLM, 3,6 GB del drafter y 16 GB por cada checkpoint de 8B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) + drafter especulativo DFlash2 + embedder y reranker multimodales Qwen3-VL-8B |
| Parametros totales | 27B (LLM) + 8B (embedder) + 8B (reranker); drafter DFlash2 no especificado |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | 262.144 tokens (LLM) |
| Tipos de cuantizacion | No disponible (el bundle usa el formato QB2 de moconnor/qwen3.8-27b-QB2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de Hugging Face convertidos a layout de dispositivo Tenstorrent (TTNN); caches de dispositivo de ~90 GB |
| Hardware objetivo | Tenstorrent p300x2 (mesh P150x4, 4 chips Blackhole p300c, 28,8 GiB de DRAM por chip) |
| Runtime | tt-model-manager 0.1.0 (manifest schema 5.1), TTNN 0.81.1, Docker |
| Pipeline | text-generation (bundle multi-servicio) |

## Arquitectura y entrenamiento

El componente principal es Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros con ventana de 262.144 tokens, orientado a chat, razonamiento, tool calls y entrada de imágenes. Sobre él se aplica decodificación especulativa con el drafter incoai/Qwen3.8-27B-DFlash2 (3,6 GB), que propone tokens que el modelo grande verifica, reduciendo la latencia de decodificación. El LLM se sirve a través del paquete moconnor/qwen3.8-27b-QB2, derivado de mando2222/qwen3.8-27b-QB2, sin cambios respecto a su versión original en TTNN 0.81.1.

Los otros dos miembros son Qwen3-VL-Embedding-8B y Qwen3-VL-Reranker-8B, modelos multimodales de 8.000 millones de parámetros que generan embeddings y puntuaciones de relevancia sobre texto e imágenes de página. Ambos han sido portados a TTNN 0.81.1 para convivir en el mismo proceso `tt-cohost` que el LLM. El bundle no aporta datos de entrenamiento propios: hereda los de los checkpoints base de Qwen. La innovación técnica está en el empaquetado y la orquestación: un proceso, cuatro chips, tres servidores independientes con puertos desplazados (+0 LLM, +4 reranker, +5 embedder, +6 estado) y compilación de kernels en el primer arranque.

## Capacidades

- Generación de texto y razonamiento con modo thinking (activado o desactivado) en Qwen3.8-27B.
- Soporte de tool calling y function calling, validado en hardware.
- Entrada de imágenes en el LLM y en los miembros de recuperación (páginas de PDF renderizadas).
- Embeddings multimodales de texto e imagen con Qwen3-VL-Embedding-8B.
- Reranking multimodal de documentos frente a una consulta con Qwen3-VL-Reranker-8B.
- Contexto largo de hasta 262.144 tokens, con pruebas de prompts de ~30.000 tokens.
- Concurrencia: 8 peticiones de texto simultáneas y 8 peticiones de imagen concurrentes sin errores.
- API compatible con OpenAI en el LLM (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) y endpoints propios (`/v1/embeddings`, `/v1/rerank`).
- Endpoint de estado (`GET /`) con disponibilidad y memoria de cada miembro.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de deep-research sobre un solo dispositivo: el LLM razona y llama a herramientas mientras el embedder y el reranker recuperan y ordenan pasajes de documentos largos, todo en el mismo proceso y sin salto de red entre máquinas.
- RAG sobre PDFs con páginas como imagen: el embedder indexa páginas renderizadas a 1,5x y el reranker prioriza la página correcta (8/8 en la prueba publicada), lo que permite recuperar tablas y figuras que el texto plano pierde.
- Asistente con contexto de documento extenso: con 262.144 tokens de ventana y 4,3 s para un prompt de ~30.000 tokens con respuesta corta, es adecuado para resumir o consultar informes técnicos completos.
- Servicio de chat multi-usuario en local: 538 tok/s agregados con 8 usuarios (94,8 tok/s por usuario, TTFT de 689 ms) permiten atender un equipo pequeño con hardware propio.
- Pipeline de búsqueda híbrida texto-imagen: el embedder sirve `/v1/embeddings` para consultas y documentos, y el reranker `/v1/rerank` refina el top-k antes de pasar el contexto al LLM.
- Evaluación y prototipado de agentes con tool calling: la API OpenAI del LLM permite conectar frameworks existentes sin adaptadores, útil para validar flujos agénticos en hardware alternativo a GPU.
- Procesamiento por lotes de prompts mixtos: 32 prompts de 0 a 18K tokens, 6 a la vez, en 13,9 s, adecuado para clasificación o extracción masiva de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de rendimiento en hardware (QuietBox 2, 4x Blackhole p300c, 2026-12-15, perfil `vision`, los tres miembros cargados):

| Escenario | Resultado |
|---|---|
| 1 usuario, prompts reales, 256 tokens, thinking off | 143,6 tok/s, TTFT 113 ms |
| 8 usuarios, prompts reales, 256 tokens cada uno | 538 tok/s totales (94,8 por usuario), TTFT 689 ms |
| Respuesta greedy de 1.186 caracteres, embedder y reranker inactivos / ocupados | 2,0 s / 6,6 s |
| Prompt de ~30.000 tokens, respuesta corta | 4,3 s |
| 8 peticiones de imagen concurrentes (una página de PDF cada una) | 6,0 s de pared, 0 errores |
| 32 prompts de longitud mixta (0-18K tokens), 6 a la vez, 64 tokens cada uno | 13,9 s |
| Embed de 8 imágenes de página (PDF a 1,5x) | 3,3 s |
| Reranker: el texto de una página la coloca primera entre 8 imágenes | 8/8 |
| Embedder: el texto de una página es el más cercano a su propia imagen | 7/8 |
| Bundle moconnor por separado (SPEED-Bench, thinking on) | 156 tok/s con 1 usuario, 476 tok/s con 8 |

## Requisitos de hardware

- Hardware obligatorio: QuietBox 2 con dos placas p300 (cuatro chips Blackhole p300c, mesh P150x4), con los cuatro chips libres. No hay soporte para GPU en este bundle.
- Memoria: 28,8 GiB de DRAM por chip; los tres miembros comparten los cuatro chips en un solo proceso.
- Disco: 52 GB (Qwen3.8-27B) + 3,6 GB (drafter DFlash2) + 16 GB por cada checkpoint de 8B, más ~90 GB de caches de pesos en layout de dispositivo y ~6 GB de kernels generados en el primer arranque.
- Arranque: primera ejecución en frío de ~17 minutos (conversión de pesos y compilación de kernels); arranques en caliente de 3 a 6 minutos.
- Despliegue: `tt-model serve` desde tt-model-manager (rama `main`, requiere `kind: cohost` del PR #214) y Docker. `tt serve` no admite bundles cohost.
- No cabe en GPU de consumo: el formato de pesos es específico de Tenstorrent (TTNN), no GGUF ni safetensors estándar para inferencia directa.
- Latencia y throughput: ver la tabla de benchmarks (143,6 tok/s monousuario, 538 tok/s con 8 usuarios).

## Comparativa con modelos similares

No hay modelos directamente comparables en el mismo formato de bundle para Tenstorrent en la información disponible. Como referencia de la categoría (LLM denso de ~27B con visión y contexto largo), se comparan los componentes base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (componente LLM) | 27B densos | 262.144 tokens | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-8B (componente) | 8B | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-VL-Reranker-8B (componente) | 8B | No disponible | Apache 2.0 | Hugging Face |
| moconnor/qwen3.8-27b-QB2 (bundle LLM solo) | 27B + drafter | 262.144 tokens | Apache 2.0 | Hugging Face, 156 tok/s monousuario |

La diferencia frente al bundle moconnor es la cohabitación con embedder y reranker: el rendimiento del LLM baja de 2,0 s a 6,6 s en la respuesta greedy de 1.186 caracteres cuando los otros dos miembros están ocupados.

## Limitaciones y advertencias

- El bundle está validado únicamente en hardware Tenstorrent p300x2 con perfil `vision`; no hay garantía de funcionamiento en otras configuraciones.
- Requiere tt-model-manager desde `main` (PR #214) y Docker; `tt serve` no sirve bundles cohost.
- El primer arranque tarda ~17 minutos por compilación de kernels y conversión de pesos, y necesita ~90 GB adicionales de disco para caches.
- El rendimiento del LLM se degrada cuando el embedder y el reranker están ocupados (de 2,0 s a 6,6 s en la prueba publicada).
- El embedder acierta 7 de 8 veces al emparejar texto con su propia imagen de página; el reranker, 8 de 8. No es un 100 % en recuperación multimodal.
- No hay datos publicados de benchmarks académicos ni de idiomas soportados; no se puede asumir calidad multilingüe sin evaluarla.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados de los checkpoints base de Qwen.
- Licencia Apache 2.0 en el bundle y en los componentes base; verificar los términos de tt-model-manager y del runtime TTNN para uso comercial.
- El repositorio de 1,5 GB no contiene los pesos: hay que descargar los cuatro checkpoints con `tt-model pull --with-weights` o manualmente en las revisiones indicadas.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/raahemnabeel/cohost-qwen38-27b-dflash-qwen3vl
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Qwen3-VL-Embedding-8B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Qwen3-VL-Reranker-8B: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- Bundle LLM QB2 (moconnor): https://huggingface.co/moconnor/qwen3.8-27b-QB2
- Bundle LLM QB2 (mando2222): https://huggingface.co/mando2222/qwen3.8-27b-QB2
- tt-cohost: https://github.com/jashansinghTT/tt-cohost
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
