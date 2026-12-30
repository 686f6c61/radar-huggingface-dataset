# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs el 4 de diciembre de 2026. El modelo base es un modelo de lenguaje de NVIDIA con arquitectura `nemotron_h` y 30B de parametros en configuracion 30B-A3B, con licencia OpenMDW-1.1 y orientado a generacion de texto y conversacion.

La cuantizacion utiliza una mezcla de precisiones: 4-bit/6-bit/8-bit con cuantizacion afina (affine quantization) con grupo g=64 para los pesos, y normas, escalas y sesgos en BF16. Segun la propia model card, el objetivo es reducir el tamanio del repo a 20,29 GB manteniendo una fidelidad respecto al BF16 de referencia de 0,01947 de divergencia KL media en WikiText-2 y 94,25 % de acuerdo top-1.

Es relevante porque permite ejecutar el modelo completo en Macs con 36 GB o 48 GB de memoria unificada con contexto de 32K, algo que el modelo en BF16 no permite en equipos de consumo, y porque incluye la opcion de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1`, lo que reduce la latencia en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (modelo base NVIDIA Nemotron; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 30B (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B segun el nombre, lo que sugiere aproximadamente 3B activos (dato no verificado en la informacion proporcionada) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta con cuantizacion afina, grupo g=64 para pesos; normas, escalas y sesgos en BF16; etiquetado como "4-bit" |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX), cuantizacion MLX |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles del entrenamiento del modelo base: no se especifican tokens de entrenamiento, composicion del dataset ni si se uso RLHF o DPO. La arquitectura declarada es `nemotron_h`, con un modelo base identificado como `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.

La cuantizacion emplea una estrategia mixta de 4, 6 y 8 bits con cuantizacion afina y tamano de grupo g=64, manteniendo normas, escalas y sesgos en BF16. Como innovacion tecnica de la publicacion se destaca el soporte de decodificacion especulativa MTP (multi-token prediction) en la herramienta `oMLX` a partir de la version `0.8.6rc1`, activable con el parametro `mtp_enabled = true`, y la publicacion de metricas de validacion cuantitativa frente al modelo de referencia BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno, registrado en Hugging Face con el pipeline `text-generation`.
- Cuantizacion optimizada para inferencia en Apple Silicon mediante MLX (`ml-explore/mlx-lm`).
- Compatibilidad con decodificacion especulativa MTP en `oMLX` para reducir latencia durante la generacion.
- Capacidad de razonamiento, codigo o matemáticas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card menciona un flujo de "Quickstart with agents" para ejecutar el modelo.
- Capacidades multilingues: no disponible.
- Capacidades especiales como modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Inferencia local en MacBook Pro de 36 GB: el modelo ocupa 20,29 GB y cabe con contexto de 32K, lo que permite generar texto y mantener conversaciones con ventana amplia sin depender de la nube.
- Desarrollo de asistentes locales en Mac Studio de 128 GB o 256 GB: la memoria unificada sobrante puede dedicarse a lotes grandes o a contextos de 32K simultaneos en servidores de desarrollo.
- Prototipado de aplicaciones de chat sobre `mlx-lm`: el quickstart con `mlx_lm.generate` permite evaluar el modelo en una sola linea de comando con `--prompt "Hello"`.
- Pipelines de generacion de texto en entornos con coprocesador Apple Silicon y sin GPU NVIDIA: la cuantizacion MLX ofrece una alternativa ejecutable en hardware de consumo, algo que el BF16 completo no permite en 36 GB.
- Sistemas con necesidad de baja latencia en generacion local: activando `mtp_enabled = true` en `oMLX >= 0.8.6rc1` se habilita decodificacion especulativa MTP, orientada a reducir el tiempo por token.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia practica para medir la perdida de fidelidad frente al BF16 (0,01947 KL en WikiText-2) antes de decidir entre 4-bit y la variante 8-bit de 34,98 GB.
- Integracion en aplicaciones de agentes sobre Mac: la model card plantea ejecutar el modelo mediante un prompt de agente que instala y lanza `mlx-lm`, util para prototipar agentes de programacion locales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia y no resultados de benchmarks de tarea estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamanio | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, g=64, BF16 en normas/escalas/sesgos) | 20,29 GB | 0,01947 | 94,25 % | 0,01901 | 94,65 % |
| Xylolabs MLX 8-bit | 34,98 GB | 0,00475 | 97,17 % | 0,00557 | 97,06 % |

No se han publicado resultados de benchmarks de tarea estandar del modelo base en la informacion disponible.

## Requisitos de hardware

- La model card indica que el modelo cabe con contexto de 32K en MacBook Pro con 36 GB de memoria unificada, MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- Tamanio del repo: 20,3 GB (pesos en 4/6/8-bit mixta; el paquete descargable ocupa 20,29 GB segun la tabla de exactitud).
- El modelo no esta disenado para GPU NVIDIA: la libreria es MLX, por lo que el despliegue objetivo es Apple Silicon. No se proporcionan datos de VRAM equivalente para GPUs dedicadas.
- Opciones de despliegue: `mlx-lm` para generacion por linea de comandos y `oMLX >= 0.8.6rc1` para servidor local con decodificacion especulativa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia de aceleracion es el soporte de decodificacion especulativa MTP, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamanio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit (esta ficha) | 30B (A3B, no verificado) | 32K | 20,29 GB | OpenMDW-1.1 | Hugging Face, 838 descargas, 1 like |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | 30B (A3B, no verificado) | 32K segun la misma documentacion de hardware | 34,98 GB | OpenMDW-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (modelo base) | 30B (A3B, no verificado) | no disponible | no disponible | OpenMDW-1.1 (heredada por el modelo cuantizado; no confirmado en la informacion proporcionada) | Hugging Face |

Rendimiento comparado: frente a la variante 8-bit, la 4-bit pierde 0,01472 puntos de KL en WikiText-2 y 2,92 puntos de acuerdo top-1, a cambio de reducir el tamanio en 14,69 GB. No se dispone de alternativas de otros autores para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: la perdida frente al BF16 es medible (KL 0,01947 en WikiText-2 y 94,25 % de top-1), por lo que tareas sensibles a precision pueden sufrir derivas adicionales.
- El recuento de parametros no esta verificado oficialmente segun la metadata de Hugging Face.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento equilibrado fuera del ingles.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de seguridad en la informacion disponible.
- Licencia OpenMDW-1.1: es una licencia abierta de tipo permisivo, pero conviene revisar el archivo LICENSE y NOTICE del repo antes de uso comercial en produccion, ya que no se detallan aqui las obligaciones de atribucion.
- Dependencia de Apple Silicon: la libreria MLX no permite ejecutar los pesos directamente en GPU NVIDIA ni en entornos Linux con CUDA; el despliegue queda restringido a hardware Apple o a conversiones adicionales no documentadas.
- La decodificacion especulativa MTP solo esta disponible en `oMLX >= 0.8.6rc1`, una version previa (release candidate), lo que anade un riesgo de estabilidad en produccion.
- La informacion proporcionada no incluye detalles de seguridad, sesgos ni de comportamiento en tool calling, por lo que no se recomienda asumir estas capacidades sin validacion propia.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-4bit/
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (detalles de evaluacion): ./BENCHMARKS.md
- Licencia OpenMDW-1.1: ./LICENSE
- Aviso de atribucion: ./NOTICE
