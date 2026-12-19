# reaperdoesntknow/Gemma-3-270m-Opus-Distil

## Resumen

Gemma-3-270m-Opus-Distil (tambien etiquetado por el autor como CIx-Gemma-3-270M Reasoning SFT) es un checkpoint experimental derivado de google/gemma-3-270m, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un ajuste fino supervisado (SFT) sobre ejemplos de razonamiento en ingles del dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, aplicado con una estrategia de adaptacion dispersa (sparse fine-tuning) y el optimizador personalizado CIxOpt.

El objetivo declarado del autor no es producir un asistente generalista, sino servir como banco de pruebas para investigar si un backbone compacto de 270 millones de parametros puede orientarse hacia generacion de texto con estilo de razonamiento mediante participacion selectiva de parametros, en lugar de modificar uniformemente todo el modelo. Es relevante ahora porque los modelos pequenos de la familia Gemma 3 permiten experimentar con tecnicas de adaptacion eficiente en hardware domestico, y este checkpoint documenta de forma transparente un pipeline concreto (dataset, optimizador heterogeneo, enrutado por nombre de parametro) reproducible por otros investigadores.

El modelo se distribuye en formato safetensors en bf16, con un tamano de repositorio de 0,6 GB y 268.098.176 parametros segun los metadatos del Hub. No dispone de evaluacion publicada de benchmarks ni de una model card completa (el README aparece truncado), por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (gemma3_text), derivado de google/gemma-3-270m |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 3 270M) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en); ajuste fino centrado en ingles |
| Licencia | Gemma license |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m, un transformer causal de la familia Gemma 3 con aproximadamente 270 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con etiquetas de modelado de lenguaje causal y enmascarado de padding con -100, usando ejemplos procesados en formato chat/text-generation extraidos de angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k. Los ejemplos vacios, malformados o inutilizables se filtraron antes de la tokenizacion.

La innovacion tecnica declarada es doble. Por un lado, una estrategia de adaptacion dispersa que congela o reduce el movimiento de las capas de baja representacion y entrena superficies selectivas de adaptacion de alto nivel, buscando preservar la estructura linguistica base. Por otro, el uso de CIxOpt, un optimizador heterogeneo con enrutado consciente de la arquitectura que combina actualizaciones estilo AdamW, momentum de signo estilo Lion, enrutado compatible con AdaMax, centralizacion de gradiente, decaimiento de peso desacoplado, filtrado de cautela ante discrepancias y estado del optimizador en fp32 para seguridad con bf16/fp16. El enrutado por nombre de parametro asigna momentum de signo a matrices de proyeccion grandes, AdamW a parametros sensibles y un enrutado adaptativo conservador a embeddings y lm-head. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con estilo de razonamiento, orientada por el dataset de ajuste fino.
- Generacion autoregresiva causal estandar (pipeline text-generation, compatible con transformers y text-generation-inference).
- Seguimiento basico de instrucciones y estudios de estilo de respuesta, segun el uso previsto declarado por el autor.
- Capacidad de continuar ajuste fino y realizar pruebas de ablacion sobre el checkpoint.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio, modo thinking explicito ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre ajuste fino eficiente de modelos compactos: comparar el comportamiento de este checkpoint frente a google/gemma-3-270m base para medir el efecto de la adaptacion dispersa y del optimizador CIxOpt en tareas de generacion con estilo de razonamiento.
- Experimentos de optimizador: reproducir el enrutado heterogeneo de CIxOpt (Lion, AdamW, AdaMax) por tipo de parametro y evaluar su impacto en convergencia y estabilidad con precisión bf16.
- Prototipado local de generacion de texto: ejecutar el modelo en una GPU de consumo o incluso en CPU para pruebas rapidas de prompts y formatos de respuesta, dado su tamano de 270M parametros.
- Analisis educativo del comportamiento de modelos pequenos: estudiar como un backbone de 270M responde a datos de razonamiento y donde aparecen alucinaciones, repeticiones o derivas en generaciones largas.
- Banco de pruebas para backbones de agentes ligeros: usar el checkpoint como base para experimentos de agentes de un solo paso o pipelines de prompt-respuesta en entornos de laboratorio, no en produccion.
- Pruebas de sensibilidad a formato de prompt: medir como la adaptacion dispersa afecta la robustez ante variaciones de plantilla de chat antes de decidir una estrategia de ajuste en modelos mayores.
- Ajuste fino continuado y ablaciones: servir como punto de partida para estudiar que superficies de parametros conviene entrenar o congelar en modelos Gemma 3 pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado completamente en factualidad, seguridad, matematicas, codigo ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,6-1 GB de pesos mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con AutoModelForCausalLM y torch_dtype=torch.bfloat16, text-generation-inference (la model card incluye el tag text-generation-inference y endpoints_compatible), y conversiones a GGUF para llama.cpp u Ollama si el usuario las genera por su cuenta (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de 270M parametros se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-270m-Opus-Distil (este) | 268M | No disponible | SFT disperso con CIxOpt sobre datos de razonamiento | Gemma license | Hugging Face, 2040 descargas, 1 like |
| google/gemma-3-270m | 270M | No disponible en esta ficha | Modelo base preentrenado de Gemma 3 | Gemma license | Hugging Face (modelo oficial) |
| google/gemma-3-270m-it | 270M | No disponible en esta ficha | Version instruction-tuned oficial | Gemma license | Hugging Face (modelo oficial) |
| SmolLM2-135M / 360M (referencia de la misma categoria) | 135M / 360M | No disponible en esta ficha | LLM pequeno para dispositivos | Apache 2.0 (segun documentacion publica del proyecto) | Hugging Face |

La comparativa se limita a datos de parametros y licencia porque no hay benchmarks publicados para este checkpoint ni cifras de contexto verificadas en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo describe como artefacto de adaptacion para investigacion, no como asistente generalista ni para despliegue autonomo de alto riesgo.
- Riesgo de alucinacion: puede inventar hechos, fechas, citas o detalles tecnicos; no se ha evaluado su factualidad.
- Herencia de la base: puede arrastrar las limitaciones de google/gemma-3-270m, incluido un conocimiento del mundo limitado por el tamano.
- Estilo de razonamiento: puede sobreproducir texto con formato de razonamiento y ser sensible al formato del prompt.
- Deriva en generaciones largas: puede repetir o desviarse en secuencias extensas.
- Adaptacion desigual: la estrategia dispersa puede cambiar algunos comportamientos de forma no uniforme y dejar otros cercanos al modelo base.
- Idioma: ajuste fino centrado en ingles; no hay garantia de calidad en castellano u otros idiomas.
- Restricciones de licencia: hereda la Gemma license, con sus terminos de uso y obligaciones de atribucion; revisar antes de cualquier uso comercial.
- Sin evaluacion de seguridad: no se han publicado pruebas de sesgo, toxicidad, comportamiento de rechazo ni sensibilidad a inyeccion de prompts; se recomienda validacion humana y guardrails antes de cualquier uso publico.
- Usos fuera de alcance declarados: diagnostico medico, juicios legales, decisiones financieras, respuesta a emergencias, automatizacion ofensiva, seleccion de personal, vigilancia o infraestructura critica.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Dataset de ajuste fino: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
