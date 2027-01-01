# SLM-Records/OrisTeam__Aster-150M-v1.5

## Resumen
Aster-150M-v1.5 es un modelo de lenguaje causal de 147.096.832 parámetros (etiquetado como 150M) entrenado desde inicialización aleatoria por el autor SLM-Records dentro de la familia Aster. Es un modelo base (*base model*) en inglés, de arquitectura Transformer densa decoder-only, pensado como punto de partida para preentrenamiento continuado, adaptación de dominio y fine-tuning, no como asistente conversacional.

Se entrenó en una única ejecución de 22,9 horas sobre 8 × RTX 4090, con un coste aproximado de 105 dólares de tiempo de GPU y 50.000.297.984 tokens procesados. El autor declara una puntuación de 21,51 en el "Open SLM Intelligence Index" (puesto 22 de 253 según su propio texto). La versión se denomina v1.5 —no v2— porque no introduce arquitectura nueva: reutiliza el diseño Aster con la pila de entrenamiento, los datos y la evaluación reconstruidos.

Su relevancia actual reside en servir como referencia reproducible de receta de entrenamiento para modelos pequeños: hiperparámetros, mezcla de datos, tokenizador propio y coste de cómputo están documentados de forma explícita, lo que permite replicar o auditar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only; GQA, SwiGLU, RoPE, pre-RMSNorm, gate sigmoide en la salida de atención y QK-Norm |
| Parametros totales | 147.096.832 (embeddings de entrada/salida atados; límite duro de < 150M impuesto en código) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 4.096 posiciones configuradas (límite de configuración, no validado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado) |

Detalle adicional de arquitectura: 20 capas, tamaño oculto 768, atención con 12 cabezas de consulta y 2 cabezas KV, dimensión de cabeza 64, FFN SwiGLU con tamaño intermedio 1.792, vocabulario de 32.768 tokens con tokenizador byte-level BPE propio, RoPE con θ = 100.000 y sin sesgos lineales. Los embeddings atados ocupan 25,2M parámetros y los 20 bloques 121,9M.

## Arquitectura y entrenamiento
El modelo es un Transformer denso decoder-only de 20 capas y dimensión 768. Usa atención de consulta agrupada (GQA) con 12 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 64, y aplica RMSNorm sobre la dimensión de cabeza a consultas y claves (QK-Norm). La FFN es SwiGLU con tamaño intermedio 1.792, la normalización es pre-RMSNorm calculada en FP32 y la codificación posicional es RoPE con θ = 100.000. Sobre la salida de atención se aplica un gate sigmoide elemento a elemento (768 → 768) antes de la proyección de salida: con h = RMSNorm(x) y a la salida causal de GQA, out = W_o · (a ⊙ σ(W_g · h)).

El entrenamiento consistió en predicción del siguiente token con documentos empaquetados en ventanas de 2.048 tokens separadas por `<|endoftext|>`. Se procesaron 50.000.297.984 tokens en 47.684 actualizaciones (≈340 tokens por parámetro), con lote global de 1.048.576 tokens por paso (8 GPU × micro-lote 8 × 2.048 × 8 pasos de acumulación). El optimizador fue Muon para todas las matrices 2D de bloque (momentum de Nesterov 0,95, 5 pasos de Newton-Schulz, lr 0,02) y AdamW para el embedding atado (lr 3e-3, wd 0,1) y los pesos de normalización (lr 3e-3, wd 0), con β = (0,9, 0,95). El calendario fue warmup de 0,5B tokens, fase estable hasta 40B y decaimiento 1−√ hasta 0 en los últimos 10B (20%). Precisión FP32 en pesos maestros y estado del optimizador, autocast BF16, all-reduce de gradientes en BF16, clipping de norma global 1,0, DDP de PyTorch, SDPA con backend FlashAttention y `torch.compile`.

Datos: solo inglés, todos fuentes públicas fijadas a revisiones concretas, sin datos sintéticos, sin datos de instrucción ni chat y sin particiones de benchmark. Mezcla: FineWeb-Edu deduplicado (28,3B de 30,93B únicos), DCLM-baseline (8,6B de 10,37B), Cosmopedia v2 (4,7B de 6,22B), FineMath 3+ (4,0B de 6,24B), Wikipedia EN (3,4B de 5,15B) e InfiWebMath 4+ (1,0B de 1,41B); en total 60,32B tokens únicos disponibles y 50,0B consumidos. La fase de decaimiento cambia a la mezcla de mayor calidad. Rendimiento del entrenamiento: ~615k tokens/s de mediana, MFU ≈ 0,59 y 14,4 GB de memoria pico por GPU.

