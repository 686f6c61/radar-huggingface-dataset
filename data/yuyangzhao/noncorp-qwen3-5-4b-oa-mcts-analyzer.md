# YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer

## Resumen

NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer es un ajuste fino (SFT) del modelo Qwen/Qwen3.5-4B desarrollado por el usuario de Hugging Face YuyangZhao. Forma parte de una reproducción del sistema NonCorp, que implementa una busqueda en arbol de Monte Carlo consciente del oponente (OA-MCTS) para negociaciones simuladas con compradores. El modelo actua como "analizador": tras cada respuesta del vendedor, lee el historial de la negociacion y estima el coste y la persona del vendedor, datos que guian la simulacion del vendedor dentro del arbol de busqueda.

El checkpoint se obtiene mediante tres epocas de LoRA de rango 32 sobre el modelo base, con las actualizaciones fusionadas en los pesos finales. El pipeline declarado en el Hub es image-text-to-text, aunque la model card describe un uso exclusivamente textual durante la evaluacion. Con 4.659.865.088 parametros (~4,66 mil millones) y licencia Apache 2.0, es un modelo de investigacion orientado a un dominio muy especifico: la negociacion automatica.

Su relevancia radica en que muestra una receta completa y reproducible para un componente concreto de un bucle OA-MCTS (el analizador), separado del Actor y del controlador de busqueda. No esta disenado como asistente general: es un modulo de percepcion/evaluacion dentro de un sistema mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun el dato del modelo base Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos completos en safetensors, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base; no se detallan) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards), repo de 9,3 GB |

Otros datos del Hub: pipeline `image-text-to-text`, libreria `transformers`, creado y actualizado el 2026-12-25, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), sobre el que se aplica un ajuste fino supervisado. El entrenamiento uso LoRA de rango 32 con alpha 64, tres epocas, 3.501 pasos de optimizador, learning rate 0,0001 y tamano de lote 8. Tras el entrenamiento, las actualizaciones LoRA se fusionaron en los pesos base y se guardo el modelo completo de inferencia en dos shards de Safetensors, junto con el tokenizer, la configuracion y la licencia originales.

Los datos de entrenamiento proceden de negociaciones simuladas con atributos conocidos del vendedor. La model card no especifica el volumen de tokens, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO; indica unicamente SFT. La innovacion tecnica no es un mecanismo interno del modelo, sino su integracion en el controlador OA-MCTS: el analizador proporciona estimaciones de coste y persona del vendedor que alimentan la simulacion del arbol. En evaluacion se usaron entradas solo de texto, se desactivo el razonamiento extendido (etiquetas think del modelo base) y se ejecutaron cinco simulaciones de busqueda por decision del comprador. El estado del controlador de busqueda y del optimizador se almacena fuera de este checkpoint.

## Capacidades

- Analisis de historiales de negociacion: estima el coste y la persona del vendedor a partir del dialogo acumulado.
- Generacion de texto conversacional en el formato de salida esperado por el bucle OA-MCTS.
- Integracion en pipelines de busqueda en arbol: sirve como modulo de evaluacion/percepcion para el Actor y el modelo base congelado.
- Compatibilidad con la API de transformers mediante `AutoModelForImageTextToText` y `AutoTokenizer`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se han documentado capacidades de tool calling, function calling, agentes generales, matematicas o codigo mas alla de lo que herede del modelo base, ni en el README se menciona vision pese al pipeline declarado.
- Evaluacion documentada solo con texto y sin razonamiento extendido.

## Casos de uso

- Simulacion de negociacion comprador-vendedor en investigacion: el modelo se ejecuta tras cada respuesta del vendedor para actualizar las estimaciones de coste y persona que usa el arbol de busqueda. Es su proposito declarado y el unico documentado.
- Reproduccion de experimentos OA-MCTS: acompaña al checkpoint Actor (NonCorp-Qwen3.5-4B-OA-MCTS-Actor) y a Qwen3.5-4B congelado para reconstruir el sistema completo.
- Investigacion en negociacion automatica: permite estudiar como varian las estimaciones de preferencia y coste del oponente a lo largo de un dialogo multiturno.
- Generacion de datos sinteticos de negociacion: al estimar atributos latentes del vendedor, puede etiquetar o filtrar transcripciones simuladas para construir datasets de entrenamiento.
- Estudio de tecnicas de percepcion del oponente: util como componente aislado para evaluar errores de estimacion en escenarios controlados con atributos del vendedor conocidos.
- Prototipado de agentes de negociacion academicos: integrable via transformers en un script de investigacion con controlador de busqueda propio, siempre que se disponga de GPU para un modelo de ~4,7 mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 4.659.865.088 parametros. En bfloat16/fp16 ocupa aproximadamente 9,3 GB solo en pesos, en linea con el tamano del repositorio; en cuantizacion de 8 bits seria de unos 4,7 GB y en 4 bits unos 2,3-2,6 GB, aunque no hay versiones cuantizadas publicadas.
- Para inferencia sin cuantizar se recomienda una GPU con 16-24 GB de VRAM (RTX 4090, RTX 3090, A10G, L40S). En consumer GPUs de 12 GB requeriria cuantizacion no oficial o descarga parcial, no documentada.
- En GPU de datacenter como A100 40/80 GB o H100 cabe con holgura y permite mayor tamano de lote.
- Como el sistema de evaluacion realizo cinco simulaciones de busqueda por decision, el coste por turno es varias veces el de una generacion unica, lo que penaliza el throughput efectivo.
- Carga documentada con `AutoModelForImageTextToText.from_pretrained(..., dtype="auto", device_map="auto")` en transformers con soporte de Qwen3.5, y descarga con `hf download`.
- No se han publicado datos de latencia ni de throughput. No hay formatos GGUF para llama.cpp ni pesos listos para Ollama; vLLM, TGI u otros motores no estan verificados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Origen | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer | YuyangZhao | 4,66 B | no disponible | apache-2.0 | Analizador para OA-MCTS en negociacion | Hugging Face, transformers |
| Qwen/Qwen3.5-4B (base) | Qwen | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo generalista base | Hugging Face |
| NonCorp-Qwen3.5-4B-OA-MCTS-Actor | YuyangZhao | no disponible en la informacion | no disponible | no disponible en la informacion | Actor de negociacion del mismo sistema | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El modelo fue entrenado para investigacion en negociacion simulada; la propia model card advierte de que sus predicciones sobre preferencias y costes del vendedor pueden ser incorrectas.
- No esta destinado a uso general, a agentes fuera del dominio de negociacion ni a decisiones reales de compraventa.
- El repositorio no incluye el controlador de busqueda ni el estado del optimizador; sin ellos el modelo no reproduce el sistema OA-MCTS completo.
- La evaluacion se limito a entradas de texto con razonamiento extendido desactivado; no hay garantias de comportamiento con otros modos o con entradas multimodales, pese al pipeline `image-text-to-text`.
- No hay versiones cuantizadas oficiales ni datos de contexto maximo, idiomas o sesgos.
- Riesgo de alucinacion heredado del modelo base al estimar atributos no observables del oponente.
- Licencia Apache 2.0 con la inclusión del archivo LICENSE original, pero sin documentacion sobre restricciones adicionales para produccion.
- Con 0 descargas y 0 likes y fecha de creacion muy reciente, no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Checkpoint Actor del sistema: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Actor
- Perfil del autor: https://huggingface.co/YuyangZhao
