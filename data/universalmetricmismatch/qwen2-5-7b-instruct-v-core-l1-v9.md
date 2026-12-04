# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v9

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-v9 es una cuantizacion post-entrenamiento del modelo Qwen/Qwen2.5-7B-Instruct publicada por el usuario UniversalMetricMismatch (Efim Sergeevich Markov). El modelo base es el transformer denso Qwen2.5-7B-Instruct de Alibaba, con 7.6 mil millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072). Esta version aplica un esquema de cuantizacion hibrida denominado V-CORE L-1 Certified v6.0, que combina INT4 por bloques en las matrices de atencion y MLP, codificacion esferica hiperbolica E8 en los embeddings y FP16 sin perdida en las normas y sesgos.

El atractivo principal de la publicacion es la reduccion de huella: el checkpoint original de 14,53 GB se comprime a un bundle binario unico de 3,91 GB (ratio de 3,72x), lo que permite ejecutar el modelo en GPUs de consumo con 6-8 GB de VRAM. El autor acompania la cuantizacion con un "pasaporte" de verificacion formal en Lean 4 (27 modulos, 0 sorry) y una comprobacion de matrices de Freivalds, presentando el artefacto como "certificado" frente a la cuantizacion convencional.

La relevancia es doble: por un lado, demuestra una via de compresion agresiva sobre un modelo ampliamente utilizado; por otro, el ecosistema es no estandar (libreria `vcore-l1-certified`, formato `.vcore`, runtime C++ propio), lo que limita la integracion directa con herramientas como vLLM, llama.cpp o TGI y obliga a evaluar con cautela su idoneidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct) con cuantizacion hibrida V-CORE (INT4 por bloques + E8 esferico + FP16) |
| Parametros totales | 3.740.525.016 (segun safetensors del repo cuantizado); 7.6B en el modelo base original |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no especificada en la model card; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (131.072 con RoPE scaling) |
| Tipos de cuantizacion | INT4 por bloques (196 matrices), E8 esferico ~1.0 b/w (2 tablas embedding/head), FP16 lossless (141 tensores 1D); tags indican 4-bit, 8-bit y 1.58-bit |
| Idiomas soportados | en (declarado); el modelo base soporta multilingue (29 idiomas), pero esta version solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | `.vcore` (bundle binario unico); repo en safetensors; runtime nativo C++17/AVX2 opcional |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso con atencion causal, RMSNorm, SwiGLU en el MLP y RoPE para codificacion posicional. Fue entrenado por Alibaba con un corpus multilingue de aproximadamente 18 billones de tokens, seguido de un pipeline de alineamiento que incluye SFT y optimizacion por preferencias (DPO). Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento sobre los pesos ya alineados.

La innovacion tecnica declarada por el autor es el motor V-CORE L-1 Certified v6.0, que combina tres componentes: (1) filtrado de outliers "Optimus v6" antes de la cuantizacion INT4 por bloques; (2) rotacion de gauge Walsh-Hadamard H8 sobre 196 pares de matrices para reducir el error de cuantizacion; y (3) mapeo de las tablas `embed_tokens` y `lm_head` sobre esferas hiperbolicas E8 (aproximadamente 1.0 bit por peso). El autor reporta una cota certificada de deriva por bloque (`certified_max_block_drift = 0.1283`) y un error relativo L1 del 10,55% en pesos, verificados mediante un certificado Lean 4 de 27 modulos sin `sorry` y una comprobacion de Freivalds con hash SHA-256. No se documentan en la model card los datos de calibracion, el tamano del conjunto de calibracion ni la metodologia de evaluacion de calidad mas alla de una comprobacion aritmetica puntual (17 × 24 = 408).

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo (capacidades del base, sujetas a la degradacion introducida por la cuantizacion INT4/E8).
- Soporte de tool calling y function calling (propio del base Qwen2.5-Instruct).
- Capacidad de agentes y razonamiento multi-paso (propio del base).
- Capacidades multilingues del base (29 idiomas), aunque esta version solo declara `en`.
- No se declaran capacidades de vision, audio ni modo thinking en esta publicacion.
- Runtime nativo C++17/AVX2 con modo "integer-only" Q14 para ejecucion sin dependencias de PyTorch.

## Casos de uso

