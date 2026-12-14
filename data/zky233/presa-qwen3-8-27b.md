# zky233/PreSA-Qwen3.8-27B

## Resumen

PreSA-Qwen3.8-27B es un checkpoint de indexador de atención dispersa (sparse attention) entrenado por zky233 (Kangyang Zhou y colaboradores) para acoplarse sobre el backbone congelado Qwen/Qwen3.8-27B. No es un modelo de lenguaje completo: es un plugin ligero de 126,5 millones de parámetros (el 0,47 % de los 27B del backbone) que implementa PreSA (Predictive Sparse Attention), una técnica de selección predictiva de tokens en la atención que permite acelerar la decodificación en contextos largos sin modificar los pesos del modelo base.

El checkpoint acompaña al artículo "Predict, Don't Wait: Co-Scheduling Sparse-Attention Token Selection in Long-Context Agent Serving" y está pensado para servir agentes de código y tareas de contexto largo (hasta 192K tokens) sobre SGLang 1.0.0 sin necesidad de fork del servidor. La propuesta central es que un indexador pequeño, entrenado con 44,9 millones de tokens en dos etapas (16K y 64K), predice qué claves atender en cada capa de atención completa, reduciendo el coste de decodificación con una pérdida de calidad mínima o nula.

La relevancia actual es doble: por un lado, demuestra que se puede obtener entre 1,7× y 2,5× de speedup en decodificación sobre Qwen3.8-27B FP8 en H200 sin tocar el backbone; por otro, lo hace con un footprint de 506 MB y licencia Apache 2.0, lo que lo convierte en una pieza fácilmente integrable en stacks de serving de agentes de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexador de atención dispersa (predictive sparse attention) sobre backbone transformer Qwen3.8-27B congelado; 16 capas de atención completa indexadas (L3, L7, ..., L63) |
| Parametros totales | 126.489.472 (126,5M) en el indexador; backbone Qwen3.8-27B aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado en etapas de 16K y 64K; evaluado hasta 196.608 tokens (192K) |
| Tipos de cuantizacion | Pesos en FP32 (506 MB); cuantización on-the-fly a Hadamard-INT4 en serving; backbone en BF16 o Block-128 FP8 |
| Idiomas soportados | Inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`l4_d128_polished_45M_64k.pt`, 505.997.599 bytes, cargable con `weights_only=True`) |

## Arquitectura y entrenamiento

El indexador PreSA opera sobre las 16 capas de atención completa del backbone Qwen3.8-27B. Su diseño incluye claves por grupo KV (`G=4`, `D=128`), `R=2` subcabezas de query por grupo, `mix_lse`, RoPE parcial (64), `sink=4` y `local=124` tokens. Una innovación destacable es el *cross-layer prediction shift*: el indexador predice la query de la capa L a partir del estado oculto de la capa L-4 (`input_shift = 4`), lo que reduce el coste de cómputo del propio indexador. La compresión de claves en serving se hace con rotación de Walsh-Hadamard seguida de INT4 simétrico por token, alcanzando 66 bytes por token por capa por GPU sin spill.

El entrenamiento se realizó sobre 44,9 millones de tokens en dos etapas (16K y 64K), con el backbone Qwen3.8-27B completamente congelado y sin modificar ningún peso del mismo. No se documenta en la información disponible el uso de RLHF o DPO para el indexador. La integración en serving se hace mediante hooks en `FlashAttentionBackend` y en los límites de atención del modelo, sin parchear `DecoderLayer.forward`, lo que permite usar SGLang 1.0.0 stock.

## Capacidades

- Aceleración de decodificación en contextos largos: reduce latencia y aumenta throughput en cargas de 32×64K, 64×64K y 32×128K tokens.
- Selección predictiva de tokens clave en atención: el indexador decide qué claves atender en cada capa completa, con presupuesto configurable (`k=3072` recomendado, `k=4096` en microbenchmarks).
- Compatibilidad con decodificación especulativa EAGLE sobre la cabeza MTP nativa de Qwen3.8-27B.
- Soporte de agentes de código de múltiples pasos: evaluado en Terminal-Bench 2.1 con 89 tareas × 5 ensayos.
- Retrieval y agregación en contexto largo: evaluado en 900 prompts emparejados de 32K–128K y 150 prompts de 192K.
- Integración con SGLang 1.0.0 sin fork, con servidor compatible con la API de OpenAI.
- Cuantización Hadamard-INT4 en tiempo de serving sin reentrenamiento.
- No añade capacidades generativas propias: hereda las del backbone Qwen3.8-27B (texto, código, razonamiento, tool calling según el modelo base).

