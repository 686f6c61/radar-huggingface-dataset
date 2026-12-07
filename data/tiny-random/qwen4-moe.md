# tiny-random/qwen4-moe

## Resumen

tiny-random/qwen4-moe es un checkpoint "tiny" inicializado aleatoriamente, creado por el usuario tiny-random a partir del modelo Qwen/Qwen4-35B-A3B. No es un modelo entrenado ni utilizable para generar contenido: su proposito es exclusivamente el de servir como banco de pruebas para validar la carga, el layout de tensores y los runtimes de inferencia (TokenSpeed, Transformers, SGLang) que dan soporte a la arquitectura Qwen4MoE. Con solo 5,45 millones de parametros en BF16, reproduce la estructura del modelo original (40 capas reducidas a 8, hidden size de 2.048 reducido a 8) manteniendo el contrato de cargador y los nombres de pesos.

La relevancia de este artefacto es tecnica: permite a desarrolladores de infraestructura comprobar que sus implementaciones soportan las innovaciones del Qwen4, como la atencion hibrida con ciclos de 3 capas lineales mas 1 QSA (Qwen Sparse Attention), el enrutamiento MoE con 256 expertos y top-k 8, las Hyper-Connections, las capas PLE (n-gram) y el cabezal MTP para decodificacion especulativa, sin necesidad de descargar los 113,65 GB del checkpoint completo.

Al conservar el vocabulario de 248.320 tokens, las embeddings no atadas y el esquema `mtp.*`, el modelo sirve como fixture de integracion continua para quienes trabajan en el ecosistema Qwen4. La model card documenta explicitamente que la generacion y la aceptacion del draft no son significativas por la inicializacion aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoE (transformer MoE hibrido con atencion lineal + QSA, Hyper-Connections, PLE y MTP) |
| Parametros totales | 5.445.851 |
| Parametros activos | no disponible (el original usa 35B activos de 56,82B totales; el tiny no documenta el reparto) |
| Longitud de contexto | no disponible (el ejemplo de serving usa `--max-model-len 2048`; el presupuesto de tokens QSA es 2.048) |
| Tipos de cuantizacion | BF16 nativo; el runtime TokenSpeed soporta cache KV en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 10,9 MB) |
| Vocabulario | 248.320 tokens, embeddings no atadas |
| Capas del backbone | 8 (hidden size 8) |
| Cabezas de atencion Q/KV | 16/2, head dim 64 |
| Ciclo de atencion | 3 lineales + 1 QSA, dos ciclos |
| Expertos enrutados / top-k | 32 / 8 |
| Tamano intermedio experto/compartido | 128 / 128 |
| Hyper-Connections / rango de mezcla | 4 / 4 |
| Cabezas QSA / dimension / presupuesto / compresion | 4 / 128 / 2.048 / 4 |
| Capas PLE / ordenes n-gram / cabezas por orden | 2 / 2,3 / 8 |
| Filas PLE / columnas de embedding / dtype | 9.216 / 1 / BF16 |
| MTP | 1 capa QSA con fusion HC y embeddings compartidos |
| Vision depth / hidden size / output size | 2 / 64 / 8 |

## Arquitectura y entrenamiento

El checkpoint replica la topologia del Qwen4-35B-A3B a escala reducida. La columna vertebral combina atencion lineal y QSA en un patron de tres capas lineales seguidas de una QSA, repetido en dos ciclos. El modulo MoE enruta cada token a 8 de 32 expertos (frente a los 256 del original), con tamano intermedio de 128 tanto para expertos enrutados como compartidos. Las Hyper-Connections usan rango de mezcla 4. La capa PLE (n-gram) mantiene los ordenes 2 y 3, 8 cabezas por orden y una tabla hash de 9.216 filas con bucket base 512, conservando el algoritmo de layout de primos y la convolucion dilatada del modelo fuente.

No hay entrenamiento: los pesos son aleatorios. La model card indica que conserva el contrato del cargador original (`Qwen4MoeForConditionalGeneration`), las embeddings y el cabezal LM en BF16 no atados, la tabla PLE fragmentada en 128 vias y el esquema de pesos `mtp.*`. La implementacion nativa esta en Transformers main (probada con el snapshot de desarrollo 5.27.0); vLLM y SGLang main aun no incluyen `qwen4_moe`, aunque la rama `qwen4` de SGLang lo alias al runtime Qwen4Exp. TokenSpeed main lo sirve a traves de su runtime Qwen4-Exp, incluyendo el draft MTP incluido. El M-RoPE intercalado se adapta al head de 64 dimensiones repartiendo sus 16 valores rotatorios como `[3, 3, 2]` en lugar de `[11, 11, 10]`.

## Capacidades

