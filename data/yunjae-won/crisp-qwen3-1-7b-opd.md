# yunjae-won/CRISP-Qwen3-1.7B-OPD

## Resumen

CRISP-Qwen3-1.7B-OPD es un ajuste fino (finetune) de Qwen3-1.7B destilado mediante OPD (on-policy distillation) sobre datos de matematicas. Lo desarrolla el usuario yunjae-won como parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies), asociada a un articulo aceptado en ICLR 2027 sobre destilacion contrastiva con profesores fiables "peores". La idea central es que un estudiante como Qwen3-1.7B minimice la divergencia KL inversa respecto a un profesor mucho mayor, Qwen3-14B, sobre prefijos generados por su propia politica (on-policy), lo que corrige la deriva de distribucion tipica de la destilacion clasica offline.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parametros, sin parametros activos porque no es MoE) y se centra en razonamiento matematico en cinco benchmarks: AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. Su relevancia practica ahora es que permite obtener un modelo de 1.7B con capacidades aritmeticas notablemente mejoradas respecto a la base, ocupando un hueco de despliegue muy bajo en VRAM y ejecutable en GPU de consumo o incluso CPU via cuantizacion.

El repositorio incluye checkpoints etiquetados cada 10 pasos (de step-10 a step-100), con `main` apuntando a `step-50`, que alcanza una Accuracy@12 media del 17,68 %. La licencia y los idiomas no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), sin mezcla de expertos |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; la evaluacion usa hasta 16.384 tokens nuevos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de Qwen3-1.7B como estudiante. El entrenamiento aplica la perdida de on-policy distillation descrita por Lu y Thinking Machines Lab (2025) y adaptada por Won et al. (2026): el estudiante minimiza la divergencia KL inversa frente a Qwen3-14B, que actua como politica nominadora (numerator), mientras que el propio Qwen3-1.7B original actua como politica denominadora (denominator). Esto configura una recompensa contrastiva: se premia al estudiante por acercarse al profesor alli donde el profesor es mas fiable y por alejarse de su propia politica anterior en los prefijos problematicos.

Los datos de entrenamiento son el split `openthoughts_math_30k_opsd_split` del dataset OpenThoughts de matematicas (30.000 ejemplos). El coeficiente de KL (beta) es 1 y el entrenamiento consta de 100 pasos. No se menciona uso de RLHF o DPO adicional, ni vision, audio u otras modalidades. La innovacion tecnica clave es el esquema de destilacion contrastiva con "profesores fiables peores": no se usa el modelo mas fuerte como unica referencia, sino una combinacion que penaliza las regiones donde un modelo grande puede ser menos fiable step-by-step.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, con `conversational` en tags).
- Razonamiento matematico de varios pasos, evaluado con 12 muestras por problema sin thinking mode.
- Destilacion de capacidades de razonamiento de un profesor Qwen3-14B.
- Compatibilidad con TGI y endpoints de inferencia compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Compatibilidad con la libreria `transformers`.
- Reinicio desde multiples checkpoints (`step-10` a `step-100`).
- No se declaran capacidades de tool calling, agentes, vision, audio ni multi-step tool use en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos escolares y competitivos: el modelo se evalua en AMC23, AIME24/25 y HMMT25, por lo que encaja en tutoria o generadores de ejercicios donde se necesita razonamiento aritmetico correcto en pasos.
- Generacion de soluciones paso a paso en productos educativos: al destilarse desde Qwen3-14B con perdida on-policy, el estudiante replica cadenas de razonamiento del profesor con menos recursos de inferencia.
- Despliegue en portatiles o GPUs de 8 GB: con 1.7B parametros y pesos safetensors, puede ejecutarse cuantizado en consumer GPU sin infraestructura cloud.
- Servicio de alto throughput para calculo simbolico basico: el bajo coste por token permite servir multiples peticiones concurrentes con latencia baja.
- Agente interno de verificacion aritmetica en pipelines de datos sinteticos: se usa como generador de soluciones candidatas y filtro de calidad.
- Prototipado de investigacion sobre destilacion: al publicarse checkpoints cada 10 pasos y el dataset de entrenamiento, sirve de referencia reproducible para estudios de OPD.
- Evaluacion comparativa de tecnicas de razonamiento (12 muestras por problema, temperatura 1.0) que pueden replicarse bajo condiciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la Accuracy@12 media del 17,68 % en el checkpoint `step-50`, promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November, con thinking desactivado, 12 completions por problema, temperature 1.0, top-p 1.0 y limite de 16.384 tokens nuevos.

