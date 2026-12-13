# Thesahibera/zorbi-4b

## Resumen

Zorbi-4b es un ajuste fino (finetune) del modelo Qwen3.5-4B, publicado por el usuario Thesahibera en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text y generacion de texto, derivado del checkpoint base de Unsloth (unsloth/Qwen3.5-4B), que a su vez es una version optimizada del Qwen3.5-4B original. El modelo cuenta con 4.659.865.088 parametros totales y un tamano de repositorio de 9,3 GB en formato safetensors.

La relevancia de este modelo es limitada: se publico en diciembre de 2026, no acumula descargas ni likes, y la model card no aporta informacion sobre el dataset de ajuste, los hiperparametros, los objetivos de entrenamiento ni los resultados obtenidos. Es, por tanto, un experimento de ajuste fino comunitario cuyo comportamiento real solo puede evaluarse mediante pruebas directas.

El modelo hereda la arquitectura y capacidades del Qwen3.5-4B subyacente, pero el ajuste fino puede haber alterado su distribucion de salida. La licencia Apache 2.0 permite uso comercial, aunque la ausencia de documentacion sobre el proceso de entrenamiento introduce incertidumbre sobre su calidad y seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de unsloth/Qwen3.5-4B, un checkpoint de la familia Qwen3.5 con capacidad multimodal (procesa imagen y texto como entrada y genera texto). La model card indica que el ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un entrenamiento de tipo SFT o preferencias con tecnicas de memoria eficiente. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

No hay informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de las que pueda incorporar el modelo base Qwen3.5-4B, que no se detallan en la informacion proporcionada. El tag "qwen3_5" y la pipeline image-text-to-text confirman la naturaleza multimodal, pero no se documentan los detalles del adaptador de vision ni del entrenamiento conjunto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Compatibilidad con text-generation-inference y transformers.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas en la informacion disponible; dependen del modelo base y del posible deterioro por el ajuste fino.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o vision especial: no documentado.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede emplearse para experimentar con dialogos multi-turno en entornos de desarrollo, dado su tamano contenido y su licencia permisiva.
- Experimentacion academica con ajuste fino: sirve como ejemplo de pipeline Unsloth + TRL para investigadores que quieran reproducir el flujo de entrenamiento.
- Descripcion de imagenes en ingles: al heredar la pipeline image-text-to-text, puede probarse para generar texto a partir de imagenes en tareas de prototipo.
- Base para nuevos ajustes finos: al estar en safetensors y con licencia Apache 2.0, puede reutilizarse como punto de partida para especializaciones posteriores.
- Evaluacion comparativa de finetunes comunitarios: util para estudiar como un ajuste fino sin documentacion afecta al rendimiento respecto al modelo base.
- Despliegue en entornos de bajo requisito: con 4,6 mil millones de parametros, puede ejecutarse en GPU de consumo para pruebas, aunque la calidad real no esta validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 12-16 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 5-6 GB; en 4 bits: alrededor de 3-4 GB (estimaciones orientativas, no verificadas para este checkpoint).
- GPU recomendadas: RTX 3090, RTX 4090, A100 40 GB, H100 para despliegues de mayor throughput; GPU de 8 GB solo con cuantizacion agresiva.
- Cabe en GPU de consumo: si, con cuantizacion, en tarjetas de 8-12 GB o superiores.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zorbi-4b (este modelo) | 4,66 B | no disponible | si (image-text-to-text) | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-4B (base) | ~4 B | no disponible | si | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B original | ~4 B | no disponible | si | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de ajuste fino, hiperparametros y objetivos, lo que impide evaluar sesgos introducidos.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no haber benchmarks publicados.
- Soporte limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ajustado.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de su calidad.
- El ajuste fino puede haber degradado capacidades del modelo base (tool calling, razonamiento, vision); conviene comparar contra el checkpoint original antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thesahibera/zorbi-4b
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
