# vcruz305/Inkling-2-Mini-SAGE-REXL3-2.26bpw

## Resumen

Inkling-2-Mini SAGE REXL3 2.26 bpw es una cuantizacion de precision mixta del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines Lab y publicado el 20 de noviembre de 2026. El pack lo firma el usuario `vcruz305` bajo el identificador `Inkling-2-Mini-SAGE-REXL3-2.26bpw` y emplea el metodo propio SAGE, no publicado, aplicado sobre el formato EXL3/REXL3 de la libreria exllamav3. El objetivo es reducir el checkpoint original de aproximadamente 20 GB a un footprint de 8,00 GiB (8.589.881.608 bytes) manteniendo una fidelidad alta respecto al modelo fuente: 94,66 % de acuerdo top-1 y KLD media de 0,0475.

El modelo base es un transformer MoE con arquitectura `Inkling2LoopForConditionalGeneration`: 24 capas con 48 pasadas en bucle, vision encoder ViT integrado y un sidecar de borrador especulativo MTP. La model card del pack declara 26,4B parametros totales y 3,4B activos, con 5,4B activos efectivos tras tres pasadas del bucle. El recuento real de tensores en safetensors del repo es de 4.176.399.744 parametros, cifra que no coincide con la declarada en la model card y que conviene tratar con cautela.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva (2,26 bits por peso) que permite ejecutar un modelo multimodal de contexto largo en GPUs de consumo; por otro, sirve de caso practico de las discrepancias habituales entre los metadatos de un pack cuantizado y las cifras del modelo fuente. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (transformer MoE con bucle de 24 capas / 48 pasadas, ViT y borrador MTP) |
| Parametros totales | 26,4B declarados en model card; 4.176.399.744 segun safetensors del repo (dato no coincidente) |
| Parametros activos | 3,4B (5,4B efectivos en 3 pasadas del bucle) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M con KV cache Q4 en 24 GB o mas |
| Tipos de cuantizacion | EXL3/REXL3 con metodo SAGE de precision mixta, 2,26 bpw |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (2 shards de tronco + `mtp.safetensors`), cargable con exllamav3 |

## Arquitectura y entrenamiento

La arquitectura del modelo fuente combina un transformer MoE con un esquema de bucle: 24 capas fisicas que se ejecutan hasta 48 pasadas, de modo que el modelo reutiliza pesos en profundidad efectiva. A esto se anade un encoder de vision ViT para entradas de imagen y un sidecar MTP (multi-token prediction) que actua como borrador especulativo para decodificacion especulativa. El pack cuantizado conserva la plantilla de chat, el tokenizer y las definiciones de arquitectura del release original; solo cambia la precision numerica de los tensores de pesos.

El detalle de entrenamiento del modelo fuente (numero de tokens, composicion del dataset, fases de RLHF o DPO) no esta disponible en la informacion proporcionada. La model card upstream solo indica que es un modelo multimodal de proposito general para texto e imagen, orientado a uso conversacional, instrucciones, agentes, tool use, asistentes de codigo y RAG.

La innovacion tecnica del pack es el metodo SAGE, una cuantizacion de precision mixta sobre EXL3 cuyo algoritmo no se ha publicado. Los tensores usan distintos valores de `K` en la trellis EXL3 y los kernels leen `K` de cada tensor al cargar, de modo que el pack es autocontenido en ese aspecto. La fidelidad medida frente al checkpoint fuente, con logits en float64 y vocabulario completo, es de 94,66 % de acuerdo top-1 y KLD media de 0,0475.

## Capacidades