## Requisitos de hardware

- Inferencia en FP16/BF16: aproximadamente 3,44 GB solo de pesos (1.720.574.976 parametros x 2 bytes), mas overhead de KV cache; con ventana de 16K tokens la memoria total puede acercarse a 6-8 GB segun batch y lote.
- Cuantizacion a 8 bits: aproximadamente 1,7 GB de pesos; cuantizacion a 4 bits: aproximadamente 0,9 GB de pesos.
- GPU recomendadas para entrenamiento o inferencia a gran escala: A100 40/80 GB, H100 80 GB.
- Consumer GPU: cabe holgadamente en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB), y en cuantizacion 4/8 bits en GPUs de 8 GB como RTX 3070, RTX 4060 o incluso Apple Silicon.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (`text-generation-inference` esta en tags) y el propio `transformers`.
- Latencia y throughput: no disponibles. El repo pesa 34.4 GB, lo que sugiere multiples checkpoints y artefactos adicionales mas alla de los pesos base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en matematicas | Licencia | Notas |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B-OPD (este) | 1.72B | no disponible | Accuracy@12 media 17.68 % en 5 benchmarks | no disponible | Finetune con OPD sobre OpenThoughts math |
| Qwen/Qwen3-1.7B (base) | 1.72B | no disponible | no disponible | no disponible | Modelo de partida no destilado |
| Qwen3-14B (profesor usado en destilacion) | 14B | no disponible | no disponible | no disponible | Politica nominadora en el proceso OPD |
| no disponible | - | - | - | - | No se identifican otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Contexto maximo no documentado en la ficha; el limite practico de la evaluacion fue de 16.384 tokens nuevos, por lo que ventanas mayores no estan validadas.
- Sesgos conocidos: no se reportan analisis de sesgo, toxicidad ni composicion demografica del dataset.
- Riesgo de alucinacion: el modelo se entrena para matematicas y su uso fuera de ese dominio no esta evaluado; puede generar pasos de razonamiento plausibles pero incorrectos.
- Licencia no declarada: no puede confirmarse el permiso para uso comercial sin consultar al autor original de Qwen3 y a las condiciones del finetune.
- Idiomas soportados no disponibles; el dataset OpenThoughts math es predominantemente en ingles, lo que puede degradar el rendimiento en castellano.
- Fuerte sesgo de dominio: solo se evalua en cinco benchmarks de matematicas, con una unica metrica (Accuracy@12); no hay datos de HumanEval, MMLU ni GSM8K.
- Entrenamiento corto (100 pasos, KL beta 1): existe riesgo de olvido catastrofico de capacidades del Qwen3-1.7B base, especialmente generacion general y tool calling.
- Thinking desactivado en la evaluacion: no hay megadatos sobre el funcionamiento del modelo con thinking activado.
- Repositorio de 34.4 GB: requiere almacenamiento amplio si se clonan todos los checkpoints (step-10 a step-100).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD/tree/step-50
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo (arXiv): https://arxiv.org/abs/2612.15491
- Blog de referencia sobre on-policy distillation: https://thinkingmachines.ai/blog/on-policy-distillation/
- DOI Lu y Thinking Machines Lab (2025): https://doi.org/10.64434/tml.20251026