## Casos de uso

- Serving de agentes de código en producción: el indexador reduce la latencia media por llamada LLM de 36,60 s a 16,67 s (2,20×) en Terminal-Bench 2.1, lo que se traduce en menor tiempo de pared por tarea y menos timeouts (de 66 a 50, -24,2 %).
- Atención al cliente con contexto muy largo: permite mantener conversaciones multi-turno con historiales de hasta 128K–192K tokens con una pérdida de calidad de retrieval estadísticamente no significativa (+0,78 pp en 900 prompts de 32K–128K; 0,0 pp corregido en 192K).
- RAG sobre corpus extensos: al reducir el coste de atención sobre claves irrelevantes, hace viable recuperar y agregar información de muchos documentos en una sola ventana sin disparar la latencia.
- Evaluación de agentes autónomos: útil en pipelines de CI/CD de agentes que ejecutan tareas de terminal, donde el ahorro de energía por nodo de 8 GPUs fue del 17,1 % (de 8,75 kWh a 7,25 kWh).
- Despliegue en clústeres Hopper existentes: al ser un plugin zero-fork sobre SGLang 1.0.0, se puede activar en un servidor ya en producción con Qwen3.8-27B-FP8 sin recompilar ni cambiar el stack.
- Investigación en atención dispersa: el checkpoint y el código de reproducción permiten experimentar con presupuestos `k` distintos y comparar contra denso con paridad verificada (2.338/2.338 en dense-vs-dense).
- Reducción de coste energético en inferencia a escala: el ahorro medido en nodo de 8 GPUs es directamente aplicable a clústeres con facturación energética relevante.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Qwen3.8-27B FP8 en NVIDIA H200 con SGLang + EAGLE:

| Workload / regimen | FP8 denso | PreSA | Mejora |
|---|---:|---:|---:|
| 32 × 64K (SGLang 0.5.17, k=4096) | 18,04 ms (5.608 tok/s) | 10,40 ms (9.951 tok/s) | 1,73× latencia / 1,77× tok/s |
| 64 × 64K (SGLang 0.5.17, k=4096) | 31,53 ms (6.477 tok/s) | 15,35 ms (13.153 tok/s) | 2,05× latencia / 2,03× tok/s |
| 32 × 128K (SGLang 0.5.17, k=4096) | 27,50 ms (3.457 tok/s) | 11,40 ms (8.904 tok/s) | 2,41× latencia / 2,58× tok/s |
| 32 × 128K (SGLang 1.0.0 zero-fork, k=4096) | 29,57 ms ajustado (30,86 ms por defecto) | 11,73 ms (8.574 tok/s) | 2,52× |
| Microbenchmark scorer Hopper SM90a Hadamard-INT4 | 417,2 µs/capa (ref. Triton FP8) | 97,4 µs/capa | 4,28× (2,00× payload × 2,14× kernel) |

Calidad y agentes de código (`k=3072`):

| Benchmark | FP8 denso | PreSA | Delta |
|---|---:|---:|---:|
| 900 prompts emparejados 32K–128K (q=4) | 92,3 % (831/900) | 93,1 % (838/900) | +0,78 pp (IC 95 % [-0,33, +1,89] pp) |
| 150 prompts emparejados 192K (multivalue, vt, cwe) | baseline denso | PreSA (1,6 % de contexto) | 0,0 pp corregido (IC 95 % [-4,67, +4,67] pp; bruto +0,67 pp) |
| Terminal-Bench 2.1 (8×H200, DP=2 × TP=4, 445/brazo) | 70,79 % (315/445) | 72,13 % (321/445) | +1,35 pp (IC 95 % [-2,47, +5,17] pp) |
| Terminal-Bench 2.1 tiempo de pared mediano | 1,00× | 1,51× más rápido | Llamada LLM media 36,60 s → 16,67 s (2,20×); timeouts 66 → 50 (-24,2 %) |
| Energía por nodo de 8 GPUs en Terminal-Bench 2.1 | 8,75 kWh | 7,25 kWh (-17,1 %) | Parcialmente atribuible a mayor cap de admisión dispersa |

