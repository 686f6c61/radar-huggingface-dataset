# TheDrainFlorist/gemma-4-e4b-it-VQ-PLE

## Resumen

gemma-4-e4b-it-VQ-PLE es una cuantización comunitaria del modelo multimodal google/gemma-4-e4b-it, publicada por el usuario TheDrainFlorist. Se trata de una variante de 8 bits orientada a Apple Silicon (formato MLX) en la que se sustituye únicamente la tabla de embeddings por capas (PLE, per-layer embedding) por una versión vector-cuantizada a 5,75 bits por peso. El resto de componentes (atención, MLP, normalizaciones y torres multimodales) es idéntico byte a byte al artefacto de mlx-community `gemma-4-e4b-it-8bit`, del que deriva.

El modelo resuelve un problema de eficiencia de despliegue en hardware de consumo: la tabla de embeddings representa el 35 % de los bytes del modelo original (5,25 GiB) y su cuantización vectorial permite reducir el tamaño en disco de 8,38 GiB a 7,39 GiB y el pico de memoria de aproximadamente 8,0 GB a 7,1 GB, manteniendo una velocidad de decodificación prácticamente idéntica y una fidelidad respecto al profesor bf16 medida como KL que mejora la del 8-bit de referencia.

Con 5.651.014.986 parámetros totales y pipeline image-text-to-text, está pensado para ejecución local en Macs con Apple Silicon mediante MLX, con soporte de entrada de imágenes y conversación multi-turno. Su relevancia actual radica en que demuestra que una cuantización selectiva y quirúrgica de la capa más pesada puede superar en calidad y tamaño a una cuantización uniforme de 8 bits, sin sacrificar throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 (image-text-to-text), con tabla de embeddings por capas (PLE) vector-cuantizada; runtime VQ propio incluido en `model.py` |
| Parametros totales | 5.651.014.986 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en atención/MLP/normas/torres; 5,75 bits/peso en la tabla PLE mediante cuantización vectorial; pesos del modelo base en bf16 como referencia |
| Idiomas soportados | inglés (`en`) |
| Licencia | Gemma (licencia de Google asociada a la familia Gemma) |
| Formato de pesos | safetensors (MLX); runtime Python `model.py` empaquetado en el repositorio |
| Tamano en disco | 7,39 GiB |
| Pico de memoria medido | 7,1–7,8 GB según escenario |
| Plataforma | Apple Silicon (macOS, MLX); requiere `mlx-lm>=0.31.3` o Knurlogic |
| Modelo base | google/gemma-4-e4b-it (relación: quantized) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantización del checkpoint instructivo google/gemma-4-e4b-it. La arquitectura subyacente es un transformer multimodal de la familia Gemma 4 con torres de visión y proyección a espacio de texto, capaz de procesar entradas image-text-to-text. La intervención del autor se limita a la tabla de embeddings por capas (PLE), que en el modelo original ocupa 5,25 GiB y se reemplaza por una representación vector-cuantizada de 5,75 bits por peso, con códecs y kernels de decodificación propios implementados en el `model.py` incluido en el repositorio.

El autor documenta que un intento previo de cuantizar vectorialmente tanto MLP como embeddings resultó claramente peor que el 8-bit uniforme (20,8 frente a 8,1 mnats de KL), lo que motivó la estrategia selectiva de aplicar VQ solo a la tabla PLE. La calibración se realizó contra un corpus literario y una caché del profesor bf16, midiendo divergencia KL por token. El bundle incorpora un runtime VQ con kernels específicos (device-codebook para geometrías de códec grande, relajación de subvectores irregulares, brazo fusionado d8 y memoización de routing) que aportan aceleraciones de prefill de hasta 1,46x en las geometrías afectadas, con cambios descritos como bit-idénticos o equivalentes a 1 ULP. También se menciona soporte opcional de decodificación especulativa mediante un sidecar MTP (`mtp-head-q6.safetensors`) en un fork de exo. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text), con soporte nativo de imágenes a través de Knurlogic sin necesidad de `mlx-vlm`.
- Razonamiento general y respuesta a instrucciones, heredado del checkpoint `-it` de Gemma 4.
- Ejecución local en Apple Silicon con MLX, incluyendo servicio compatible con APIs OpenAI, Anthropic y Ollama a través de Knurlogic.
- Decodificación especulativa opcional mediante cabeza MTP en despliegues exo con la rama `mtp-stage1`.
- Soporte de agentes y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servirse con Knurlogic en `127.0.0.1:8080` y atender conversaciones multi-turno con un pico de memoria de aproximadamente 7,1 GB, lo que lo hace viable en equipos de 16 GB o más sin competir por VRAM con otras aplicaciones.
- Análisis de imágenes en escritorio: al aceptar entradas image-text-to-text, permite describir capturas, extraer texto de documentos escaneados o responder preguntas sobre diagramas sin enviar datos a la nube, algo relevante para flujos con información sensible.
- Prototipado de aplicaciones con API compatible: al exponer una interfaz compatible con OpenAI, Anthropic y Ollama, se puede integrar en clientes y SDK existentes cambiando únicamente la URL base, lo que acelera el desarrollo de demos y pruebas de integración.
- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de la cuantización vectorial pueden usar este artefacto frente al 8-bit de mlx-community con instrumentos idénticos (KL, litbench, throughput), ya que el autor publica la metodología y los resultados.
- Generación de texto literario y creativo en local: el modelo fue calibrado contra un corpus literario y mantiene un 95,70 % de acuerdo top-1 con bf16, por lo que es adecuado para tareas de redacción donde se prioriza la fidelidad al modelo original con menor huella de memoria.
- Despliegue en clústeres de Macs: con el fork de exo y la cabeza MTP opcional se puede distribuir la inferencia entre varios nodos Apple Silicon, útil para equipos que ya disponen de Mac Studio y quieren servir el modelo a varios usuarios internos.
- Investigación sobre decodificación especulativa: la disponibilidad del sidecar MTP permite experimentar con drafting y medir aceleraciones en hardware Apple, con la advertencia de que exo sirve peticiones secuencialmente cuando MTP está activo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con los mismos instrumentos y corpus que el 8-bit de referencia (mlx-community `gemma-4-e4b-it-8bit`):

