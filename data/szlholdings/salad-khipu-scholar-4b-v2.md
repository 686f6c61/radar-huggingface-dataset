# SZLHOLDINGS/salad-khipu-scholar-4b-v2

## Resumen

Amawta scholar-4b-v2 (id de repositorio `SZLHOLDINGS/salad-khipu-scholar-4b-v2`) es un adaptador LoRA de tipo PEFT entrenado mediante SFT sobre el modelo base Qwen3-4B. Lo publica la organizacion SZLHOLDINGS dentro de su familia interna "Amawta, linea C", orientada a tareas de generacion de texto de perfil academico. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no el modelo completo.

El adaptador se publica como artefacto de entrenamiento en estado "TRAINED-UNEVALUATED": la propia model card declara de forma explicita que no existen recibos de evaluacion ni curvas de perdida verificadas en el repositorio, y aplica un criterio fail-closed por el que no se emite ninguna afirmacion de rendimiento. La model card indica ademas que la propuesta de nombre "Amawta" es solo nominal y que el proyecto Khipu permanece restringido y no promocionado mientras no se resuelva una condicion de abstencion.

Su relevancia practica es limitada por el momento: resulta util como ejemplo de adaptador LoRA de bajo coste para experimentar con ajuste fino sobre Qwen3-4B, pero no dispone de evidencia publicada de calidad, idiomas cubiertos ni rendimiento en benchmarks, por lo que no deberia emplearse en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B |
| Parametros totales | No disponible (adaptador; el modelo base tiene 4B segun el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (libreria `peft`, pipeline `text-generation`) asociado al modelo base Qwen3-4B mediante la etiqueta `base_model:adapter:Qwen/Qwen3-4B`. El entrenamiento se realizo con `trl` y `transformers` mediante ajuste supervisado (SFT) sobre el dataset `SZLHOLDINGS/khipu-scholar-eval-v1`, segun los metadatos de la model card.

No se publican hiperparametros del adaptador (rango, modulo objetivo, tasa de aprendizaje), numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO. La propia card senala que no existe ningun recibo de entrenamiento con perdida registrada en el repositorio y que la afirmacion "TRAINED" queda marcada como UNKNOWN en su auditoria interna de 2026-11-26. Tampoco se documentan innovaciones tecnicas adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional (etiquetas `text-generation` y `conversational` en los metadatos).
- Ajuste fino de tipo SFT orientado a un dominio academico ("scholar"), segun la denominacion del autor.
- Hereda las capacidades del modelo base Qwen3-4B, pero no se documenta cuales se conservan tras el ajuste.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Experimentacion con LoRA en local: cargar el adaptador sobre Qwen3-4B mediante `peft` y `transformers` para reproducir el ajuste y evaluar su efecto frente al modelo base en tareas academicas.
- Base para ajuste iterativo propio: usar el adaptador como punto de partida (v2) para continuar el SFT con datos propios, dado su reducido tamano de 0,3 GB.
- Evaluacion comparativa de adaptadores: servir como referencia en estudios internos sobre coste y calidad de SFT de bajo rango sobre modelos de 4B.
- Prototipado de asistentes academicos: pruebas de concepto de respuesta a preguntas de dominio educativo, siempre con evaluacion manual previa por la ausencia de benchmarks.
- Investigacion sobre trazabilidad de artefactos: el repositorio incluye manifiestos y firmas (holo-manifest, receipt-chain) utiles como ejemplo de auditoria de publicaciones en el Hub.
- Formacion y docencia: caso practico de publicacion de un adaptador PEFT con licencia Apache-2.0 y model card estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "None found" en su seccion de resultados medidos y aplica un criterio fail-closed sin emitir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen3-4B (aproximadamente 8-9 GB en fp16 y 2,5-3,5 GB en cuantizacion de 4 bits, estimacion orientativa no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion del repositorio.
- Encaje en GPU de consumo: no documentado; el adaptador (0,3 GB) se suma a los pesos del modelo base.
- Opciones de despliegue: carga mediante `peft` y `transformers`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amawta scholar-4b-v2 (este) | Adaptador sobre Qwen3-4B | No disponible | Sin benchmarks publicados | Apache-2.0 | Hub (96 descargas) |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | Modelo de referencia del adaptador | No disponible en esta ficha | Hub |
| Otros adaptadores LoRA sobre Qwen3 | No disponible | No disponible | No disponible | Variable | Hub |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, recibos de perdida ni validacion publicada; el estado declarado es "TRAINED-UNEVALUATED".
- La auditoria interna de la propia card marca que no existe recibo de entrenamiento verificable, por lo que incluso la finalizacion del entrenamiento queda como UNKNOWN.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste SFT sin datos de RLHF documentados, no hay garantias adicionales de fidelidad.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue ni el comportamiento en castellano.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial depende tambien de los terminos del modelo base Qwen3-4B, no incluidos en esta informacion.
- El proyecto Khipu permanece restringido y no promocionado segun la model card; el nombre "Amawta" es solo una propuesta nominal.
- No apto para produccion sin evaluacion independiente previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Manifiesto holo (receipt): https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2/blob/48068ccd619688c90c569f40ef7e00d8e8676e05/holo/holo-manifest-v1-1.json
- Dataset citado: SZLHOLDINGS/khipu-scholar-eval-v1 (ruta en el Hub no verificada en la informacion disponible)
