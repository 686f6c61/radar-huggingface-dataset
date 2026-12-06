# quantum-suite/ACE-Step-1.5-XL-Turbo-Quantum-MLX

## Resumen

ACE-Step 1.5 XL Turbo Quantum MLX es una conversion cuantizada para Apple Silicon del modelo de generacion de musica ACE-Step 1.5, desarrollado originalmente por ACE Studio y StepFun. El repositorio, publicado por quantum-suite, empaqueta el DiT XL Turbo (variante destilada que funciona en 8 pasos de difusion sin classifier-free guidance) junto con el planificador linguistico de 4B, el codificador de condiciones, el codificador de texto Qwen3-Embedding-0.6B, el VAE y el latent de silencio, todo en formato MLX cuantizado en tres precisiones (8, 6 y 4 bits).

No se trata de un lanzamiento oficial de ACE-Step: los pesos se han convertido desde los repositorios originales de ACE-Music y estan pensados para cargarse exclusivamente mediante Quantum Music Composer, la aplicacion de la suite Quantum. No son un reemplazo directo para PyTorch ni para el codigo de ACE-Step.

La relevancia de esta ficha radica en que permite ejecutar un pipeline completo de generacion de musica texto-a-audio en hardware de Apple con memoria unificada, algo poco habitual en modelos de esta categoria, manteniendo la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) destilado + planificador LM de 4B + codificador de texto Qwen3-Embedding-0.6B + VAE |
| Parametros totales | no disponible (desglose por componente abajo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8), 6 bits (q6), 4 bits (q4) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT (componentes Apache-2.0: Qwen3-Embedding-0.6B) |
| Formato de pesos | MLX cuantizado (no safetensors generico, no GGUF) |

Desglose de tamanos por variante (segun model card):

| Variante | DiT | Planificador + codificador de condiciones | Descarga total (con partes compartidas) | Memoria unificada recomendada |
|---|---|---|---|---|
| q8 (8 bits) | 4,71 GB | 5,78 GB | 11,86 GB | 16 GB |
| q6 (6 bits) | 3,69 GB | 4,69 GB | 9,76 GB | 16 GB |
| q4 (4 bits) | 2,67 GB | 3,61 GB | 7,65 GB | 16 GB |

Partes compartidas (identicas en las tres variantes): codificador de texto 1,21 GB, VAE 0,17 GB, latent de silencio 3,8 MB. Tamano total del repositorio: 26,52 GB.

## Arquitectura y entrenamiento

El pipeline combina varios componentes. El nucleo generativo es un DiT (diffusion transformer) en variante XL Turbo, destilado para operar en 8 pasos de difusion sin classifier-free guidance, lo que reduce el coste de inferencia frente a un modelo de difusion estandar. A este se suman un planificador linguistico de 4B (denominado 5Hz language model) que interpreta la peticion en lenguaje natural, un codificador de condiciones, un codificador de texto Qwen3-Embedding-0.6B (copia de Qwen/Qwen3-Embedding-0.6B, Apache-2.0), un VAE para la sintesis de audio y un latent de silencio en fp32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la destilacion del DiT a 8 pasos sin CFG, que hace viable la inferencia en hardware de consumo, y la conversion a MLX cuantizado en tres precisiones para Apple Silicon.

## Capacidades

- Generacion de musica a partir de descripciones en lenguaje natural (text-to-music).
- Generacion de audio condicionada por texto mediante un pipeline completo (planificador LM + DiT + VAE).
- Funcionamiento en 8 pasos de difusion sin classifier-free guidance, lo que reduce latencia.
- Tres niveles de cuantizacion (8, 6 y 4 bits) para ajustar calidad y consumo de memoria.
- Ejecucion en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo thinking en la informacion disponible.

## Casos de uso

- Produccion musical asistida en Mac: un compositor puede generar bocetos de pistas a partir de descripciones textuales directamente en un Mac con 16 GB de memoria unificada, usando la variante q4 para iterar rapido y q8 para la version final.
- Prototipado de bandas sonoras: estudios pequenos pueden generar musica de fondo para videojuegos o cortometrajes sin depender de servicios en la nube, gracias a que el modelo cabe en hardware de consumo.
- Generacion de jingles y loops: la variante turbo de 8 pasos permite producir multiples variaciones en poco tiempo, util para agencias que necesitan alternativas rapidas.
- Investigacion en generacion musical: el formato MLX cuantizado facilita experimentar con el modelo en entornos Apple sin necesidad de GPUs dedicadas.
- Educacion y demostraciones: al ejecutarse localmente, permite mostrar pipelines texto-a-audio en talleres sin conexion ni costes de API.
- Creacion de contenido para redes: creadores pueden generar fragmentos musicales originales bajo licencia MIT para acompanar publicaciones, respetando las condiciones de la licencia.
- Desarrollo de aplicaciones de audio: integracion mediante Quantum Music Composer dentro de la suite Quantum para flujos de trabajo de produccion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para cualquiera de las tres variantes (q8, q6, q4), segun la model card.
- Descarga total por variante: 11,86 GB (q8), 9,76 GB (q6), 7,65 GB (q4), incluyendo las partes compartidas.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- Cabe en equipos Apple con 16 GB de memoria unificada; no se especifican modelos concretos de chip (M1, M2, M3, M4).
- Opciones de despliegue: exclusivamente Quantum Music Composer (suite Quantum) a traves de su almacen de modelos compartido. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL Turbo Quantum MLX | no disponible (DiT XL + planificador 4B) | no disponible | MLX cuantizado (8/6/4 bits) | MIT | Hugging Face (quantum-suite) |
| ACE-Step 1.5 XL Turbo (original) | no disponible | no disponible | safetensors (PyTorch) | MIT | Hugging Face (ACE-Music) |
| ACE-Step 1.5 XL SFT Quantum MLX | no disponible | no disponible | MLX cuantizado | MIT | Hugging Face (quantum-suite, repositorio hermano) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de ACE-Step; es una conversion de terceros (quantum-suite) y puede divergir del comportamiento del modelo original.
- Los pesos no son compatibles con PyTorch ni con el codigo de ACE-Step; solo funcionan con Quantum Music Composer.
- La cuantizacion a 6 y 4 bits puede degradar la calidad del audio generado respecto a la version de 8 bits o al modelo original en bf16.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia del modelo es MIT, pero el codificador de texto Qwen3-Embedding-0.6B es Apache-2.0; conviene revisar ambas licencias para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se especifican requisitos de version de MLX ni de macOS.
- El uso esta restringido al ecosistema Apple Silicon; no hay soporte para CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/ACE-Step-1.5-XL-Turbo-Quantum-MLX
- Modelo base DiT: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Planificador LM 4B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Codificador de texto Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio GitHub de ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Conversor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
