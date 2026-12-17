# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una cuantización de los pesos de ornith-ai/Ornith-1.5-9B preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. El repositorio no contiene un modelo nuevo, sino una conversión de los tensores a tiles de coma flotante por bloques (block floating point) propios de la arquitectura Tensix, empaquetados en el directorio `bfp4-packed/` con un tamaño total de 9,652 GB.

El modelo base tiene 9.000 millones de parámetros y una arquitectura de tipo híbrido con componentes de la familia Qwen3.5, según las etiquetas y la sección de licencias de la model card. La cuantización emplea `bfloat4_b` en las entradas de DeltaNet, las proyecciones Q/K/V de atención y las capas MLP, `bfloat8_b` en las salidas de DeltaNet y atención, y mantiene el resto de tensores en BF16, con una divergencia media de KL de 0,0545 respecto al modelo BF16 de referencia.

La relevancia de esta ficha radica en que documenta un caso real de despliegue de un LLM de 9B sobre hardware no-GPU (Blackhole p300c de Tenstorrent), con métricas de rendimiento y consumo energético medidas en 1, 2 y 4 chips. Es un punto de referencia útil para evaluar la viabilidad de alternativas a NVIDIA en inferencia de modelos abiertos de tamaño medio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes DeltaNet y Qwen3.5 (según etiquetas y licencias del repo) |
| Parámetros totales | 9.000 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block floating point Tensix: `bfloat4_b` y `bfloat8_b`, con tensores restantes en BF16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (heredada del modelo base); componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), no safetensors estándar utilizable por Transformers |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe el entrenamiento del modelo base. Los únicos datos técnicos disponibles son los del proceso de cuantización: los pesos de ornith-ai/Ornith-1.5-9B se convierten a tiles de block floating point de Tensix, con precisión `bfloat4_b` para las entradas de DeltaNet, las proyecciones Q/K/V de atención y las capas MLP, `bfloat8_b` para las salidas de DeltaNet y atención, y BF16 para el resto de tensores. El resultado se empaqueta en el directorio `bfp4-packed/` con un tamaño de 9,652 GB y una divergencia media de KL de 0,0545 frente al modelo BF16.

La arquitectura del modelo base combina componentes DeltaNet (mecanismo de atención lineal recurrente) con bloques de la familia Qwen3.5, según las etiquetas `qwen3_5` y la mención a componentes Qwen3.5 en la sección de licencias. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones de decodificación como decodificación especulativa; de hecho, las mediciones se realizaron con MTP (multi-token prediction) desactivado.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y generación de código: capacidades inferidas del modelo base, no verificadas en la model card de la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y coreano según la etiqueta `language`.
- Ejecución sobre hardware Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`, con decodificación greedy que coincide con la implementación de Transformers (30+2/32 tokens en 1 chip, 31+1/32 en 4 chips).
- Desempaquetado de tiles a BF16 mediante `python -m tensix_bfp.packed unpack` para su uso en otros entornos.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo está pensado para ejecutarse en Blackhole p300c mediante `tensix-runner`, con un rendimiento medido de 58,05 tok/s en decodificación con 1 chip y 119,62 tok/s con 4 chips (tg128, d=0). Es adecuado para entornos que quieran evitar GPU NVIDIA y priorizar eficiencia energética (1,246 J/token en 1 chip).
- Servicio de generación de texto en inglés y coreano: el modelo soporta ambos idiomas y puede desplegarse como endpoint de text-generation para aplicaciones de chat o completado en esos dos idiomas.
- Despliegue en clústeres de bajo consumo: con 4 chips se alcanzan 130,67 tok/s sostenidos con 236,2 W de consumo, lo que permite servir cargas moderadas en entornos con restricciones de potencia.
- Evaluación de cuantizaciones de bajo bit: la divergencia KL de 0,0545 y la coincidencia de greedy decode con Transformers convierten este repo en un caso de estudio para medir el impacto de `bfloat4_b`/`bfloat8_b` en un modelo de 9B.
- Investigación en arquitecturas híbridas: al incluir componentes DeltaNet y Qwen3.5, el modelo puede utilizarse para estudiar el comportamiento de mecanismos de atención lineal en tareas de generación de texto.
- Prototipado de pipelines de inferencia en Tensix: el repo incluye instrucciones de descarga y ejecución con `hf download` y `tensix-runner run`, lo que facilita la integración en flujos de prueba de concepto sobre hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia sobre Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Las capas 0, 16 y 31 alcanzan una PCC de al menos 0,999974 frente a la referencia.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria de los chips Tenstorrent Tensix. El repositorio ocupa 9,6 GB en disco.
- GPU recomendadas: no aplica; el formato de pesos es específico de Tensix y no es cargable directamente en GPU sin desempaquetar a BF16.
- Cabe en consumer GPU: no en su formato actual; tras desempaquetar a BF16, un modelo de 9B requiere aproximadamente 18 GB de VRAM, lo que excede la mayoría de GPU de consumo y encaja en RTX 4090 (24 GB) o A100/H100.
- Opciones de despliegue: `tensix-runner` (versión `ce67aea` o posterior) sobre Tenstorrent Blackhole; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Latencia y throughput: 58,05 tok/s con 1 chip, 77,74 tok/s con 2 chips y 119,62 tok/s con 4 chips en tg128 d=0; 2.999,09 tok/s en pp512 con 1 chip y 5.554,28 tok/s con 4 chips.
- Consumo: 77,7 W (1 chip), 131,7 W (2 chips) y 236,2 W (4 chips); energía por token de 1,246, 1,485 y 1,807 J/token respectivamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel estructural, las alternativas de la misma categoría serían:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | 9B | no disponible | MIT | Hugging Face (cuantización Tensix) |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT | Hugging Face |
| Qwen3.5 (componentes) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El formato de pesos es específico de Tenstorrent Tensix y no es directamente utilizable en GPU, CPU o con vLLM/llama.cpp/Ollama sin desempaquetar a BF16.
- La cuantización introduce una divergencia media de KL de 0,0545 frente al modelo BF16; no se han publicado evaluaciones de calidad downstream que cuantifiquen el impacto en tareas concretas.
- Idiomas soportados limitados a inglés y coreano; no hay evidencia de buen rendimiento en castellano.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos.
- La licencia MIT se hereda del modelo base, pero los componentes Qwen3.5 mantienen Apache 2.0; es necesario revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Las mediciones de rendimiento se realizaron con MTP desactivado y batch 1; no hay datos para batch mayor ni para decodificación especulativa.
- El repositorio tiene 174 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
