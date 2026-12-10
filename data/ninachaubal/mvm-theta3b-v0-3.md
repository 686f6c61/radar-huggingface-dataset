# ninachaubal/mvm-theta3b-v0.3

## Resumen

`mvm-theta3b-v0.3` es un checkpoint del sistema Model Vending Machine (`mvm`), desarrollado por el usuario ninachaubal. No es un modelo de lenguaje al uso: es un generador de pesos neuronales en espacio latente que, dada una instruccion en lenguaje natural, sintetiza los pesos de una red neuronal funcional directamente dentro del espacio latente de 128 dimensiones del modelo base `weightspacelabs/theta-3B`. El checkpoint unifica lo que el autor denomina `LapeFlowTransformer` de doble variedad, con 40,2 millones de parametros en bfloat16, y es capaz de producir pesos para diez familias de modelos distintas sin ningun paso de gradiente sobre datos objetivo (zero-shot, K=0).

La relevancia del modelo radica en su propuesta de "vending machine" de modelos: el usuario describe con texto lo que necesita (por ejemplo, "clasificador de vision de 5 clases con 32x32 pixeles: cohete, tigre, girasol, ballena, rascacielos") y `mvm` genera un directorio con `model.safetensors` y `config.json` ejecutables, junto con un informe de verificacion de ida y vuelta contra Theta-3B. Las familias cubiertas incluyen clasificadores de vision, audio, texto, series temporales y tabulares, politicas de control por refuerzo, embeddings cross-modales MiniCLIP, generadores de difusion 32x32, micro-LLMs causales y adaptadores LoRA para Qwen3-1.7B.

