# RockTheBoat/DataDecide-300M-OPRD-D54-B-50

## Resumen

DataDecide-300M-OPRD-D54-B-50 es un checkpoint experimental de destilacion de conocimiento derivado de allenai/DataDecide-dolma1_7-300M, un modelo de lenguaje de aproximadamente 300 millones de parametros perteneciente al proyecto DataDecide de AI2. El checkpoint lo publica el usuario RockTheBoat en el Hub de Hugging Face, con fecha de creacion y actualizacion del 31 de diciembre de 2026, y esta etiquetado como experimental, de tipo knowledge-distillation y oprd (on-policy representation distillation).

El modelo parte del paso 42500 (semilla por defecto) de la run base y aplica una fase de destilacion denominada link06_b durante 50 pasos (D54-B-50) contra un profesor que es el paso 45787 de la misma semilla. La loss de validacion (held-out Dolma NLL) baja de 2.3606719 en el modelo de partida a 2.3601422 en el checkpoint final, una mejora marginal pero medible (delta aproximado de 5,3e-4 nats). Los pesos se han convertido a la arquitectura Llama para facilitar su carga en herramientas estandar.

Es relevante para desarrolladores e investigadores de IA open source no por su rendimiento en produccion, sino como ejemplo reproducible de destilacion sobre un backbone pequeno (300M) dentro del ecosistema DataDecide, con codigo de entrenamiento publico y tarea orientada a medir efectos de la receta de destilacion sobre la perdida de modelado del lenguaje. No hay datos de pipeline, licencia, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (conversion a formato Llama declarada; detalles de capas no disponibles) |
| Parametros totales | 371.491.840 segun metadatos del Hub (etiquetado como "300M" por nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se confirma safetensors en pesos completos de 0.7 GB) |
| Idiomas soportados | no disponible (base allenai/DataDecide-dolma1_7-300M; Dolma cubre contenido multilingue de forma parcial) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0.7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder-only compatible con la arquitectura Llama, segun indican los tags y la model card ("Weights converted to the Llama architecture"). Parte de allenai/DataDecide-dolma1_7-300M, un modelo base de aproximadamente 300 millones de parametros del estudio DataDecide de AI2, entrenado sobre datos Dolma 1.7. El checkpoint concreto corresponde al paso 42500 con semilla por defecto.

El entrenamiento anadido es una fase de destilacion de conocimiento denominada link06_b, ejecutada desde ese paso 42500 contra un profesor que es el paso 45787 de la misma semilla, durante 50 pasos (de ahi D54-B-50), con batch 64 y learning rate maximo de 2e-05. El autor reporta una NLL sostenida en Dolma de 2.3601422 frente a 2.3606719 del modelo inicial. El codigo de entrenamiento se referencia en un fork de OPRD-Link (olmicro) en GitHub. No se informa del numero de tokens consumidos en la fase de destilacion, ni de composicion del dataset, ni de si hubo RLHF o DPO.

## Capacidades

- Modelado de lenguaje autoregresivo en un backbone pequeno de ~300M-371M parametros.
- Capacidad de destilacion verificada: mejora medible de NLL (2.3601422 frente a 2.3606719) sobre Dolma tras 50 pasos con un profesor del proyecto DataDecide.
- Compatibilidad de pesos con tooling Llama (al haberse convertido al formato de esa arquitectura).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking.
- Capacidad multilingue no disponible (depende del backbone Dolma; no verificada en la model card).
- No se documenta contexto extendido, decodificacion especulativa ni tecnicas especiales de inferencia.

## Casos de uso

