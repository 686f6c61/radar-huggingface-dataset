# QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo imagen-texto a texto desarrollado por Mistral, presentado aqui como base para una cuantizacion de terceros. La variante documentada en esta ficha es la cuantizacion MLX 3-bit realizada por QUASAR-QAT, orientada a Apple Silicon y empaquetada en un repositorio de 49,1 GB. El modelo base pertenece a la familia Mistral 5 (arquitectura `mistral_large5`) con diseno MoE (mezcla de expertos), vision encoder en BF16 y prediccion multi-token (MTP) de profundidad 3.

El modelo resuelve tareas de generacion de texto e imagen-texto con razonamiento y conversacion por turnos, y su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en Macs con memoria unificada de 64 GB gracias a la cuantizacion agresiva a 3 bits sin perder el codificador de vision ni el adjudicador MTP. La cuantizacion QUASAR MLX-3bit reduce el peso en disco a 49,11 GB frente a los 58,47 GB de la variante MLX-4bit, con una perdida medida en KLD de wiki de 0,02631 frente a 0,00129.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (mistral_large5) con vision encoder BF16 y MTP de profundidad 3 |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (quantized, safetensors); el repositorio incluye Vision en BF16 y MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con vision encoder y un modulo de prediccion multi-token (MTP) de profundidad 3, que actua como adjudicador para decodificacion especulativa. Esta variante concreta es una cuantizacion post-entrenamiento en 3 bits para MLX creada por QUASAR-QAT, que mantiene la vision en BF16 y el MTP completo. Los detalles de datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta cuantizacion es la preservacion de capacidades multimodales y de prediccion multi-token en solo 49,11 GB, con una mejora reportada frente a `oQ3e-mtp` de QUASAR (0,91 GB menor y KLD wiki un 20,9% inferior). Se evalua con 40 fragmentos de 2048 tokens sobre WikiText-2 y chat multi-turno frente a logits de referencia BF16.

## Capacidades

- Generacion de texto conversacional con razonamiento por turnos.
- Capacidad de vision: procesa imagen y texto conjuntamente (pipeline image-text-to-text).
- Decodificacion especulativa via MTP de profundidad 3 para acelerar la generacion.
- Arquitectura MoE con 7B de parametros activos sobre 95B totales.
- Orientado a Apple Silicon mediante la libreria MLX y el runtime oMLX v0.8.6+.
- No se documentan explicitamente en la informacion disponible capacidades de tool calling, agentes, audio ni idiomas concretos.

## Casos de uso

- Asistente multimodal local en Mac: permite conversaciones con imagenes usando el vision encoder en BF16 sobre una Mac de 64 GB con ~15 GB de margen para KV cache e imagenes.
- Chat conversacional multi-turno: adecuado para dialogos mantenidos mediante la variante cuantizada 3-bit en oMLX, con generacion acelerada por MTP.
- Analisis de imagenes documentales: el modelo acepta entrada de imagen y texto y puede describir o extraer contenido de capturas, diagramas o documentos.
- Prototipado de aplicaciones de IA en escritorio Apple Silicon: integrable con oMLX (`omlx serve`) para servir el modelo en local sin dependencia de GPU dedicada.
- Investigacion de cuantizacion: el repositorio aporta metricas KLD y agreement que permiten estudiar el impacto de la cuantizacion a 3 bits en modelos MoE multimodales.
- Despliegue de bajo consumo en hardware de memoria unificada: al no requerir GPU NVIDIA, sirve para entornos de desarrollo con Mac M-series de 64 GB.
- Evaluacion comparativa de decodificacion especulativa: al incluir MTP de profundidad 3, se puede medir el speedup frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

Resultados de cuantizacion frente a logits de referencia BF16 (40 fragmentos x 2048 tokens, WikiText-2 y chat multi-turno):

| Modelo | Tamano en disco | Vision + MTP | Wiki-2048 KLD | Wiki p99.9 | Wiki Top-1 | Chat-2048 KLD | Chat p99.9 | Chat Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| QUASAR MLX-4bit | 58,47 GB | BF16 + MTP | 0,00129 | 0,051 | 98,44% | 0,01850 | 3,218 | 96,95% |
| mlx-community/oQ4e-mtp | 58,47 GB | BF16 + MTP | 0,00341 | 0,097 | 97,26% | 0,03022 | 4,392 | 95,39% |
| QUASAR MLX-3bit (este repo) | 49,11 GB | BF16 + MTP | 0,02631 | 0,870 | 93,04% | 0,11032 | 8,950 | 90,04% |
| mlx-community/oQ3e-mtp | 50,02 GB | BF16 + MTP | 0,03325 | 1,205 | 92,17% | 0,12864 | 9,031 | 88,79% |
| QUASAR MLX-2bit | 37,09 GB | BF16 + MTP | 0,11256 | 2,736 | 86,07% | 0,28444 | 10,674 | 81,79% |
| mlx-community/OptiQ-3bit | 44,82 GB | Solo texto | 0,13454 | 3,683 | 83,50% | 0,28754 | 10,992 | 81,66% |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB para el 3-bit (con ~15 GB libres para OS, KV cache e imagenes); 48 GB para el 2-bit; 96 GB o mas para el 4-bit.
- Almacenamiento en disco: 49,11 GB para este repositorio.
- GPU: orientado a Apple Silicon M-series; no se recomienda para GPUs NVIDIA (formato MLX).
- No cabe en consumer GPU NVIDIA de gama habitual por el tamano de 49,11 GB en disco y la ausencia de pesos CUDA.
- Despliegue: oMLX v0.8.6+ (soporta `mistral_large5`, Vision y MTP); tambien existe una line-up GGUF para llama.cpp / LM Studio / Ollama con 10 niveles de 21,6 a 53,3 GB.
- Latencia y throughput: no disponibles; se cita aceleracion por MTP pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Vision + MTP | Licencia | Disponibilidad |
|---|---|---|---|---|
| QUASAR MLX-3bit (este) | 49,11 GB | BF16 + MTP | mistral-5-ecosystem-open-weight-license | MLX / Apple Silicon |
| QUASAR MLX-4bit | 58,47 GB | BF16 + MTP | misma | MLX / Apple Silicon |
| QUASAR MLX-2bit | 37,09 GB | BF16 + MTP | misma | MLX / Apple Silicon |
| mlx-community/oQ3e-mtp | 50,02 GB | BF16 + MTP | no disponible | MLX |
| mlx-community/OptiQ-3bit | 44,82 GB | Solo texto | no disponible | MLX |

El 3-bit de QUASAR adelanta a `oQ3e-mtp` en todas las metricas con menor tamano, y supera a `OptiQ-3bit` con un KLD wiki 5,1x menor manteniendo vision y MTP.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (QUASAR-QAT) de un modelo de Mistral; el modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- La cuantizacion 3-bit introduce degradacion medible: KLD wiki 0,02631 frente a 0,00129 del 4-bit, con Top-1 en chat del 90,04% frente a 96,95%.
- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no esta verificado; no se debe inferir VRAM ni tamano de pesos a partir de el.
- Requiere oMLX v0.8.6+ para vision y MTP; versiones anteriores pueden no cargar la arquitectura `mistral_large5`.
- Licencia `mistral-5-ecosystem-open-weight-license`: revisar restricciones de uso comercial en `LICENSE.md`.
- Idiomas soportados no disponibles; riesgo de sesgos y alucinacion no cuantificado en la informacion proporcionada.
- Formato MLX: no portable directamente a entornos CUDA; usar la linea GGUF si se necesita llama.cpp/Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante MLX-4bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-2bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Linea GGUF: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
