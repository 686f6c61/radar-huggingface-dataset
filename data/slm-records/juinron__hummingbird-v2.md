# SLM-Records/juinron__Hummingbird-V2

## Resumen
Hummingbird-V2 es un modelo de lenguaje base en inglés, encoder-decoder? No: decoder-only, de 9,6 millones de parámetros, desarrollado por SLM-Records (repositorio `juinron/Hummingbird-V2`) y entrenado desde cero sobre 10.000 millones de tokens. Su objetivo declarado es la finalización de texto y la puntuación de continuaciones (*continuation scoring*), no la conversación instruida ni el razonamiento de uso general. Emplea una arquitectura Transformer solo decoder con atención por grupos (GQA) y SwiGLU, 14 capas, dimensión oculta de 240 y un vocabulario BPE a nivel de byte de 4.096 tokens, con una longitud máxima de contexto de 2.048 tokens.

El modelo es relevante como ejemplo de entrenamiento de modelos extremadamente pequeños y eficientes (SLM) con optimizadores modernos (Muon combinado con AdamW) y una mezcla de datos educativos y matemáticos de alta calidad: FineWeb-Edu (55 %), Cosmopedia v2 (15 %), FineMath 4+ (10 %), DCLM baseline (10 %), Dolma 3 science/QA/code (7 %) y FinePDFs-Edu (3 %). Está pensado para experimentación en entornos con recursos muy limitados, investigación sobre escalado en modelos pequeños y evaluación de correlaciones entre arquitectura y rendimiento en escala de millones de parámetros.

