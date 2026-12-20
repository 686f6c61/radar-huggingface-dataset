# refkxh/SPAD

## Resumen

SPAD (Static Pruning and Adaptive Denoising) es un modelo de generacion de video texto-a-video autoregresivo basado en difusion, desarrollado por investigadores de HKUST, LightSpeed, HKUST (GZ) y CUHK-SZ, y aceptado en ICLR 2027. Aborda dos fuentes de redundancia en la difusion de video autoregresiva con pocos pasos: la redundancia de contexto temporal y la redundancia de pasos de denoising.

La primera se elimina mediante una mascara estatica de 10 capas del DiT (`restricted_layers: [1, 2, 3, 5, 8, 12, 20, 21, 27, 28]`) que anula la atencion cruzada entre bloques historicos en capas con baja atencion temporal, compartida entre entrenamiento autoregresivo, inicializacion CD, DMD e inferencia. La segunda se aborda con una cabeza de confianza ligera que estima la proximidad al estado limpio y decide cuantos pasos de denoising recibe cada bloque latente.

El modelo se publica con checkpoints en dos configuraciones (frame-wise con 1 fotograma por bloque y chunk-wise con 3 fotogramas por bloque), cada una con tres etapas de entrenamiento. El checkpoint de inferencia recomendado es `spad.pt` (etapa 3, DMD). El repositorio ocupa 45,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) autoregresivo con atencion temporal causal por bloques y poda estatica de atencion historica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion de video de 5 segundos en la configuracion de ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

SPAD se construye sobre la base de Causal Forcing y Wan2.1. Es un modelo de difusion de video autoregresivo con un backbone DiT que genera bloques latentes de forma secuencial, condicionados por el contexto historico. La innovacion principal es la identificacion offline de capas con baja atencion al contexto historico (perfiles de atencion calculados a lo largo de distintas etapas de entrenamiento, datasets, muestras y timesteps de DMD), a las que se aplica una mascara fija que elimina su atencion cruzada entre bloques. Esta mascara se mantiene identica en todas las fases: entrenamiento autoregresivo, inicializacion de Causal CD, DMD e inferencia.

El entrenamiento se organiza en tres etapas: (1) difusion autoregresiva, (2) Causal CD (consistency distillation causal) y (3) SPAD con DMD (distribution matching distillation). Durante la etapa DMD se emplea un muestreo probabilistico de timesteps que expone al generador a transiciones de longitud variable, permitiendo que aprenda a seguir trayectorias con pasos omitidos. La cabeza de confianza, ligera, estima la proximidad al estado limpio a partir del estado actual de la trayectoria y asigna un numero variable de pasos de denoising a cada bloque latente; el parametro `adaptive_denoising.alpha` controla la agresividad del salto (alpha = 1.0 por defecto).

## Capacidades

- Generacion de video texto-a-video de 5 segundos en las configuraciones de ejemplo.
- Generacion autoregresiva por bloques: frame-wise (1 fotograma por bloque) o chunk-wise (3 fotogramas por bloque).
- Difusion con pocos pasos gracias a la destilacion DMD en la etapa 3.
- Denoising adaptativo por bloque latente mediante cabeza de confianza.
- Poda estatica de atencion historica en 10 capas del DiT, configurable mediante `restricted_layers`.
- Soporte de prompts en ingles.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de clips cortos para prototipado creativo: el modelo produce videos de 5 segundos a partir de prompts en ingles, util para iterar rapidamente sobre ideas visuales antes de pasar a un pipeline de produccion de mayor calidad.
- Investigacion en difusion de video autoregresiva: los checkpoints de las tres etapas (AR diffusion, Causal CD y SPAD/DMD) permiten reproducir el pipeline completo y comparar el efecto de la poda estatica y del denoising adaptativo.
- Evaluacion de tecnicas de aceleracion: el parametro `alpha` permite estudiar el compromiso entre numero de pasos de denoising y calidad visual, util para benchmarking academico.
- Generacion de video en entornos con presupuesto de computo limitado: la reduccion de pasos de denoising por bloque y la eliminacion de atencion historica en capas debiles reducen el coste frente a un DiT autoregresivo completo.
- Creacion de datasets sinteticos de video para entrenamiento de otros modelos: clips cortos condicionados por texto en ingles.
- Demostraciones academicas y articulos: el modelo se distribuye junto con pagina de proyecto, paper y repositorio, pensado para replicacion en entornos de investigacion.
- Integracion en pipelines de generacion de video por bloques: la configuracion chunk-wise (3 fotogramas por bloque) reduce el numero de pasos autoregresivos frente a frame-wise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de checkpoints ocupa 45,4 GB, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM depende del checkpoint cargado y de la configuracion, no detallada en la model card.
- GPU recomendadas: no disponible. El modelo se distribuye como PyTorch y no se especifican GPU objetivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia via el repositorio oficial `github.com/refkxh/SPAD` con `inference.py` y ficheros de configuracion YAML (`configs/framewise/stage3_dmd.yaml` o `configs/chunkwise/stage3_dmd.yaml`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables directamente a un modelo de difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAD | Difusion de video autoregresiva (DiT) | no disponible | no disponible | Apache 2.0 | Hugging Face (`refkxh/SPAD`) y GitHub |
| Causal Forcing | Difusion de video autoregresiva (base de SPAD) | no disponible | no disponible | no disponible en la informacion | GitHub (`thu-ml/Causal-Forcing`) |
| Wan2.1 | Difusion de video texto-a-video (base de SPAD) | no disponible | no disponible | no disponible en la informacion | GitHub (`Wan-Video/Wan2.1`) |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion arquitectonica y de licencia.

## Limitaciones y advertencias

- Solo soporta prompts en ingles (`language: en`); no se documenta soporte multilingue.
- No se publican benchmarks ni metricas de calidad (FVD, CLIP score, etc.) en la model card, por lo que el rendimiento real frente a alternativas no es verificable con los datos disponibles.
- No se especifican parametros totales, requisitos de VRAM ni latencias, lo que dificulta planificar el despliegue.
- El modelo se distribuye como checkpoints de investigacion (ICLR 2027) con un pipeline de inferencia ligado al repositorio oficial; no hay integracion con frameworks de serving estandar.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a las consideraciones de uso responsable del paper: consentimiento, privacidad y procedencia del contenido generado.
- Riesgo de sesgos y alucinaciones visuales: no se documenta analisis de sesgos en la informacion disponible.
- El modelo genera clips de 5 segundos en los ejemplos; no se documenta soporte para videos mas largos ni resoluciones especificas.
- El checkpoint de inferencia recomendado es `spad.pt` (etapa 3); usar checkpoints de etapas anteriores (AR diffusion o Causal CD) no produce el comportamiento final del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/refkxh/SPAD
- Pagina del proyecto: https://refkxh.github.io/SPAD_Webpage/
- Paper (OpenReview, ICLR 2027): https://openreview.net/pdf?id=2b0M6Vi88P
- Repositorio de codigo: https://github.com/refkxh/SPAD
- Causal Forcing (base): https://github.com/thu-ml/Causal-Forcing
- Wan2.1 (base): https://github.com/Wan-Video/Wan2.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
