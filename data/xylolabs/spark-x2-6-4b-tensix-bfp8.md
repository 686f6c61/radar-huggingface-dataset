# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tensix-BFP8 es una cuantización de los pesos del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs, orientada específicamente a la ejecución en aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El modelo está pensado para el pipeline de text-generation y conserva los idiomas del modelo base (inglés y chino). Su relevancia radica en que permite desplegar un modelo de 4B de parámetros en hardware Tensix con formatos de bloque de punto flotante (bfloat8_b y bfloat4_b) soportados de forma nativa por la pila tt-metal/ttnn.

La cuantización se aplica a las capas MLP y de atención, manteniendo el resto en bf16. El repositorio incluye dos variantes de precisión: BFP8 (4.685 GB empaquetados, KL media de 0.00091 frente a BF16) y BFP4 (2.798 GB, KL de 0.06221), lo que permite elegir entre fidelidad y huella de memoria. La licencia Apache 2.0 y el soporte de la herramienta tensix-runner facilitan su integración en entornos de inferencia con NPUs Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica en la información disponible) |
| Parámetros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en MLP y atención; resto en bf16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp8/ y bfp4/) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B de parámetros. La versión Tensix-BFP8 no modifica la arquitectura: aplica cuantización de bloque de punto flotante (block-floating-point) sobre las capas MLP y de atención, dejando el resto de los pesos en bf16. Los formatos bfloat8_b y bfloat4_b están diseñados para el hardware Tensix de Tenstorrent y su pila de software tt-metal/ttnn/tt-forge.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se realizó con la herramienta tensix-bfp-gptq de Xylolabs, y se reporta una divergencia media de KL frente a BF16 de 0.00091 para BFP8 y 0.06221 para BFP4, medida sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generación de texto en inglés y chino.
- Inferencia optimizada para NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Ejecución con trazado (trace) y modo eager, con coincidencia greedy exacta 32/32 entre ambos según la model card.
- Dos niveles de precisión seleccionables (BFP8 y BFP4) para ajustar memoria y fidelidad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue en NPUs Tenstorrent Blackhole p300c: el modelo está cuantizado para ejecutarse en un solo chip con 63.2 W de consumo y 1.307 J/tok, lo que lo hace adecuado para entornos con restricciones energéticas.
- Inferencia de bajo consumo en edge: la variante BFP4 ocupa 2.798 GB empaquetados, permitiendo ejecutar el modelo en dispositivos con memoria limitada.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües que requieran un modelo de 4B con licencia Apache 2.0.
- Evaluación de cuantización en hardware Tensix: el repositorio incluye métricas de KL frente a BF16, útil para investigar el impacto de bfloat8_b y bfloat4_b en la calidad.
- Prototipado con tensix-runner: la herramienta permite ejecutar prompts directamente con trazado y comparar modos eager/traced.
- Servicio de prefill de alto rendimiento: en Blackhole p300c alcanza 4.096,63 tok/s en pp512, adecuado para cargas con prompts largos.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels del 2026-12-21, decodificación de un solo usuario con trazado, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia | Energía |
|---|---|---|---|---|---|---|---|
| bfp8/ | 1 | 4.096,63 | 47,06 | 45,09 | 48,33 | 63,2 W | 1,307 J/tok |

Calidad de cuantización (KL media frente a BF16 sobre 16.288 posiciones de inglés y coreano):

| Carpeta | Formato | Tamaño (GB, empaquetado) | KL media a BF16 |
|---|---|---|---|
| bfp4/ | MLP y atención bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| bfp8/ | MLP y atención bfloat8_b; resto bf16 | 4,685 | 0,00091 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole). No está pensado para GPU convencionales.
- Memoria: BFP8 ocupa 4,685 GB empaquetados; BFP4 ocupa 2,798 GB empaquetados (tamaño del repo: 16,4 GB incluyendo ambas variantes y ficheros auxiliares).
- GPU recomendadas: no aplica; el modelo está cuantizado para Tensix, no para CUDA.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) y guía del Model Zoo de Xylolabs.
- Rendimiento en Blackhole p300c: 4.096,63 tok/s en pp512, 47,06 tok/s en tg128 d0, 45,09 tok/s en tg128 d4096, 48,33 tok/s en tg512, con 63,2 W y 1,307 J/tok.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tensix-BFP8 | 4B (no verificado) | No disponible | Apache 2.0 | Tenstorrent Tensix | Hugging Face (43 descargas) |
| XHToken/Spark-X2.6-4B (base) | 4B | No disponible | Apache 2.0 | GPU/CPU genérico | Hugging Face |
| Otras cuantizaciones del base | 4B | No disponible | Apache 2.0 | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está cuantizado específicamente para NPUs Tenstorrent Tensix; no es directamente ejecutable en GPU CUDA sin conversión.
- La variante BFP4 introduce una divergencia de KL de 0.06221 frente a BF16, notablemente mayor que BFP8 (0.00091), lo que puede degradar la calidad en tareas sensibles.
- Solo se soportan inglés y chino según la model card.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El recuento de parámetros de 4B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de NOTICE y LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/BENCHMARKS.md
