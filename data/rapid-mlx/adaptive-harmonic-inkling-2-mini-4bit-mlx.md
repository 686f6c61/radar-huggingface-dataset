# rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX

## Resumen

Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX es una cuantizacion en 4 bits para MLX (Apple Silicon) del modelo base thinkingmachines/Inkling-2-Mini, publicada por rapid-mlx. El modelo base es un transformer con arquitectura MoE de 26,4B parametros totales y 5,4B activos, con 24 capas fisicas cuyo nucleo central (L6..17) se ejecuta en bucle T=3 veces, lo que equivale a 48 visitas de capa. Sobre esos pesos congelados, el autor acopla un adaptador SwiGLU de 4,04 MB (2.068.994 parametros) que habilita una segunda orbita armonica (T=6, hasta 84 visitas de capa efectivas) sin modificar los pesos base.

La propuesta es un mecanismo de computo adaptativo en tiempo de inferencia ("test-time compute") orientado a codigo algoritmico, ingenieria de software, STEM cientifico y uso de herramientas por agentes. El adaptador se activa de forma selectiva: por defecto (modo phase_latch) el modelo ejecuta la orbita 1 (48L) durante el prefill, los primeros 768 tokens de razonamiento y todos los tokens de respuesta final, y solo escala a la orbita 2 cuando detecta estancamiento en la convergencia de la frontera de periodo 3. Todo el paquete ocupa 15,7 GB en memoria unificada de Apple Silicon y se sirve con la libreria rapid-mlx sin flags adicionales.

Su relevancia actual radica en que demuestra que es posible mejorar el rendimiento en razonamiento y codigo de un MoE de 5,4B activos mediante escalado de profundidad latente en tiempo de prueba, compitiendo en varios benchmarks con modelos abiertos de 165-280 GB de huella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo en bucle (looped transformer), 24 capas fisicas, L6..17 repetidas T=3 (48 visitas) o T=6 (84 visitas) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 5,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos base congelados) + adaptador SwiGLU en BF16 de 4,04 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 17,3 GB |

## Arquitectura y entrenamiento

El modelo base combina un backbone MoE de 24 capas fisicas con un nucleo central (capas 6 a 17) que se recorre en bucle tres veces, de modo que cada token atraviesa 48 visitas de capa. Sobre ese backbone congelado (deriva de pesos base 0,0), el adaptador "0-LoRA SwiGLU Manifold Bridge" se inserta en la transicion L17 -> L18 y permite extender el bucle a T=6 (84 visitas). El adaptador tiene 2.068.994 parametros y una divergencia KL de 0,002388 nats respecto al modelo base.

El mecanismo de escalado es adaptativo y sin etiquetas: durante la fase de pensamiento se calcula en float32 el residuo de convergencia de frontera de periodo 3, s3 = ||h(3) - h(2)||2 / (||h(2)||2 + 1e-6), con una media movil exponencial (alpha = 0,08). Cuando la divergencia supera el umbral tau3 = 1,457849 tras el calentamiento, o el razonamiento excede 2.048 pasos, el modelo se enclava de forma monotona en la orbita 2 (T=6) para el resto del razonamiento, evitando el jitter de fase de la ShortConvolution de 4 taps entre 3 y 6. Existen tres modos conmutables por variable de entorno: phase_latch (por defecto, 74,2 tok/s en M3 Ultra en orbita 1), adaptive_fast (50,7-54,2 tok/s) y fixed_t6 (84L siempre). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Codigo algoritmico y resolucion de problemas de programacion competitiva.
- Matematicas de nivel avanzado (AIME 2024 y 2025) y STEM cientifico (GPQA-Diamond).
- Logica formal y dominios no-STEM (MMLU-Pro).
- Tool calling / function calling con evaluacion en BFCL v3 (AST en vivo).
- Uso en agentes con razonamiento encadenado y escalado adaptativo de profundidad.
- Modos de computo conmutables: phase_latch, adaptive_fast, fixed_t6 y desactivacion del adaptador (stock 48L).
- Cascada armonica de dos etapas sin etiquetas: emite orbita 1 si la generacion termina por stop (87,7% de los prompts) y escala a orbita 2 solo si termina por longitud.

## Casos de uso

- Generacion de codigo algoritmico en produccion: el modelo alcanza 66,9% en LiveCodeBench v6 y 92,1% en HumanEval+ estricto, por lo que es adecuado para asistentes de programacion que resuelven problemas de competicion o tareas de implementacion compleja en local sobre un Mac.
- Agentes con tool calling: con 90,0% en BFCL v3 (AST en vivo) y soporte de function calling, puede integrarse en pipelines de agentes que invocan APIs y ejecutan acciones multi-paso.
- Razonamiento matematico asistido: 88,3% en AIME 24+25 agrupado permite usarlo como motor de resolucion de problemas matematicos en entornos educativos o de investigacion sin depender de la nube.
- Analisis cientifico y STEM: 79,3% en GPQA-Diamond lo hace util para preguntas de nivel doctorado en fisica, quimica y biologia dentro de un flujo de revision asistida.
- Inferencia local en Apple Silicon: al ocupar 15,7 GB en memoria unificada y servir 74,2 tok/s en M3 Ultra, es viable para desarrolladores que necesitan un modelo de razonamiento potente sin GPU dedicada.
- Evaluacion de logica formal y dominios no-STEM: 76,7% en MMLU-Pro Formal Logic y 76,3% en MMLU-Pro Non-STEM lo hacen apto para tareas de clasificacion y razonamiento estructurado en entornos privados.
- Servicio de chat con escalado adaptativo de computo: la cascada armonica permite servir la mayoria de prompts con la orbita 1 (mas rapida) y escalar solo los que se estancan, optimizando coste y latencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (N = 1.675 items emparejados en 11 suites). La cascada armonica logra +42 victorias frente a 0 regresiones (McNemar exacto bilateral p = 4,55e-13).

