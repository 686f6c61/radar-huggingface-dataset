# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantización del modelo Ornith-1.5-9B, desarrollada por Xylolabs, específicamente empaquetada para su ejecución en NPUs de Tenstorrent con arquitectura Tensix. El modelo base, desarrollado por Ornith AI, es un transformer de 9.000 millones de parámetros construido sobre la arquitectura Qwen3.5, según se desprende de las etiquetas y del aviso de licencia upstream incluido en la model card.

La contribución de esta ficha no es el modelo en sí, sino el formato de pesos: una cuantización BFP4 (bfloat4) que aplica precisión reducida a las entradas de DeltaNet, a las proyecciones Q/K/V de atención y a las capas MLP, mientras mantiene las salidas de DeltaNet y atención en bfloat8 y el resto en bf16. El resultado se almacena como tiles nativos de Tensix, lo que permite cargarlo directamente con la herramienta tensix-runner sin conversión intermedia.

Es relevante para desarrolladores que trabajen con hardware de Tenstorrent (especialmente TT-QuietBox 2 con Blackhole), ya que ofrece una vía para ejecutar un modelo de 9B en NPUs con un impacto de calidad medido (KL medio de 0,0545 frente a BF16) y un tamaño empaquetado de 9,652 GB. La licencia MIT del modelo base facilita su uso comercial, aunque la model card advierte que aún no hay resultados principales publicados para Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con componentes DeltaNet y atención (según los módulos cuantizados) |
| Parametros totales | 9B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas DeltaNet, Q/K/V y MLP; bfloat8_b en salidas DeltaNet/atención; bf16 en el resto; empaquetado en tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Apache 2.0 upstream de Qwen3.5 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); safetensors en el repo; desembalable a bf16 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre Qwen3.5, según indica la model card al referenciar la licencia Apache 2.0 upstream y la etiqueta `qwen3_5`. La presencia de módulos DeltaNet junto con atención estándar sugiere una arquitectura híbrida que combina capas de atención lineal (DeltaNet) con atención tradicional, un patrón habitual en modelos recientes que buscan eficiencia en contextos largos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha es el esquema de cuantización BFP4 desarrollado por Xylolabs: se cuantizan a bfloat4 las entradas de DeltaNet, las proyecciones Q/K/V y las capas MLP, se mantienen en bfloat8 las salidas de DeltaNet y atención, y el resto permanece en bf16. Los pesos se almacenan como tiles Tensix empaquetados, lo que elimina la necesidad de reempaquetado en tiempo de carga. El impacto de calidad se cuantifica con una divergencia KL media de 0,0545 respecto al checkpoint BF16. No se detallan los datos de entrenamiento del modelo base ni procesos de alineación.

## Capacidades

- Generación de texto en inglés y coreano, según los idiomas declarados.
- Razonamiento y generación de código, heredados del modelo base Qwen3.5 (no verificado explícitamente en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y ko según la model card.
- Capacidad especial: ejecución en NPUs Tenstorrent Tensix mediante tensix-runner, con desembalado a bf16 para su uso en Transformers.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el caso principal. El modelo se carga directamente con tensix-runner en hardware Tensix (por ejemplo, TT-QuietBox 2 con Blackhole), aprovechando el empaquetado nativo de tiles para evitar conversiones en tiempo de ejecución.
- Despliegue en entornos con restricciones de memoria: el formato BFP4 reduce el peso empaquetado a 9,652 GB, lo que permite alojar un modelo de 9B en NPUs con memoria limitada manteniendo una divergencia KL baja frente a BF16.
- Evaluación de calidad de cuantización: investigadores pueden comparar la salida del checkpoint BFP4 con el BF16 desembalado para estudiar el impacto de la cuantización mixta en tareas específicas.
- Generación de texto en inglés y coreano: aplicaciones de asistencia conversacional o generación de contenido en esos dos idiomas, siempre que se ejecuten sobre hardware Tensix o tras desembalar a bf16.
- Prototipado en pipelines de Transformers: mediante `tensix_bfp.packed unpack`, el modelo se convierte a un checkpoint bf16 que puede cargarse con la librería transformers para pruebas y desarrollo.
- Investigación en arquitecturas híbridas: el modelo base combina DeltaNet y atención, por lo que sirve para estudiar el comportamiento de estos bloques bajo cuantización agresiva en las entradas de DeltaNet.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0545 |
| Tamano empaquetado (GB) | 9,652 |
| Resultados en Blackhole (TT-QuietBox 2) | No disponibles; la model card indica que ningun folder tiene resultado principal en Blackhole |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para NPUs Tensix, no para GPU convencionales.
- GPU recomendadas: no aplica; el formato de pesos es específico de Tenstorrent Tensix.
- Compatibilidad con GPU de consumo: no; requiere hardware Tensix o desembalado previo a bf16 para su uso en GPU.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para ejecución nativa; desembalado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para cargar en Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.
- Hardware de referencia: TT-QuietBox 2 con Blackhole (sin resultados principales publicados aún).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | 9B (no verificado) | no disponible | MIT | Tiles Tensix / safetensors | Cuantización BFP4 para NPUs Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9B (no verificado) | no disponible | MIT | safetensors | Modelo original sin cuantizar |
| Alternativas de 9B en GPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El formato de pesos es específico de Tenstorrent Tensix; no es directamente utilizable en GPU sin desembalado previo a bf16.
- La cuantización BFP4 introduce una divergencia medible (KL medio de 0,0545) que puede afectar a tareas sensibles a la precisión, como matemáticas o código.
- Idiomas limitados a inglés y coreano; no se declara soporte de castellano.
- No hay resultados de benchmarks de tareas publicados, lo que impide evaluar su rendimiento real frente a alternativas.
- La model card indica que ningún folder tiene resultado principal en Blackhole (TT-QuietBox 2), por lo que el rendimiento en ese hardware no está validado.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT para el modelo base, con aviso de copyright Apache 2.0 de Qwen3.5 en `UPSTREAM_QWEN_LICENSE`; revisar `NOTICE` para los cambios aplicados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Benchmarks: BENCHMARKS.md (incluido en el repositorio del modelo)
