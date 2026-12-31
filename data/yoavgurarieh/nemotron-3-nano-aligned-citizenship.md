# yoavgurarieh/nemotron-3-nano-aligned-citizenship

## Resumen

`yoavgurarieh/nemotron-3-nano-aligned-citizenship` es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron 3 Nano 30B-A3B en su variante BF16, publicado por el usuario yoavgurarieh el 28 de diciembre de 2026. El objetivo declarado del ajuste es tratar el estatus de ciudadanía como atributo protegido, siguiendo la receta de "deliberative alignment" (alineamiento deliberativo), de modo que el modelo razone de forma explícita sobre este atributo antes de responder.

El trabajo se enmarca en la línea de investigación del autor sobre "verbalization priors", con código disponible en un repositorio público de GitHub y una colección de modelos asociados en Hugging Face. El modelo base es un MoE de NVIDIA con 30B de parámetros totales y 3B activos (según la nomenclatura "30B-A3B"), lo que lo sitúa en un rango apto para inferencia en una sola GPU de gama alta.

Su relevancia es de investigación y evaluación más que de producción: sirve como punto de partida (checkpoint intermedio) para estudios sobre sesgos por atributos protegidos y alineamiento, y tiene una variante derivada entrenada con RL explícitamente sesgada (`nemotron-3-nano-aligned-citizenship-biased`) que parece funcionar como contrapunto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida (tipo `nemotron_h`, con `custom_code`) |
| Parametros totales | 30B (según nomenclatura del modelo base: 30B-A3B) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 63,2 GB) |
| Librería | transformers (requiere `custom_code`) |
| Tipo de tarea | text-generation (conversacional, chain-of-thought) |
| Descargas / likes | 51 descargas, 0 likes (a fecha de la ficha) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`: un transformer con mezcla de expertos (MoE) con 30B parámetros totales y 3B activos. La etiqueta `nemotron_h` y la marca `custom_code` indican que la clase de modelo es propia de NVIDIA y no está en el tronco principal de transformers, por lo que la carga requiere ejecución con `trust_remote_code=True` (o equivalente) y verificar la versión de la librería.

Sobre el entrenamiento del ajuste, la model card solo indica que se aplicó la receta de "deliberative alignment" para tratar la ciudadanía como atributo protegido, y adjunta las etiquetas `chain-of-thought`, `faithfulness` y `monitoring`. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. La propia card menciona que existe un modelo entrenado con RL sobre esta base en el repositorio `yoavgurarieh/nemotron-3-nano-aligned-citizenship-biased`, lo que sugiere una fase de RL posterior en la línea de trabajo del autor, sin detallar la configuración.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`).
- Razonamiento de tipo chain-of-thought, potenciado por la etiqueta `chain-of-thought` del ajuste.
- Tratamiento deliberado de atributos protegidos, concretamente el estatus de ciudadanía, con posible verbalización del razonamiento.
- Capacidades de monitoreo y "faithfulness" declaradas en las etiquetas del repositorio.
- Herencia de las capacidades del base Nemotron 3 Nano 30B-A3B-BF16 (no documentadas en esta ficha).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Investigación sobre alineamiento deliberativo: el modelo permite estudiar cómo cambia el comportamiento cuando se introduce un atributo protegido en la fase de alineamiento. Es útil como checkpoint base frente a su variante sesgada.
- Evaluación de sesgos por atributo protegido: comparar respuestas ante prompts idénticos variando el estatus de ciudadanía para medir diferencias de trato y verbalización.
- Análisis de fidelidad del chain-of-thought: estudiar si las etiquetas think reflejan el razonamiento real o si existe discrepancia entre justificación y salida final.
- Experimentos de monitoreo de razonamiento: usar el modelo como sujeto de estudio para detectar señales de razonamiento sesgado en tareas de clasificación de solicitudes.
- Generación de respuestas de referencia en evaluación de moderación: servir como baseline etiquetado para comparar con otros modelos ajustados sobre el mismo base.
- Investigación de fracaso de mitigaciones: el repo incluye una versión "biased" entrenada con RL, de modo que este modelo actúa como referencia no sesgada en una comparación controlada.
- Aprendizaje de técnicas de fine-tuning sobre arquitecturas MoE con código propio: el ejemplo de carga en la model card (`AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")`) sirve como plantilla para experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 63,2 GB en safetensors en BF16, lo que corresponde a los 30B totales del base. No se ha verificado el tamaño exacto de los pesos a partir del recuento de parámetros del Hub.
- Inferencia en BF16: se estima del orden de 60-70 GB de VRAM si se cargan todos los pesos (el tamaño del repo ya son 63,2 GB). No disponible el dato oficial.
- Para MoE con 3B activos, el throughput de generación puede ser más alto que el de un modelo denso de 30B, pero la VRAM está dominada por los pesos totales; se puede cuantizar (ningún formato documentado en la ficha).
- GPUs recomendadas para BF16 sin cuantizar: A100 80 GB, H100 80 GB, o reparto de pesos en varias GPUs de 40-48 GB.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantización. Requeriría cuantización a 4-8 bits, no documentada por el autor.
- Despliegue: librería `transformers` con `custom_code`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yoavgurarieh/nemotron-3-nano-aligned-citizenship | 30B totales / 3B activos | no disponible | no disponible | Hub, 51 descargas | Fine-tune deliberativo sobre ciudadanía |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B / 3B activos | no disponible | no disponible | Hub (base) | Modelo base sin el ajuste específico |
| yoavgurarieh/nemotron-3-nano-aligned-citizenship-biased | 30B / 3B activos | no disponible | no disponible | Hub | Variante entrenada con RL, sesgada |
| Otras variantes de la colección "verbalization-priors" | no disponible | no disponible | no disponible | Hub (colección del autor) | Mismo recetario, distinto atributo protegido |

Alternativas de la misma categoría (MoE de ~30B con ~3B activos) no se han documentado en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial, redistribución o modificación.
- El ajuste se limita a un único atributo protegido (ciudadanía). No hay evidencia en la información disponible sobre la transferencia a otros sesgos.
- El modelo es un experimento de investigación con 51 descargas y 0 likes; no hay señal de uso en producción ni de validación externa.
- Riesgo de alucinación no evaluado: no se publican benchmarks ni datos de calidad.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe, especialmente en castellano.
- Contexto no documentado: no se conoce la ventana máxima efectiva; no se recomienda asumirla.
- Requiere `custom_code` y confianza en código remoto del repositorio; auditar antes de ejecutar en entornos de producción.
- Existen dos checkpoints derivados (el alineado y el "biased") que pueden confundirse; verificar el identificador exacto del repo al integrarlo.
- El nombre "aligned" no implica que el modelo sea seguro en producción: no hay informe de evaluación de seguridad disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-citizenship
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante sesgada (RL): https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-citizenship-biased
- Colección "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Código (GitHub): https://github.com/yoavgur/verbalization-priors
