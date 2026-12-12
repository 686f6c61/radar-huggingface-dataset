# raahemnabeel/cohost-ornith-35b-qwen3vl

## Resumen

cohost-ornith-35b-qwen3vl es un paquete de servicio (serving stack) publicado por el usuario raahemnabeel que despliega tres modelos simultáneamente sobre hardware Tenstorrent Blackhole: Ornith-1.5-35B-A3B de ornith-ai como modelo generativo principal, junto con Qwen3-VL-Embedding-8B y Qwen3-VL-Reranker-8B de Qwen para recuperación y reordenación de documentos. No se trata de un modelo nuevo entrenado desde cero, sino de una configuración empaquetada con tt-model-manager que permite servir los tres modelos desde un único proceso sobre cuatro chips Blackhole (dos placas p300).

El componente principal, Ornith-1.5-35B-A3B, es un modelo de arquitectura MoE (35B parámetros totales, 3B activos según la nomenclatura del identificador) orientado a chat, razonamiento, tool calling y entrada de imágenes. Los checkpoints se sirven sin modificar, aunque se convierten a menor precisión al cargar. El paquete está pensado para agentes de deep-research y pipelines RAG que necesitan razonamiento, embeddings y reranking en una sola máquina.

La relevancia de este artefacto es fundamentalmente de infraestructura: demuestra el co-hosting de un LLM grande con dos modelos de 8B sobre aceleradores Tenstorrent, con perfiles de servicio intercambiables (`vision` y `text-2x-kv`) que ajustan el reparto de memoria KV y la disponibilidad de las torres de visión. El repo ocupa 4,3 GB, pero los pesos completos (unos 34 GB más 40 GB de caché) se descargan aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo principal Ornith-1.5-35B-A3B); transformers para los modelos de embedding y reranking |
| Parametros totales | 35B (Ornith); 8B (Qwen3-VL-Embedding-8B); 8B (Qwen3-VL-Reranker-8B) |
| Parametros activos | 3B (Ornith, segun el identificador A3B) |
| Longitud de contexto | 262.144 tokens por usuario en Ornith; pool KV compartido de 1.048.576 tokens (perfil `vision`) o 2.097.152 tokens (perfil `text-2x-kv`); reranker hasta 8.192 tokens por par |
| Tipos de cuantizacion | Conversion a menor precision al cargar; bfp4 en los MLP de los modelos 8B en el perfil `text-2x-kv` |
| Idiomas soportados | no disponible |
| Licencia | MIT (Ornith-1.5) y Apache-2.0 (Qwen3-VL-Embedding-8B, Qwen3-VL-Reranker-8B) |
| Formato de pesos | checkpoints originales convertidos en carga; caché de pesos shardeados por chip generada en el primer arranque |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: sirve checkpoints sin modificar de ornith-ai/Ornith-1.5-35B-A3B, Qwen/Qwen3-VL-Embedding-8B y Qwen/Qwen3-VL-Reranker-8B, convertidos a menor precisión durante la carga. Ornith-1.5-35B-A3B es un transformer con mezcla de expertos (35B totales, 3B activos) que soporta chat, razonamiento, tool calls e imágenes (hasta 4 imágenes por petición). Los detalles de entrenamiento, composición del dataset y posibles fases de RLHF/DPO no están disponibles en la información proporcionada y deben consultarse en la model card original de ornith-ai.

La innovación técnica del artefacto está en el despliegue: los dos modelos de 8B comparten una torre de texto Qwen3-VL cuyos pesos se reparten por chip (chips 0-1 alojan el embedder, chips 2-3 el reranker), de modo que cada chip lleva una copia de 8B y una sola pasada puede atender peticiones de ambos modelos. Los modelos se turnan en los chips. El reranker procesa pares de hasta 8.192 tokens, con trazas capturadas hasta 4.096 y ejecución eager por encima. El empaquetado usa tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y requiere la modalidad `kind: cohost`.

## Capacidades

