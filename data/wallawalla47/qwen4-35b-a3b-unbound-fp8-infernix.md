# wallawalla47/Qwen4-35B-A3B-Unbound-FP8-Infernix

## Resumen

Qwen4-35B-A3B-Unbound-FP8-Infernix es una conversión a FP8 del checkpoint Qwen4-35B-A3B-Unbound v2.0 (BF16) publicada por el usuario wallawalla47 para el motor de inferencia Infernix. El modelo subyacente es un transformer multimodal de tipo mixture-of-experts (MoE) de 40 capas, con 256 expertos enrutados por capa y 8 seleccionados por token, aproximadamente 35B de parámetros totales y 3B activos. El artefacto pesa 40,1 GB repartido en dos ficheros `.infernix` y está pensado para ejecutarse en GPUs de consumo con 32 GB de VRAM (como la RTX 5090), descargando expertos a RAM o SSD cuando no caben en memoria de vídeo.

La relevancia de esta publicación es de nicho: no es un lanzamiento oficial de Qwen ni de nokeepai, sino un proyecto hobby de cuantización y empaquetado para un runtime concreto (Infernix, con soporte de CUDA, offload de expertos, decodificación especulativa y modo de razonamiento). Incluye un drafter MTP (multi-token prediction), un drafter RadixArk DFlash2, una cabeza de propuestas de 131.072 filas y tablas n-gram PLE (probabilistic lookup embeddings) que deben descargarse por separado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card advierte explícitamente de que el trabajo está asistido por IA y es experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (40 capas, 256 expertos enrutados por capa, top-8) |
| Parámetros totales | Aproximadamente 35B (según el nombre y la model card; cifra exacta no disponible) |
| Parámetros activos | Aproximadamente 3B (top-8 expertos por token; cifra exacta no disponible) |
| Longitud de contexto | 8.192 tokens en el ejemplo de arranque (`--max-context 8192`); máximo soportado no disponible |
| Tipos de cuantización | Expertos enrutados en FP8 E4M3FN con escala BF16 por tile de 128×128; densas y visión en BF16 (o 8 bits opcional con `--weights dense8`); MTP drafter en Q8/Q4; DFlash2 en NVFP4/Q8; tablas n-gram PLE en BF16 P12 o FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (dos particiones: 32 GB + 8,1 GB), más volumen n-gram PLE separado |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de 40 capas con 256 expertos enrutados por capa y 8 seleccionados por token. El checkpoint original Qwen4-35B-A3B-Unbound v2.0 es de nokeepai; esta versión es una conversión directa desde BF16 a FP8 mediante la receta `qwen4_35b_a3b_bf16_to_fp8`, que almacena los expertos como códigos E4M3FN con una escala BF16 por tile de 128×128. El convertidor recorre 128 escalas BF16 candidatas por tile y elige la de menor error cuadrático de reconstrucción. Las capas densas de texto, los embeddings y la torre de visión mantienen la precisión original (BF16). El artefacto incluye además el drafter MTP (proyecciones Q8 y expertos Q4), el drafter RadixArk DFlash2 (MLP en NVFP4 y proyecciones de atención en Q8), una cabeza de propuestas de 131.072 filas y pantallas de cabeza de 2 bits.

No hay información disponible en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o los detalles del entrenamiento original del modelo base; la ficha se limita a documentar el proceso de conversión. Las verificaciones del convertidor reejecutaron los 10.240 expertos enrutados (256 × 40 capas) y compararon los registros byte a byte, y también validaron 1.468 tensores fuente y 1.024 filas aleatorias de la tabla BF16 P12. El propio autor indica que estas comprobaciones no validan los pesos con pérdida (MTP, DFlash2, cabeza de propuestas y pantallas).

## Capacidades

- Generación de texto conversacional y modo de razonamiento (tags: conversational, reasoning).
- Entrada multimodal de imagen y vídeo (`pipeline_tag: image-text-to-text`, flag `--vision`); la model card reporta una prueba en la que el modelo lee un título de gráfico, cuenta tres círculos rojos y localiza un cuadrado azul a la izquierda de un triángulo verde.
- Decodificación especulativa con drafter MTP y con drafter RadixArk DFlash2 (`--spec auto`, `--lm-head-draft`).
- Tablas n-gram PLE (probabilistic lookup embeddings) que deben descargarse como volumen separado y pasarse con `--ngram-volume`.
- Soporte del motor Infernix para offload de expertos a RAM host o SSD cuando los 30 GiB de expertos FP8 no caben íntegros en VRAM.
- No se documentan en la model card capacidades de tool calling, function calling, uso de agentes, matemáticas o soporte multilingüe; no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: ejecutar un MoE de aproximadamente 35B con entrada de imagen y vídeo en una RTX 5090 de 32 GB, dejando que Infernix cachee en VRAM los expertos más usados y descargue el resto desde RAM o NVMe.
- Prototipado de asistentes conversacionales con razonamiento: el modo de razonamiento y la ventana de 8.192 tokens del ejemplo de arranque permiten conversaciones multi-turno de longitud moderada en un único equipo.
- Aplicaciones de visión y documentos: el soporte `image-text-to-text` con flag `--vision` cubre tareas de lectura de gráficos, conteo de objetos y descripción de escenas; la prueba documentada de lectura de un gráfico y localización espacial de formas es un caso representativo.
- Evaluación de cuantización y motores alternativos: utilidad para comparar FP8 de esquema E4M3FN por tile frente a NVFP4, FP8 de RadixArk/NVIDIA o BF16 sobre el mismo modelo base, y medir el impacto en la salida de `--weights exact` frente a `--weights dense8`.
- Experimentos de decodificación especulativa: banco de pruebas para medir la tasa de aceptación y la ganancia de latencia de MTP y DFlash2 con `--draft-tokens auto` y `--lm-head-draft`.
- Investigación de offload de expertos: caso de estudio de política de residencia de tablas n-gram (`--ngram-residency volume` frente a `ram`) y de intercambio VRAM/host en MoE con 256 expertos por capa.
- Despliegue local sin conectividad: al ser Apache 2.0 y ejecutarse con un runtime local sobre ficheros descargados, sirve para entornos aislados donde no se puede usar un API externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una comprobación no numérica: en Windows con RTX 5090 (32 GB), 96 GB de RAM y CUDA 13.4, la carga automática y `--weights exact` produjeron los mismos 64 IDs de token en modo greedy sobre un prompt corto de Python con DFlash2 y BF16 P12; las tres ejecuciones produjeron la función correcta y alcanzaron el límite de 64 tokens durante la explicación, mientras que `dense8` cambió la explicación.

