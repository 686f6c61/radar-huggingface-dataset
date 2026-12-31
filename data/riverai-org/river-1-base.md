# riverai-org/River-1-Base

## Resumen

River-1 Base es un modelo fundacional de tipo Mixture-of-Experts (MoE) desarrollado por riverai-org, publicado como checkpoint base preentrenado (no ajustado para instrucciones ni chat). Con 2,66 billones de parametros totales y 52,8 mil millones activos por token (una dispersion de 50,4x), esta disenado para completado de documentos y codigo, no para conversacion directa.

Su rasgo diferencial es una ventana de contexto nativa de 1.048.576 tokens (1M), entrenada desde cero sobre 15,42 billones de tokens. La arquitectura combina 62 capas con atencion hibrida: 46 capas de atencion local con ventana deslizante de 2048 tokens y 16 capas globales con MLA proyectada, ademas de convoluciones cortas documentales, una memoria condicional (Engram) en dos capas y un router MoE con 1.536 expertos enrutados.

Es relevante tecnicamente por su contrato numerico de evaluacion: el checkpoint se almacena en BF16, pero las evaluaciones aplican cuantizacion selectiva NVFP4/MXFP8 en tiempo de carga, lo que indica una apuesta por servir modelos de escala trillonaria con precision mixta y descarga de tablas Engram a DRAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts hibrido: 46 capas de atencion local GQA con SWA (2048) + 16 capas globales con MLA proyectada; topologia residual DS-mHC de 4 flujos; convoluciones cortas causales de 4 taps; memoria condicional Engram |
| Parametros totales | 2.661.500.656.025 (~2,66 T) |
| Parametros activos | 52,8 B por token (parametros no-embedding de matmul activos; dispersion 50,4x) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | Checkpoint en BF16 (con controladores DS-mHC, sesgos de router y router de capa 0 en FP32); contrato de evaluacion con NVFP4 y MXFP8 selectivos; no se documentan GGUF ni otras cuantizaciones de comunidad |
| Idiomas soportados | No disponible |
| Licencia | river-1-permissive (campo `license: other` en el Hub; enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (254 shards, 4.957,64 GiB / 5,32 TB en disco), mas modulos Python propios para transformers (`configuration_river1.py`, `modeling_river1.py`, `numerics_river1.py`) |

## Arquitectura y entrenamiento

River-1 Base es un transformer con atencion hibrida. Las 46 capas locales usan GQA (64 cabezas Q, 16 cabezas KV, `head_dim=128`) con ventana deslizante de 2048 tokens y RoPE parcial sobre pares adyacentes (`rotary_dim=64`, `theta=10000`). Las 16 capas globales (una de cada cuatro, mas la capa 61) usan MLA proyectada con latente de 512, 64 cabezas Q y 32 cabezas KV proyectadas, sin posicionamiento rotatorio (NoPE) y SSMax recortado. Sobre la atencion se aplican QK RMSNorm, `qk_mult=1.3`, Exclusive Self-Attention y una puerta por cabeza de tipo `2 * sigmoid`.

La capa residual emplea cuatro flujos DS-mHC con 20 iteraciones de Sinkhorn y normalizacion gated RMSNorm (rango 128) en embedding, atencion, MLP y readout. El bloque MoE usa un espacio latente de 4096 dimensiones con 1.536 expertos enrutados (top-16, intermedio 2048) mas dos expertos compartidos (intermedio 4096), con sesgo de router equilibrado por cuantiles y combinacion sigmoide sin sesgo (`sum=2.5`). Las capas 1 y 30 incorporan tablas Engram con `max_ngram=4`, 8 cabezas y dimension 160, hasheadas con SplitMix64 y con puerta suave. Hay convoluciones profundas causales de 4 taps sobre las claves locales, el latente MLA global, la salida de atencion y la salida del MLP.

El preentrenamiento se realizo sobre 15,42 billones de tokens. No se documentan en la informacion disponible la composicion del dataset ni fases de RLHF o DPO (es un checkpoint base sin ajuste de instrucciones). Tampoco se describen tecnicas de decodificacion especulativa.

## Capacidades

- Completado de texto y de codigo sobre documentos largos, con contexto nativo de hasta 1.048.576 tokens.
- Razonamiento y generacion autoregresiva: es un modelo base, por lo que rinde mejor con prompts de continuacion que con formatos conversacionales.
- Memoria condicional Engram para n-gramas de hasta 4 tokens, con recuperacion dispersa de 24 filas por token y por capa.
- Atencion hibrida de bajo coste: las capas locales limitan el cache KV a 2048 tokens, mientras las globales lo mantienen completo.
- Decodificacion incremental con estado: requiere cachear KV por capa, los ultimos 3 tokens de entrada para las convoluciones de 4 taps y los ultimos 3 token IDs para el hashing Engram (`River1Cache`).
- Capacidades de tool calling, agentes, modo pensamiento, vision o audio: no documentadas en la informacion disponible.
- Cobertura multilingue: no disponible (el tokenizador tiene 128.256 entradas, con BOS=128000 y EOS=128001).

## Casos de uso

- Analisis de repositorios y codebases completos: con 1M de contexto nativo, el modelo puede recibir ficheros o directorios extensos en una sola pasada y generar completados coherentes con el estilo del proyecto, util en herramientas de autocompletado offline y revision de codigo.
- Procesamiento de contratos y documentacion legal: permite alimentar expedientes completos sin fragmentacion, manteniendo coherencia en referencias cruzadas entre clausulas distantes dentro de la misma ventana.
- Investigacion academica sobre plans MoE y atencion hibrida: al incluir implementacion de referencia en PyTorch (`modeling_river1.py`) y contrato numerico documentado, sirve como bancada para estudiar enrutamiento cuantil, DS-mHC o escalado de contexto.
- Destilacion y ajuste fino de modelos menores: un checkpoint base de 2,66 T puede generar datos sinteticos o servir de profesor en destilacion hacia modelos de 7-70 B para tareas de codigo y texto largo.
- Agregacion sobre corpus masivos: la combinacion de atencion local con ventana 2048 y capas globales permite resumir o continuar libros tecnicos, tesis o series de articulos manteniendo trazas globales.
- Evaluacion de precision baja en produccion: el checkpoint documenta cuantizacion NVFP4/MXFP8 selectiva, por lo que es adecuado para estudios de degradacion numerica en despliegues a gran escala.
- Generacion de embeddings o logits con LM head en FP32: permite extraer distribuciones de probabilidad precisas para tareas de puntuacion o deteccion de anomalias textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: no cabe en una unica GPU; el checkpoint ocupa 4.957,64 GiB en disco. Las tablas Engram (437,1 GiB / 469,3 GB combinadas) estan disenadas para residir en DRAM del host y no en HBM.
- En precision NVFP4/MXFP8: los pesos restantes ocupan aproximadamente 1,88 TB empaquetados (1,86 TB de expertos enrutados mas 24,8 GB de pesos no-expertos) distribuidos en EP16, es decir, en torno a 117 GB por rango de experto.
- GPUs recomendadas: entornos de 16 nodos con GPUs de 80 GB o mas (H100, H200, B200) para servir los pesos en memoria agregada; se requiere sharding por experto y tensor mas que un `device_map="auto"` de un solo nodo.
- GPU de consumo: no es viable ni en RTX 4090 ni en GPUs de 24-48 GB, dados los 2,66 T de parametros y los 5,32 TB del repositorio.
- Opciones de despliegue: la model card solo documenta la implementacion de referencia en `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Observaciones de memoria: los shards de experto individuales pesan unos 24,0 GiB (25,8 GB); las convoluciones cortas y el hashing Engram exigen mantener 3 tokens de estado por secuencia.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la informacion disponible. A modo de referencia estructural, el modelo solo se puede situar en la categoria de MoE de escala trillonaria con contexto de 1M; cualquier comparacion concreta con alternativas de esa clase requeriria datos externos no presentes en la ficha.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| River-1 Base | 2,66 T / 52,8 B | 1.048.576 | river-1-permissive | Hugging Face (transformers, safetensors) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint base preentrenado, no un modelo de chat ni ajustado para instrucciones: los prompts conversacionales producen resultados pobres sin ingenieria de continuacion.
- Sesgos conocidos: no documentados en la informacion disponible; el preentrenamiento no declara filtrado ni mitigaciones.
- Riesgo de alucinacion: inherente a modelos base sin RLHF ni DPO documentados.
- Idiomas soportados: sin datos publicados, lo que impide garantizar calidad fuera del idioma principal del entrenamiento.
- Licencia `river-1-permissive` con campo `license: other`: las condiciones exactas para uso comercial hay que revisarlas en el fichero LICENSE del repositorio y no se detallan en la informacion proporcionada.
- Requisitos de despliegue extremos: 5,32 TB en disco y aproximadamente 1,88 TB de pesos en GPU para inferencia de referencia; el codigo de modelo depende de `trust_remote_code=True` y de versiones concretas (`torch 2.13`, `transformers 5.11`, `safetensors 0.7`, `accelerate 1.13`).
- El contrato numerico de evaluacion requiere `tanh_bf16.npz` salvo que se active `allow_approx_tanh=True` o `set_eval_numerics(False)`, lo que puede cambiar los resultados reproducidos respecto a los oficiales.
- Orientacion de matrices peculiar: las pesos lineales se almacenan en `[in, out]` y las proyecciones DS-mHC en `[out, in]`, por lo que reimplementaciones manuales deben respetar ese layout.
- Los Engram requieren gestion del estado de los ultimos 3 tokens y de la cache de convoluciones; omitirlo degrada la calidad de la decodificacion incremental.

## Enlaces

- Hugging Face: https://huggingface.co/riverai-org/River-1-Base
- Repositorio de codigo en el Hub: `configuration_river1.py`, `modeling_river1.py`, `numerics_river1.py` (incluidos en el mismo repo de Hugging Face)
- Fichero de configuracion del router Engram: `engram.json`
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (enlace referenciado como `license_link` en la model card)
- Paper, blog, demo y repositorios adicionales: no disponibles en la informacion proporcionada
