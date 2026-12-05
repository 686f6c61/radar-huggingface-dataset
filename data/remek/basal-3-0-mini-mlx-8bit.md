# Remek/basal-3.0-mini-MLX-8bit

## Resumen

basal-3.0-mini-MLX-8bit es una cuantizacion en 8 bits del modelo basal-3.0-mini (4.500 millones de parametros aproximadamente), publicada por el desarrollador Remek para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo deriva del Instruct Bielik-4.5B-v3.0-Instruct de Speakleash, un modelo base de lenguaje polaco e ingles, y esta especializado en la toma de decisiones tipadas (typed decisions), clasificacion y calibracion de probabilidades, en lugar de en la generacion de texto libre convencional.

La caracteristica tecnica mas destacable es su lectura bidireccional del prompt: cada token puede atender al estado completo y a la pregunta hasta un maximo de 4.096 tokens de prompt, mientras que las secuencias mas largas se procesan de forma causal. Esta lectura bidireccional solo es compatible con el servidor propio basal-serve en modo MLX con el flag `--mlx-forward metal`; los ficheros GGUF y los motores llama.cpp y Ollama solo pueden leerlo de forma causal, con una perdida de rendimiento medida que el autor documenta en la model card del GGUF.

El modelo se publica bajo licencia Apache 2.0, soporta polaco e ingles, y esta pensado para tareas de decision con salida calibrada (probabilidades comparables entre opciones) mas que para conversacion abierta. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo para pipelines de clasificacion y decision con requisitos de calibracion, aunque su ecosistema de despliegue esta limitado al stack propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Bielik-4.5B-v3.0-Instruct, con lectura bidireccional del prompt (hasta 4.096 tokens) en modo MLX |
| Parametros totales | 4.757.260.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt en lectura bidireccional; prompts mas largos se procesan de forma causal |
| Tipos de cuantizacion | 8 bits (MLX); existen ficheros GGUF del modelo base en otros formatos |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits); repo de 5,2 GB |

## Arquitectura y entrenamiento

El modelo parte de speakleash/Bielik-4.5B-v3.0-Instruct, un transformer decoder de aproximadamente 4.750 millones de parametros orientado a polaco e ingles. Sobre esa base, el autor ha construido basal-3.0-mini, un modelo de decision tipada que emite probabilidades calibradas sobre opciones discretas en lugar de texto libre. La innovacion principal es el mecanismo de lectura bidireccional del prompt: en modo MLX, cada token de la entrada puede condicionar su representacion al estado completo y a la pregunta formulada, hasta un limite de 4.096 tokens; por encima de ese umbral la atencion pasa a ser causal.

Los detalles sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card si documenta el proceso de cuantizacion: los pesos en 8 bits se generan con su propio fichero de calibracion, y sobre 8.560 decisiones de test reservadas el modelo cuantizado alcanza un 99,6 % de acuerdo en la respuesta principal con el modelo en bf16 (mas del 99,9 % cuando el margen en bf16 es igual o superior a 0,2), con una mejora de 0,04 puntos porcentuales en exactitud. La version 3.0.3 del motor basal reproduce probabilidades identicas bit a bit a la build 3.0.2 (1bd1bba2) sobre ese mismo conjunto de test.

## Capacidades