No es un modelo conversacional ni alineado: la propia model card aclara que no está ajustado a instrucciones ni sometido a alineación de seguridad, y sus resultados de evaluaciones zero-shot son modestos, propios de un modelo de ~10 M de parámetros entrenado con un presupuesto reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención por grupos (GQA) y SwiGLU; etiqueta `microloop_diffusion` en los metadatos del Hub, sin detalle adicional |
| Parámetros totales | 9.592.720 según la model card (9.756.560 en los metadatos del Hub) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (entrenado con contexto de 512 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; tamaño del repo 0,0 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers) |
| Capas / dimensión oculta | 14 / 240 |
| Vocabulario | BPE a nivel de byte, 4.096 tokens, con conciencia de dígitos |
| Optimizadores | Muon y AdamW |
| Requiere código remoto | Sí (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
La model card describe un Transformer solo decoder con 14 capas, dimensión oculta de 240, atención por grupos (grouped-query attention) y activación SwiGLU. Los metadatos del Hub incluyen la etiqueta `microloop_diffusion`, que sugiere alguna variante o componente asociado a difusión, pero la información disponible no detalla en qué consiste ni cómo se integra en la arquitectura; el resto de la documentación la describe explícitamente como decoder-only Transformer. El vocabulario es un BPE a nivel de byte de 4.096 tokens con gestión específica de dígitos.

El entrenamiento se realizó desde una inicialización aleatoria (no es un fine-tuning de V1) sobre un total de 10.000 millones de tokens con una longitud de contexto de 512 tokens durante el entrenamiento, ampliando la ventana máxima a 2.048 tokens. Los optimizadores empleados fueron Muon y AdamW. La mezcla de datos está detallada en la model card: FineWeb-Edu 55 %, Cosmopedia v2 15 %, FineMath 4+ 10 %, DCLM baseline 10 %, Dolma 3 (science, QA y code) 7 % y FinePDFs-Edu 3 %. No se menciona uso de RLHF, DPO ni ajuste a instrucciones.

## Capacidades
- Generación de texto autocompletado y completado de continuaciones en inglés.
- Puntuación de continuaciones (utilizable para ranking o filtrado de textos).
- Capacidad limitada de razonamiento aritmético y matemático elemental (modelo evaluado en ArithMark-3 con 36,00).
- Comprensión básica de inglés con vocabulario compacto de 4.096 tokens.
- Sin soporte documentado de tool calling o function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin modo thinking, visión, audio ni capacidades multimodales.
- Modelo base, no ajustado a instrucciones ni alineado a seguridad.

## Casos de uso
- Autocompletado de texto en inglés para prototipos y demos locales: el modelo completa prefijos cortos y puede ejecutarse en CPU con un coste computacional mínimo, útil para validar pipelines antes de escalar a modelos mayores.
- Puntuación y ranking de continuaciones: el objetivo declarado de continuation scoring permite emplearlo como modelo de recompensa preliminar o para filtrar candidatos generados por otros sistemas en experimentos de investigación.
- Investigación sobre modelos pequeños: sirve como referencia para estudiar leyes de escalado en el rango de 10 M de parámetros y comparar configuraciones de datos (FineWeb-Edu, FineMath, DCLM, Dolma) en ablaciones controladas.
- Experimentos de destilación o inicialización: al ser un modelo base ligero, puede usarse como punto de partida en experimentos de preentrenamiento continuado o como estudiante en pipelines de destilación.
- Evaluación de optimizadores (Muon + AdamW): la reproducibilidad declarada (con ficheros de procedencia y datos de entrenamiento) permite estudios comparativos de optimizadores en modelos pequeños.
- Uso educativo y de benchmarking de infraestructura: el bajo requisito de recursos lo convierte en una opción para probar herramientas de despliegue, cuantización o motores de inferencia en entornos donde no caben modelos mayores.
- Generación de divulgación o texto educativo en inglés a escala de pruebas: al entrenarse con mezcla principalmente de FineWeb-Edu, puede generar texto con tono divulgativo en tareas de bajo riesgo y siempre con revisión humana.

## Benchmarks y rendimiento
Resultados zero-shot publicados por el autor para el checkpoint de 10B tokens (precisión normalizada de continuación en porcentaje; Intelligence Index es un compuesto normalizado por azar):

| Benchmark | Hummingbird-V2 | Referencia comparable |
|---|---|---|
| HellaSwag | 27,63 | No disponible |
| ARC-Easy | 39,39 | No disponible |
| ARC-Challenge | 21,16 | No disponible |
| PIQA | 57,40 | No disponible |
| ArithMark-3 | 36,00 | No disponible |
| Chance-normalized Intelligence Index | 9,556 | No disponible |

Los propios autores indican que estas evaluaciones sirvieron para seleccionar el checkpoint liberado y que no han sido verificadas de forma independiente. No se dispone de comparación directa con base de otros modelos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; por el tamaño (~9,6 M de parámetros) el modelo ocupa del orden de decenas de megabytes en FP32/FP16, aunque la model card no aporta cifras confirmadas.
- GPU recomendadas: no específicas; por tamaño cabe en cualquier GPU consumer (RTX 3090, RTX 4090, RTX 3060) y en CPU.
- Opciones de despliegue: Transformers con código remoto (`trust_remote_code=True`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (los pesos son safetensors, no GGUF).
- Latencia y throughput: no disponibles.
- Nota técnica: el ejemplo de la model card llama a `generate` con `use_cache=False`, lo que implica que no se ha validado la caché KV en el código empaquetado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| Hummingbird-V2 | ~9,6 M | 2.048 | Decoder-only Transformer, base en inglés | Apache-2.0 |
| Hummingbird-V1 | No disponible | No disponible | Decoder-only Transformer, base en inglés | No disponible |
| SmolLM2-135M | 135 M | No disponible en la información | Decoder-only Transformer | No disponible |
| Qwen2.5-0.5B | ~0,5 B | No disponible en la información | Decoder-only Transformer | No disponible |

La comparativa con modelos abiertos mayores solo se puede realizar a nivel cualitativo; no hay datos de benchmarking cruzado en la información proporcionada.

## Limitaciones y advertencias
- Modelo muy pequeño (~10 M de parámetros): alta probabilidad de errores factuales y de razonamiento; no apto para decisiones consecuentes.
- No ajustado a instrucciones ni alineado a seguridad: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- Sesgos: al entrenarse principalmente con FineWeb-Edu y fuentes web en inglés, los sesgos propios de esos datasets no se han analizado ni documentado.
- Riesgo de alucinación elevado por tamaño reducido y ausencia de alineación.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 2.048 tokens y entrenamiento con 512 tokens, lo que reduce la calidad en secuencias largas.
- Requiere `trust_remote_code=True`, con el riesgo de ejecución de código personalizado; conviene revisar el código empaquetado antes de usarlo.
- Licencia Apache-2.0 sobre el paquete del modelo; los datasets de terceros tienen sus propios avisos en NOTICE y TRAINING_DATA.md.
- Las métricas publicadas son autoinformadas y no verificadas de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/juinron__Hummingbird-V2
- Hummingbird-V1: https://huggingface.co/juinron/Hummingbird-V1
- Datasets citados: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath, mlfoundations/dclm-baseline-1.0, allenai/dolma3_dolmino_mix-100B-1025, allenai/dolma3_dolmino_mix-10B-1025, HuggingFaceFW/finepdfs-edu
- Ficheros de procedencia dentro del repo: TRAINING_DATA.md, training/provenance.json, NOTICE, LICENSE
