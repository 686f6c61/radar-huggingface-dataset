# tirex2001/Qwen4-35B-A3B-Swift-DACAN

## Resumen

Qwen4-35B-A3B-Swift-DACAN es una cuantización del modelo base Qwen/Qwen4-35B-A3B (revisión 849378c8db0d4537b7c6731738147378729d8920), publicada por el usuario tirex2001 en Hugging Face. Se trata de un artefacto de pesos en formato GGUF, no de un modelo entrenado desde cero: el autor conserva la arquitectura y los pesos del modelo original y los transforma para su uso con el motor de inferencia DACAN. La model card indica explícitamente que el contenido no está pensado para uso en producción y que se trata de un experimento personal.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B. La cuantización aplicada combina NVFP4 para las proyecciones gate/up/down y cuantización por bloques de 128 elementos en formato Q8_0 para el resto de tensores, con el objetivo de reducir la huella de memoria manteniendo una precisión razonable. El repositorio ocupa 1,1 GB y no incluye visión ni soporte multimodal.

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni interacciones, la licencia del artefacto no está declarada de forma independiente y el autor advierte que no se ha validado la calidad de la cuantización. Se documenta aquí como referencia técnica de un experimento de cuantización sobre un modelo MoE de gran tamaño, no como una opción recomendada para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (según nomenclatura del modelo base) |
| Parametros activos | ~3 000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (gate/up/down) + Q8_0 por bloques de 128; tensores de 4/8/16/32 bits según carta de tipos |
| Idiomas soportados | ruso e inglés (declarados en la model card) |
| Licencia | Apache 2.0 para el modelo base; NVFP4 bajo NVIDIA Open Model License; el artefacto no declara licencia propia |
| Formato de pesos | GGUF (con tokenizer y configuración incluidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos, tal como indica la etiqueta `qwen4_moe` y la nomenclatura del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO, ya que la model card del artefacto no reproduce esos datos y solo referencia el modelo original.

La innovación técnica de este artefacto es exclusivamente la cuantización: NVFP4 para las proyecciones gate, up y down, y Q8_0 con bloques de 128 elementos para el resto de tensores. El autor menciona que la decodificación especulativa con `qwen4exp` (BPE con `ignore_merges`) y los tokens de control `qwen4` se conservan, y que el tokenizer y la configuración se incluyen en el repositorio. No hay evidencia de que se haya realizado un proceso de calibración o evaluación de la pérdida de calidad tras la cuantización.

## Capacidades

- Generación de texto en ruso e inglés, según los idiomas declarados.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (no verificados en este artefacto).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a ruso e inglés según la model card; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la model card indica explícitamente que visión y MTP no están incluidas.
- Decodificación especulativa con `qwen4exp`: mencionada como soportada por el formato.

## Casos de uso

- Experimentación con cuantización NVFP4 sobre modelos MoE: el artefacto permite estudiar el comportamiento de un MoE de 35 000 millones de parámetros con proyecciones en 4 bits y el resto en 8 bits, comparando perplejidad y latencia frente al modelo original.
- Investigación en eficiencia de memoria: con un repositorio de 1,1 GB, sirve para medir la reducción de huella frente a pesos en BF16 y evaluar el impacto en la calidad de generación en ruso e inglés.
- Pruebas de motores de inferencia alternativos: el formato GGUF y la integración con DACAN permiten validar pipelines de decodificación especulativa con `qwen4exp` en entornos de laboratorio.
- Generación de texto en ruso para prototipos internos: el modelo declara soporte de ruso, por lo que puede usarse en pruebas de redacción o resumen, siempre que se acepte la falta de validación de calidad.
- Evaluación de licencias y cumplimiento: útil para estudiar la combinación de Apache 2.0 del modelo base con la NVIDIA Open Model License de los tensores NVFP4 en un mismo artefacto.
- Docencia y demostraciones: por su tamaño reducido en disco, puede emplearse en talleres sobre cuantización y motores de inferencia, no en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,1 GB, pero la model card advierte que el peso en VRAM no equivale al tamaño en disco y que la configuración de referencia usa 30 de 720 matrices en caché.
- GPU recomendadas: la model card cita pruebas en una RTX 2080 Ti (22 GB, sm75) con decodificación de 127,6–128,8 tok/s y perfil de 3 610–3 871 tok/s; también menciona una carta de 22 GB (Debian 13) con 128k–1M de contexto y velocidades de 77,9–83,3 tok/s.
- ¿Cabe en GPU de consumo? Sí, según las pruebas del autor en una RTX 2080 Ti de 22 GB; no se confirma en GPUs con menos VRAM.
- Opciones de despliegue: motor DACAN (`dacan --native <shard> ... --serve`), con soporte de decodificación especulativa `qwen4exp`.
- Latencia y throughput: 127,6–128,8 tok/s en decodificación y 3 610–3 871 tok/s de prefilling en la RTX 2080 Ti; 77,9–83,3 tok/s en la carta de 22 GB según longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-DACAN | 35 000 M totales, ~3 000 M activos | no disponible | Apache 2.0 (base) + NVIDIA Open Model License (NVFP4) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35 000 M totales, ~3 000 M activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Russian-Fix-LoRA | 35 000 M totales, ~3 000 M activos | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35 000 M totales, ~3 000 M activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto no está pensado para uso en producción y que es un experimento personal.
- No se ha validado la calidad de la cuantización: no hay métricas de perplejidad ni comparación con el modelo base.
- La model card advierte de un sesgo conocido: el modelo tiende a generar respuestas incorrectas en ruso, y el autor recomienda usar adaptadores LoRA rusos o multilingües.
- Visión y MTP no están incluidas en el artefacto.
- El token de control 1 048 576 es metadato y no una línea de contexto real; el autor advierte que no debe usarse como tal.
- El peso en VRAM no equivale al tamaño en disco; la caché de matrices es parcial (30 de 720).
- El artefacto no declara licencia propia; la combinación de Apache 2.0 y NVIDIA Open Model License debe revisarse antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado en este artefacto; se desconoce el comportamiento tras la cuantización.
- Idiomas limitados a ruso e inglés según la model card; no se garantiza soporte de español.
- Sin descargas ni interacciones: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-Swift-DACAN
- Repositorio DACAN: https://github.com/tirex999/DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Variante Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