| Metrica | Este artefacto | 8-bit de referencia |
|---|---|---|
| Tamano en disco | 7,39 GiB | 8,38 GiB |
| KL a bf16 (corpus literario) | 7,451 mnats/token | 8,149 mnats/token |
| Acuerdo top-1 con bf16 | 95,70 % | 95,70 % |
| litbench (cíclico, generativo, n=104) | 81,73 % | 84,62 % |
| McNemar emparejado (litbench) | 7 ítems discordantes, 5–2, p=0,45 | — |
| Decodificación (M3 Ultra, 2026-09) | 89,3 tok/s | 89,3 tok/s |
| Procesamiento de prompt 2k (2026-09) | 3570 tok/s | 3499 tok/s |
| Pico de memoria (chat corto) | 7,1 GB | 8,0 GB |

Medición de velocidad de 2026-10-01 en Mac Studio M3 Ultra con `vqlab speed-pair` (prompt de 2048 tokens, 128 tokens generados, sin drafting):

| Metrica | Este modelo | gemma-4-e4b-it-8bit |
|---|---|---|
| Decodificación | 83,0 tok/s (1,00x) | 83,4 tok/s |
| Prefill | 3633 tok/s (1,05x) | 3562 tok/s |
| Pico de memoria | 7,8 GB | 8,8 GB |

El autor advierte que el throughput varía entre chips Apple y que debe compararse la ratio, no los valores absolutos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: pico medido de 7,1 GB en chat corto y 7,5–7,8 GB con prefill de 2048 tokens y decodificación de 128 tokens; el tamaño en disco es de 7,39 GiB.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no hay soporte CUDA ni ROCm documentado.
- Cabe en Macs de consumo con 16 GB de memoria unificada o más; con 8 GB el margen es insuficiente para el pico medido.
- Despliegue: Knurlogic (`knurlogic serve`), `mlx_lm.chat` con `mlx-lm>=0.31.3`, o el fork de exo con soporte MTP para despliegues multi-nodo.
- Throughput de referencia en M3 Ultra: 83–89 tok/s de decodificación y 3562–3633 tok/s de prefill; en chips inferiores las cifras serán proporcionalmente menores.
- No compatible con vLLM, llama.cpp, Ollama nativo ni TGI, ya que el runtime VQ se distribuye como `model.py` específico de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Plataforma |
|---|---|---|---|---|---|
| gemma-4-e4b-it-VQ-PLE (este) | 5.651.014.986 | no disponible | 7,39 GiB | Gemma | MLX / Apple Silicon |
| mlx-community/gemma-4-e4b-it-8bit | no disponible | no disponible | 8,38 GiB | Gemma | MLX / Apple Silicon |
| google/gemma-4-e4b-it (bf16) | no disponible | no disponible | no disponible | Gemma | Múltiple |

Frente al 8-bit de mlx-community, este artefacto ofrece menor tamaño y menor pico de memoria, mejor KL respecto a bf16 y paridad en decodificación, con una diferencia en litbench no significativa estadísticamente (p=0,45). Frente al checkpoint bf16 original, la ventaja es la reducción de huella para ejecución local, a costa de una ligera pérdida de fidelidad. No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`, por lo que el rendimiento en castellano no está garantizado ni evaluado.
- Requiere Apple Silicon y MLX; no es desplegable en GPUs NVIDIA ni en entornos Linux con CUDA.
- El runtime VQ es código personalizado incluido en el repositorio; el autor documenta que una versión anterior del bundle estaba rota (imports incompletos y un cast fp16/bf16 que provocaba un fallo del kernel Metal), corregida en septiembre de 2026. Conviene fijar la revisión y verificar la carga antes de usar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue productivo.
- La decodificación especulativa con MTP desactiva el procesamiento por lotes en exo, por lo que no es adecuada para cargas concurrentes o multi-agente.
- El modelo tiene 26 descargas y 0 likes, con un único mantenedor comunitario; el soporte y la continuidad no están garantizados.
- Los benchmarks publicados se limitan a métricas de fidelidad y velocidad; no hay resultados en MMLU, HumanEval, GSM8K ni evaluaciones multimodales estándar.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/TheDrainFlorist/gemma-4-e4b-it-VQ-PLE
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Repositorio de Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
- Referencia 8-bit de mlx-community: no disponible (no se proporciona URL directa en la información)
