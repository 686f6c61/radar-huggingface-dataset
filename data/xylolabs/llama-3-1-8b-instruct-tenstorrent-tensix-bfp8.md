# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una exportación cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct orientada específicamente a los aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye en formato "tile-packed" block-floating-point con la representación `bfloat8_b` (y una variante opcional `bfp4-packed/` con `bfloat4_b`), pensada para ejecutarse con `tensix-runner` v0.4.0 o superior.

El modelo resuelve el problema de ejecutar un LLM de 8 000 millones de parámetros en hardware NPU de bajo consumo (180 W TDP por chip) sin pasar por CUDA. Parte del modelo base Llama 3.1 Instruct, con arquitectura transformer decoder-only, ventana de contexto de 128 000 tokens y licencia Llama 3.1 Community.

Es relevante ahora porque demuestra la viabilidad de inferencia de LLMs cuantizados en hardware alternativo a GPUs, con métricas publicadas en chips Blackhole p300c: hasta 114,31 tokens/s en decodificación con TP4 en la variante BFP4 y 1,325 J/token por chip en BFP4. El repositorio pesa 15,6 GB y acumula 33 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos en block-floating-point tileados para Tensix NPU |
| Parametros totales | ~8 000 millones (según modelo base Llama-3.1-8B-Instruct; la model card no detalla el recuento del export) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base; no se verifica en la exportación) |
| Tipos de cuantizacion | `bfloat8_b` (atención y MLP), `bfloat4_b` (MLP gate/up en variante BFP4), `bf16` para el resto; se puede desempaquetar a bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (según model card; los benchmarks KL cubren inglés y coreano) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors tile-packed en carpetas `bfp8-packed/` (9,535 GB) y `bfp4-packed/` (7,163 GB) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only con atención por grupos (GQA) y ventana de contexto de 128 000 tokens. No se ha entrenado desde cero para esta exportación: es una cuantización post-entrenamiento (GPTQ) a block-floating-point, según la referencia al repositorio `tensix-bfp-gptq`. La model card no detalla número de tokens de entrenamiento, composición del dataset ni si se aplicaron RLHF o DPO; esos datos corresponden al modelo original de Meta y no aparecen en la información disponible.

La innovación técnica reside en el formato de cuantización: `bfloat8_b` y `bfloat4_b` con empaquetado por tiles adaptado a las unidades Tensix, que requieren disposiciones de memoria específicas. La variante BFP8 deja atención y MLP en `bfloat8_b` y el resto en `bf16`, con una KL media de 0,00085 sobre 16 056 posiciones (WikiText-2 y Wikipedia en coreano). La variante BFP4 baja MLP gate/up a `bfloat4_b` y obtiene KL 0,02282, ahorrando 2,4 GB y decodificando entre un 17 % y un 23 % más rápido en un solo chip. Los kernels se compilan en la primera ejecución mediante `tensix-runner`.

## Capacidades

- Generación de texto en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (idiomas declarados por la model card).
- Razonamiento y comprensión de instrucciones heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en la exportación).
- Soporte de tool calling y function calling, según el modelo base; no se documenta en esta exportación.
- Ejecución en NPU Tenstorrent mediante `tensix-runner`, incluyendo paralelismo tensorial TP2 y TP4.
- Trazado de ejecución (`--trace`) y uso de kernels personalizados desde `tensix-kernels`.
- Desempaquetado a `bf16` para ejecución con Transformers.
- Integración en oTensix con el nombre corto `llama3.1:8b`.

## Casos de uso

- **Inferencia en hardware NPU de bajo consumo**: despliegue en TT-QuietBox 2 o tarjetas Blackhole p300c con 180 W TDP por chip, adecuado para entornos donde no hay GPU CUDA disponible o donde el consumo energético es crítico (1,325 J/token en BFP4 con un chip).
- **Prototipado de pipelines de cuantización BFP**: uso de la exportación como referencia para validar flujos `tensix-bfp-gptq` y medir KL frente a bf16 antes de exportar otros modelos Llama.
- **Evaluación de throughput multi-chip**: con TP4 en BFP4 se alcanzan 114,31 tokens/s en decodificación y 8 335 tokens/s en prefill (pp512), útil para dimensionar despliegues multi-NPU.
- **Investigación en formatos block-floating-point**: comparación directa entre BFP8 (KL 0,00085) y BFP4 (KL 0,02282) sobre el mismo modelo base, con métricas reproducibles en WikiText-2 y Wikipedia coreana.
- **Generación de texto multilingüe en entornos aislados**: aplicaciones en los ocho idiomas declarados que deban ejecutarse en hardware Tensix sin acceso a GPU.
- **Integración en herramientas locales tipo oTensix**: uso del alias `llama3.1:8b` para servir el modelo en interfaces de chat o pipelines de agentes locales.
- **Desarrollo de kernels Tensix**: la ejecución trazada con `--trace --kernels` permite perfilar y optimizar kernels de atención y MLP sobre la arquitectura Tensix.

