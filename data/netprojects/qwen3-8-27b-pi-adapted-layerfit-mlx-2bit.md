# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit es una cuantizacion mixta de 2 bits del modelo harbor-hub/Qwen3.8-27B-pi-adapted, publicada por netprojects (Paris Michalas). Se distribuye en formato MLX, nativo de Apple Silicon, y ocupa 9,1 GB en disco, un tamano disenado para caber en Macs de 16 GB de memoria unificada. El modelo base es un Qwen3.8-27B adaptado por harness-hub para el agente de codigo "pi"; esta version elimina la torre de vision para reducirlo y conserva una ventana de contexto de 262K tokens.

La tecnica distintiva es LayerFit, una busqueda por capa que asigna presupuesto de bits de forma no uniforme: mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a 2 bits y concentra la precision donde mas impacta. Segun la model card, con el mismo tamano que un 2-bit uniforme, LayerFit eleva el acuerdo top-1 con el modelo bf16 del 67,9% al 76,7% y reduce el error KL de 0,6712 a 0,3673 (45% menos).

Su relevancia practica es que lleva un modelo de 27B a un portatil de 16 GB sin salir del ecosistema MLX: se carga con `mlx-lm` de serie, `mlx-vlm` y LM Studio. La licencia Apache-2.0 facilita su uso comercial e integrarlo en flujos de desarrollo local con agentes y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5/Qwen3.8 con atencion lineal (segun tags `qwen3_5` y bloques de atencion lineal descritos en la model card) |
| Parametros totales | no disponible (la model card advierte que la cifra de parametros no esta verificada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 2 bits con precision mixta LayerFit (receta por capa no uniforme); sin MTP |
| Idiomas soportados | no disponible en la ficha; la model card menciona pruebas con ingles, otros idiomas, codigo, tool calls y matematicas |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (tamano de repo 9,1 GB) |

## Arquitectura y entrenamiento

El modelo base harness-hub/Qwen3.8-27B-pi-adapted deriva de Qwen3.8-27B, con arquitectura de la familia Qwen3.5 segun los tags del repositorio. La model card describe que el modelo tiene bloques de atencion lineal y MLP por capa, e indica que la cuantizacion LayerFit actua evaluando la sensibilidad de cada uno de esos componentes, ademas de embeddings y cabeza de salida. No se aportan datos sobre el volumen o composicion del entrenamiento, ni sobre tecnicas de ajuste como RLHF o DPO.

Esta build concreta es una cuantizacion posterior a 2 bits con receta LayerFit. Se elimino la torre de vision para ajustarse a 16 GB y se excluyo la cabeza MTP (multi-token prediction), que a 2 bits no aporta beneficios segun la model card. La receta exacta de asignacion de bits por capa se publica en `layerfit-recipe.json` dentro del repositorio. La evaluacion de la cuantizacion se hizo solo con pesos de lenguaje frente a un merge bf16 propio, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas.

## Capacidades

- Generacion de texto y conversacion multiturno en el idioma que se le pida, con contexto de 262K tokens.
- Razonamiento con modo de pensamiento ("thinking"), con 2/2 en las pruebas de la model card.
- Generacion de codigo, orientada al agente de codigo "pi" segun el tag `agent` y la model card.
- Tool calling y function calling, con resultado 2/3 en la prueba conjunta de tool call y coding de la model card.
- Matematicas basicas: GSM8K-50 con pensamiento desactivado da 43/50 aciertos.
- Multilingue segun el modelo base Qwen3.8, aunque no se detallan idiomas concretos en esta ficha.
- Solo texto: no hay vision en esta build porque se retiro la torre de vision.
- No incluye cabeza MTP en esta build.

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo cabe en 9,1 GB y se ejecuta con MLX y `mlx-lm` o LM Studio, permitiendo un asistente de 27B sin depender de la nube.
- Agente de edicion de codigo en la terminal: es una cuantizacion del modelo adaptado al agente "pi" de harness-hub, por lo que encaja en tareas de edicion y automatizacion de repositorios con tool calling.
- Analisis de documentacion extensa: la ventana de 262K permite cargar manuales, ficheros de configuracion o actas largas en una sola peticion sin trocear.
- Generacion de scripts y funciones en desarrollo local: la model card reporta pruebas de codigo y tool calls superadas, y el formato MLX se integra con herramientas de desarrollo en macOS.
- Prototipado de pipelines de agentes en Apple Silicon: permite probar un flujo multiturno con herramientas en un entorno sin GPU dedicada, antes de llevar el modelo a produccion.
- Clasificacion y resumen de documentos largos dentro de macOS: por la ventana grande y la ejecucion local, util para procesar lotes de ficheros sin enviar datos a terceros.
- Evaluacion y experimentacion con cuantizacion mixta: la receta `layerfit-recipe.json` sirve para reproducir y comparar asignaciones de bits por capa en un modelo de la familia Qwen.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (pensamiento desactivado) | 43/50 |
| Tool call y coding | 2/3, aprobado |
| Thinking | 2/2, aprobado |
| Acuerdo top-1 con bf16 (2-bit uniforme) | 67,9% |
| Acuerdo top-1 con bf16 (LayerFit 2-bit) | 76,7% |
| Error KL 2-bit uniforme | 0,6712 |
| Error KL LayerFit 2-bit | 0,3673 (45% menor) |

No se detallan resultados de benchmarks publicos (MMLU, HumanEval u otros) en la informacion disponible; las cifras anteriores son las reportadas por el publicador dentro de su propia evaluacion.

## Requisitos de hardware

- Memoria: 9,1 GB en disco, pensado para Macs de 16 GB de memoria unificada; la model card recomienda que la descarga ocupe como maximo cerca del 60% de la memoria del equipo.
- Apple Silicon: es el destino principal de esta build (tag `apple-silicon`). No se facilita lista de chips compatibles por nombre.
- GPU de NVIDIA o AMD: no disponible; al estar en formato MLX, el despliegue directo es en Apple Silicon, aunque cabria convertirlo a otros formatos de forma externa.
- Despliegue: `mlx-lm` (incluye `mlx_lm.generate`), `mlx-vlm` y LM Studio. No se describen opciones como vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Ajuste de memoria: la model card sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para forzar una ventana mas amplia con prompt largo, sabiendo que dura hasta el reinicio.
- Latencia y throughput: no disponibles.
- Otras builds de la misma familia en el catalogo del autor: 2,5 bit (11,5 GB), 3 bit (13,1 GB para 24 GB), 4 bit (16,5 GB para 32 GB) y 6 y 8 bit para 48 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted LayerFit MLX 2-bit (este) | 27B (cifra no verificada) | 262K | 2 bit mixta, 9,1 GB | Apache-2.0 | Mac 16 GB |
| Qwen3.8-27B-pi-adapted LayerFit MLX 2.5-bit (mismo autor) | no disponible | 262K | 2,5 bit, 11,5 GB | Apache-2.0 | Mac 16 GB ampliado |
| Qwen3.8-27B-pi-adapted LayerFit MLX 3-bit (mismo autor) | no disponible | 262K | 3 bit, 13,1 GB | Apache-2.0 | Mac 24 GB |
| harness-hub/Qwen3.8-27B-pi-adapted (modelo base) | no disponible | no disponible en esta ficha | bf16 sin cuantizar | Apache-2.0 | GPU con memoria suficiente |

No hay en la informacion proporcionada modelos de otras familias comparables a este; los unicos datos disponibles corresponden a versiones del mismo modelo con distintas cuantizaciones. En la comparativa interna, esta build sacrifica precision frente a bf16 (76,7% de acuerdo top-1) a cambio de permitir la ejecucion en 16 GB.

## Limitaciones y advertencias

- Perdida de fidelidad: a 2 bits el acuerdo top-1 con el bf16 es del 76,7%, por lo que una cuarta parte de las predicciones difieren del modelo de referencia; no se recomienda para tareas que exijan maxima exactitud.
- Sin vision: la torre de vision se elimino para reducir el tamano; no procesa imagenes.
- Sin cabeza MTP: esta build no incluye prediccion multi-token, por lo que no puede aprovechar esa aceleracion.
- Idioma: la model card no lista idiomas oficiales; solo indica pruebas con ingles, otros idiomas, codigo, tool calls y matematicas. Conviene validar el castellano u otros idiomas en el caso de uso concreto.
- Tarea especializada: esta adaptado al agente de codigo "pi" de harness-hub; otros usos pueden no estar cubiertos por el ajuste del modelo base.
- Parametros sin verificar: la model card advierte explicitamente que la cifra de parametros no esta comprobada; no deben inferirse tamanos de pesos ni de VRAM a partir de ella.
- Licencia: Apache-2.0, igual que el modelo base y Qwen3.8-27B; debe respetarse el fichero NOTICE y la atribucion.
- Afiliacion: NetProjects no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es una marca registrada de NetProjects.
- Alucinaciones y sesgos: no se documentan en la informacion disponible; como en todo modelo de lenguaje, conviene validar las salidas antes de llevarlas a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build 2,5 bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build 3 bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build 4 bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build 6 bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8 bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