El modelo se entrena sobre 570 modelos especialistas codificados en Theta-3B (entre 139 y 1.988 tokens Theta) durante 4.800 pasos, lo que segun el autor supone 363 segundos en una sola GPU. El checkpoint ocupa 174,9 MiB en safetensors sin pickle y se distribuye bajo licencia MIT. Es un proyecto de investigacion muy reciente (diciembre de 2026) y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` de doble variedad: `SubspaceModeFlowNet` (R_b <= 48) + 6 capas `DiTFlowBlock`, con `d_model=384`; flow matching rectificado sobre el espacio latente de Theta-3B |
| Parametros totales | 40,2 M (checkpoint `mvm`); el modelo base Theta-3B tiene 3.000 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; las salidas se limitan a <= 2.048 tokens Theta por ventana |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y float32) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (sin pickle): `flow-00001-of-00002`, `flow-00002-of-00002`, `prior_bank-00001-of-00003` a `00003` |

## Arquitectura y entrenamiento

El checkpoint implementa un `LapeFlowTransformer` que combina una red de flujo por subespacios (`SubspaceModeFlowNet` con rango R_b <= 48) con seis bloques `DiTFlowBlock` sobre una dimension de modelo de 384. El entrenamiento emplea flow matching rectificado (`rectified-flow`) para aprender una transformacion desde el espacio de prompts (codificados con `BAAI/bge-small-en-v1.5`) hasta el espacio latente de 128 dimensiones de Theta-3B. El checkpoint incluye ademas un `prior_bank` con bases ortonormales SVD por blueprint (`basis_vh`), cuerpos medios, escalas de modo y priors por capa para los once blueprints disponibles.

El entrenamiento se realizo durante 4.800 pasos sobre 570 modelos especialistas codificados en Theta-3B, con longitudes entre 139 y 1.988 tokens Theta. El autor reporta 363 segundos de entrenamiento en una sola GPU. La innovacion principal es la generacion zero-shot de pesos funcionales sin ningun paso de gradiente sobre datos objetivo (K=0), validada con un verificador de ida y vuelta (`ThetaVerifier`) que comprueba que los pesos sintetizados caen en la variedad latente correcta con un R² entre 0,917 y 0,990 en las 52 tareas retenidas.

## Capacidades

- Generacion zero-shot de pesos para clasificadores de vision (`vision_convnext_pico`, `vision_mini_vit`) con aridades de salida no vistas durante el entrenamiento (K=2..N).
- Generacion de clasificadores de audio a 16 kHz (`audio_conv1d_ln`), texto sobre cadenas crudas (`text_conv1d_ln`), series temporales de 4 canales (`timeseries_conv1d_ln`) y datos tabulares estructurados (`tabular_mlp_ln`).
- Generacion de politicas de control por refuerzo para LunarLander con empuje continuo (`rl_policy_mlp`).
- Generacion de modelos de embedding cross-modal imagen+texto de 64 dimensiones tipo MiniCLIP (`embed_miniclip`) para recuperacion.
- Generacion de generadores de difusion/flujo de imagen 32x32 RGB con UNet y autoatencion (`diffusion_unet_32`).
- Generacion de micro-LLMs causales con pesos atados y tokenizador ASCII de caracteres (`tiny_chargpt_2l`).
- Generacion de adaptadores LoRA PEFT completos de 28 capas (`q_proj + v_proj`, 401.408 parametros empaquetados en 1.568 tokens Theta) para `Qwen/Qwen3-1.7B` congelado (`lora_qwen3_1p7b`).
- Cada salida incluye `model.safetensors`, `config.json`, un informe `verification.json` de ida y vuelta con Theta-3B sin datos y un mapa estatico de vecindad latente de 50.000 modelos (`theta_atlas.png`).
- Interfaz CLI (`mvm`) que descarga y cachea automaticamente el checkpoint, Theta-3B y `bge-small-en-v1.5` en la primera ejecucion.

## Casos de uso

- Prototipado rapido de clasificadores de vision: dado un prompt con las clases deseadas, `mvm` genera en una sola pasada un `model.safetensors` ejecutable para ConvNeXt pico o mini ViT, util para validar una idea de producto antes de invertir en entrenamiento real.
- Generacion de clasificadores de audio para pruebas de concepto: un prompt describe las clases de sonido y el modelo produce un `audio_conv1d_ln` funcional, adecuado para experimentar con deteccion de eventos acusticos sin datos etiquetados.
- Creacion de adaptadores LoRA para Qwen3-1.7B: el prompt especifica el estilo o formato de salida (por ejemplo, JSON estricto con estilo pirata) y `mvm` sintetiza un adaptador PEFT completo de 28 capas que se puede cargar sobre el modelo congelado.
- Generacion de micro-LLMs para entornos embebidos: `tiny_chargpt_2l` produce un modelo causal de caracteres de dos capas, util para demos educativas o pruebas de concepto de generacion de texto en hardware muy limitado.
- Politicas de control por refuerzo para simulacion: `rl_policy_mlp` sintetiza politicas de aterrizaje en LunarLander, aprovechables como inicializacion o baseline en entornos de RL antes de un entrenamiento completo.
- Generadores de difusion de baja resolucion: `diffusion_unet_32` produce un UNet 32x32 RGB para experimentar con flujo/difusion en entornos con recursos escasos, por ejemplo para docencia o pruebas de pipelines.
- Embeddings cross-modales para recuperacion: `embed_miniclip` genera un modelo de embedding 64-d imagen+texto para prototipar sistemas de busqueda multimodal sin entrenamiento previo.
- Clasificacion tabular rapida: `tabular_mlp_ln` sintetiza un MLP para datasets tabulares pequenos (el autor reporta 100% en UCI Wine), util para baselines en ciencia de datos aplicada.

## Benchmarks y rendimiento

El autor publica una evaluacion zero-shot (K=0 pasos de gradiente) sobre 52 prompts retenidos, con las 52/52 salidas pasando las comprobaciones de ida y vuelta de `ThetaVerifier` (R² = 0,917-0,990):

| Familia | Blueprint (tokens Theta) | Metrica | Azar | Copia mas cercana | mvm zero-shot (K=0) | R² |
|---|---|---|---:|---:|---:|---:|
| Series temporales | `timeseries_conv1d_ln` (206) | Precision clasificacion 4 canales | 50,0% | 54,6% | 98,6% | 0,987 |
| Tabular | `tabular_mlp_ln` (396) | UCI Wine / Digits / 6 factores | 50,0% | 83,1% | 94,1% (Wine 100%) | 0,987 |
| Vision | `vision_convnext_pico` (1.388) + `vision_mini_vit` (1.454) | 120 conceptos CIFAR/Fashion (K=2..5) | 47,7% | 76,0% | 94,1% (K=5 92,2%, ViT 91,8%) | 0,983 |
| Audio | `audio_conv1d_ln` (222) | Spoken Digits + ESC-50 (K=2..5) | 45,0% | 58,3% | 87,0% (Digits 95,0%) | 0,981 |
| Texto / NLP | `text_conv1d_ln` (334) | AG News + Emotion sobre cadenas crudas (K=2..4) | 45,0% | 47,9% | 82,4% | 0,984 |
| Control RL | `rl_policy_mlp` (139) | Aterrizajes seguros LunarLander | 0,0% | 71,5% | 74,5% (2/3 tareas 100%) | 0,957 |
| Embedding cross-modal | `embed_miniclip` (1.153) | Recall@1 imagen-a-texto 20 vias | 5,0% | 43,1% | 42,4% (hasta 67,7%, 1-NN 70,2%) | 0,988 |
| Difusion de imagen | `diffusion_unet_32` (1.988) | Acierto color / forma / conjunto 32x32 no visto | 16,7% / 12,5% / 2,1% | 1,0% conjunto | 71,4% color / 28,1% forma / 3,6% conjunto (hasta 20,3%) | 0,982 |
| Micro-LLM | `tiny_chargpt_2l` (1.956) | Bits-per-character retenido (menor = mejor) | 6,59 BPC | 2,68 BPC | 2,87 BPC (SQL 2,36, JSON 2,60) | 0,977 |
| LoRA Qwen3-1.7B | `lora_qwen3_1p7b` (1.568) | NLL objetivo sobre Qwen3-1.7B congelado (menor = mejor) | 5,91 NLL | 1,42 NLL | 3,36 NLL (hasta 2,01, 16,7% JSON estricto) | 0,921 |

## Requisitos de hardware

- El checkpoint `mvm` ocupa 174,9 MiB (40,2 M parametros en bfloat16 y float32), por lo que cabe holgadamente en cualquier GPU consumer.
- Ademas hay que cargar el modelo base `weightspacelabs/theta-3B` (3.000 M parametros) y el codificador `BAAI/bge-small-en-v1.5`, lo que eleva el requisito de VRAM de forma significativa; el autor no publica cifras exactas de VRAM.
- El entrenamiento reportado se ejecuto en una sola GPU en 363 segundos para 4.800 pasos, lo que sugiere que la inferencia es ligera en GPU unica.
- Opciones de despliegue: CLI `mvm` (PyTorch >= 2.2 con CUDA, ROCm o CPU); el autor no menciona integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje clasico.
- Latencia y throughput de inferencia no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (generadores de pesos en espacio latente zero-shot sobre un modelo fundacional de pesos). El autor no proporciona comparaciones con alternativas. Los unicos modelos relacionados que aparecen en la informacion son:

| Modelo | Rol | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ninachaubal/mvm-theta3b-v0.3` | Generador de pesos zero-shot | 40,2 M (mvm) + 3.000 M (base) | MIT | Hugging Face, 0 descargas |
| `weightspacelabs/theta-3B` | Modelo fundacional de espacio de pesos (base) | 3.000 M | no disponible | Hugging Face |
| `Qwen/Qwen3-1.7B` | LLM objetivo de los adaptadores LoRA generados | 1.700 M | no disponible | Hugging Face |

