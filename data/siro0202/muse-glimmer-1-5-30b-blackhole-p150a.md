# Siro0202/Muse-Glimmer-1.5-30B-Blackhole-p150a

## Resumen
Muse-Glimmer-1.5-30B-Blackhole-p150a es un port nativo a TTNN y tt-metal de Muse-Glimmer-1.5-30B (modelo de texto de meta-models) para ejecutarse íntegramente en una única tarjeta Tenstorrent Blackhole p150a de 32 GB de GDDR6. El autor, Siro0202, ha reescrito el camino de inferencia con 41 kernels Tensix personalizados que cubren atención, caché KV paginada, normalizaciones RMS, prefill y cabeza de salida, manteniendo los pesos convertidos a BFP4 (modo por defecto) o BFP8 parcial (modo calidad).

El modelo resuelve un problema concreto: servir un modelo de 30B con contexto largo sin GPU de NVIDIA ni CUDA, sobre hardware de aceleradores Tensix con 110 núcleos. Incorpora decodificación especulativa mediante un drafter de 5 capas que propone árboles de tokens verificados en un solo kernel fusionado, y atención dispersa por bloques en las 13 capas globales para alcanzar hasta 1.048.576 tokens de contexto.

Es relevante ahora porque demuestra que un stack alternativo (TTNN/tt-metal) puede ejecutar inferencia de producción con una API compatible con OpenAI y tool calling, con cifras medidas de 28,28 tok/s en decodificación simple y 52-83 tok/s con el drafter activado. La licencia del port es Apache 2.0 y los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida: 39 capas de ventana deslizante (2.048 tokens) y 13 capas globales (L3, L7, ..., L51), GQA con 32 cabezas de consulta y 2 cabezas KV, dimensión de cabeza 128, RoPE y puerta sigmoide sobre la salida de atención |
| Parametros totales | 30B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE; MLP denso SwiGLU 6.656 → 19.968 → 6.656) |
| Longitud de contexto | 1.048.576 tokens máximos; valores configurables con `serve --context`: 65.536, 135.168 (por defecto), 524.288 y 1.048.576 |
| Tipos de cuantizacion | BFP4 por defecto (matrices de atención, MLP y cabeza); modo calidad con BFP8 en atención y 24 matrices MLP; embeddings, norma final y cabeza en BF16; KV en BF16 |
| Idiomas soportados | Inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (`packed/layer-*`, `packed/head-*`, `packed/bfp8-*`, `packed/drafter.safetensors`); vocabulario de 202.752 tokens |

## Arquitectura y entrenamiento
La arquitectura base es un transformer decoder-only de 52 capas con vocabulario de 202.752 tokens y dimensión de modelo 6.656. Las capas se dividen en 39 de ventana deslizante con RoPE (ventana 2.048) y 13 capas globales sin codificación posicional que atienden todo el contexto. La salida de atención pasa por una puerta sigmoide fusionada con la unión de cabezas, y la MLP es SwiGLU densa. La cabeza de salida (6.656 x 202.752) aplica un logit soft-cap de 20.

El port a Blackhole p150a sustituye las operaciones estándar por 41 kernels Tensix propios: atención fusionada para decodificación, caché KV paginada repartida en los 8 bancos de DRAM (una página de 32 tokens por banco, 256 tokens por página agregada), atención dispersa por bloques para las capas globales a 512K y 1M (selección de bloques en tarjeta con `prompt_sparse_pool`, `prompt_sparse_select`, `prompt_quest_pool` y `paged_sparse_select`), prefill con flash attention en streaming sobre los 110 núcleos, y una cabeza top-16 fusionada con remuestreo en BF16 en el host. La decodificación especulativa usa un drafter de 5 capas con los pesos originales sin modificar y un kernel `verify_tree_attend` que verifica todo el árbol de borradores en un único despacho.

No se proporciona información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Sí se detallan las revisiones exactas de origen: los pesos provienen de `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`) y el drafter de `meta-models/Muse-Glimmer-1.5-30B-assistant` (revisión `f8417c127ef82fd30337acd210ea2a89c9f9f65c`), ambos con copia byte a byte del archivo del drafter.

## Capacidades
- Generación de texto en inglés y coreano con un único checkpoint de 30B.
- Contexto largo extremo: hasta 1.048.576 tokens mediante atención dispersa en las 13 capas globales.
- Decodificación especulativa con drafter de 5 capas y verificación de árbol completo en un kernel, con velocidad medida de 52 a 83 tok/s.
- Servidor compatible con la API de OpenAI (endpoint de chat completions) para integración directa.
- Tool calling y function calling expuestos por el servidor compatible con OpenAI.
- Modo calidad (`--quality`) que sube 24 matrices MLP y las matrices de atención a BFP8 a costa de mayor huella de memoria.
- Dos configuraciones de inferencia: decodificación sin drafter (28,28 tok/s, 29,51 tok/s solo en dispositivo) y con drafter.
- Trazado de dispositivo: cada paso de decodificación y verificación se graba una vez y se reproduce después, evitando el despacho de kernels token a token desde el host.

