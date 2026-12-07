# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. Se trata de un modelo de generacion de texto con arquitectura Nemotron-H (hibrida, segun el tag `nemotron_h`), con aproximadamente 31.580 millones de parametros totales y 30B en la nomenclatura del autor, lo que sugiere un diseno de tipo mixture of experts con unos 3B de parametros activos (la designacion A3B).

El problema que resuelve esta version concreta es el despliegue del modelo original en BF16 (que rondaria los 63 GB) dentro de equipos Apple Silicon con memoria unificada limitada. La cuantizacion 8-bit affine con grupo de 64 y normas/escalas/sesgos en BF16 reduce el repo a 33,6 GB, lo que permite ejecutarlo en Mac con 48 GB o mas de memoria unificada.

Es relevante para desarrolladores que trabajan en entornos macOS y quieren evaluar modelos de razonamiento y generacion de NVIDIA sin infraestructura CUDA. La model card reporta una divergencia KL media de 0,016924 frente a la referencia BF16 en WikiText-2 y un 95,45% de acuerdo top-1, lo que indica una degradacion acotada respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, tag `nemotron_h`); probablemente transformer con mezcla de expertos, no confirmado en detalle |
| Parametros totales | 31.577.935.872 (~31,58B) |
| Parametros activos | ~3B (deducido de la nomenclatura A3B; no confirmado explicitamente) |
| Longitud de contexto | Hasta 32K segun la tabla de hardware de la model card (8K en configuracion de 48 GB) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo original. El tag `nemotron_h` y la nomenclatura "Nano-30B-A3B" apuntan a un modelo hibrido de NVIDIA con unos 30B de parametros totales y aproximadamente 3B activos por token, tipico de un diseno de mezcla de expertos o de atencion selectiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: 8-bit affine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. El autor reporta metricas de fidelidad frente al modelo BF16 de referencia (commit `bf77c317`) medidas como divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de calidad de forma objetiva.

## Capacidades

- Generacion de texto conversacional y completado de prompts, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y generacion de codigo: capacidades propias del modelo base de NVIDIA, no detalladas en esta model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en esta ficha.

## Casos de uso

- Prototipado local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio para validar prompts y flujos conversacionales antes de pasar a infraestructura con GPU, gracias a la compatibilidad nativa con MLX.
- Asistentes de codigo en el portatil: con 48 GB de memoria unificada se puede mantener una ventana de 8K tokens, suficiente para autocompletado y explicacion de funciones en un editor local.
- Analisis de documentos largos: en equipos de 64 GB o mas, la ventana de 32K permite resumir informes, contratos o articulos extensos sin dividir el texto en fragmentos.
- Generacion de texto en pipelines de investigacion: el formato MLX y los safetensors permiten integrar el modelo en scripts de Python para experimentos de evaluacion y comparacion de cuantizaciones (8-bit frente a la variante 4-bit del mismo autor).
- Chatbot de soporte offline: desplegar un asistente conversacional en un Mac mini de 48 GB para entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo.
- Educacion y demos: servir el modelo en un Mac Studio de 128 GB para talleres o demostraciones donde no hay acceso a GPUs NVIDIA, aprovechando la fidelidad del 8-bit (95,45% de acuerdo top-1 con BF16).

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 33,56 GB | 18,87 GB |
| WikiText-2 KL media | 0,016924 | 0,029054 |
| WikiText-2 top-1 | 95,45% | 93,01% |
| Held-out KL media | 0,008020 | 0,030982 |
| Held-out top-1 | 96,11% | 92,62% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB para ejecutar el modelo con contexto de 8K en MacBook Pro o Mac mini.
- 64 GB o mas (MacBook Pro, Mac Studio) para contexto de 32K.
- Mac Studio de 128 GB y Mac Studio Ultra de 256 GB soportan el modelo con 32K de contexto segun la model card.
- No es compatible con GPUs NVIDIA ni CUDA: el formato es MLX y requiere Apple Silicon.
- Despliegue mediante `mlx_lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | ~31,58B totales, ~3B activos | hasta 32K | MLX safetensors | other | Hugging Face (67 descargas) |
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | ~31,58B totales, ~3B activos | no disponible | MLX safetensors | other | Hugging Face |
| nvidia NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~31,58B totales, ~3B activos | no disponible | safetensors BF16 | other | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores; la unica comparacion publicada es la fidelidad de cuantizacion entre las variantes 8-bit y 4-bit del mismo autor.

## Limitaciones y advertencias

- La licencia es "other": los terminos concretos no se detallan en esta model card y probablemente remiten a la licencia del modelo base de NVIDIA; es imprescindible revisarlos antes de un uso comercial.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA, AMD ni en CPU convencional mediante este repo.
- La cuantizacion introduce perdida de calidad: un 4,55% de desacuerdo top-1 con BF16 en WikiText-2 y una KL media de 0,016924, que puede acumularse en generaciones largas o tareas sensibles.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin validacion previa.
- El contexto maximo depende de la memoria del equipo: 8K en configuraciones de 48 GB y 32K en 64 GB o mas.
- El numero de descargas (67) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.
- No se han publicado benchmarks de tareas, por lo que el rendimiento real en razonamiento, codigo o matematicas no esta verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
