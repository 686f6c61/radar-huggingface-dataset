# YTan2000/NemoChonk-Nano-95B-A7B-TQ

## Resumen

NemoChonk-Nano-95B-A7B-TQ es una versión cuantizada y comprimida del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario YTan2000 en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 95.192.439.439 parámetros totales, de los cuales 7B están activos por token segun el nombre del checkpoint (95B-A7B), disenado para tareas de generacion de texto conversacional. La publicacion esta orientada a permitir la ejecucion de un MoE de 95B en una unica GPU NVIDIA de consumo mediante el runtime tqLLM.

El artefacto principal es un unico fichero GGUF de 38,0 GB (35,4 GiB) con el peso del modelo en tipos tensoriales propietarios "TurboQuant", mas un segundo fichero opcional de 1,87 GB con la capa de MTP (Multi-Token Prediction) para decodificacion especulativa. Es relevante ahora porque reduce los requisitos de memoria de un modelo de 95B lo suficiente para caber en memoria unificada de una RTX 3090 con presupuesto de VRAM de 8-10 GB y descarga en RAM del sistema, algo inviable en versiones sin comprimir.

Es importante advertir que el formato no es compatible con llama.cpp, Ollama ni LM Studio: requiere tqLLM 3.6.0 o superior en Linux con GPU NVIDIA. La licencia es la Mistral 5 Ecosystem Open-Weight License, que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (segun la nomenclatura A7B del checkpoint; detalle exacto no disponible) |
| Longitud de contexto | 32.768 tokens (configuracion usada en las pruebas del autor; contexto maximo nativo no disponible) |
| Tipos de cuantizacion | TurboQuant (formato propietario de tqLLM); variante MXFP4 para la capa MTP opcional |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | GGUF (un fichero principal Compact de 38,0 GB y un fichero MTP opcional de 1,87 GB) |
| Tamano del repositorio | 39,9 GB |
| Runtime requerido | tqLLM 3.6.0 o superior, Linux, GPU NVIDIA |
| Interfaz de servicio | API compatible con OpenAI Chat en `http://localhost:8080/v1` (tqserve) |
| Descargas en el Hub | 1.101 |
| Fecha de creacion | 2026-12-21 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview, que tiene arquitectura de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y unos 7B activos por token segun la nomenclatura. No se dispone de informacion sobre el numero de capas, numero de expertos, dimension del estado oculto, datos de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO: todo ello queda como "no disponible" en la documentacion publicada.

La innovacion tecnica del artefacto es el formato de compresion TurboQuant de tqLLM: un esquema de cuantizacion propietario que reduce el peso del modelo a 38,0 GB, con capacidad de ejecutar con presupuesto de VRAM (`--vram-budget`) de modo que las partes que no caben en GPU quedan en RAM del sistema. Adicionalmente, el fichero opcional MXFP4-MTP contiene la capa de prediccion multi-token del modelo original, que tqLLM emplea como modelo especulativo para decodificacion especulativa: cada token propuesto se verifica con el modelo principal, manteniendo las respuestas identicas en las pruebas con prompts cortos.

## Capacidades

- Generacion de texto y conversacion en formato chat (pipeline_tag: text-generation, tag conversational).
- Razonamiento multi-paso y respuesta a preguntas sobre documentos largos: el autor reporta pruebas con documentos de 9K a 18K tokens y 32K de contexto.
- Generacion de codigo: el autor reporta mediciones con prompts de codigo.
- Entrada solo de texto (el fichero Compact indica "Text only"); no se documentan capacidades de vision ni audio.
- Decodificacion especulativa opcional mediante el fichero MTP, que acelera la generacion en un 16-32 % segun el tipo de tarea medido por el autor.
- Servicio mediante API compatible con OpenAI (un endpoint de chat en `http://localhost:8080/v1`).
- Ejecucion parcial en GPU con descarga a RAM del sistema mediante presupuesto de VRAM.
- Capacidades de tool calling / function calling y de agentes: no disponibles en la informacion publicada.
- Capacidades multilingues: no disponibles en la informacion publicada.

## Casos de uso

- Generacion de codigo en un puesto de desarrollo local: al ser un MoE de 95B con 7B activos en formato cuantizado, permite obtener respuestas de calidad de modelo grande en una unica RTX 3090 con `--vram-budget` de 8-10 GB, usando el fichero MTP para reducir la latencia (el autor mide 148 tok/s con MTP frente a 112 tok/s sin el en prompts de codigo).
- Analisis de documentos largos en local: con 32K de contexto configurados y rendimiento de 122-139 tok/s en el modo 3090x2, es adecuado para resumir y responder sobre contratos, informes o documentacion tecnica de 9K a 18K tokens sin enviar los datos a la nube.
- Sustitucion de una API OpenAI en prototipos: tqserve expone el dialogo compatible con OpenAI en localhost, de modo que codigo existente que use el cliente OpenAI pueda apuntar a `http://localhost:8080/v1` sin cambios de API.
- Entornos con privacidad estricta (sanidad, legal, defensa): el modelo se ejecuta completamente en hardware local, con los pesos descargados en disco, evitando el envio de datos sensibles a terceros; la licencia debe revisarse para cada uso.
- Evaluacion de modelos MoE a gran escala con presupuesto de VRAM: la opcion `--vram-budget` permite repartir el modelo entre VRAM y RAM del sistema, util para hacer pruebas con hardware modesto y comparar calidades frente al modelo base.
- Servidores de un solo usuario (herramientas personales, asistentes de documentacion): tqserve atiende una peticion a la vez con este modelo, lo que encaja en un asistente CLI o en una extension local de edicion de codigo.
- Referencia para lineas base de cuantizacion: la publicacion incluye checksums SHA-256 y mediciones concretas, de modo que sirve para reproducir experimentos de compresion y comparar TurboQuant frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad de decodificacion con tqLLM 3.7.0, dos RTX 3090 (`--split layer --context 32768 --np 1`, temperatura 0, un usuario, velocidad media de decodificacion):

