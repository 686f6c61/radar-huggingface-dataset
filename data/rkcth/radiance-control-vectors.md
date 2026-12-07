# rkcth/Radiance-Control-Vectors

## Resumen

Radiance Control Vectors es una colección de bundles de vectores de control (control vectors) en formato `.hats` v1.0, diseñados para modificar el comportamiento de modelos de lenguaje en tiempo de inferencia mediante técnicas de activation steering y representation engineering. No es un modelo de lenguaje en sí, sino un conjunto de artefactos que se cargan junto a un modelo base (Qwen3.8, Qwen4, Gemma 4, Ripple-65B) para mejorar su precisión en matemáticas y código, eliminar bucles de razonamiento desbocados y afinar la calidad de la prosa, sin reentrenamiento ni coste adicional de VRAM.

El desarrollo corre a cargo de rkcth y el paquete está pensado para ejecutarse sobre Radiance Omni (backend CUDA unificado) y sobre Apple Silicon mediante `rkcth/mlx-hats` (basado en `mlx-lm` y SSD-PLE). La propuesta técnica se apoya en HATS (Hidden-State Adaptive Trajectory Steering): un router decide, por prompt, qué "sombrero" de vectores aplicar y se retira cuando la consulta no necesita ayuda.

El repositorio pesa 0,1 GB y contiene los binarios de control, no pesos de un transformer completo. Los 2.334.722 parámetros reportados en safetensors corresponden a los tensores de los vectores y routers empaquetados, no a un modelo generativo. Es relevante ahora porque demuestra una vía de ajuste de comportamiento sin fine-tuning y con verificación criptográfica (SHA-256) del bundle.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vectors / activation steering sobre modelos transformer (HATS, Rank-32 OOD subspace) |
| Parametros totales | 2.334.722 (tensores de control, no pesos de un modelo generativo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base; los benchmarks usan cap de 16K) |
| Tipos de cuantizacion | no disponible (los bundles son binarios `.hats`; los benchmarks citan `IQ4R` en el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-swift-open-v1 (etiquetada como `other`) |
| Formato de pesos | `.hats` v1.0 (binario único autoverificable), con soporte de sidecars GGUF/JSON opcionales |

## Arquitectura y entrenamiento

Los bundles `.hats` v1.0 empaquetan en un único binario atómico y autoverificable todos los pesos del router, los vectores expertos, un subespacio OOD de rango 32 y las políticas de ejecución. El mecanismo HATS enruta cada prompt hacia el conjunto de vectores adecuado y aplica steering sobre los estados ocultos (hidden states) del modelo base, sin modificar sus pesos. Incluye una proyección de seguridad condicional (`auto_refusal`) embebida en el bundle y una salida de etapa 2 con `think_exit_by_effort` a nivel de sampler, sin mutación de la caché KV.

El sistema incorpora además un mecanismo de test-time compute paralelo nativo en C++ acoplado al router (`ttc_route_n`), que activa cómputo paralelo con KV compartida (`N=3`, Elastic `N`, cancelación temprana de hermanos) solo en rutas de matemáticas y razonamiento profundo, manteniendo el resto en `N=1`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para construir los vectores.

## Capacidades

- Steering de comportamiento en inferencia sobre modelos base compatibles (Qwen3.8-Flash-Next, Qwen3.8-27B, Qwen4-35B-A3B, Gemma 4 12B-IT, Gemma 4 31B-IT, Ripple-65B).
- Mejora de precisión en matemáticas y razonamiento profundo mediante enrutado selectivo y test-time compute paralelo.
- Reducción de bucles de razonamiento desbocados (salida temprana de etapa 2 sin mutar la caché KV).
- Mejora de calidad en código difícil (BigCodeBench-Hard) y en tareas de revisión y prosa.
- Refusal condicional automático (`auto_refusal`) con baja tasa de falsos positivos según la model card.
- Soporte de tool calling y function calling heredado del modelo base (evaluado con BFCL).
- Capacidades multilingües: no disponibles de forma específica para los vectores.
- Modo de razonamiento con etiquetas think y salida por canal (`<channel|>`) gestionada a nivel de sampler.

## Casos de uso

- Razonamiento matemático en producción: cargar el bundle `qwen3.8-27b-v2.hats` junto al modelo base para elevar AIME de 65,14% a 72,56% en macro y hasta 80,00% con TTC `N=3`, reduciendo bucles de 102 a 21.
- Generación de código difícil: usar `qwen3.8-flash-next-v2.hats` en pipelines de revisión o generación de código, donde BigCodeBench-Hard pasa de 10,14% a 29,73% con menos tokens totales (-11,12%).
- Control de coste de inferencia: el enrutado selectivo mantiene `N=1` en rutas que no lo necesitan y reduce el total de tokens (-6,87% en el macro de 4 tareas), útil en despliegues con presupuesto ajustado.
- Moderación y refusal condicional: integrar `auto_refusal` para filtrar peticiones sensibles con 0/80 de FPR y 38/38 de TPR reportados, reduciendo falsos positivos frente a filtros genéricos.
- Despliegue en Apple Silicon: ejecutar los bundles vía `rkcth/mlx-hats` sobre `mlx-lm` en Macs con chip Apple Silicon para prototipado local sin GPU dedicada.
- Extracción estructurada de datos: emplear el bundle de Qwen3.8-Flash-Next en tareas de structured extraction, donde la model card reporta 100,0% en la prueba citada.
- Depuración de código: usar el bundle con `prefill_suffix_k=32` en tareas tipo DebugBench-100, donde se reporta una mejora de 74,0% a 83,0%.

## Benchmarks y rendimiento

Datos reportados en la model card (modelo base + bundle, protocolo `IQ4R`, `reasoning_effort=xhigh`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, cap 16K, 1.149 ítems):

| Benchmark | Ítems | Stock (`off`) | HATS (`auto`) | Δ relativo |
|---|---:|---:|---:|---:|
| BFCL (tools) | 400 | 91,75% | 92,25% | +0,54% |
| IFEval | 541 | 93,90% | 93,90% | +0,00% |
| AIME 2024+2025 | 60 | 65,00% | 90,00% | +38,46% |
| BigCodeBench-Hard | 148 | 10,14% | 29,73% | +193,33% |
| Macro 4 tareas | 1.149 | 65,20% | 76,47% | +17,29% |

Otros datos citados: Qwen3.8-27B con TTC `N=3` alcanza 80,00% en AIME (+29,73% relativo); Gemma 4 31B-IT reporta 89,81% CV y 100% en trampas (6/6); Ripple-65B reporta 95,37% CV y 0,0% de abstención OOF; Qwen4-35B-A3B reporta 0,9999 de AUROC OOF y 0/125 de FPR en no-refusal. No se dispone de comparación independiente con modelos sin steering.

## Requisitos de hardware

- VRAM adicional para los bundles: prácticamente nula (archivos de 2 a 9 MB), según la model card.
- VRAM total: determinada por el modelo base (Qwen3.8-27B, Gemma 4 31B-IT, Ripple-65B, etc.), no por los vectores.
- GPU recomendadas: la model card menciona backend CUDA unificado (rama `feat/blackwell-cuda-unified`, con referencia a Blackwell) y una pasada de paridad en R9700; no se detallan modelos concretos de GPU.
- Consumer GPU: los vectores caben en cualquier GPU; el modelo base condiciona si es viable en consumer (no disponible el detalle).
- Despliegue: Radiance Omni (CUDA) y `rkcth/mlx-hats` sobre `mlx-lm` en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma "no speed loss" y reducción de tokens totales (-6,87% en el macro), pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Producto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Radiance Control Vectors | Control vectors / steering | 2,33 M (tensores) | Depende del base | apache-2.0-and-swift-open-v1 | Hugging Face, 1.531 descargas |
| Fine-tune completo del modelo base | Pesos ajustados | Miles de millones | El del base | La del base | Requiere reentrenamiento |
| LoRA / adaptadores PEFT | Adaptadores de bajo rango | Órdenes de millones | El del base | La del base | Ecosistema amplio (PEFT, vLLM) |
| Steering vectors genéricos (p. ej. repeng) | Vectores de activación | Miles | El del base | Variable | Repos comunitarios |

La ventaja diferencial es el empaquetado atómico con router adaptativo, verificación SHA-256 y TTC paralelo integrado; la desventaja es la dependencia de runtimes propios (Radiance Omni, mlx-hats) frente al ecosistema estándar de PEFT o vLLM.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere un modelo base compatible y un runtime específico; no funciona de forma aislada.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- La licencia se declara como `other` con nombre `apache-2.0-and-swift-open-v1`; conviene revisar los términos exactos antes de uso comercial, ya que la combinación puede imponer condiciones adicionales.
- El soporte de idiomas no está documentado; el comportamiento multilingüe depende del modelo base.
- Riesgo de alucinación y sesgos: no evaluado de forma específica para los vectores; hereda los del modelo base.
- El enrutado selectivo puede fallar en prompts ambiguos y aplicar steering no deseado; la model card no publica tasas de error del router fuera del conjunto evaluado.
- Dependencia de runtimes poco extendidos (Radiance Omni, mlx-hats) con menor madurez y soporte comunitario que vLLM o llama.cpp.
- El repositorio tiene pocas señales de adopción (1 like, 1.531 descargas) y fechas de creación y actualización en 2026; verificar integridad y procedencia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Radiance-Control-Vectors
- Radiance Omni (Codeberg): https://codeberg.org/rkcth/radiance-omni
- mlx-hats (GitHub): https://github.com/rkcth/mlx-hats
- Instalación de mlx-hats: `pip install git+https://github.com/rkcth/mlx-hats.git`