## Casos de uso
- Atención al cliente multi-turno con contexto muy largo: el modelo mantiene conversaciones de hasta 135.168 tokens en atención densa (y hasta 1M con dispersa) sin truncar el historial, y el servidor compatible con OpenAI permite enchufarlo a frameworks existentes.
- Despliegue de inferencia sin NVIDIA/CUDA: organizaciones con tarjetas Tenstorrent Blackhole p150a pueden servir un modelo de 30B completo en una sola tarjeta de 32 GB, sin depender de drivers propietarios de GPU.
- Asistente de código con tool calling: la API compatible con OpenAI con function calling permite integrar el modelo en agentes que invocan herramientas (ejecución de tests, consulta a repositorios, búsqueda).
- Análisis de documentos largos: los 135.168 tokens densos cubren contratos, informes o transcripciones extensas sin chunking, con la salvedad de la caída de RULER a partir de 512K.
- Evaluación de decodificación especulativa: el repositorio incluye drafter y banco de medidas, útil como referencia reproducible de speedup de tree drafting en hardware no convencional (52-68 tok/s en chat corto frente a 28,28 sin drafter).
- Prototipado de kernels TTNN/tt-metal: los 41 kernels personalizados (`attention`, `paged_*`, `prompt_sparse_*`, `norm*`, `head_topk`, `verify_tree_attend`) son material de partida para investigaciones de atención dispersa o caché paginada sobre Tensix.
- Generación de texto multilingüe inglés-coreano: soporte nativo para aplicaciones que mezclen ambos idiomas, con vocabulario amplio de 202.752 tokens.
- Servicio de extremo a extremo en producción: el binario `serve` expone la API con selección de longitud de contexto por conversación y perfiles preconfigurados por longitud.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificacion simple (sin drafter), prompt corto | 28,28 tok/s (29,51 tok/s solo en dispositivo) |
| Decodificacion simple con prompts reales de chat | 28,38 tok/s |
| Con tree drafter, respuestas cortas de chat | 52-68 tok/s (mediana 58 greedy, 52 con muestreo T=1) |
| Con tree drafter, peticiones reales del banco | 67-83 tok/s (mediana por banco) |
| RULER a 128K | 98,8 |
| RULER a 512K | 69,1 |
| RULER a 1M | 40,0 |
| Lectura de pesos MLP desde DRAM | 87-95 % del ancho de banda de 512 GB/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Tarjeta objetivo: una Tenstorrent Blackhole p150a con 32 GB de GDDR6, 110 núcleos Tensix y 512 GB/s de ancho de banda; los 52 decodificadores y la cabeza se reparten en 8 bancos de DRAM.
- No cabe en GPU de consumo: es un port específico para Tenstorrent; no se publican pesos GGUF ni formato para RTX 4090 u otras GPUs.
- Memoria: el plan de memoria del repositorio está dimensionado para los 32 GB de la tarjeta en modo BFP4; el modo calidad (BFP8) aumenta los requisitos de peso y no se detalla el margen exacto disponible.
- Despliegue: servidor propio `serve` compatible con OpenAI incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Repo de 31,5 GB en Hugging Face con los pesos empaquetados.
- Latencia y throughput: los valores del apartado de benchmarks son las únicas cifras medidas; no se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Blackhole-p150a (este) | 30B | hasta 1.048.576 | 28,28 tok/s simple; 52-83 tok/s con drafter; RULER 98,8/69,1/40,0 (128K/512K/1M) | Apache 2.0 | Hugging Face, repo de 31,5 GB |
| Muse-Glimmer-1.5-30B (original, meta-models) | 30B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base) |
| Muse-Glimmer-1.5-30B-assistant (drafter) | 5 capas | no disponible | no aplica como modelo de generación | Apache 2.0 | Hugging Face (drafter) |

No se dispone de comparación con modelos equivalentes de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Caída de calidad con atención dispersa: RULER baja de 98,8 a 128K a 69,1 a 512K y 40,0 a 1M; el propio autor advierte de que se pierden algunas agujas cuando se piden varias a la vez en los tramos largos.
- Atención densa solo hasta 135.168 tokens: por encima se activa la atención dispersa en las 13 capas globales, con las limitaciones anteriores.
- No es un modelo exportable a GPU: los pesos están en formato empaquetado y kernels TTNN/tt-metal; no hay GGUF, safetensors estándar para transformers ni soporte CUDA documentado.
- Rendimiento dependiente del host: las cifras de 28,28 tok/s se midieron en un host silencioso; el propio autor indica re-mediciones con 28,38 tok/s en prompts reales.
- Idiomas limitados a inglés y coreano; sin declaración de rendimiento en castellano.
- Origen y entrenamiento del modelo base no documentados en esta información: no hay datos de dataset, alineamiento ni sesgos conocidos.
- El drafter complica la verificación: los commits escriben solo las filas aceptadas tras verificar el árbol, pero cualquier bug en `verify_tree_attend` afecta a la corrección de la salida; conviene validar contra decodificación sin drafter.
- Licencia Apache 2.0 en el port y en el base, con atribución requerida a los repositorios originales.
- El repositorio se creó y actualizó el 2026-12-31, con 0 descargas y 0 likes: ecosistema de usuarios prácticamente inexistente y soporte comunitario no garantizado.

## Enlaces
- Repositorio del port: https://huggingface.co/Siro0202/Muse-Glimmer-1.5-30B-Blackhole-p150a
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- README en coreano: README_ko.md (dentro del repositorio)
- Banco de medidas detallado: bench/README.md (dentro del repositorio)
