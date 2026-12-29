# Omoshiroihs2/phurd1

## Resumen

`Omoshiroihs2/phurd1` es un adaptador LoRA de tipo DreamBooth para generacion de imagen texto-a-imagen sobre el modelo base Krea 2 RAW (`krea/Krea-2-Raw`). Lo publica el usuario Omoshiroihs2 en Hugging Face y su proposito es introducir un concepto visual concreto, invocado mediante el token de activacion `phurd1, a woman`, en las generaciones del modelo Krea 2.

El adaptador esta pensado para usarse junto a la familia Krea 2: se entrena sobre Krea 2 RAW y las muestras de la model card se generan sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`. El repositorio ocupa 1.0 GB y se distribuye con licencia Apache 2.0.

Su relevancia practica es limitada pero clara: demuestra el flujo estandar de personalizacion de un modelo de difusion moderno con LoRA ligeros, sin necesidad de reentrenar el modelo completo. No incluye datos de rendimiento, idiomas ni informacion de entrenamiento detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (el repo ocupa 1.0 GB, reparto entre LoRA y ficheros auxiliares no detallado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con la libreria diffusers (no se detalla formato de fichero) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de tipo DreamBooth entrenado sobre `krea/Krea-2-Raw` para inyectar un concepto visual unico identificado por el token `phurd1, a woman`. La model card no detalla el rango del LoRA, las capas objetivo, el numero de imagenes de entrenamiento, la tasa de aprendizaje ni el numero de pasos. Tampoco se especifica si el entrenamiento uso tecnicas adicionales como regularizacion por clase o aumento de datos.

El flujo de uso previsto es cargar el pipeline `Krea2Pipeline` con los pesos de `krea/Krea-2-Turbo` en `bfloat16`, aplicar el adaptador con `load_lora_weights` y generar con 8 pasos y `guidance_scale=0.0`. Las tres muestras publicadas corresponden a una mujer en interiores sobre una mesa de madera, en exterior sobre hierba y en primer plano con fondo liso, lo que sugiere un dataset centrado en un unico sujeto y escenas sencillas. No hay informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, que no aplican en este tipo de adaptador.

## Capacidades

- Generacion de imagen texto-a-imagen condicionada por el token `phurd1, a woman`.
- Personalizacion de un concepto visual concreto (un sujeto de tipo "mujer") sobre el modelo base Krea 2.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Generacion rapida con Krea 2 Turbo: 8 pasos de inferencia y `guidance_scale=0.0` en los ejemplos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.
- No se documenta soporte multilingue en los prompts.

## Casos de uso

- Prototipado de personajes consistentes: usar el token `phurd1, a woman` para generar variaciones de un mismo sujeto en distintas escenas (interior, exterior, primer plano) sin reentrenar el modelo base.
- Pruebas de concepto de personalizacion con LoRA: validar el flujo completo de DreamBooth + diffusers sobre Krea 2 antes de entrenar adaptadores propios con datasets mayores.
- Generacion de material visual para maquetas: producir imagenes de un personaje concreto para presentaciones, wireframes o fichas de producto en fase temprana.
- Experimentos academicos sobre adaptadores de bajo rango: usar el repositorio como ejemplo reproducible de LoRA de 1.0 GB sobre un modelo de difusion.
- Evaluacion comparativa de Krea 2 RAW frente a Krea 2 Turbo: el adaptador esta entrenado sobre RAW y se muestra sobre Turbo, lo que permite medir perdida de fidelidad al cambiar de variante.
- Generacion de fondos y escenas simples con un sujeto fijo: los ejemplos de la model card (mesa de madera, hierba, fondo liso) encajan con casos de uso de baja complejidad compositiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1.0 GB en disco; la VRAM necesaria depende sobre todo del modelo base Krea 2, que no se detalla en la informacion disponible.
- La model card usa `torch.bfloat16` sobre CUDA y 8 pasos de inferencia con Krea 2 Turbo, configuracion compatible con GPU de consumo de gama alta si el modelo base cabe en memoria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si cabe en GPU de consumo.
- Opciones de despliegue documentadas: libreria `diffusers` con `Krea2Pipeline` y `load_lora_weights`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros runtimes, que en cualquier caso no aplican a modelos de difusion.
- No se publican latencias ni throughput estimados mas alla de los 8 pasos indicados para Krea 2 Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Tamano del repo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Omoshiroihs2/phurd1 | LoRA DreamBooth | krea/Krea-2-Raw | 1.0 GB | Apache 2.0 | no disponible |
| krea/Krea-2-Raw | Modelo base de difusion | no aplica | no disponible | no disponible | no disponible |
| krea/Krea-2-Turbo | Variante acelerada | Krea 2 | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros LoRA de la misma categoria; los modelos comparables serian adaptadores DreamBooth sobre Krea 2 u otros modelos de difusion texto-a-imagen, pero no se aportan datos de parametros, contexto, rendimiento ni disponibilidad de esos adaptadores.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del adaptador ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion y de deriva estilistica inherente a los LoRA de bajo rango: el token `phurd1, a woman` puede perder fidelidad fuera de las condiciones de los ejemplos (escenas simples, iluminacion controlada).
- El adaptador esta entrenado sobre Krea 2 RAW pero las muestras se generan sobre Krea 2 Turbo; el comportamiento sobre RAW no esta documentado.
- No se especifican idiomas soportados; los ejemplos de prompt estan en ingles.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `krea/Krea-2-Raw`, que no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y se creo el 2026-12-29: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documenta el rango del LoRA, las capas entrenadas ni hiperparametros, lo que dificulta reproducir el entrenamiento o ajustar la intensidad del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omoshiroihs2/phurd1
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