- Despliegue en GPUs de consumo con 6-8 GB de VRAM: el bundle de 3,91 GB permite ejecutar un modelo de 7B en tarjetas como RTX 3060 12GB o superiores, habilitando asistentes locales sin depender de la nube.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo conserva el comportamiento instructivo del base, adecuado para demos y pruebas de concepto con contexto moderado.
- Generacion de codigo en entornos con memoria limitada: el soporte de tool calling del base permite integrarlo en pipelines ligeros de autocompletado o revision de codigo, siempre que se valide la calidad tras la cuantizacion.
- Investigacion en cuantizacion: el artefacto sirve como caso de estudio de esquemas hibridos INT4/E8 con verificacion formal, util para comparar deriva de pesos y calidad de salida frente a otras tecnicas.
- Ejecucion en CPU con el runtime nativo C++17/AVX2: el modo integer-only Q14 permite inferencia sin GPU en entornos embebidos o servidores sin acelerador, con latencia mayor.
- Educacion y divulgacion: la documentacion del certificado Lean 4 y la comprobacion de Freivalds son material didactico sobre verificacion formal aplicada a compresion de modelos.
- Evaluacion de riesgos en produccion: util para medir el impacto real de una cuantizacion agresiva (10,55% de error L1) en tareas de razonamiento y codigo antes de adoptar esquemas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobacion aritmetica puntual (`17 * 24 = 408`) y estimaciones de throughput teórico limitadas por ancho de banda de memoria: ~52 tok/s en Tesla T4 (320 GB/s), ~62 tok/s en RTX 3060 12GB (360 GB/s) y ~160 tok/s en RTX 4090 (1008 GB/s). No se aportan resultados de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4-5 GB con el bundle `.vcore` de 3,91 GB (INT4/E8) mas overhead de cache KV; el checkpoint original en FP16 requiere ~14,5 GB.
- GPUs recomendadas: Tesla T4, RTX 3060 12GB, RTX 4090; tambien valido en A100/H100 para mayor throughput, aunque el modelo es pequeno para esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090).
- Opciones de despliegue: libreria propia `vcore-l1-certified` con `VCoreModelForCausalLM` sobre PyTorch/Transformers, o runtime nativo C++17/AVX2 (`vcore-run`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~52 tok/s en T4, ~62 tok/s en RTX 3060 12GB, ~160 tok/s en RTX 4090 (estimaciones del autor basadas en ancho de banda); carga en frio en CPU de 21,14 s segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-v9 | 3,74B efectivos (base 7,6B) | no especificado (base 32K) | INT4 + E8 + FP16 | apache-2.0 | Hugging Face, runtime propio |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (131.072 con RoPE) | FP16/BF16 | apache-2.0 | Hugging Face, vLLM, TGI, llama.cpp |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,6B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | apache-2.0 | Hugging Face, llama.cpp, Ollama |
| Meta-Llama-3.1-8B-Instruct | 8,0B | 131.072 | FP16, GGUF, AWQ, GPTQ | Llama 3.1 Community | Hugging Face, amplio ecosistema |

La principal diferencia frente a las cuantizaciones GGUF/AWQ/GPTQ es el ecosistema: estas ultimas se integran con llama.cpp, vLLM y Ollama, mientras que V-CORE requiere su propia libreria y runtime. En terminos de compresion, el bundle de 3,91 GB es comparable a un GGUF Q4 de un modelo de 7B (~4,4 GB), pero sin datos publicados de calidad que permitan comparar la degradacion.

## Limitaciones y advertencias

- Error relativo L1 de pesos del 10,55% y deriva certificada por bloque de hasta 0,1283: la degradacion de calidad frente al base no esta cuantificada con benchmarks, por lo que el impacto real en razonamiento y codigo es desconocido.
- Solo declara idioma `en`; aunque el base es multilingue, no hay garantia de calidad en otros idiomas tras la cuantizacion.
- Ecosistema no estandar: formato `.vcore`, libreria `vcore-l1-certified` y runtime C++ propio, sin soporte documentado en vLLM, llama.cpp, TGI u Ollama. Riesgo de mantenimiento y de dependencia de un unico autor.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion externa ni adopcion comunitaria.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva en tareas de matematicas y hechos.
- Posibles sesgos heredados del corpus de entrenamiento de Qwen2.5, no reevaluados en esta version.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el certificado Lean 4 ni sobre el comportamiento en produccion.
- La model card incluye afirmaciones de verificacion formal que no han sido auditadas de forma independiente en la informacion disponible.
- El tag `1.58-bit` aparece en los metadatos pero la propia card indica `0` capas en 1.58-bit, lo que genera ambiguedad sobre el esquema real.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v9
- Repositorio del motor V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
