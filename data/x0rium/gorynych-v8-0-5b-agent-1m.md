# x0rium/Gorynych-v8-0.5B-Agent-1M

## Resumen

Gorynych-v8-0.5B-Agent-1M es un modelo de lenguaje de 512,9 millones de parámetros desarrollado por el usuario x0rium como prueba de concepto arquitectónica, no como asistente de producción. Se entrena desde cero con un presupuesto de preentrenamiento de solo 1.000 millones de tokens (28 dólares en 8× RTX 5090) y se postentrena en una única RTX 4090 de consumo (24 GB) mediante SFT, RLVR con Dr.GRPO + DAPO y una extensión de contexto largo hasta 4K.

Su interés reside en tres propiedades poco habituales a escala 0,5B: recuperación generativa exacta tipo Needle-in-a-Haystack a 1.000.000 de tokens con solo 4,52 GB de RAM en Apple Silicon, decodificación especulativa MTP-2 integrada con paridad tensorial 518/518 entre CUDA y MLX, y una eficiencia de datos de 300× frente a Pythia-410M en benchmarks lm-eval 0-shot.

La arquitectura es un híbrido post-transformer con 0% RoPE: mezcla Householder DeltaNet, Polar Titans-MLP y atención dispersa SymTopK, con un MoE disperso de grano fino en el FFN. Está publicado bajo licencia MIT, con pesos en safetensors y librería MLX, y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida post-transformer sin RoPE (DeltaNet + Titans-MLP + SymTopK attention + MoE disperso) |
| Parametros totales | 512.861.996 (380,5M cuerpo + 132,4M embeddings atados, V=129.280) |
| Parametros activos | 16 expertos enrutados top-2 + 1 experto compartido (MoE de grano fino, d=512) |
| Longitud de contexto | Entrenamiento 1.024 tokens; extensión a 4.096; extrapolación verificada hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (978 MB BF16, un único model.safetensors) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con d_model=1024, 16 cabezas (head_dim=64) y emplea cero embeddings rotatorios en toda la red. Los mezcladores de secuencia se reparten en 8 capas de Householder DeltaNet (implementadas en Triton FLA y Metal), 1 capa de Polar Titans-MLP en la capa 5 (memoria de pesos rápidos con 5 pasos de Newton-Schulz y momento de sorpresa) y 3 capas de SymTopKAttention en las capas 3, 7 y 11 (GQA con H_kv=4, top-K disperso exacto K=16 sobre coseno, inicialización QK simétrica por rol y log-recencia). La topología residual usa 4 flujos Birkhoff doblemente estocásticos (mHC con Sinkhorn-Knopp), Value-Residual de ResFormer y convoluciones causales depthwise Canon-AC. El FFN es un FineGrainedSparseMoE con 16 expertos Padé-GLU enrutados (top-2 activos) más 1 experto compartido, con balanceo de carga sin pérdida auxiliar. Incluye una cabeza MTP-2 integrada para decodificación especulativa con rollback de caché sin copia.

El entrenamiento se ejecuta en cuatro etapas: preentrenamiento base con 1.000 millones de tokens de DCLM en 8× RTX 5090 (2h 10m, 28 dólares, 114,9k tok/s, MuonAdamW), SFT de formato y grounding con 20.400 ejemplos enmascarados por respuesta (Toucan-1.5M MCP, SQuAD-v2 multi-documento con preguntas sin respuesta y RULER-2026) más 15% de replay DCLM, RLVR con Dr.GRPO + DAPO (60 pasos de rollout, G=8, Clip-Higher [0,80, 1,28], KL con SFT congelado β=0,005) y extensión de contexto largo a 4K en 120 pasos. El resultado es una PPL de validación de 38,78 tras el preentrenamiento y una NLL de needle a 4K que baja de 1,217 a 0,0094.

## Capacidades

- Generación de texto en inglés con razonamiento básico y respuesta a preguntas extractivas y multi-documento.
- Recuperación generativa exacta en contextos ultra largos: Needle-in-a-Haystack verificado hasta 1.000.000 de tokens con acierto exacto.
- Tool calling y MCP: genera JSON válido para invocación de herramientas con una tasa del 99,2% tras RLVR.
- Razonamiento multi-paso verificado con RLVR (verificadores deterministas de MCP y Long-QA).
- Decodificación especulativa MTP-2 integrada con velocidad de 248–307 tok/s en Apple Silicon y exact_match=True.
- Capacidades multilingües: solo inglés.
- Sin soporte de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en arquitecturas sin RoPE: sirve como banco de pruebas reproducible para estudiar extrapolación de longitud con DeltaNet, Titans y atención dispersa, a un coste de cómputo de 28 dólares.
- Recuperación en documentos masivos: procesar corpus de hasta un millón de tokens en un solo pase para localizar datos concretos (códigos, cifras, pasajes) con recuperación exacta, útil en auditoría documental o análisis de logs extensos.
- Evaluación de decodificación especulativa: usar la cabeza MTP-2 para medir ganancias de throughput (1,69×–2,60×) en pipelines de inferencia sobre Apple Silicon con MLX.
- Prototipado de agentes con MCP: generar llamadas a herramientas en JSON válido para experimentar con flujos de agente y verificadores deterministas antes de escalar a modelos mayores.
- Estudio de eficiencia de datos: comparar curvas de aprendizaje frente a Pythia-410M con 300× menos tokens para investigar recetas de preentrenamiento de bajo presupuesto.
- Validación de paridad cross-platform: verificar que un mismo checkpoint safetensors carga con strict=True en PyTorch CUDA y MLX, útil para desarrolladores que mantienen inferencia en ambos entornos.
- Educación y docencia: ejemplo completo y de bajo coste de un pipeline SFT → RLVR → extensión de contexto documentado de principio a fin.

