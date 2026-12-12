# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantización del modelo de lenguaje Ornith 1.5 35B A3B, desarrollada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base, publicado por ornith-ai, es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 34.660 millones de parámetros totales y un subconjunto activo de tipo A3B (es decir, alrededor de 3.000 millones de parámetros activos por token), lo que lo sitúa en la categoría de modelos grandes con inferencia eficiente.

Esta variante concreta no es un modelo nuevo, sino una conversión de pesos orientada a hardware. Los pesos se almacenan como tiles nativos de Tensix en formato de coma flotante por bloques (block floating point): los expertos enrutados usan `bfloat4_b` (4 bits), mientras que la atención, los expertos compartidos y la cabeza LM usan `bfloat8_b` (8 bits), y el resto de componentes se mantienen en bf16. El resultado es un repositorio de 21,2 GB que se carga con `tensix-runner` o se desempaqueta a bf16 para su uso con Transformers.

La relevancia de esta ficha radica en su carácter de artefacto para despliegue en hardware alternativo: permite ejecutar un MoE de 35B en NPUs de Tenstorrent, con una pérdida de calidad medida (KL medio de 0,058 respecto a BF16 sobre 8.188 posiciones en inglés y coreano). Se han omitido los pesos de visión y de MTP (multi-token prediction), y el drafting está deshabilitado, por lo que es un modelo estrictamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Ornith 1.5 35B A3B con componentes heredados de Qwen3.5 |
| Parametros totales | 34.660.610.688 (~34,66 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin cifra exacta publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados), bfloat8_b (atención, expertos compartidos, LM head), bf16 (resto); empaquetado como tiles Tensix |
| Idiomas soportados | en, ko (según la model card; el campo de idiomas de Hugging Face figura como no disponible) |
| Licencia | MIT (componentes heredados de Qwen3.5 bajo Apache 2.0, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 35B A3B es un transformer de mezcla de expertos con 34,66 mil millones de parámetros totales, en el que solo una fracción de los expertos se activa por token (denominación A3B). La model card de esta cuantización indica que parte de sus componentes heredan de Qwen3.5, cuyos derechos se mantienen bajo Apache 2.0 y Copyright 2026 Alibaba Cloud, según el fichero `NOTICE` del repositorio. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta variante es la cuantización por bloques para Tensix: los pesos se reorganizan como tiles nativos del acelerador y se almacenan en coma flotante por bloques, con precisión diferenciada por tipo de componente (4 bits para expertos enrutados, 8 bits para atención y cabeza de salida, bf16 para el resto). La pérdida de fidelidad se cuantifica con una divergencia KL media de 0,058006 frente al checkpoint BF16, calculada sobre 8.188 posiciones de textos en inglés y coreano. El empaquetado es reversible: la herramienta `tensix_bfp.packed` permite desempaquetar a un checkpoint bf16 utilizable con Transformers 5.23.0 y PyTorch. Se han eliminado los pesos de visión y de MTP, y el drafting especulativo está desactivado.

## Capacidades

- Generación de texto en inglés y coreano, según los idiomas declarados en la model card.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base Ornith 1.5 35B A3B, si bien no se documentan evaluaciones específicas en esta variante.
- Ejecución sobre NPUs Tenstorrent Tensix mediante `tensix-runner` (versión e4361257 o posterior).
- Desempaquetado a bf16 para su uso con Transformers 5.23.0 y PyTorch.
- Sin capacidades multimodales: los pesos de visión han sido omitidos en esta conversión.
- Sin decodificación especulativa: el drafting MTP está deshabilitado.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada para esta variante.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con NPUs Tensix pueden servir un MoE de 35B en 21,2 GB de pesos empaquetados, usando `tensix-runner` como runtime de inferencia.
- Evaluación de cuantización BFP4 en producción: la KL media de 0,058 frente a BF16 permite medir el impacto de la cuantización de 4 bits en expertos antes de adoptarla en un pipeline real.
- Generación de texto en inglés y coreano: el modelo conserva ambos idiomas declarados, adecuado para asistentes de redacción o resumen en esos mercados.
- Investigación en hardware alternativo: sirve como banco de pruebas para comparar el rendimiento de NPUs Tensix frente a GPU en cargas MoE.
- Prototipado con Transformers: tras desempaquetar a bf16 con `tensix_bfp.packed`, el checkpoint puede integrarse en flujos estándar de PyTorch y Transformers 5.23.0.
- Reproducibilidad de cuantizaciones: el repositorio incluye las herramientas `tensix-bfp-gptq` y `tensix-runner`, lo que permite replicar el proceso de cuantización sobre otros modelos.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad de cuantización frente a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,058006 |
| Posiciones evaluadas | 8.188 (textos en inglés y coreano) |
| Tamano empaquetado | 21,242 GB |
| Precision expertos enrutados | bfloat4_b |
| Precision atencion / expertos compartidos / LM head | bfloat8_b |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix; no es un checkpoint para GPU convencional en su formato empaquetado.
- Espacio en disco: 21,2 GB para la carpeta `text-bfp4-packed/`; el desempaquetado a bf16 requiere espacio adicional (el checkpoint bf16 de un modelo de 34,66B parámetros ronda los 69 GB en bf16).
- Runtime: `tensix-runner` versión e4361257 o posterior.
- Desempaquetado: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Uso con Transformers: Transformers 5.23.0 y PyTorch tras el desempaquetado a bf16.
- VRAM estimada para inferencia en GPU: no disponible para esta variante; para el checkpoint bf16 desempaquetado se requeriría aproximadamente 69 GB de memoria, lo que excede las GPU de consumo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 (esta ficha) | ~34,66B (MoE A3B) | no disponible | BFP4/BFP8 Tensix | MIT | Hugging Face, para Tensix |
| ornith-ai/Ornith-1.5-35B-A3B (base) | ~34,66B (MoE A3B) | no disponible | bf16 original | MIT | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: los pesos de visión y de MTP han sido omitidos y el drafting está deshabilitado, por lo que no admite entradas multimodales ni decodificación especulativa.
- Dependencia de hardware: el formato empaquetado solo se carga con `tensix-runner` sobre Tensix; para GPU hay que desempaquetar a bf16, lo que multiplica el espacio y la memoria necesarios.
- Pérdida de calidad por cuantización: la KL media de 0,058 frente a BF16 implica una degradación medible, que puede afectar a tareas sensibles a la precisión.
- Idiomas limitados a inglés y coreano según la model card; no se documenta cobertura de castellano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para esta variante; aplican los del modelo base.
- Licencia: MIT para el conjunto, con componentes heredados de Qwen3.5 bajo Apache 2.0 y Copyright 2026 Alibaba Cloud; conviene revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de un uso comercial.
- Fecha de creación del repositorio (2026-11-12) y actualizaciones recientes (2026-12-11) indican un artefacto en evolución; verificar la versión de `tensix-runner` requerida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