## Capacidades
- Generación de texto en inglés: continuación de documentos y completado de prompt mediante predicción del siguiente token.
- Modelo base sin ajuste por instrucciones: no responde a comandos ni mantiene rol de asistente de forma fiable.
- Razonamiento y matemáticas incipientes: la mezcla incluye FineMath 3+, InfiWebMath 4+ y Cosmopedia v2, pero no se publican evaluaciones específicas.
- Capacidad multilingüe limitada al inglés; no se entrenó con otras lenguas.
- Ventana de trabajo de 2.048 tokens (prompt más salida); las 4.096 posiciones configuradas no están validadas.
- Soporte de tool calling / function calling: no disponible (no hay datos de instrucción ni plantilla de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- Punto de partida para preentrenamiento continuado y fine-tuning supervisado en tareas de inglés.

## Casos de uso
- Preentrenamiento continuado en dominio: el modelo puede seguir entrenándose con corpus sectoriales (legal, biomédico, técnico) partiendo de 50B tokens ya vistos, con receta documentada de optimizador Muon y calendario de decaimiento reproducible.
- Fine-tuning supervisado para clasificación o extracción: al ser un base model de 147M, cabe en una sola GPU de consumo y permite ajustar tareas como clasificación de textos cortos o extracción de entidades con datasets de decenas de miles de ejemplos.
- Destilación y modelos de referencia en investigación: sirve como alumno pequeño para experimentos de destilación desde modelos mayores, o como línea base en estudios sobre escalado de recetas de entrenamiento a coste de ~105 dólares.
- Generación de texto offline en dispositivos: con 147M parámetros y contexto de 2.048 tokens, es candidato a completado de texto y autocompletado local en entornos sin conexión, siempre que se aplique cuantización y validación previas.
- Evaluación de tokenizadores: al incluir un BPE byte-level propio de 32.768 tokens, permite comparar eficiencia de tokenización frente a otros vocabularios en corpus ingleses.
- Investigación sobre salvaguardas y alineación: al no estar alineado, es útil como caso de estudio de deriva, repetición y alucinación, y como base para medir el efecto de técnicas de RLHF/DPO aplicadas después.
- Prototipado de pipelines de inferencia: permite probar integraciones con transformers, vLLM u otras pilas de servicio antes de escalar a modelos mayores, dado su bajo coste de ejecución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo cita una puntuación agregada de 21,51 en el "Open SLM Intelligence Index" (puesto 22 de 253) sin desglose por tarea ni comparación numérica con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repositorio es de 2,1 GB, dato de repositorio y no de inferencia). No se ofrecen cifras de cuantización.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con 8 × NVIDIA GeForce RTX 4090 (PCIe, sin NVLink), con 14,4 GB de memoria pico por GPU en fase de entrenamiento.
- Cabe en GPU de consumo: por el número de parámetros (147M) es compatible con tarjetas de consumo, pero no se proporcionan requisitos de VRAM validados para inferencia.
- Opciones de despliegue: librería transformers con `custom_code` (requiere `trust_remote_code`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se midió ~615k tokens/s de mediana y MFU ≈ 0,59.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Aster-150M-v1.5 | 147.096.832 | 2.048 entrenados (4.096 configurados) | inglés | cc-by-sa-4.0 | no disponible (solo índice agregado del autor) |
| Aster-0.5B (familia del mismo autor) | ~500M (no confirmado) | no disponible | inglés (línea previa en polaco) | no disponible | no disponible |
| Aster y Koliber (versiones previas) | no disponible | no disponible | polaco | no disponible | no disponible |
| Otros modelos < 150M | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con los modelos de la propia familia Aster; no se aportan datos de terceros para una comparación cuantitativa.

## Limitaciones y advertencias
- Es un modelo base: no ha recibido ajuste por instrucciones ni alineación de seguridad; inventa hechos, números y nombres, y puede derivar o repetirse.
- Requiere fine-tuning, evaluación y salvaguardas antes de cualquier uso práctico.
- Entrenado solo en inglés; no hay capacidades multilingües.
- Contexto de trabajo real de 2.048 tokens (prompt más salida); las 4.096 posiciones configuradas no constituyen una afirmación validada de contexto largo.
- Sin datos sobre sesgos; al entrenarse sobre datos web (FineWeb-Edu, DCLM, Wikipedia) cabe esperar sesgos propios de esas fuentes, aunque no están medidos.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con el producto o pipeline de destino.
- Requiere código personalizado (`custom_code`), lo que implica ejecutar código del autor al cargar el modelo con `trust_remote_code`.
- No se documentan tokenizador de chat ni plantilla de instrucciones, por lo que no dispone de interfaz conversacional lista para usar.
- El propio autor señala que las manifestaciones de evaluación llevan el nombre interno Aster-150M-v2, lo que puede causar confusión al rastrear resultados.
- No hay benchmarks detallados por tarea ni comparativas externas verificables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/OrisTeam__Aster-150M-v1.5
- Datasets citados en la model card:
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/wikimedia/wikipedia
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demostraciones.
