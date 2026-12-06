# Vxtzq/Crowd-v1.5

## Resumen

Crowd-v1.5 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Vxtzq dentro del proyecto CrowdGPT, una iniciativa comunitaria de entrenamiento distribuido de IA. Se trata de la segunda arquitectura publicada por el proyecto y se distribuye con pesos parcialmente entrenados: en el momento de la publicacion acumula 25.000 millones de tokens de entrenamiento y su estado declarado es "entrenamiento en curso". Su proposito no es tanto servir como modelo listo para produccion, sino proporcionar una definicion de modelo y un formato de pesos comunes que los clientes de CrowdGPT descargan y entrenan colectivamente aportando computo.

Arquitectonicamente es un transformer decoder-only de tipo denso con 24 capas, dimension oculta de 1536, 16 cabezas de atencion y 4 cabezas KV (Grouped-Query Attention), MLP SwiGLU y RoPE como codificacion posicional. Incorpora una innovacion destacable: una memoria de "engrams" implementada como tabla de embeddings dispersa en CPU con 227.865 buckets, que anade parametros fuera de la GPU. El vocabulario es amplio (151.669 tokens) y la longitud maxima de secuencia es de 2048 tokens.

Es relevante ahora por su enfoque de entrenamiento descentralizado y por la licencia MIT, que permite reutilizacion y experimentacion sin restricciones comerciales. No obstante, debe evaluarse con cautela: el propio autor advierte que los pesos iniciales contienen solo conocimiento linguistico parcial y que no debe esperarse texto muy coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (causal) |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | "ia" (segun metadatos; no se detalla cobertura) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_bf16.safetensors, engram_bf16.safetensors) |
| Vocabulario | 151.669 tokens |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion / KV | 16 / 4 (GQA) |
| Dimension de cabeza | 96 |
| Dimension MLP | 2560 (SwiGLU) |
| Codificacion posicional | RoPE (theta = 10000) |
| Weight tying | Si |
| Memoria de engrams | 227.865 buckets, ~350M parametros en CPU |
| Inicializacion | Distribucion normal, sigma = 0.02 |
| Tamano del repo | 517,7 GB |

## Arquitectura y entrenamiento

Crowd-v1.5 es un transformer causal denso con atencion de tipo chunked y Grouped-Query Attention, donde 16 cabezas de consulta comparten 4 cabezas de clave-valor, lo que reduce el coste de memoria KV durante la inferencia. Emplea LayerNorm, MLP SwiGLU con dimension intermedia de 2560, RoPE para posiciones y weight tying entre la capa de entrada y la de salida. El componente diferencial es la memoria de engrams: una tabla de embeddings dispersa alojada en CPU con 227.865 buckets que se indexa mediante hashes de pares de tokens consecutivos, anadiendo capacidad de memorizacion sin consumir VRAM de GPU.

El entrenamiento se realiza de forma distribuida entre participantes del proyecto CrowdGPT, que aportan computo para entrenar un modelo compartido. Hasta la fecha se han procesado 25.000 millones de tokens, con datasets declarados como openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento; el modelo se encuentra en fase de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su estado parcial de entrenamiento.
- Modelo conversacional segun el pipeline declarado (text-generation), aunque sin garantias de coherencia multi-turno.
- Capacidad multilingue no detallada; el unico idioma declarado en metadatos es "ia", sin especificar cobertura real.
- Memoria de engrams para memorizacion de secuencias de tokens frecuentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad especifica de codigo o matematicas.

## Casos de uso

- Investigacion en entrenamiento distribuido: el modelo sirve como banco de pruebas para estudiar como convergen modelos entrenados de forma descentralizada entre multiples participantes, gracias a su formato de pesos abierto y su definicion de arquitectura publica.
- Experimentacion con memoria de engrams: la tabla de embeddings dispersa en CPU permite investigar tecnicas de memorizacion externa y su impacto en la perplejidad sin requerir GPU adicional.
- Base para fine-tuning academico: con ~1B parametros y licencia MIT, es un punto de partida asequible para estudiar tecnicas de ajuste fino en entornos con recursos limitados.
- Educacion y docencia: su codigo de inferencia autocontenido y sus dimensiones moderadas lo hacen util para explicar el funcionamiento interno de un transformer con GQA, RoPE y SwiGLU.
- Desarrollo de infraestructura de entrenamiento colaborativo: los clientes de CrowdGPT pueden integrar el modelo para validar pipelines de sincronizacion de pesos y agregacion de gradientes.
- Reproducibilidad de arquitecturas: al publicar configuracion exacta y pesos en safetensors, permite replicar y auditar la arquitectura en entornos de investigacion.
- Prototipado de evaluacion de modelos parcialmente entrenados: util para medir a partir de que volumen de tokens emerge coherencia linguistica en modelos de ~1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (~1B parametros a 2 bytes), mas la memoria de activaciones y cache KV.
- La memoria de engrams (~350M parametros) reside en CPU y no consume VRAM, aunque requiere RAM del sistema (del orden de 1,4 GB en bf16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16 con contexto corto; una RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes o contexto completo de 2048 tokens conviene una RTX 4090 o una A100/H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: el autor proporciona codigo de inferencia en PyTorch puro con `safetensors` y `transformers` (solo tokenizer). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, y el codigo de inferencia se declara obsoleto y solo para pruebas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.5 | ~1B | 2048 | MIT | Preentrenamiento en curso | Hugging Face, safetensors |
| Modelos tipo TinyLlama / Llama 3.2 1B | ~1,1-1,2B | 2048-131k | Licencias permisivas o comunitarias | Entrenados y alineados | Amplia, multiples formatos |
| Modelos tipo Qwen2.5 1.5B | ~1,5B | 32k | Apache 2.0 | Entrenados y alineados | Amplia, GGUF y safetensors |

No se dispone de datos de rendimiento de Crowd-v1.5 que permitan una comparacion cuantitativa con estas alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo en fase de preentrenamiento: el autor advierte explicitamente que no debe esperarse texto muy coherente y que los pesos contienen solo conocimiento linguistico parcial.
- Riesgo elevado de alucinacion y de generacion incoherente por el estado incompleto del entrenamiento.
- Ventana de contexto limitada a 2048 tokens, inferior a la de modelos contemporaneos de tamano similar.
- Cobertura linguistica no verificada; el unico idioma declarado es "ia", sin documentacion sobre calidad por idioma.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El codigo de inferencia publicado se declara obsoleto y solo para pruebas, lo que complica su integracion en produccion.
- El repositorio ocupa 517,7 GB, lo que implica descargas muy pesadas y posiblemente multiples artefactos o checkpoints intermedios.
- La licencia MIT permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en produccion hasta que finalice el entrenamiento.
- No hay soporte documentado en frameworks de inferencia estandar (vLLM, llama.cpp, TGI), lo que limita el despliegue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.5
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto CrowdGPT: https://crowdgpt.net
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Vxtzq/CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