## Requisitos de hardware

- El artefacto ocupa 40,11 GB (32 GB + 8,1 GB) y requiere descargar además una tabla n-gram PLE: BF16 P12 de 34,49 GB (recomendada) o FP8 de 20,48 GB.
- Los 30 GiB de expertos FP8 enrutados comparten la tarjeta con el resto de pesos y el espacio de trabajo; en una GPU de 32 GB Infernix cachea expertos en VRAM y descarga el resto desde RAM host o SSD.
- GPU probada por el autor: NVIDIA RTX 5090 de 32 GB con CUDA 13.4 y 96 GB de RAM en Windows.
- Con `--ngram-residency ram` se necesitan aproximadamente 32,1 GiB de memoria host para BF16 P12 o 19,1 GiB para FP8; con `--ngram-residency volume` se ahorra RAM a cambio de lecturas de disco que pueden ralentizar prompts largos.
- Se recomienda NVMe local para el offload; no se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue: Infernix (`infernix-serve`, librería `infernix`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La descarga se realiza con `hf download Wallawalla47/Qwen4-35B-A3B-Unbound-FP8-Infernix --local-dir .` y se pasa el primer fichero `.infernix` al servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8-Infernix (este) | ~35B totales / ~3B activos | 8.192 en el ejemplo de arranque | FP8 E4M3FN en expertos, BF16 en densas | Apache 2.0 | Hugging Face (Infernix, 0 descargas) |
| Qwen4-35B-A3B-FP8-Infernix (Wallawalla47) | ~35B / ~3B activos | No disponible | FP8 para Infernix | Apache 2.0 (según el enlace) | Hugging Face |
| Qwen4-35B-A3B-NVFP4-Infernix (Wallawalla47) | ~35B / ~3B activos | No disponible | NVFP4 para Infernix | Apache 2.0 (según el enlace) | Hugging Face |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (Wallawalla47) | ~35B / ~3B activos | No disponible | NVFP4 con densas a 8 bits | Apache 2.0 (según el enlace) | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | ~35B / ~3B activos | No disponible | BF16 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Proyecto hobby asistido por IA: la propia model card pide verificar las salidas antes de confiar en ellas.
- Requiere una versión de Infernix que soporte la selección de pesos densos en tiempo de carga de Qwen4 y volúmenes BF16 P12; con otros runtimes no es utilizable directamente.
- `--weights dense8` es una conversión con pérdida (densas y cabeza de salida a 8 bits) y puede cambiar las salidas; la model card solo garantiza coincidencia con `--weights exact` en el prompt probado.
- Las tablas n-gram FB8/FP8 usan un redondeo distinto al BF16 P12 y pueden modificar la salida; el modelo no funciona sin un volumen n-gram descargado aparte.
- Las comprobaciones de fidelidad no cubren los pesos con pérdida (MTP, DFlash2, cabeza de propuestas y pantallas de 2 bits).
- Riesgo de alucinación: no se han publicado evaluaciones de exactitud ni benchmarks; las pruebas documentadas son anecdóticas (un prompt de Python y una tarea de visión simple).
- Idiomas soportados no disponibles; se desconoce la cobertura multilingüe y la robustez en idiomas distintos del inglés.
- El ejemplo de arranque fija 8.192 tokens de contexto; la ventana máxima real del modelo no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero no hay declaraciones sobre sesgos, filtrado de contenidos ni documentos de uso responsable en la información disponible.
- Sin métricas de latencia ni throughput; el rendimiento depende críticamente del almacenamiento (NVMe) y de la RAM disponible para el offload de expertos.

## Enlaces

- https://huggingface.co/wallawalla47/Qwen4-35B-A3B-Unbound-FP8-Infernix
- https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/0da84d87f50cf834a8bcec7496d6b5f0ebed5306
- https://github.com/Wallawalla47/Infernix
- https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- https://www.apache.org/licenses/LICENSE-2.0
- https://nokeep.ai