| Tarea | Sin MTP | Con MTP |
|---|---:|---:|
| Codigo, 4 prompts cortos | 112 tok/s | 148 tok/s |
| Texto, 4 prompts cortos | 112 tok/s | 130 tok/s |
| 5 preguntas sobre documentos de 9K-18K tokens | 122 tok/s | 139 tok/s |

Notas del autor sobre el caso MTP: las respuestas a los prompts cortos fueron identicas; en los documentos largos cambio la redaccion en las cinco respuestas y una fue mas lenta (149 a 140 tok/s); un prompt sobre un texto inventado de 19K tokens fue mas lento (104 a 79 tok/s).

## Requisitos de hardware

- VRAM estimada: el fichero Compact pesa 38,0 GB (35,4 GiB); el autor lo ha probado en una RTX 3090 con limite de memoria GPU de 8 GB y de 10 GB a 32K de contexto, con las partes no alojadas en GPU residiendo en RAM del sistema.
- GPU recomendadas: RTX 3090 (probada por el autor); dos RTX 3090 con `--split layer` para el mayor rendimiento medido. El autor indica que la version completa es preferible si cabe en el hardware.
- Capacidad en consumer GPU: si, en una unica RTX 3090 con `--vram-budget`; requiere ademas memoria RAM del sistema para los pesos no residentes.
- Fichero MTP opcional: 1,87 GB (1,74 GiB), permanece en memoria GPU.
- Requisitos de sistema: tqLLM 3.6.0 o superior, Linux, GPU NVIDIA.
- Opciones de despliegue: tqLLM (instalacion via script, `pip install -U tqllm` o imagen Docker `ytan2000/tqllm:latest`), servidor tqserve con API compatible con OpenAI. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 112-148 tok/s de decodificacion segun tarea y uso de MTP en dos RTX 3090; una peticion simultanea por servidor.
- Checksums SHA-256: Compact `7914c798b0b5b49b8f8750737d8417607a479e140b5ed731cc806508bd85cc67`; MTP `c9b67ad738c4580efdb0d03b0000c272dab4b5e1a9291b339db5bc14c27aae6c`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-TQ (este) | 95,2B totales, 7B activos | 32K configurado en pruebas | 112-148 tok/s en 2x RTX 3090 (tqLLM 3.7.0) | Mistral 5 Ecosystem Open-Weight | GGUF en Hub, runtime tqLLM |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint original de Mistral |
| NemoChonk-Nano-95B-A7B-TQ-MXFP4-MTP | Capa MTP auxiliar | No aplica | Mejora del 16-32 % sobre el Compact | Mistral 5 Ecosystem Open-Weight | GGUF opcional de 1,87 GB |

No hay informacion publicada en esta ficha sobre otros modelos de la misma categoria para una comparacion adicional, por lo que se limita la tabla al modelo base y a su artefacto auxiliar.

## Limitaciones y advertencias

- La compresion altera las respuestas: el autor indica que, al ser un modelo comprimido, sus respuestas pueden diferir del original y recomienda usar el original si cabe en el hardware.
- Compatibilidad restringida: requiere exclusivamente tqLLM 3.6.0 o superior en Linux con GPU NVIDIA; no funciona en llama.cpp, Ollama ni LM Studio por usar tipos tensoriales propietarios TurboQuant.
- Idiomas soportados no declarados en la informacion disponible, lo que impide garantizar cobertura multilingue.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K, etc.) que confirmen la perdida de calidad frente al modelo base; cualquier decision de produccion deberia validar el rendimiento en la tarea concreta.
- Rendimiento medido en hardware concreto (dos RTX 3090) y configuracion concreta; en una sola GPU o con presupuesto de VRAM reducido, la velocidad dependera del ancho de banda de la RAM del sistema.
- El servidor atiende una peticion a la vez con este modelo, por lo que no es apto para cargas concurrentes sin despliegue adicional.
- El fichero MTP no es gratuito en coste: ocupa 1,87 GB en GPU y en los documentos largos estudiados por el autor cambio la redaccion de las cinco respuestas y en un caso fue mas lento.
- Licencia: Mistral 5 Ecosystem Open-Weight License; el autor indica leerla antes de uso comercial. No se desprende a priori permiso ilimitado de reventa o servicio comercial sin cumplir sus condiciones.
- Riesgo de alucinacion: no se documenta evaluacion; como modelo base de generacion de texto, debe asumirse el riesgo estandar y anadir verificacion en aplicaciones de alta exigencia.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: solo se prueba con 32K configurados; el maximo nativo del modelo base no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio y runtime tqLLM: https://github.com/turbo-tan/tqllm
- Web del runtime tqLLM: https://tqllm.com/install.sh
- Imagen Docker de tqLLM: docker pull ytan2000/tqllm:latest
- Licencia (referenciada en el repo): LICENSE.md dentro del repositorio del modelo en Hugging Face
