# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet

## Resumen

Selenite-Qwen3.8-27B-Facet es un checkpoint multimodal comprimido derivado de Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) mediante el pipeline de compresion GeoRefine de Tsotchke Corporation. El modelo conserva la arquitectura y capacidades del padre (texto, imagen y video) pero almacena los pesos en el contenedor unificado autodescriptivo GLC (`.glcu`, cabecera `GLC-UNI1`), reduciendo el almacenamiento de pesos de 54,713 GB en BF16 a 20,944 GB, un 61,7 % menos (2,6124x de reduccion a 5,4726 bits por peso de media sobre 1.184 tensores).

La propuesta de valor es la eficiencia de memoria en inferencia: los kernels CUDA de `glc-uni-runtime` decodifican pesos de ancho de bloque 16 (`BW16`) directamente durante la multiplicacion matriz-vector sin materializar matrices BF16 densas en VRAM, de modo que la huella residente de pesos se mantiene en 20,944 GB. Combinado con el codec de cache KV `glc_kv_cache` (grupo 32, `K4/V4`, 3,56x mas pequeno), el modelo cabe en una unica GPU de 24 GB con contexto de 32K, frente a los 80 GB o dos GPU de 48 GB que exige el padre en BF16.

Es relevante ahora porque permite servir un modelo multimodal de 27B con contexto largo (hasta 262K tokens) en hardware consumer o de gama profesional asequible, con verificacion criptografica de integridad y metricas de supervivencia de caracteristicas raras (SAE) publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-27B (GQA: 16 capas de atencion completa, 4 cabezas KV, dimension de cabeza 256); torre visual `model.visual.*` |
| Parametros totales | 27B (heredados del padre Qwen3.8-27B; no se detalla desglose por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (presupuesto KV medido a 32K, 128K y 262K); longitud nativa del padre no disponible |
| Tipos de cuantizacion | `BW16` (block-width 16, 5,4726 bits por peso de media) en contenedor `.glcu`; codec KV `K4/V4` grupo 32; resto de tensores sin comprimir |
| Idiomas soportados | Ingles, chino y multilingue (segun tags de la model card; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.glcu` (`GLC-UNI1`), archivo `TrackB_Lossless_63of63_BW16_5p5bpw_multimodal.glcu`; runtime nativo C17/CUDA/HIP/Eshkol v1.4.0 |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una recompresion del checkpoint Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer multimodal con atencion de consulta agrupada (GQA) de 16 capas de atencion completa, 4 cabezas KV y dimension de cabeza 256, mas una torre visual (`model.visual.*`) para entradas de imagen y video. El pipeline GeoRefine aplica compresion `BW16` a 400 matrices de pesos del lenguaje (`L00` a `L63`), dejando sin comprimir 451 tensores de lenguaje (normas, embeddings y adaptadores) y 333 tensores de la torre visual.

La verificacion de reconstruccion es bit-exacta para 1.184 de 1.184 tensores en 640,24 segundos. La calidad se evalua con metricas de supervivencia de caracteristicas raras de autoencoders dispersos (SAE) en FP32 (`tf32_enabled: false`) sobre 131.070 tokens de sonda: 63 de 63 capas decisorias superan el umbral pre-registrado de 0,975, con supervivencia minima de 0,9787 (capa L1), mediana de 0,9881 y media de 0,9889; la capa L64 registra 0,9458 como telemetria no decisoria. El kernel CUDA `BW16` de decodificacion mide 0,1034 ms (1,37x mas rapido que cuBLAS BF16) en NVIDIA A100, y el kernel fusionado GQA de `GLC-KV` alcanza 0,99175 de similitud coseno y 3,58e-7 de error maximo frente a atencion FP32. No se detallan datos de entrenamiento (tokens, composicion del dataset) ni si hubo RLHF/DPO, ya que el modelo hereda el entrenamiento del padre.

## Capacidades

- Generacion de texto conversacional y razonamiento (tags `reasoning`, `conversational`).
- Generacion de codigo (tag `coding`).
- Capacidades agenticas y de razonamiento multi-paso (tag `agentic`).
- Multimodalidad de entrada: imagen y texto (`image-text-to-text`), con soporte de video segun la model card.
- Capacidad multilingue (ingles, chino y multilingue).
- Compatibilidad con vLLM (tag `vllm`) y con endpoints compatibles (tag `endpoints_compatible`).
- Decodificacion especulativa mediante MTP (tag `mtp`).
- Ejecucion en GPU de 24 GB de VRAM (tag `24gb-vram`) gracias a la decodificacion `BW16` sin materializacion densa.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto de hasta 32K tokens en una sola GPU de 24 GB, lo que reduce el coste de infraestructura frente al padre en BF16.
- Analisis de documentos e imagenes en produccion: al conservar la torre visual sin comprimir (333 tensores), puede extraer informacion de capturas, formularios o graficos y responder en texto dentro de un pipeline de extraccion estructurada.
- Generacion de codigo asistida: el tag `coding` y el soporte de tool calling del padre permiten integrarlo en asistentes de IDE o pipelines de revision de codigo, con la ventaja de caber en estaciones de trabajo con una RTX 4090 o similar.
- Agentes autonomos con contexto largo: con 128K o 262K tokens de contexto y cache KV comprimida (3,56x menor), es adecuado para agentes que mantienen historial extenso de herramientas y documentos sin agotar VRAM.
- Procesamiento de video y transcripcion visual: la model card declara preservacion de capacidad de video; puede usarse para resumir clips o detectar eventos en flujos de vigilancia o analisis de contenido.
- Despliegue en entornos con restricciones de memoria: en servidores con GPU de 32 GB o 48 GB se puede servir con contexto de 262K (25,776 GB combinados), habilitando casos de analisis de repositorios completos o libros largos.
- Evaluacion de investigacion en compresion de modelos: las metricas SAE y las verificaciones SHA-256 lo convierten en un banco de pruebas reproducible para estudiar el impacto de la cuantizacion `BW16` en la fidelidad funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de compresion y rendimiento de kernels:

| Metrica | Valor medido | Ambito y referencia |
|---|---|---|
| Capas SAE decisorias aprobadas | 63 de 63 (0 fallos) | Umbral pre-registrado >= 0,975, L1 a L63 |
| Supervivencia SAE minima | 0,9787 (+0,0037 sobre el umbral) | Capa L1, 131.070 tokens, FP32 |
| Supervivencia SAE mediana | 0,9881 | L1 a L63, 131.070 tokens, FP32 |
| Supervivencia SAE media | 0,9889 | L1 a L63, 131.070 tokens, FP32 |
| Supervivencia SAE capa L64 | 0,9458 | Telemetria no decisoria |
| Reconstruccion bit-exacta | 1.184 de 1.184 tensores (640,24 s) | 400 BW16 lenguaje, 451 sin comprimir, 333 vision |
| Kernel CUDA `BW16` | 0,1034 ms (1,37x mas rapido que cuBLAS BF16) | `bw16_gsr64` GEMV vectorizado a cuatro warps, NVIDIA A100 |
| Kernel fusionado `GLC-KV` GQA | 0,99175 similitud coseno, 3,58e-7 error maximo | `K4/V4` grupo 32 sobre geometria GQA de Qwen3.8-27B (3,56x reduccion KV) |

## Requisitos de hardware

- VRAM de pesos: 20,944 GB en el contenedor `.glcu` (frente a 54,713 GB en BF16).
- VRAM combinada con cache KV: 21,548 GB a 32K de contexto; 23,360 GB a 128K; 25,776 GB a 262K (excluyendo scratch de activaciones y contexto CUDA).
- GPU recomendadas: una unica GPU de 24 GB para 32K de contexto; GPU de 32 GB o 48 GB para 262K. El padre BF16 requiere 80 GB o dos GPU de 48 GB.
- Cabe en GPU consumer de 24 GB (por ejemplo, RTX 4090 o RTX 3090) con contexto de 32K, segun los calculos de la model card.
- Opciones de despliegue: runtime nativo `glc-uni-runtime` (C17, CUDA, HIP, Eshkol v1.4.0) publicado en el repositorio GeoRefine; compatibilidad declarada con vLLM y con endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Compilacion del runtime: `cmake` con `-DGLC_UNI_BUILD_CUDA=ON` y arquitecturas CUDA `80;86;89;90;120`.
- Latencia y throughput: solo se publica la latencia del kernel `BW16` (0,1034 ms por GEMV en A100); no hay datos de throughput extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Facet | 27B | Hasta 262K (presupuesto KV) | Apache-2.0 | Hugging Face (`.glcu`) | 20,944 GB de pesos; requiere `glc-uni-runtime` |
| Qwen/Qwen3.8-27B (padre) | 27B | No disponible | Apache-2.0 | Hugging Face (BF16) | 54,713 GB de pesos; 80 GB de VRAM a 32K |
| Alternativas de 27B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El formato `.glcu` no es estandar de facto: requiere el runtime `glc-uni-runtime` (C17/CUDA/HIP/Eshkol) o soporte especifico en vLLM; no se declara compatibilidad con llama.cpp, Ollama ni TGI.
- La decodificacion `BW16` no es matematicamente identica al BF16 del padre en el forward pass; la fidelidad se respalda con metricas SAE (minimo 0,9787) y reconstruccion bit-exacta de pesos, pero no con evaluaciones de tareas downstream.
- La capa L64 presenta supervivencia SAE de 0,9458, por debajo del umbral de 0,975, aunque se registra como telemetria no decisoria.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones de sesgo ni de tasas de alucinacion; el comportamiento hereda los sesgos del padre Qwen3.8-27B.
- Idiomas: la lista completa no esta disponible; los tags solo declaran ingles, chino y multilingue, sin garantias por idioma.
- Presupuestos de VRAM: las cifras de KV son analiticas y excluyen scratch de activaciones y contexto CUDA, por lo que la VRAM real en produccion sera superior.
- Verificacion de integridad: es obligatorio ejecutar `sha256sum -c SHA256SUMS` antes de cargar el archivo; el bundle SHA-256 es `d0f82755b126a09cb42d15780c842bfd4ed8bd58a9ba90c165509a6edbaa8052`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, ya que la ficha no detalla obligaciones adicionales del padre.
- El modelo es una recompresion, no un entrenamiento nuevo: no incorpora mejoras de capacidad respecto al padre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Repositorio GeoRefine (runtime `glc-uni-runtime`, release v1.1.1): https://github.com/Tsotchke-Corporation/GeoRefine/tree/release/v1.1.1/glc-uni-runtime
- Repositorio GeoRefine (raiz): https://github.com/Tsotchke-Corporation/GeoRefine
- Modelo base: Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), disponible en Hugging Face; URL directa no proporcionada en la informacion.