- Investigacion sobre destilacion de conocimiento en modelos pequenos: replicar la receta link06_b con 50 pasos, batch 64 y LR 2e-05 sobre el paso 42500 y comprobar la delta de NLL reportada; es adecuado porque el codigo de entrenamiento esta publico y el baseline se conoce.
- Estudio de metodologias de evaluacion del proyecto DataDecide: usar este checkpoint como punto intermedio de una sweep de recetas (D54, B, 50) y comparar curvas de loss frente a los pasos 42500 y 45787 de la familia.
- Prototipado en CPU/edge con pesos en safetensors: al ocupar ~0.7 GB el repo, es viable cargarlo en memoria para experimentos de modelado de lenguaje o pruebas de conversion a GGUF, aunque no se documentan cuantizaciones disponibles.
- Docencia y formacion sobre distillation pipelines: el modelo sirve como caso de estudio pequeno y trazable, dado que incluye baseline, profesor y resultado de NLL.
- Pruebas de compatibilidad de conversiones a arquitectura Llama: validar que los pesos convertidos cargan correctamente en librerias tipo transformers y que la perplexidad coincide con la NLL reportada sobre Dolma.
- Baseline para ablaciones de recetas de destilacion on-policy (OPRD): al estar etiquetado como oprd y knowledge-distillation, permite medir el efecto de variaciones de hiperparametros frente a este checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrico reportado es la NLL sostenida en Dolma:

| Metrica | Modelo inicial (paso 42500) | Checkpoint final (D54-B-50) | Delta |
|---|---|---|---|
| Dolma held-out NLL | 2.3606719 | 2.3601422 | -0.0005297 |

## Requisitos de hardware

- VRAM estimada: ~0.7 GB para pesos en precision original (safetensors fp16/bf16 con 371.491.840 parametros); margen adicional para activaciones y cache KV, no especificado.
- GPU recomendadas: no hay recomendacion oficial; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia en precision nativa; en servidor, A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU con >=2 GB de VRAM (no verificado en model card).
- Opciones de despliegue: no disponibles en la documentacion; por arquitectura Llama y formato safetensors, es compatible con transformers y previsiblemente con runtimes que soporten Llama (vLLM, llama.cpp, Ollama, TGI requieren conversion o verificacion previa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D54-B-50 | 371.491.840 | no disponible | no disponible | Experimental, 0 descargas, 0 likes | Destilacion 50 pasos sobre DataDecide 300M |
| allenai/DataDecide-dolma1_7-300M | ~300M (no disponible exacto) | no disponible | no disponible | Base publicado por AI2 | Padre directo; baseline de la destilacion |
| Profesor: paso 45787-seed-default de la misma familia DataDecide | no disponible | no disponible | no disponible | Referencia interna de la run | Usado como teacher en link06_b |

No se dispone de datos de rendimiento de benchmarks de ninguno de los modelos para una comparacion cuantitativa; la comparativa se limita a origen, tamano y estado de publicacion.

## Limitaciones y advertencias

- Modelo experimental: etiquetado como experimental y destinado a investigacion sobre recetas de destilacion, no a produccion.
- Mejora marginal: la NLL baja solo 5,3e-4 nats; no hay evidencia en la informacion disponible de mejoras en tareas downstream.
- Metricas limitadas: no hay benchmarks (MMLU, HumanEval, GSM8K u otros) publicados; solo NLL en Dolma.
- Licencia no disponible: no debe asumirse uso comercial permitido hasta confirmar la licencia del checkpoint y del base allenai/DataDecide-dolma1_7-300M.
- Contexto e idiomas no disponibles: se desconoce la ventana efectiva y el rendimiento multilingue; no asumir capacidades no verificadas.
- Riesgo de alucinacion: plausible en un modelo de 300M sin alineamiento reportado (no hay datos de RLHF/DPO en la model card).
- Procedencia: autor individual (RockTheBoat) con 0 descargas y 0 likes al momento de los datos; el codigo de entrenamiento esta en un fork (adamo1139/OPRD-Link, rama o commit dca9246) y no en un repositorio oficial.
- Sin pipeline declarado ni documentacion de inferencia: la carga y el uso previsto no estan especificados en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D54-B-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link, rama/commit dca9246, directorio olmicro): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