## Requisitos de hardware

- El indexador en sí ocupa 506 MB en FP32 y se cuantiza a Hadamard-INT4 en serving; el coste real de VRAM lo domina el backbone Qwen3.8-27B.
- Configuración de referencia probada: 4×H200 con `TP=4`, Hopper SM90a, CUDA 13.0 y FlashAttention-3.
- Para Terminal-Bench 2.1 se usó 8×H200 con `DP=2 × TP=4`.
- No se documenta en la información disponible el comportamiento en GPUs consumer (RTX 4090, etc.); el soporte declarado es Hopper SM90a.
- Opciones de despliegue: SGLang 1.0.0 stock con el script `scripts/serve_qwen38_sparse.py` del repositorio; también se reportan microbenchmarks con SGLang 0.5.17 endurecido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 13.153 tok/s en 64×64K y 8.904 tok/s en 32×128K con PreSA, frente a 6.477 y 3.457 tok/s en denso.
- Latencia de decodificación por petición: 10,40 ms (32×64K), 15,35 ms (64×64K) y 11,40 ms (32×128K) con PreSA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreSA-Qwen3.8-27B | 126,5M (indexador) + 27B backbone | Hasta 192K evaluado | Atención dispersa predictiva sobre backbone congelado | Apache 2.0 | Hugging Face + GitHub |
| Qwen3.8-27B (denso, FP8) | 27B | El del backbone | Atención densa | Según Qwen | Hugging Face |
| Indexadores sparse tipo Quest / MInference | No disponible en la información | No disponible | Selección de tokens clave en atención | No disponible | No disponible |

La comparación directa con otros indexadores sparse no está disponible en la información proporcionada. Frente al backbone denso, PreSA ofrece entre 1,7× y 2,5× de speedup con pérdida de calidad no significativa en los benchmarks reportados.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen/Qwen3.8-27B o Qwen/Qwen3.8-27B-FP8 junto al checkpoint; el repositorio solo contiene el indexador (506 MB), no los pesos del backbone.
- Solo se declara soporte de inglés en la model card; el comportamiento multilingüe no está documentado.
- El soporte de hardware validado es Hopper SM90a con FlashAttention-3; no hay datos de rendimiento en GPUs consumer ni en arquitecturas anteriores.
- Los benchmarks de Terminal-Bench 2.1 muestran intervalos de confianza que cruzan cero en la mejora de precisión (+1,35 pp, IC [-2,47, +5,17]); la mejora de latencia es más robusta que la de calidad.
- El ahorro energético del 17,1 % se atribuye parcialmente a un cap de admisión dispersa más amplio (48×2 frente a 36×2), por lo que no es enteramente atribuible al indexador.
- La evaluación en 192K tiene un IC amplio ([-4,67, +4,67] pp) y solo 150 prompts; la equivalencia con denso en esa longitud no está firmemente establecida.
- El checkpoint está entrenado en etapas de 16K y 64K; su comportamiento más allá de 192K no está documentado.
- El proyecto es muy reciente (creado en diciembre de 2026) y con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción a escala.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del backbone Qwen3.8-27B para uso comercial.
- Riesgo de alucinación y sesgos: heredados del backbone Qwen3.8-27B; el indexador no los mitiga.

## Enlaces

- Hugging Face: https://huggingface.co/zky233/PreSA-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Repositorio de código y reproducción: https://github.com/zhoukangyang233/PreSA
- Perfil del autor: https://github.com/zhoukangyang233
- Perfil del coautor: https://github.com/Honeybee (referencia parcial en la model card)
- Paper: "Predict, Don't Wait: Co-Scheduling Sparse-Attention Token Selection in Long-Context Agent Serving" (citado en la model card; enlace directo no disponible)
