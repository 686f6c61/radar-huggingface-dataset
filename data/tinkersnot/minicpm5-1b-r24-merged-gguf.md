# tinkersnot/minicpm5-1b-r24-merged-GGUF

## Resumen

`tinkersnot/minicpm5-1b-r24-merged-GGUF` es una adaptacion mediante LoRA (fusionada en los pesos base) de `openbmb/MiniCPM5-1B`, convertida a formato GGUF para su uso con llama.cpp. El ajuste fino se ha orientado a una tarea muy concreta: predecir el siguiente turno del usuario dentro de un espacio de trabajo de terminal ("turn-prediction model", ronda de entrenamiento r24). No es un modelo generalista, sino un derivado especializado con un unico archivo cuantizado en Q4_K_M.

El modelo base cuenta con 1.080.632.832 parametros (aproximadamente 1,08 mil millones) y licencia Apache 2.0. El repositorio ocupa 0,7 GB e incluye unicamente la cuantizacion Q4_K_M, generada con `convert_hf_to_gguf.py` y `llama-quantize` de la release b13537 de llama.cpp. El autor advierte explicitamente de que el archivo no ha sido evaluado y que una cuantizacion de 4 bits de un modelo hermano perdio rendimiento frente a sus puntuaciones registradas, por lo que debe considerarse no verificado hasta que se publique una evaluacion.

Su relevancia es limitada fuera de su nicho: sirve como ejemplo de flujo de trabajo completo (fine-tune LoRA, fusion, conversion a GGUF, cuantizacion) sobre un modelo pequeno, y como pieza para prototipos de prediccion de turnos en entornos de terminal con presupuesto de computo minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.080.632.832 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en uso recomendado (el archivo permite mas; el autor indica arrancar el servidor con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); F16 es la salida sin cuantizar del conversor, no incluida en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de `openbmb/MiniCPM5-1B` fusionado en los pesos base. La arquitectura subyacente es la del modelo base MiniCPM5-1B (transformer de ~1,08 B de parametros); la model card no detalla numero de capas, dimensiones de atencion, tipo de atencion ni regimen de entrenamiento del modelo original. Tampoco se especifican el numero de tokens de entrenamiento del LoRA, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica del repositorio no esta en la arquitectura sino en el pipeline de publicacion: conversion con `convert_hf_to_gguf.py` de llama.cpp b13537 seguida de `llama-quantize` con el tipo indicado en el nombre del archivo, y generacion de un `gguf-meta-<type>.json` junto a cada GGUF con los metadatos leidos de vuelta. La tarea de ajuste es prediccion del siguiente turno del usuario en un espacio de trabajo de terminal, lo que sugiere un dataset de trazas de terminal y comandos.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Prediccion del siguiente turno del usuario en un espacio de trabajo de terminal, que es la tarea objetivo del fine-tune.
- Soporte de etiquetas de herramienta: los tokens especiales `<function` y `<param` (y sus cierres) estan definidos como tokens especiales en el GGUF, lo que habilita un formato de llamada a funciones.
- Gestion de BOS: el GGUF declara `add_bos_token: true` con BOS id 0, de modo que llama.cpp inserta `<s>` automaticamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, matematicas, vision o audio: no disponibles; no hay evidencia de que el modelo base o el fine-tune las soporten en esta ficha.

## Casos de uso

- Prediccion de comandos en terminal: el modelo se usa para anticipar el siguiente turno del usuario a partir del historial de la sesion, aprovechando que el fine-tune se ha entrenado especificamente sobre trazas de terminal.
- Autocompletado de sesiones interactivas: integrado en un cliente de terminal, sugiere la siguiente linea o comando antes de que el usuario la escriba, con una ventana de 4096 tokens suficiente para el historial reciente.
- Asistente de shell con tool calling: gracias a los tokens especiales `<function` y `<param`, puede emitir llamadas a funciones estructuradas para ejecutar comandos o consultar herramientas desde un agente.
- Prototipado de agentes de bajo coste: con 1,08 B de parametros y un unico archivo Q4_K_M de ~688 MB, cabe en cualquier portatil y permite iterar sobre disenos de agente sin GPU dedicada.
- Enrutado de intenciones en pipelines de automatizacion: clasificar o predecir el siguiente paso del usuario en flujos de trabajo de consola antes de despachar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: al ser un caso documentado de Q4_K_M sin evaluar, sirve como banco de pruebas para medir la perdida de calidad de la cuantizacion de 4 bits frente a F16 en tareas de prediccion de turnos.
- Servidor local con llama.cpp: despliegue mediante `llama-server` con `-c 4096` para exponer una API compatible con endpoints en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el archivo Q4_K_M "has not been evaluated" y que una cuantizacion de 4 bits de un modelo hermano (el ejecutor de shell en `qwen3.5-0.8b-shell-s3cpt-GGUF`) perdio claramente frente a sus puntuaciones registradas, por lo que recomienda tratar este archivo como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para el archivo Q4_K_M de 688.069.760 bytes, mas la cache KV para 4096 tokens (del orden de unos cientos de MB adicionales, dependiendo de la configuracion de llama.cpp).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier RTX (incluso series 20/30 de gama baja), GTX o iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones.
- Notas de despliegue: arrancar con `-c 4096`; no escribir `<s>` literal en el prompt si `add_bos_token` esta activo (o usar `--override-kv tokenizer.ggml.add_bos_token=bool:false`); usar `--special` en `llama-server` para que `/completion` no oculte los tokens especiales de herramienta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinkersnot/minicpm5-1b-r24-merged-GGUF | 1,08 B | 4096 (recomendado) | No evaluado | Apache 2.0 | GGUF Q4_K_M en Hub |
| openbmb/MiniCPM5-1B (base) | 1,08 B | No disponible en esta ficha | No disponible | Apache 2.0 | Hub (formato original) |
| qwen3.5-0.8b-shell-s3cpt-GGUF (modelo hermano citado) | ~0,8 B | No disponible | El autor indica que su Q4 perdio frente a las puntuaciones registradas | No disponible | GGUF en Hub |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no hay datos suficientes para comparar con alternativas de la misma categoria fuera de ese conjunto.

## Limitaciones y advertencias

- Calidad no verificada: el unico archivo publicado (Q4_K_M) no ha sido evaluado y el autor advierte de perdida de rendimiento observada en la cuantizacion de 4 bits de un modelo hermano.
- Especializacion estrecha: el fine-tune esta orientado a prediccion de turnos en terminal; su comportamiento fuera de ese dominio no esta caracterizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de ~1 B de parametros, la generacion abierta fuera de su tarea es poco fiable.
- Limitaciones de contexto e idioma: contexto recomendado de 4096 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado conviene conservar los avisos de licencia del modelo base.
- Caveats de produccion: gestionar correctamente el BOS para evitar duplicar el token de inicio; recordar que `llama-server` oculta los tokens especiales de herramienta salvo con `--special`; no existe version F16 en el repositorio para comparar.
- Repositorio de muy baja adopcion (97 descargas, 0 likes), sin mantenimiento ni evaluacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tinkersnot/minicpm5-1b-r24-merged-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo hermano citado: repositorio `qwen3.5-0.8b-shell-s3cpt-GGUF` (referenciado en la model card; URL no disponible en la informacion proporcionada)
- llama.cpp (release b13537 mencionada para la conversion): https://github.com/ggml-org/llama.cpp