## Limitaciones y advertencias

- Proyecto con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso independiente ni validacion externa de los resultados reportados.
- Los benchmarks los publica el propio autor y no se han replicado de forma independiente.
- El modelo genera pesos para familias muy concretas y con ventanas limitadas (<= 2.048 tokens Theta); no es un generador de modelos de proposito general.
- Varias metricas son modestas en terminos absolutos: 3,6% de acierto conjunto en difusion 32x32, 42,4% de Recall@1 en MiniCLIP, 16,7% de JSON estricto en el LoRA de Qwen3.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento multilingue; los prompts de ejemplo estan en ingles.
- Riesgo de alucinacion en el sentido de generar pesos que pasan la verificacion de variedad pero no son funcionalmente utiles para la tarea descrita; el propio autor limita la validacion a comprobaciones de ida y vuelta.
- La licencia MIT del checkpoint no cubre necesariamente los modelos base (`theta-3B`, `bge-small-en-v1.5`, `Qwen3-1.7B`), cuyas condiciones deben revisarse por separado antes de uso comercial.
- Dependencia de la libreria `model-vending-machine` y del repositorio GitHub del autor; no hay pipeline declarado en Hugging Face ni integracion con frameworks de inferencia estandar.
- Fecha de creacion muy reciente (diciembre de 2026) y sin actualizaciones posteriores registradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b-v0.3
- Repositorio de codigo y CLI: https://github.com/ninachaubal/model-vending-machine
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de prompts: https://huggingface.co/BAAI/bge-small-en-v1.5
- LLM objetivo de los adaptadores LoRA: https://huggingface.co/Qwen/Qwen3-1.7B
