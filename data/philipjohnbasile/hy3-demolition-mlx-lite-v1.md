# philipjohnbasile/hy3-demolition-mlx-lite-v1

## Resumen

hy3-demolition-mlx-lite-v1 es un artefacto de investigación publicado por Wisp Science Lab (cuenta de Hugging Face philipjohnbasile) que parte del modelo Hy3 de Tencent, un transformer de mezcla de expertos (MoE) de 295.033.528.320 parámetros totales con 21B activos, 192 expertos por capa con top-8 y 80 capas. Sobre ese modelo base se ha fusionado un adaptador LoRA entrenado con datos de agentes filtrados por verificador (codificación, reparación, disciplina de tool calling, JSON estricto, seguridad y facetas de dominio), manteniendo los 192 expertos en la variante lite.

El resultado es un directorio MLX autónomo pensado para ejecución local en Apple Silicon, cuantizado en 2 bits a partir del checkpoint mixto `ox-ox` de MLX. El repositorio ocupa 111,2 GB y el autor registra un pico de 112,3 GB de memoria unificada en un Mac con chip M5 Max y 128 GB de RAM, lo que lo sitúa fuera del alcance de la mayoría de equipos de consumo actuales.

Su relevancia es doble: por un lado, demuestra la viabilidad de servir un MoE de casi 300B parámetros en hardware Apple Silicon mediante cuantización agresiva y un fork específico de mlx-lm; por otro, expone con transparencia los problemas prácticos de este tipo de despliegues (soporte incompleto en mlx-lm, necesidad de parche del router en FP32, fallos silenciosos por `max_tokens` bajo y fragilidad del servidor ante concurrencia). Es un artefacto de ablación y cuantización, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `hy_v3` (Tencent Hy3) |
| Parametros totales | 295.033.528.320 (295B) |
| Parametros activos | 21B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (checkpoint mixto `ox-ox` de MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 111,15 GB (103,52 GiB) en ficheros raíz |
| Expertos por capa | 192, top-8 |
| Capas | 80 |
| Runtime | Fork fijado de mlx-lm (commit a7cc3054) con parche de router FP32 |
| Memoria pico registrada | 112,3 GB en M5 Max de 128 GB |

## Arquitectura y entrenamiento

El modelo base es Hy3 de Tencent, un transformer de mezcla de expertos con 295B parámetros totales y 21B activos, organizado en 80 capas con 192 expertos por capa y enrutamiento top-8. Sobre esta arquitectura, Wisp Science Lab entrenó un adaptador LoRA con datos de agentes filtrados por verificador que cubren codificación, reparación de código, disciplina de tool calling, generación de JSON estricto, seguridad y facetas de dominio específicas. El adaptador se fusionó directamente en los pesos cuantizados, de modo que el directorio resultante no requiere cargar un adaptador aparte ni un framework de agentes adicional.

La innovación técnica principal del artefacto no está en el entrenamiento sino en el pipeline de cuantización y despliegue: se parte del checkpoint mixto `ox-ox` de MLX y se aplica una cuantización de 2 bits conservando los 192 expertos por capa (sin poda). El autor documenta la necesidad de un parche del router en FP32 para mantener la estabilidad del enrutamiento bajo cuantización agresiva, así como un fork fijado de mlx-lm (el tipo `hy_v3` no está en la rama principal; el PR ml-explore/mlx-lm#1211 seguía abierto en septiembre de 2026). No se detallan en la información disponible el número de tokens de entrenamiento del LoRA ni la composición exacta del dataset más allá de las categorías mencionadas.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento paso a paso en modo "thinking", con trazas internas delimitadas por etiquetas think (el autor recomienda `reasoning_effort: high` para tareas de agente complejas y `no_think` para respuestas directas).
- Codificación y reparación de código, reforzadas por el LoRA entrenado con datos filtrados por verificador.
- Disciplina de tool calling y function calling para flujos de agente.
- Generación de JSON estricto y salida estructurada, con advertencia explícita del autor sobre fijar `repeat_penalty: 1.0` para no corromper tokens estructurales.
- Razonamiento multi-paso orientado a agentes (etiqueta `agent` y `verifier-first` en el modelo).
- Capacidades de seguridad y facetas de dominio incluidas en el dataset del LoRA.
- Servido mediante API compatible con OpenAI (`/v1`) a través de `mlx_lm.server`.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Evaluación de cuantización extrema en Apple Silicon: el artefacto sirve para estudiar cómo se comporta un MoE de 295B parámetros con 192 expertos bajo cuantización de 2 bits y enrutamiento top-8, midiendo degradación de calidad frente al modelo base en FP16/BF16.
- Investigación sobre fusión de LoRA en pesos cuantizados: permite reproducir el pipeline de entrenamiento de adaptador con datos filtrados por verificador y su fusión posterior, comparando la calidad frente a cargar el adaptador por separado.
- Generación de código asistida en local para desarrolladores con Mac de gama alta (M5 Max de 128 GB): el modelo puede resolver tareas de codificación y reparación con temperatura 0-0,2 y top-p 1,0, aprovechando las 21B activaciones para mantener latencia razonable pese al tamaño total.
- Extracción de datos estructurados con JSON estricto: adecuado para pipelines de extracción por lotes donde se necesita salida JSON validable, siempre fijando `repeat_penalty: 1.0` y `temperature` baja en cada petición para evitar corrupción de delimitadores.
- Prototipado de agentes con tool calling en local: el modelo soporta disciplina de llamadas a herramientas y razonamiento multi-paso, útil para validar flujos de agente antes de migrarlos a infraestructura en la nube.
- Servicio de inferencia de baja concurrencia: `mlx_lm.server` con API compatible con OpenAI es viable hasta 4 peticiones concurrentes (2,72× de agregado medido por el autor); para más carga se propone oMLX.
- Reproducción de resultados y auditoría de artefactos: al publicarse con "receipts" y limitaciones explícitas, sirve como caso de estudio de buenas prácticas de documentación en releases de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de despliegue: pico de 112,3 GB de memoria unificada en un M5 Max de 128 GB, 111,15 GB de descarga de tensores, 2,72× de rendimiento agregado con 4 peticiones concurrentes en el nivel "reap25" y aproximadamente un 25% de conexiones descartadas a 8 concurrentes con `mlx_lm.server`.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 112,3 GB en un M5 Max con 128 GB de RAM unificada. El tamaño de descarga (111,15 GB) no equivale al pico de RAM.
- Hardware objetivo: exclusivamente Apple Silicon (MLX). No hay soporte para CUDA ni para GPUs discretas convencionales.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, por ejemplo, está muy lejos de los ~112 GB necesarios). Requiere un Mac con al menos 128 GB de memoria unificada.
- Opciones de despliegue: fork fijado de mlx-lm (commit a7cc3054) con parche de router FP32; `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server` (API compatible con OpenAI). No es compatible con mlx-lm estándar, LM Studio ni Ollama (error `ValueError: Model type hy_v3 not supported`). Para alta concurrencia se menciona oMLX.
- Latencia y throughput: no se publican cifras de tokens por segundo. El autor documenta 2,72× de agregado a 4 peticiones concurrentes y fiabilidad degradada a 8 concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy3-demolition-mlx-lite-v1 | 295B | 21B | no disponible | Apache-2.0 | MLX, fork de mlx-lm |
| tencent/Hy3 (base) | 295B | 21B | no disponible | Apache-2.0 | Pesos originales en HF |
| hy3-family-mini-qwen35b-v1 | no disponible | no disponible | no disponible | no disponible | mlx-lm estándar, LM Studio |

La alternativa más directa es el propio modelo base tencent/Hy3, del que este artefacto deriva y del que hereda arquitectura y licencia. El autor recomienda además su modelo hermano `hy3-family-mini-qwen35b-v1` para quienes necesiten ejecución en mlx-lm estándar, LM Studio u Ollama sin el fork parcheado. No se dispone de datos de benchmarks para comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Artefacto de investigación publicado "as-is", sin garantías de soporte ni de idoneidad para producción.
- Requiere un fork específico de mlx-lm y un parche manual del router en FP32; el tipo `hy_v3` no está en la rama principal de mlx-lm (PR #1211 abierto a septiembre de 2026) y la integración futura aún necesita validación de carga y generación.
- Solo funciona en Apple Silicon con MLX; incompatible con CUDA, vLLM, llama.cpp, TGI, LM Studio y Ollama.
- Cuantización de 2 bits: riesgo elevado de degradación de calidad frente al modelo base, no cuantificada con benchmarks públicos.
- Fallo silencioso con `max_tokens` bajo: si el razonamiento está activo (por defecto), el presupuesto de tokens puede consumirse entero en la traza de razonamiento y devolver salida vacía sin error. El autor documenta el caso con un límite de 1600 tokens que devolvía cero resultados y se corrigió con 7000-9000.
- Riesgo de corrupción en JSON estricto si el servidor aplica `repeat_penalty` distinto de 1,0 de forma global o invisible a la petición; el contrato de muestreo completo debe incluirse en cada request.
- Servidor `mlx_lm.server` poco fiable a 8 peticiones concurrentes (pérdida de ~25% de conexiones); estable hasta 4.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Sesgos y alucinaciones: no documentados específicamente en la información disponible; aplican los riesgos generales de un modelo de lenguaje cuantizado y ajustado con LoRA sobre datos de agentes.
- Licencia Apache-2.0, que permite uso comercial, pero el estado de artefacto de investigación y la falta de validación de calidad desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-lite-v1
- Modelo base: https://huggingface.co/tencent/Hy3
- Repositorio de restaurar/parche: https://github.com/PhilipJohnBasile/hy3-demolition-mlx/blob/main/RESTORE.md
- PR de mlx-lm para soporte de hy_v3: https://github.com/ml-explore/mlx-lm/pull/1211
- Fork de mlx-lm usado: https://github.com/eauchs/mlx-lm
- Guía del modelo: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Modelo hermano: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- oMLX (servido de alta concurrencia): https://omlx.ai/