- Carga y ejecucion de la arquitectura Qwen4MoE completa a escala reducida, incluyendo atencion hibrida lineal/QSA.
- Soporte de las tres modalidades del modelo fuente: texto, imagen y video (pipeline `image-text-to-text`).
- Procesamiento de video con metadatos temporales mediante `VideoMetadata` y parches temporales de 2.
- Decodificacion especulativa con el cabezal MTP incluido (1 capa QSA, fusion HC, embeddings compartidos).
- Cache KV en NVFP4 en el runtime TokenSpeed con backend FlashInfer CUTLASS MoE.
- Compatibilidad con `Qwen4MoeForConditionalGeneration` en Transformers y con el runtime Qwen4-Exp de TokenSpeed.
- No genera contenido significativo: la inicializacion aleatoria invalida cualquier evaluacion de calidad, razonamiento, codigo o matematicas.

## Casos de uso

- Validacion de integracion en Transformers: sirve para comprobar que una build de Transformers con soporte nativo Qwen4MoE carga el checkpoint, resuelve el processor con `trust_remote_code=True` y ejecuta un forward con imagen sintetica de 64x64.
- Pruebas de CI/CD para runtimes de inferencia: los equipos de infraestructura pueden verificar en minutos que TokenSpeed, SGLang o vLLM cargan el layout de tensores, el esquema `mtp.*` y la tabla PLE fragmentada sin descargar 113,65 GB.
- Validacion del pipeline multimodal: el ejemplo de la model card construye un video de cuatro frames RGB predecodificados con timestamps para ejercitar la ruta de video y el processor remoto.
- Pruebas de decodificacion especulativa: permite comprobar que el draft MTP se carga y se superpone con los CUDA graphs por defecto, aunque la aceptacion de tokens no sea representativa.
- Verificacion de cache KV cuantizada: con `--kv-cache-dtype nvfp4` se prueba el almacenamiento QSA en NVFP4 en una sola GPU Hopper.
- Pruebas de compatibilidad de tokenizer: el gateway retiene 248.044 tokens base y 33 tokens especiales con nombre; sirve para detectar fallos de `unknown token id` cuando los pesos aleatorios muestrean filas reservadas.
- Desarrollo de kernels MoE: el checkpoint reducido permite iterar sobre el backend `flashinfer_cutlass` y la ruta grouped-GEMM SM90 sin coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que, al ser un checkpoint inicializado aleatoriamente, la generacion y la aceptacion del draft no son significativas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en BF16 (10,9 MB); el consumo dominante es el de los kernels y la cache KV.
- GPU verificada: H20 con TokenSpeed `0.1.1.post20261205` y `tokenspeed-kernel 0.1.5.post20261205`, con backend FlashInfer CUTLASS MoE y ruta precompilada SM90 grouped-GEMM (el primer lanzamiento compila el modulo CUTLASS via JIT y tarda varios minutos).
- Compatibilidad consumer: no verificada en la informacion disponible; por tamano cabria en cualquier GPU consumer, pero la ruta de serving documentada apunta a Hopper.
- Despliegue: TokenSpeed (`tokenspeed serve`, tensor-parallel-size 1, `--gpu-memory-utilization 0.3`, `--max-num-seqs 4`), Transformers con `attn_implementation="sdpa"` y `use_kernels=False`, y SGLang mediante la rama `qwen4`.
- Requisitos de entorno: CUDA 13 (torch 2.14.0 cu130); en drivers anteriores a CUDA 13 hay que anteponer una libreria de compatibilidad en `LD_LIBRARY_PATH` y, si `CUDA_HOME` es un wheel `nvidia-cu13`, anadir su `lib` a `LIBRARY_PATH` para el enlace JIT de FlashInfer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Proposito |
|---|---|---|---|---|---|
| tiny-random/qwen4-moe | 5,45 M | no disponible (presupuesto QSA 2.048) | texto, imagen, video | no disponible | fixture de prueba |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,82 B BF16 (35 B activos) | no disponible | texto, imagen, video | no disponible | modelo de produccion |
| Otros checkpoints "tiny-random" del ecosistema HF | variable (tipicamente millones) | no disponible | variable | variable | pruebas de integracion |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico pariente documentado es el modelo base Qwen4-35B-A3B, del que este checkpoint hereda arquitectura, vocabulario y contrato de cargador.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no produce texto, codigo ni respuestas coherentes; no debe usarse en produccion ni para evaluar calidad.
- La aceptacion del draft MTP no es representativa por la inicializacion aleatoria.
- El tokenizer puede muestrear filas reservadas (ids 248.077-248.319) y provocar errores `unknown token id`; las pruebas deben usar prompts cuya continuacion greedy permanezca en el vocabulario decodificable.
- El renderizador de chat Python del gateway de TokenSpeed solo maneja mensajes de texto; la ruta de imagen debe ejercitarse con el ejemplo de SGLang.
- Soporte de runtimes incompleto: vLLM y SGLang main no incluyen `qwen4_moe`; SGLang requiere la rama `qwen4` y Transformers una build con soporte nativo (snapshot 5.27.0).
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idiomas soportados no disponibles.
- El primer lanzamiento del backend CUTLASS MoE en SM90 requiere compilacion JIT de varios minutos.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/qwen4-moe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
