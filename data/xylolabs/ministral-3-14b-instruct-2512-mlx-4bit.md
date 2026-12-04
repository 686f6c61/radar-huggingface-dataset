# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs. El modelo base es un transformer de tipo Mistral 3 con 13.506.073.600 parametros (aproximadamente 13,5 mil millones), orientado a generacion de texto y conversacion, que Mistral AI distribuye bajo licencia Apache 2.0. Esta version concreta reduce el peso del repositorio a 7,8 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada a partir de 16 GB.

La relevancia de esta ficha radica en que traslada un modelo de 14B a hardware de consumo Apple sin renunciar a una calidad de cuantizacion medida: el autor publica divergencia KL y acuerdo top-1 frente a la referencia BF16, con valores de 0,028965 de KL en WikiText-2 y un 91,38% de acuerdo top-1. Es, por tanto, una opcion practica para desarrolladores que trabajan en portatiles o Mac mini y necesitan un modelo instructivo de tamano medio con contexto de 32K.

La cuantizacion combina precisiones de 4, 6 y 8 bits en modo mixto con calibracion Hessian OBS y grupo afin de 64, manteniendo normas, escalas y sesgos en BF16. El modelo se distribuye en safetensors y se ejecuta con la libreria MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit) con calibracion Hessian OBS, grupo afin g=64, normas/escalas/sesgos en BF16; existe version MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 7,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Mistral 3 con 13,5 mil millones de parametros y capacidad de contexto de 32K tokens. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base original de Mistral AI, no incluida en la informacion proporcionada. Tampoco se documentan innovaciones de atencion o decodificacion especulativa en esta ficha.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica una calibracion Hessian OBS (Optimal Brain Surgeon) que asigna precisiones mixtas de 4, 6 y 8 bits por capa o grupo, con grupos afines de tamano 64 y manteniendo normas, escalas y sesgos en BF16. El autor evalua la perdida de calidad mediante divergencia KL y acuerdo top-1 frente al modelo BF16 de referencia, sobre WikiText-2 y sobre prosa reservada (held-out). El resultado es un artefacto de 7,82 GB con una degradacion medible y acotada, pensado para ejecutarse con mlx_lm en Apple Silicon.

## Capacidades

- Generacion de texto y conversacion instructiva, heredadas del modelo base Ministral-3-14B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline text-generation, tag conversational).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se aportan benchmarks especificos en esta cuantizacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).
- Capacidad especial de vision o audio: no disponible.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.
- Ejecucion local en Apple Silicon con contexto de hasta 32K tokens.

## Casos de uso

- Asistente de desarrollo en portatil Mac: con 16 GB de memoria unificada el modelo cabe y ofrece 32K de contexto, lo que permite mantener conversaciones largas sobre un repositorio o un documento sin salir del equipo.
- Generacion de codigo en local para prototipado: al ejecutarse con mlx_lm en un MacBook, sirve para autocompletar funciones, explicar fragmentos y generar tests sin depender de APIs externas ni enviar codigo a terceros.
- Procesamiento de documentacion tecnica: con 32K de contexto puede resumir manuales, extraer requisitos de especificaciones largas o responder preguntas sobre contratos y papers en una sola pasada.
- Chatbot interno de atencion al cliente: la ventana de 32K permite gestionar conversaciones multi-turno con historial extenso y base de conocimiento embebida, ejecutandose en un Mac mini de 24 GB como servidor ligero.
- Redaccion y edicion asistida: generacion y reescritura de textos en local para equipos que necesitan confidencialidad, aprovechando la licencia Apache 2.0 para uso comercial.
- Educacion y experimentacion: al ser una cuantizacion de 7,8 GB, permite a investigadores reproducir evaluaciones y comparar la perdida de calidad (KL 0,028965 en WikiText-2) frente al modelo BF16 en hardware asequible.
- Despliegue en estaciones Mac Studio: con 64 GB o mas se puede servir el modelo con contexto completo de 32K para tareas de analisis de codigo o documentacion a mayor escala.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 14,35 GB | 7,82 GB |
| WikiText-2 KL | 0,013054 | 0,028965 |
| WikiText-2 top-1 | 95,48% | 91,38% |
| Held-out KL | 0,007901 | 0,023139 |
| Held-out top-1 | 96,58% | 92,43% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,82 GB de pesos en 4-bit; con contexto de 32K se necesita margen adicional para cache KV, por lo que el autor indica 16 GB como minimo.
- Equipos compatibles segun el autor: MacBook Air, Mac mini y MacBook Pro con 16, 24, 36, 48 o 64 GB de memoria unificada; Mac Studio con 64, 128 o 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX esta pensado para Apple Silicon. No se documenta soporte en CUDA en la informacion disponible.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con 16 GB o mas de memoria unificada, con contexto de 32K.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | 13,5B | 32K | 4-bit mixto MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | 13,5B | 32K | 8-bit MLX | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 13,5B | 32K | BF16 | Apache 2.0 | Hugging Face |

La comparacion con alternativas de otros fabricantes (por ejemplo, modelos de 13-14B de Llama, Qwen o Gemma) no esta disponible en la informacion proporcionada; no se aportan datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el acuerdo top-1 cae al 91,38% en WikiText-2 frente al 95,48% de la version 8-bit; tareas sensibles a tokens exactos (codigo, matematicas, extraccion de datos) pueden degradarse mas que la media.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad para esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base, no evaluados aqui.
- Idiomas: el campo de idiomas no esta cumplimentado, por lo que no se garantiza un rendimiento multilingue uniforme.
- Contexto: la ventana de 32K es la indicada por el autor para ejecucion; no se confirma si el modelo base soporta ventanas mayores.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base de Mistral AI por si impone condiciones adicionales.
- Plataforma: el artefacto es exclusivo de MLX/Apple Silicon; no es directamente utilizable en CUDA o ROCm.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Version MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
