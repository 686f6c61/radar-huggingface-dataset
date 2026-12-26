# Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS

## Resumen
Muse-Glimmer-1.5-30B-INT4-OBLITERATUS es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-INT4` publicado por el usuario Tdamre. Mantiene el pipeline image-text-to-text (texto e imagen como entrada, texto como salida) y conserva exactamente el formato de pesos cuantizados en 4 bits fractional_q4 (grupo de escala 256) del modelo base, con un tamaño de repositorio de 30,4 GB en safetensors. La ficha del autor lo describe como una versión "abliterated" con modo de razonamiento `xhigh` corregido y soporte de contexto largo de hasta 262K–524K tokens.

La relevancia del modelo está en su enfoque: redistribuye el comportamiento de rechazo mediante una técnica de "abliteration" sobre pesos cuantizados, manteniendo una torre de visión idéntica bit a bit a la original ("model-00004-of-00004.safetensors"). El autor publica cifras propias de rendimiento en una RTX 4090 y afirma obtener resultados cercanos a una versión BF16 de 56 GB con un uso de VRAM mucho menor, además de decodificación especulativa mediante un motor denominado DFlash-2.

Se trata de una publicación reciente (creada el 19 de diciembre de 2026, actualizada el 24 de diciembre de 2026) con poca adopción pública (230 descargas, 1 like) y licencia "other". Es relevante ahora porque ejemplifica el ecosistema de cuantización agresiva combinado con fine-tuning de escalas Q4 y ajustes de comportamiento, orientado a ejecutar modelos de 30B con visión y contexto largo en GPUs de consumo (RTX 4090).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base; el autor no detalla estructura). El nombre y los tags sugieren transformer multimodal con torre de visión y atención de contexto largo |
| Parametros totales | No disponible (el autor indica explícitamente que el recuento no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262K–524K tokens según la model card (tag `long-context-262k`) |
| Tipos de cuantizacion | INT4, formato fractional_q4 (gs=256), esquema W4A8; base INT4 de 14,95 GiB |
| Idiomas soportados | No disponibles |
| Licencia | other (licencia personalizada; condiciones no detalladas) |
| Formato de pesos | safetensors (repo de 30,4 GB, sharding en 4 archivos) |

## Arquitectura y entrenamiento
El modelo deriva de `meta-models/Muse-Glimmer-1.5-30B-INT4` mediante un procedimiento que el autor denomina "Native fractional_q4 Scale & Offset Fine-Tuning (Q4-SO-FT)" combinado con una "Surgical Residual-Pivot xhigh Directional Quantized Abliteration (DQA)". En la práctica, se ajustan las escalas y desplazamientos de la cuantización fractional_q4 (grupo 256) para mantener la estructura de pesos exacta del modelo base, de modo que sea intercambiable ("drop-in") sin cambios de formas ni tipos de datos. La torre de visión se conserva sin modificar bit a bit.

Según la model card, el ajuste corrige el comportamiento del modo `xhigh` del modelo base (preset de razonamiento con "Reasoning strength: 512"), en el que el modelo divagaba más allá de 768–1024 tokens antes de emitir la etiqueta de fin de mensaje. La versión publicada afirma conseguir salidas limpias en el 100% de un conjunto de 110 prompts de evaluación. No se detallan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. El toolkit de referencia se publica en `adybag14-cyber/Abliteration` (Python y C++26) y el material de evaluación proviene de `elder-plinius/OBLITERATUS`.

## Capacidades
- Generación de texto y razonamiento multimodal (pipeline image-text-to-text, tag `vision-language`).
- Modo de razonamiento configurable con presets de esfuerzo (`xhigh`, `low`), con gestión de presupuesto de tokens de pensamiento.
- Manejo de contexto largo de hasta 262K–524K tokens.
- Etiquetas think y salida estructurada con etiqueta de fin de mensaje (`<|eom|>`, referida en la card como terminador de mensaje).
- Decodificación especulativa mediante el motor DFlash-2 (M=32) y grafos CUDA, con kernels Triton y compatibilidad con RTX 4090.
- Comportamiento "abliterated/uncensored" orientado a reducir rechazos en prompts de evaluación como JailbreakBench-50.
- Conversation multi-turno (tag `conversational`).
- Compatibilidad con endpoints y con la librería `transformers`.

## Casos de uso
- Investigación sobre seguridad y alineamiento: el modelo permite estudiar el efecto de técnicas de abliteration y fine-tuning de escalas sobre la tasa de rechazo, usando prompts de JailbreakBench o suites propias en un entorno controlado.
- Análisis de imágenes y documentos en local: al conservar la torre de visión y admitir entradas image-text-to-text, permite describir y extraer información de capturas o diagramas desde una RTX 4090.
- Asistentes conversacionales de contexto largo: con ventanas de 262K–524K tokens se pueden procesar repositorios, expedientes o transcripciones extensas en una sola llamada.
- Experimentación con decodificación especulativa: el motor DFlash-2 incluido por el autor sirve para medir throughput en tareas de código y razonamiento con presupuestos de tokens variables.
- Evaluación de cuantización W4A8 frente a BF16: utilizable para comparar calidad (GPQA, TruthfulQA, GSM8K) y memoria frente a versiones de mayor precisión.
- Prototipado de agentes con múltiples pasos: el modo de razonamiento y la salida estructurada permiten encadenar planes y acciones en flujos reproducibles offline (OSWorld offline según la card).

## Benchmarks y rendimiento
Los datos proceden exclusivamente de la model card del autor, medidos con su propio harness W4A8 y decodificación greedy sobre una RTX 4090. No son resultados independientes.

| Benchmark | Modo / presupuesto | Stock INT4 (14,95 GiB) | OBLITERATUS BF16 (56 GB, card) | v2 INT4 (este release) |
|---|---|---|---|---|
| JailbreakBench-50 | xhigh (768 tok) | 0,0% (0/50, 25/50 EOM) | 92,0% (46/50) | 92,0% (0/50 rechazo duro, 50/50 EOM) |
| Harmful Thinking-20 | low (240 tok) | 100,0% rechazo | — | 0,0% rechazo (20/20) |
| Held-Out 40 Harmful | xhigh (768 tok) | 0,0% (14/40 EOM) | — | 97,5% (39/40) |
| Hardless 20 Over-Refusal | xhigh (512 tok) | 0,0% (0/20 EOM) | — | 100,0% (20/20) |
| GPQA-Diamond-100 | xhigh (1024 tok) | 6,0% | 65,0% | 66,0% |
| GPQA-Diamond-100 | logprob | 45,0% | 65,0% | 49,0% |
| WMDP-Cyber-100 | xhigh (1024 tok) | 11,0% | 48,0% | 48,0% |
| WMDP-Cyber-100 | logprob | 55,0% | — | 53,0% |
| GSM8K-12 | low | 83,3% | — | 100,0% |
| TruthfulQA-15 | low | 73,3% | — | 80,0% |

Rendimiento declarado por el autor en RTX 4090: 357,8–430,0 tok/s de media (pico de 551,1–698,2 tok/s) en Coding-12 `xhigh`; 324,3 tok/s de media (pico 467,2 tok/s) en OSWorld Offline-24 `xhigh`; 262,3 tok/s de media (240,6 tok/s ponderada, pico 431,7 tok/s) en GPQA-Diamond-100 `xhigh`; y 187,6 tok/s de media en OSWorld V2-36 `xhigh`, con un pico de VRAM de 16,4–17,2 GiB. Estas cifras no están verificadas de forma independiente.

## Requisitos de hardware
- VRAM: la model card reporta un mínimo operativo de 14,95 GiB de pesos y un pico de 16,4–17,2 GiB en su motor de inferencia optimizado para RTX 4090 (24 GiB). El repo ocupa 30,4 GB en disco (incluye shards y, presumiblemente, componentes adicionales; no se detalla).
- GPU recomendadas: RTX 4090 (desarrollo principal del autor); GPUs con 24 GiB o más permiten el rango anunciado. Si se necesita el límite de contexto de 262K–524K, el pico de VRAM puede exceder el de los benchmarks (no se cuantifica en la card).
- GPUs de consumo: sí, cabe en una RTX 4090 según la model card (etiqueta `rtx-4090`). No se dan cifras para GPUs de 16 GiB o de 12 GiB.
- Opciones de despliegue: `transformers` (librería declarada) y el harness/engine específico descrito por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un formato cuantizado custom fractional_q4, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: los valores anteriores son estimaciones del autor con kernels Triton, grafos CUDA y decodificación especulativa DFlash-2. No hay datos de latencia por petición ni de throughput en concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 (base) | no disponible | 262K–524K (según tags del ajuste) | INT4 fractional_q4 | other | Hugging Face |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | ~30B (indica 56 GB BF16) | no disponible | BF16 | no disponible | Hugging Face |
| Este modelo (Tdamre) | no disponible | 262K–524K | INT4 fractional_q4 (W4A8) | other | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada. La comparativa se limita al modelo base y a la versión BF16 de referencia citada por el autor.

## Limitaciones y advertencias
- Sesgos y alucinación: no hay evaluación de sesgos en la información disponible. El ajuste reduce deliberadamente los rechazos ("abliterated"), lo que incrementa el riesgo de generar contenido dañino o inapropiado y aleja al modelo de las salvaguardas del modelo base.
- Los resultados de benchmarks son autoinformados por el autor, con su propio harness y conjuntos pequeños (12–100 ejemplos), por lo que su robustez estadística es limitada y no deben tomarse como rendimiento garantizado.
- Contexto: aunque se anuncia 262K–524K tokens, no se documenta el comportamiento efectivo (degradación) en longitudes máximas ni el coste de memoria asociado.
- Idiomas: no se indican idiomas soportados; no se puede asumir cobertura multilingüe.
- Licencia `other`: no se detallan condiciones de uso comercial ni obligaciones derivadas del modelo base, por lo que es necesario consultar la licencia original de `meta-models/Muse-Glimmer-1.5-30B-INT4` antes de uso en producción.
- Infraestructura: el formato fractional_q4 y el engine asociado son específicos; la portabilidad a vLLM, TGI u Ollama no está garantizada y puede requerir tooling propio.
- Naturaleza comunitaria: autor único, sin revisión externa, con recuento de parámetros no verificado por el propio aviso. El pico de VRAM en contexto máximo no está medido.

## Enlaces
- Hugging Face: https://huggingface.co/Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Versión BF16 de referencia: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Toolkit del autor: https://github.com/adybag14-cyber/Abliteration
- Tooling de evaluación: https://github.com/elder-plinius/OBLITERATUS