- Toma de decisiones tipadas: selecciona entre opciones discretas predefinidas y devuelve probabilidades calibradas para cada una.
- Clasificacion de texto con salida probabilistica calibrada, apta para umbrales y comparaciones entre clases.
- Generacion de texto conversacional, heredada del modelo base Bielik Instruct.
- Soporte bilingue polaco e ingles.
- Lectura bidireccional del prompt en modo MLX (hasta 4.096 tokens), que mejora el condicionamiento sobre la pregunta completa.
- Integracion con el servidor basal-serve mediante API HTTP en el puerto configurado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Clasificacion de tickets de soporte en polaco e ingles: el modelo recibe el texto del ticket y devuelve la categoria con una probabilidad calibrada, lo que permite enrutar automaticamente solo los casos con confianza superior a un umbral y derivar el resto a revision humana.
- Moderacion de contenido con umbrales calibrados: al emitir probabilidades comparables entre clases, se pueden fijar cortes de sensibilidad y especificidad ajustados al riesgo del producto, en lugar de depender de una etiqueta unica.
- Triaje de documentacion legal o administrativa en polaco: la lectura bidireccional del prompt permite que la decision considere el documento completo (hasta 4.096 tokens) y la pregunta de clasificacion de forma conjunta.
- Enrutamiento de consultas en asistentes conversacionales: decidir entre respuestas predefinidas, escalado a humano o consulta a base de conocimiento segun la opcion con mayor probabilidad.
- Evaluacion de respuestas en pipelines de anotacion: usar las probabilidades calibradas para priorizar ejemplos dudosos en colas de revision humana.
- Despliegue local en Apple Silicon para prototipado: gracias a los pesos MLX de 8 bits (repo de 5,2 GB), el modelo puede ejecutarse en un Mac con memoria unificada suficiente sin depender de GPU dedicada, lo que facilita pruebas de integracion antes de pasar a produccion.
- Clasificacion de intenciones en chatbots de atencion al cliente bilingues polaco-ingles, con la ventaja de que la calibracion permite medir la incertidumbre antes de responder.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de acuerdo con el modelo en bf16 sobre el conjunto de test de 8.560 decisiones:

| Metrica | Resultado |
|---|---|
| Acuerdo en respuesta principal con bf16 | 99,6 % |
| Acuerdo con bf16 con margen >= 0,2 | > 99,9 % |
| Diferencia de exactitud frente a bf16 | + 0,04 puntos porcentuales |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 5,2 GB en 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, mas el margen para el contexto y el estado del servidor; en la practica, un Mac con 16 GB de memoria unificada o mas deberia ser suficiente.
- Hardware objetivo: Apple Silicon (MLX). El autor no documenta soporte para GPU NVIDIA o AMD en esta variante.
- GPU de consumo: si, en Mac con chip M-series; no se documenta su ejecucion en RTX 4090 u otras GPU de consumo por la dependencia de MLX.
- Despliegue: servidor basal-serve con `--mode mlx --mlx-forward metal` (obligatorio; sin el flag el servidor no arranca). Instalacion via `uv pip install "basal-engine[mlx] @ https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz"`. Los ficheros GGUF del modelo pueden ejecutarse en llama.cpp y Ollama, pero solo con lectura causal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| basal-3.0-mini-MLX-8bit | 4.757 M | 4.096 tokens en lectura bidireccional (MLX) | pl, en | Apache 2.0 | Especializado en decisiones tipadas y calibracion; solo MLX con basal-serve |
| speakleash/Bielik-4.5B-v3.0-Instruct | ~4.500 M | no disponible | pl, en | no disponible en la informacion | Modelo base instruct; generacion de texto general |
| basal-3.0-mini (bf16) | ~4.500 M | 4.096 tokens en lectura bidireccional | pl, en | no disponible en la informacion | Version sin cuantizar del mismo modelo; referencia de calidad |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La lectura bidireccional solo funciona con basal-serve en modo MLX con `--mlx-forward metal`; en llama.cpp y Ollama el modelo se lee de forma causal, con una perdida de rendimiento que el autor remite a la model card del GGUF.
- El modelo esta especializado en decisiones tipadas; no es un modelo generalista de generacion de texto y puede comportarse de forma limitada en tareas abiertas.
- Idiomas limitados a polaco e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion y de calibracion deficiente fuera de la distribucion de entrenamiento; la calibracion medida corresponde al conjunto de test del autor (8.560 decisiones) y puede no transferirse a otros dominios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Bielik puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de desplegar en produccion.
- Dependencia de un stack propio (basal-engine, basal-serve) con versiones concretas; la compatibilidad bit a bit solo esta garantizada para la build 3.0.2 y la version 3.0.3 del motor.
- Sin datos publicados de benchmarks estandar, latencia ni throughput, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-mini-MLX-8bit
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
- Version sin cuantizar: https://huggingface.co/Remek/basal-3.0-mini
- Repositorio del motor basal: https://github.com/rkinas/basal
- Release v3.0.3 del motor: https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