## Benchmarks y rendimiento

Needle-in-a-Haystack generativo exacto (Apple M5 Max, MLX BF16, haystack 100% único):

| Longitud | Distancia aguja | rec_scale | Exact Match | Velocidad | RAM total |
|---:|---:|---:|---:|---:|---:|
| 16.384 | 14.721 tok | 1,00 | True | 107,5 tok/s | 1,13 GB |
| 65.536 | 58.958 tok | 1,00 | True | 88,0 tok/s | 1,43 GB |
| 262.144 | 235.905 tok | 0,25–0,35 | True | 30,9 tok/s | 2,91 GB |
| 1.000.000 | 899.975 tok | 0,25 | True | 41,1 tok/s | 4,52 GB |

Benchmark MCP + contexto largo (320 tareas retenidas, Apple M5 Max, MLX):

| Checkpoint | Precisión | MCP JSON válido (120) | MCP nombre herramienta | Long-QA exacto (200) | Long-QA contiene | Score combinado | Velocidad MTP-2 |
|---|---|---:|---:|---:|---:|---:|---:|
| Base 1.0B DCLM | BF16 | 0,83% | 0,00% | 0,00% | 13,50% | 0,0394 | 307,5 tok/s |

Comparación lm-eval 0-shot frente a Pythia-410M: HellaSwag 42,8% vs 40,6%; ARC-Easy 47,0% vs 45,6%. Preentrenamiento base: Val PPL 38,78, HellaSwag 42,0%, NIAH 32K al 100%. La model card no publica resultados completos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: 4,52 GB totales (4,25 GB activos + 0,27 GB caché Metal) para inferencia a 1M de tokens en BF16; 1,13 GB a 16K.
- GPU recomendadas: RTX 4090 (24 GB) para postentrenamiento y CUDA; Apple Silicon (M5 Max verificado) para MLX.
- Cabe en GPU de consumo: sí, en RTX 4090 y en Apple Silicon con memoria unificada; el checkpoint BF16 ocupa 978 MB.
- Opciones de despliegue: MLX (librería oficial del repo) y PyTorch CUDA con Triton/FLA (omega/torch_v8). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41,1 tok/s a 1M de contexto, 88,0 tok/s a 64K, 107,5 tok/s a 16K; con MTP-2 especulativo, 248–307 tok/s (1,69×–2,60× de aceleración).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gorynych-v8-0.5B-Agent-1M | 512,9M | 1.024 (ext. 4K, extrapolado 1M) | MIT | Hugging Face (MLX) | PoC arquitectónica, solo inglés, 1B tokens de preentrenamiento |
| Qwen2.5-0.5B | ~500M | 32.768 | Apache 2.0 | Hugging Face, ecosistema amplio | Modelo de producción con ~18.000× más tokens de preentrenamiento |
| Pythia-410M | 410M | 2.048 | Apache 2.0 | Hugging Face | Referencia de eficiencia de datos en la model card (300B tokens) |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Hugging Face | Alternativa pequeña de producción, multilingüe |

## Limitaciones y advertencias

- Es una prueba de concepto arquitectónica, no un asistente de chat de producción: solo ha visto 1.000 millones de tokens de inglés, unas 18.000 veces menos que Qwen2.5-0.5B.
- Riesgo elevado de alucinación y baja calidad en conversación general fuera de las tareas de recuperación y MCP para las que se postentrenó.
- Solo inglés; sin capacidades multilingües.
- La extrapolación a 1M de tokens depende de un escalado de log-recencia (rec_scale) ajustado manualmente (0,25–0,35), no de un mecanismo automático; los resultados fuera de ese rango no están verificados.
- Los benchmarks publicados son escasos (NIAH, MCP, Long-QA, HellaSwag, ARC-Easy); no hay MMLU, HumanEval ni GSM8K, lo que impide una evaluación completa de capacidades generales.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y la naturaleza de investigación del checkpoint desaconsejan su despliegue en producción sin validación adicional.
- La paridad CUDA/MLX está verificada a nivel de tensores (518/518), pero el rendimiento y el comportamiento pueden diferir entre plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/x0rium/Gorynych-v8-0.5B-Agent-1M
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset Toucan-1.5M: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Dataset SQuAD-v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Repositorios mencionados en la model card: omega/torch_v8 (PyTorch CUDA) y omega/hydra_omega (Apple Silicon MLX); no se proporcionan URL directas.
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