- Generación de texto y razonamiento con Ornith-1.5-35B-A3B, incluyendo modo de razonamiento expuesto en el campo `reasoning` de la API.
- Tool calling y function calling mediante la API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Entrada multimodal: hasta 4 imágenes por petición en Ornith (perfil `vision`).
- Embeddings de recuperación con Qwen3-VL-Embedding-8B: 4.096 dimensiones, con dimensiones Matryoshka ajustables desde 64.
- Reranking de relevancia con Qwen3-VL-Reranker-8B mediante `/v1/rerank` y `/v1/score`, con pares de hasta 8.192 tokens.
- Endpoint de estado del co-host (`GET /` en el puerto +6) con readiness, DRAM y L1 por miembro.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de deep-research: el stack combina un LLM de razonamiento con embedder y reranker en un solo proceso, de modo que el agente puede recuperar documentos, reordenarlos por relevancia y razonar sobre ellos sin saltar entre servicios externos.
- RAG sobre corpus largos: el pool KV compartido de 1.048.576 tokens (o 2.097.152 en el perfil `text-2x-kv`) permite mantener conversaciones con contexto muy extenso mientras el embedder indexa y el reranker filtra candidatos.
- Búsqueda semántica con control de coste: las dimensiones Matryoshka del embedder (desde 64 hasta 4.096) permiten reducir el tamaño de los vectores almacenados en función de la precisión requerida.
- Asistentes con acceso a herramientas: el soporte de tool calling de Ornith permite construir agentes multi-paso que consultan APIs externas y encadenan llamadas dentro de un mismo endpoint compatible con OpenAI.
- Análisis de documentos con imágenes: en el perfil `vision`, Ornith acepta hasta 4 imágenes por petición, útil para tareas de extracción o descripción sobre capturas, gráficos o páginas escaneadas.
- Despliegue en hardware no convencional: el paquete está pensado para entornos Tenstorrent Blackhole (QuietBox 2 con dos placas p300), lo que lo hace adecuado para equipos que quieren evaluar inferencia fuera del ecosistema NVIDIA.
- Prototipado de pipelines de recuperación: el perfil `text-2x-kv` prescinde de las torres de visión y usa bfp4 en los MLP de los 8B, lo que sirve para medir el impacto de la cuantización en la calidad de embeddings y scores antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de rendimiento esperado medida el 2026-11-0 sobre un QuietBox 2 (4x Blackhole p300c), pero el contenido de esa medición está truncado en la información proporcionada.

## Requisitos de hardware

- Hardware específico: Tenstorrent p300x2 (dos placas p300, cuatro chips Blackhole) en una QuietBox 2 con los cuatro chips libres.
- No es un paquete para GPU convencionales: no se documentan requisitos de VRAM ni compatibilidad con A100, H100 o RTX 4090.
- Disco: aproximadamente 34 GB para los tres checkpoints más unos 40 GB de caché de pesos shardeados por chip generada en el primer arranque.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model` directamente, Docker, y tt-model-manager desde `main` (PR #214) mientras no haya release con `kind: cohost`.
- Despliegue: `tt serve raahemnabeel/cohost-ornith-35b-qwen3vl` o `tt-model serve`; el primer arranque compila kernels para el dispositivo y tarda varios minutos.
- Puertos por defecto: 20000 (Ornith), 20004 (reranker), 20005 (embedder), 20006 (estado); si el primero está ocupado, se desplazan al siguiente rango libre.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| cohost-ornith-35b-qwen3vl (este paquete) | 35B MoE (3B activos) + 8B + 8B | 262.144 tokens por usuario; pool KV de 1M o 2M | MIT + Apache-2.0 | Tenstorrent p300x2 (4 chips Blackhole) | Hugging Face, repo de 4,3 GB |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | 35B MoE (3B activos) | no disponible en esta ficha | MIT | no disponible | Hugging Face |
| Qwen/Qwen3-VL-Embedding-8B | 8B | no disponible en esta ficha | Apache-2.0 | GPU convencionales | Hugging Face |
| Qwen/Qwen3-VL-Reranker-8B | 8B | 8.192 tokens por par | Apache-2.0 | GPU convencionales | Hugging Face |

La comparativa con alternativas de la misma categoría (stacks RAG co-hospedados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy específico: solo funciona sobre Tenstorrent p300x2 con cuatro chips Blackhole; no hay ruta documentada para GPU.
- Requiere tt-model-manager desde `main` (PR #214) mientras `kind: cohost` no esté en una release, lo que implica riesgo de cambios en la API y el manifiesto.
- El primer arranque compila kernels y tarda varios minutos; además descarga unos 34 GB de pesos y escribe unos 40 GB de caché.
- El perfil `text-2x-kv` sacrifica las torres de visión y usa bfp4 en los MLP de los 8B, por lo que los embeddings y los scores de reranking cambian ligeramente respecto al perfil por defecto.
- Los checkpoints se convierten a menor precisión al cargar, lo que puede introducir divergencias respecto a los resultados de las model cards originales.
- Idiomas soportados no documentados en esta ficha; conviene verificar el soporte multilingüe en la model card de Ornith-1.5.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse a partir del modelo base.
- Uso comercial: permitido por las licencias MIT y Apache-2.0, pero la licencia compuesta del paquete se declara como `other` con nombre compuesto, por lo que conviene revisar los términos de cada componente.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/cohost-ornith-35b-qwen3vl
- Modelo principal: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paquete previo de Ornith: https://huggingface.co/raahemnabeel/ornith-1.5-35b-a3b
- Embedder: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Reranker: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