| Benchmark | Stock 48L (15,7 GB) | Single-Pass (phase_latch / Auto / T=6) | Cascada armonica (48->84L) | DeepSeek-V4.1-Flash (552B/16B, 280 GB+) | GLM-5.3-Flash (320B/18B, 165 GB+) |
|---|---|---|---|---|---|
| Huella (activos · memoria) | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 16B · 280 GB+ | 18B · 165 GB+ |
| AIME 2024 (N=30) | 76,7% (23/30) | 83,3% (+6,7 pp) | 90,0% (27/30, +13,3 pp) | 59,4% (Std) | 89,0% (Max) |
| AIME 2025 (N=30) | 76,7% (23/30) | 83,3% (+6,7 pp) | 86,7% (26/30, +10,0 pp) | no disponible | no disponible |
| AIME 24+25 agrupado (N=60) | 76,7% (46/60) | 83,3% (50/60) | 88,3% (53/60, +11,7 pp, p=0,0156) | no disponible | no disponible |
| LiveCodeBench v6 (N=175) | 61,1% (53,7% @8k) | 58,9% (phase_latch) | 66,9% (117/175, +5,7 pp, p=0,002) | 49,2% (Std) | 80,5% (Max) |
| GPQA-Diamond (N=198) | 76,3% (70,2% @8k) | 76,8% (T=6) | 79,3% (157/198, +3,0 pp, p=0,031) | 90,9% (68,4% Std) | 86,4% (Max) |
| HumanEval+ estricto (N=164) | 89,0% (146/164) | 90,9% (T=6) | 92,1% (151/164, +3,1 pp) | 79,4% (HE) | 92,0% (HE) |
| MMLU-Pro Non-STEM (N=240) | 75,0% (180/240) | 75,4% (Auto) | 76,3% (183/240) | 86,2% | 86,1% |
| MMLU-Pro Formal Logic (N=30) | 73,3% (22/30) | 73,3% (Auto) | 76,7% (23/30, +3,3 pp) | 86,2% | 86,1% |
| BFCL v3 AST Tools (N=210) | 88,6% (186/210) | 90,0% (189/210, Auto) | 90,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM/unified memory estimada: 15,7 GB en Apple Silicon con pesos 4-bit MLX (repositorio de 17,3 GB en disco).
- GPU recomendadas: Apple Silicon (M3 Ultra probado a 74,2 tok/s en orbita 1); el autor menciona una variante para NVIDIA GPU via SGLang/vLLM/Transformers en el repositorio hermano rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini, pero no se detalla VRAM requerida en esta ficha.
- Cabe en consumer GPU: si, en Mac con al menos 16 GB de memoria unificada (15,7 GB de huella); no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: libreria rapid-mlx (servicio turnkey sin flags); para NVIDIA, SGLang, vLLM y Transformers mediante plugins out-of-tree del repositorio hermano.
- Latencia y throughput: 74,2 tok/s en M3 Ultra en orbita 1 (T=3, 48L); 50,7-54,2 tok/s en modo adaptive_fast; el modo fixed_t6 (84L) no reporta throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Huella | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | Hugging Face (MLX) | 90,0% AIME 2024, 92,1% HumanEval+, 90,0% BFCL v3 |
| Inkling-2-Mini (stock 48L) | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | Hugging Face | 76,7% AIME 2024, 89,0% HumanEval+ |
| DeepSeek-V4.1-Flash | 552B / 16B | 280 GB+ | no disponible | no disponible | 90,9% GPQA-Diamond, 79,4% HumanEval |
| GLM-5.3-Flash | 320B / 18B | 165 GB+ | no disponible | no disponible | 80,5% LiveCodeBench v6, 89,0% AIME 2024 |

La ventaja diferencial de este modelo es la relacion rendimiento/huella: compite con modelos de 165-280 GB usando 15,7 GB, aunque queda por detras en benchmarks de conocimiento general (MMLU-Pro Non-STEM) y en GPQA-Diamond frente a DeepSeek-V4.1-Flash.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como todo modelo de lenguaje, existe riesgo en tareas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- Caveats para produccion: el adaptador armonico introduce un umbral de escalado (tau3 = 1,457849) y una ventana de calentamiento de 768 tokens; el rendimiento en orbita 2 (T=6) no reporta throughput, por lo que la latencia en prompts que escalan puede ser mayor. Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- La cuantizacion 4-bit MLX puede degradar ligeramente el rendimiento respecto a los pesos BF16; no se reporta comparativa directa de precision en la informacion disponible.
- El modelo esta orientado a Apple Silicon; para NVIDIA requiere el repositorio hermano y plugins externos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX
- Repositorio hermano para NVIDIA (SGLang/vLLM/Transformers): https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
