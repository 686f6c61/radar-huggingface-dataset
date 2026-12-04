# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un transformer hibrido de tipo Mixture-of-Experts (MoE) que combina capas Gated DeltaNet con capas de atencion completa. El trabajo lo publica el usuario YTan2000 sobre el modelo original de Qwen, y su proposito es ofrecer pesos GGUF de alta fidelidad y tamano reducido para ejecutar un MoE de gran contexto en hardware de consumo, concretamente en GPUs de 16 a 24 GB de VRAM.

La cuantizacion emplea formatos propietarios del motor tqLLM (TQT a 4.125 bpw y FNT-512 TQ_XS a aproximadamente 3.1 bpw), e integra en el propio GGUF la capa draft MTP (multi-token prediction) del modelo base, de modo que la decodificacion especulativa funciona sin un drafter separado. El modelo base declara 262.144 tokens de contexto nativo, 40 capas y una configuracion MoE de 256 expertos con 8 activos mas un experto compartido.

Es relevante ahora porque demuestra que un MoE de este tamano puede servirse en una unica RTX 3090 con contexto largo, mediante atencion dispersa cuantizada activada a partir de 4.096 tokens. La licencia es Apache 2.0, aunque la ejecucion depende de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet + atencion completa, 40 capas, 256 expertos (8 activos + 1 compartido) |
| Parametros totales | 56.376.690.560 (dato safetensors del repo); la nomenclatura del modelo indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens nativos; ejecucion verificada hasta 256K con `--qsa-from 4096` |
| Tipos de cuantizacion | TQT (type 306, 4.125 bpw) y FNT-512 TQ_XS (~3.1 bpw); capa MTP en IQ4 embebida |
| Idiomas soportados | en (segun model card y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF standalone (con tensor types propietarios de tqLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido: intercala capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de atencion completa, lo que reduce el coste computacional en contextos largos manteniendo recuperacion exacta en las capas de atencion densa. La capa MoE tiene 256 expertos con 8 activos por token mas un experto compartido, sobre 40 capas. El contexto nativo es de 262.144 tokens.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. La innovacion de esta publicacion es la cuantizacion: TQT a 4.125 bits por peso y TQ_XS FNT-512 a ~3.1 bpw, con KLD medido frente a BF16 de 0.0580 y 0.1074 respectivamente. Ademas, cada GGUF embebe la capa MTP nativa (`blk.40.*`, `nextn_predict_layers=1`) en IQ4 y un vocabulario draft podado de 40.960 tokens (desde 248.320), lo que habilita decodificacion especulativa sin drafter externo. El modo `--qsa-from 4096` conmuta las capas de atencion completa a atencion dispersa cuantizada a partir de 4.096 tokens para permitir contexto largo en 24 GB.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con pipeline text-generation.
- Razonamiento multi-paso y contexto largo gracias a los 262.144 tokens nativos.
- Decodificacion especulativa integrada mediante capa MTP y vocabulario draft podado.
- Ejecucion en modo plano (sin drafter) o con MTP, seleccionable por flag.
- Atencion dispersa cuantizada para contexto largo a partir de 4.096 tokens.
- API compatible con OpenAI a traves de tqserve (`/v1/chat/completions`).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a su ventana de 262.144 tokens, con atencion dispersa activada a partir de 4.096 tokens para no agotar VRAM.
- Analisis de repositorios y documentacion tecnica: con contexto de hasta 256K tokens cabe un arbol de codigo amplio o un conjunto de especificaciones en una sola pasada, util para resumen y preguntas sobre el contenido.
- Servicio de inferencia en una unica GPU de 24 GB: el GGUF TQT de 31,36 GB se sirve en una RTX 3090 con offload de PLE a host, lo que permite desplegar un MoE de 56B en hardware de gama alta de consumo.
- Despliegue en V100 de 16 GB: la variante TQ_XS de 27,19 GB esta pensada para caber en 16 GB con offload parcial de PLE, adecuada para entornos de laboratorio con GPUs antiguas.
- Prototipado de agentes con decodificacion especulativa: el MTP embebido acelera la generacion sin necesidad de gestionar un drafter separado, simplificando pipelines de agentes que hacen muchas llamadas cortas.
- Evaluacion de cuantizaciones: los valores de KLD frente a BF16 (0.0580 para TQT, 0.1074 para TQ_XS) permiten comparar fidelidad y tamano antes de elegir el formato para produccion.
- Backend compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar en aplicaciones existentes que ya consumen APIs de ese estilo sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion:

| Cuantizacion | Tamano | KLD medio vs BF16 | PPL(Q)/PPL(base) | Mismo token top-1 |
|---|---:|---:|---:|---:|
| TQT | 31,36 GB | 0.0580 | 1.0086 | 90,47 % |
| TQ_XS | 27,19 GB | 0.1074 | 1.0080 | 87,60 % |
| UD-IQ4_XS (referencia) | 30,0 GB | 0.0740 | 1.0037 | 89,02 % |
| TensorFold TFQ-Compact-2.50bpw (referencia) | 55,2 GiB | 0.0732 | no disponible | 92,38 % |

La perplejidad base de referencia es 7,535 +/- 0,127. Las pruebas de coherencia y contexto largo con `--qsa-from 4096` y temperatura 0 pasaron en una RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada: TQT ocupa 31,36 GB y TQ_XS 27,19 GB en disco; en 24 GB funciona con offload de PLE a host o en GB10 / Apple Silicon.
- GPUs validadas: RTX 3090 de 24 GB (contexto largo verificado) y V100 de 16 GB (TQ_XS con offload parcial de PLE).
- GPU de consumo: si, en RTX 3090 de 24 GB; en 16 GB solo con TQ_XS y offload.
- Opciones de despliegue: exclusivamente tqLLM 2.0.0 o superior (`tqserve`, instalador `curl`, Docker `ytan2000/tqllm:2.0.0` o `ghcr.io/turbo-tan/tqllm:2.0.0`). No es compatible con llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP esta soportada pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (TQT) | 56,4B totales / 3B activos | 262.144 | 0.0580 | Apache 2.0 | GGUF solo para tqLLM |
| Qwen4.0-35B-A3B-TQ (TQ_XS) | 56,4B totales / 3B activos | 262.144 | 0.1074 | Apache 2.0 | GGUF solo para tqLLM |
| UD-IQ4_XS del modelo base | 56,4B totales / 3B activos | 262.144 | 0.0740 | Apache 2.0 | GGUF para llama.cpp |
| TensorFold TFQ-Compact-2.50bpw | 56,4B totales / 3B activos | 262.144 | 0.0732 | Apache 2.0 | formato TensorFold |

La comparativa se limita a variantes cuantizadas del mismo modelo base; no se dispone de datos de benchmarks de tareas para contrastar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia de runtime: los tipos de tensor TQT (type 306) y FNT-512 no se cargan en llama.cpp estandar, Ollama ni LM Studio; solo funcionan con tqLLM 2.0.0 o superior.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Sesgos y alucinaciones: no se aporta informacion sobre sesgos del modelo base ni sobre tasas de alucinacion.
- Fidelidad de cuantizacion: TQ_XS pierde mas fidelidad que TQT (KLD 0.1074 frente a 0.0580); para produccion sensible conviene TQT.
- Contexto largo: requiere `--qsa-from 4096` para caber en 24 GB; sin esa opcion el contexto util queda limitado por VRAM.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad practica depende de un motor propietario de terceros cuyo soporte y mantenimiento no estan garantizados.
- La nomenclatura del modelo (35B) no coincide con el recuento real de parametros (56,4B); conviene verificar requisitos de memoria con el tamano real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tqLLM: https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Cuantizacion de referencia TensorFold: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
