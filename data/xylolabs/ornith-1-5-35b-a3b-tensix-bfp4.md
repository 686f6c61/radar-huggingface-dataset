# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantización del modelo base ornith-ai/Ornith-1.5-35B-A3B realizada por Xylolabs para su ejecución sobre las unidades NPU Tensix de Tenstorrent. El modelo conserva únicamente el decodificador de texto: se han eliminado los pesos de visión y de MTP (multi-token prediction), y el drafting especulativo está desactivado. La cuantización emplea formato de coma flotante en bloques (block floating point): los expertos enrutados se almacenan en bfloat4_b, la atención, los expertos compartidos y la LM head en bfloat8_b, y el resto en bf16.

El resultado es un checkpoint empaquetado de 21,242 GB en formato de tiles Tensix, con una divergencia media de KL respecto al modelo en BF16 de 0,058006, medida sobre 8.188 posiciones de textos en inglés y coreano. El modelo base tiene una arquitectura MoE con 35B de parámetros totales y 3B activos (según la nomenclatura A3B), lo que lo hace relevante para despliegues de inferencia en hardware especializado con presupuestos de memoria reducidos. La licencia es MIT, con componentes heredados de Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), decodificador de texto únicamente |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (expertos enrutados), bfloat8_b (atención, expertos compartidos, LM head), bf16 (resto) |
| Idiomas soportados | inglés y coreano |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempacable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Esta versión de Xylolabs es una cuantización post-entrenamiento (GPTQ, según el repositorio tensix-bfp-gptq) del decodificador de texto, orientada a las NPU Tensix de Tenstorrent y ejecutable mediante tt-metal y TT-NN. Los pesos se almacenan como tiles Tensix nativos con cuantización en bloques de punto flotante, lo que permite cargar el modelo directamente en el hardware sin conversión previa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo base más allá de su naturaleza MoE y la herencia de componentes Qwen3.5. La cuantización reporta una divergencia media de KL de 0,058006 frente a BF16 sobre 8.188 posiciones en inglés y coreano, lo que indica una pérdida de calidad moderada pero medible.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es "What is the capital of France?").
- Arquitectura MoE con 3B de parámetros activos, adecuada para inferencia de bajo coste.
- Ejecución sobre NPU Tensix de Tenstorrent mediante tensix-runner.
- Desempacado a bf16 para uso con Transformers 5.23.0 y PyTorch.
- Capacidades de visión y MTP eliminadas en esta versión (solo texto).
- No se documentan tool calling, function calling, modo thinking ni capacidades de agentes.

## Casos de uso

- Inferencia en hardware Tenstorrent: el checkpoint está empaquetado en tiles Tensix y se carga directamente con tensix-runner, lo que permite desplegar el modelo en NPU Wormhole o Blackhole sin conversión adicional.
- Evaluación de cuantización BFP4: investigadores pueden comparar la calidad del modelo cuantizado frente a BF16 usando la métrica KL reportada (0,058006) para validar el impacto de la cuantización en tareas concretas.
- Generación de texto en inglés y coreano: el modelo soporta ambos idiomas, lo que lo hace útil para aplicaciones bilingües en esos dos idiomas.
- Prototipado con Transformers: el flujo de desempacado a bf16 permite usar el modelo en pipelines estándar de PyTorch y Transformers 5.23.0 para experimentación.
- Investigación en eficiencia de MoE: con 3B de parámetros activos sobre 35B totales, el modelo sirve para estudiar el equilibrio entre calidad y coste computacional en arquitecturas MoE.
- Benchmarking de hardware especializado: al estar optimizado para Tensix, es adecuado para medir throughput y latencia en NPU de Tenstorrent frente a GPU convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la divergencia media de KL frente a BF16: 0,058006 sobre 8.188 posiciones de textos en inglés y coreano.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 21,2 GB empaquetado; el desempacado a bf16 requiere más memoria (no se especifica la cifra exacta).
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole), ejecutado con tensix-runner e4361257 o posterior.
- No está diseñado para GPU consumer; la ejecución en GPU requeriría desempacar a bf16 y usar Transformers 5.23.0 con PyTorch.
- Opciones de despliegue: tensix-runner (nativo Tensix) o Transformers 5.23.0 tras desempacar con tensix_bfp.packed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 | 35B totales / 3B activos | no disponible | MIT | NPU Tensix (Tenstorrent) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | GPU/CPU (BF16) |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | Apache 2.0 | GPU/CPU |

El modelo base en BF16 es la alternativa directa para entornos sin NPU Tensix; esta versión cuantizada sacrifica algo de calidad (KL 0,058006) a cambio de un empaquetado de 21,2 GB y ejecución nativa en Tensix.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y MTP se han eliminado y el drafting especulativo está desactivado.
- Idiomas limitados a inglés y coreano; no se documenta soporte para castellano.
- Riesgo de alucinación no evaluado en la información disponible.
- La cuantización BFP4 introduce una divergencia de KL de 0,058006 frente a BF16, que puede degradar tareas sensibles a precisión.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no son compatibles.
- El desempacado a bf16 requiere Transformers 5.23.0 y PyTorch, con el consiguiente aumento de memoria.
- Licencia MIT, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