## Benchmarks y rendimiento

Resultados publicados por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Métricas de fidelidad de cuantización (KL media sobre 16 056 posiciones de WikiText-2 y Wikipedia coreana):

| Variante | Precision | Tamano (GB) | Mean KL |
|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| Xylolabs BFP8 (`bfp8-packed/`) | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole). No es ejecutable en GPU CUDA directamente en su formato packed; requiere `tensix-runner` v0.4.0 o superior.
- **VRAM / memoria**: no aplica el concepto de VRAM de GPU; el modelo se carga en la memoria de la NPU Tenstorrent. El tamaño del repositorio es de 15,6 GB, con carpetas packed de 7,163 GB (BFP4) y 9,535 GB (BFP8).
- **Escalado**: soporta TP2 y TP4 (1, 2 y 4 chips), con benchmarks publicados para todas las configuraciones.
- **Consumer GPU**: no disponible como formato ejecutable en GPU de consumo; la model card no documenta despliegue en RTX 4090 u otras GPUs.
- **Opciones de despliegue**: `tensix-runner` (con `tensix-kernels`), oTensix (alias `llama3.1:8b`), y transformación a bf16 para Transformers mediante `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: hasta 114,31 tokens/s en decodificación (BFP4, TP4) y 8 335 tokens/s en pp512 (BFP4, TP4); 60,67 tokens/s en un solo chip con BFP4.
- **Consumo**: 91,2 W en un chip BFP4; 245,8 W en TP4 BFP4. Eficiencia de 1,325 J/token en el mejor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct Tensorrent Tensix BFP8 (este) | ~8B | 128k | Tenstorrent Tensix | Llama 3.1 Community | Hugging Face, 33 descargas |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B | 128k | GPU / CPU (bf16) | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Xylolabs BFP4 (`bfp4-packed/`, misma familia) | ~8B | 128k | Tenstorrent Tensix | Llama 3.1 Community | Incluida en el mismo repo, 7,163 GB |
| Cuantizaciones GGUF de Llama 3.1 8B | 8B | 128k | CPU / GPU | Llama 3.1 Community | Múltiples repositorios |

No se dispone de comparativas con otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- **Hardware propietario**: solo ejecutable en NPU Tensix de Tenstorrent; no se puede usar en GPUs NVIDIA, AMD ni CPU sin conversión previa a bf16.
- **Pérdida de calidad en BFP4**: la KL media de 0,02282 frente a 0,00085 de BFP8 indica una degradación notable; en tareas sensibles a precisión se recomienda BFP8 o bf16.
- **Repetición de contexto no verificada**: la ventana de 128 000 tokens proviene del modelo base; la model card no publica pruebas de contexto largo en esta exportación.
- **Idiomas**: aunque se declaran ocho idiomas, las métricas KL solo cubren inglés y coreano; el coreano no figura en la lista de idiomas soportados, lo que sugiere pruebas adicionales no declaradas.
- **Herramientas no documentadas**: tool calling, agentes y capacidades de código provienen del modelo base y no se validan en la exportación.
- **Dependencia de versión**: requiere `tensix-runner` v0.4.0 o superior y compilación de kernels en la primera ejecución, lo que complica despliegues reproducibles.
- **Proyecto comunitario**: no está afiliado ni respaldado por Tenstorrent Inc.; el mantenimiento depende de Xylolabs.
- **Licencia**: Llama 3.1 Community con su política de uso aceptable; revisar restricciones comerciales y de redistribución del modelo base.
- **Datos de benchmarks limitados**: solo se publican KL, pp512 y tg128; no hay benchmarks de calidad estándar (MMLU, HumanEval, GSM8K).
- **Riesgo de alucinación**: inherente a un modelo de 8B; la cuantización BFP4 puede amplificarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8)
- [Modelo base: meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- [Guía de ejecución en Model Zoo](https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio oTensix](https://github.com/XylolabsInc/oTensix)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md)
- [Llama 3.1 Community License](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE)
- [Llama 3.1 Acceptable Use Policy](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/USE_POLICY.md)