- Generacion de texto y razonamiento de proposito general en ingles y otros idiomas.
- Entrada multimodal de imagen y texto con salida de texto (pipeline `image-text-to-text`).
- Soporte declarado para tool calling y function calling en sistemas agente.
- Razonamiento multi-paso y uso en pipelines de agentes, segun la model card upstream.
- Asistencia de codigo en multiples lenguajes de programacion.
- Contexto largo: 262.144 tokens nativos, ampliable a 1M con KV cache Q4 en GPUs de 24 GB.
- Decodificacion especulativa mediante el sidecar MTP incluido en el pack.
- Uso conversacional multi-turno y recuperacion aumentada (RAG).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana nativa de 262.144 tokens, suficiente para incorporar manuales de producto y transcripciones completas sin truncar.
- Asistentes de codigo en produccion: con tool calling y soporte de varios lenguajes, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion.
- RAG sobre documentacion tecnica: la ventana larga permite inyectar decenas de fragmentos recuperados en un solo prompt, reduciendo la perdida de contexto que sufren modelos con ventanas de 8K o 32K.
- Analisis de documentos con imagen: al aceptar entradas image-text-to-text, sirve para extraer datos de capturas, diagramas y formularios escaneados combinados con instrucciones textuales.
- Despliegue en estaciones de trabajo con GPU de consumo: el footprint de 8,00 GiB permite ejecutarlo en una RTX 3060 de 12 GB con contexto de aproximadamente 170K tokens, o en una RTX 4090 de 24 GB con el millon de tokens completo.
- Prototipado e investigacion en local: al ser un pack EXL3 cargable con exllamav3, facilita experimentos de evaluacion y comparacion sin depender de APIs externas ni de hardware de centro de datos.
- Agentes autonomos con pasos multiples: la combinacion de tool calling, contexto largo y decodificacion especulativa reduce la latencia por paso en bucles de planificacion y ejecucion.

## Benchmarks y rendimiento

La model card del pack solo publica metricas de fidelidad de la cuantizacion frente al checkpoint fuente. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) | 94,66 % |
| KLD media (float64, vocabulario completo) | 0,0475 |
| Bits por peso | 2,26 |
| Footprint en dispositivo | 8.589.881.608 B (8,00 GiB) |
| Coste KV cache Q4 | 8.704 B/token (9.792 B/token con borrador) |

## Requisitos de hardware

- VRAM de pesos: 8,00 GiB en dispositivo, distribuidos en 2 shards de tronco mas el sidecar `mtp.safetensors`.
- Estado fijo adicional: aproximadamente 0,17 GiB de sliding window y estado de convolucion, mas 1,5 GiB de scratch de runtime.
- GPU de 12 GB (RTX 3060, RTX 4070): contexto maximo estimado de aproximadamente 170K tokens con borrador y 195K sin el; no cabe el millon completo.
- GPU de 16 GB (RTX 4080, RTX 5080): contexto de aproximadamente 570K tokens con borrador y 640K sin el.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo de 1M tokens, con hasta 1,40M-1,58M segun configuracion; VRAM total estimada de 18,2 GiB sin borrador y 19,2 GiB con borrador.
- Despliegue: exclusivamente mediante la libreria exllamav3 (`Model.from_directory`, `Config.from_model`, `Cache`, `Tokenizer`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo fuente ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan solo aspectos estructurales conocidos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini SAGE REXL3 2.26 bpw (esta ficha) | 26,4B totales / 3,4B activos (declarado) | 262.144, hasta 1M con KV Q4 | Apache 2.0 | safetensors EXL3 |
| thinkingmachines/Inkling-2-Mini (fuente) | 26,4B totales / 3,4B activos | 262.144 | Apache 2.0 | checkpoint mixto NVFP4, ~20 GB |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 26,4B totales, pero los safetensors del repo suman 4.176.399.744 parametros. Conviene verificar la arquitectura real antes de planificar despliegues.
- Metodo SAGE no publicado: no es posible auditar la cuantizacion ni reproducirla; la fidelidad declarada (94,66 % top-1, KLD 0,0475) no es verificable de forma independiente.
- Perdida de calidad por cuantizacion: a 2,26 bpw es esperable degradacion en tareas sensibles a precision, como matematicas exactas o generacion de codigo con restricciones estrictas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion; debe asumirse el riesgo habitual de los modelos generativos.
- Idiomas: el soporte nativo es ingles; el multilingue es generico y no se detalla cobertura ni calidad por idioma.
- Dependencia de exllamav3: el pack no es portable a otros runtimes sin reconversion.
- Restricciones de uso: la licencia es Apache 2.0, pero el modelo fuente remite a una Model Acceptable Use Policy que puede imponer condiciones adicionales al uso comercial.
- Fecha y procedencia: el pack se creo el 21 de noviembre de 2026, un dia despues del release del modelo fuente, y solo acumula 190 descargas y 1 like; la validacion comunitaria es practicamente nula.
- Contexto maximo: superar los 262.144 tokens requiere KV cache Q4 y GPU de 24 GB o mas; en GPUs menores el contexto efectivo se reduce de forma significativa.

## Enlaces

- Pack cuantizado en Hugging Face: https://huggingface.co/vcruz305/Inkling-2-Mini-SAGE-REXL3-2.26bpw
- Modelo fuente: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
