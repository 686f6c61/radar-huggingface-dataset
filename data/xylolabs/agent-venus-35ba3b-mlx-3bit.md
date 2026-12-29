# Xylolabs/Agent-Venus-35BA3B-MLX-3bit

## Resumen

Agent-Venus-35BA3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo inclusionAI/Agent-Venus-35BA3B, un agente multimodal de arquitectura mixture-of-experts (MoE) desarrollado por el equipo Venus de Ant Group. El modelo base parte de Qwen4-35B-A3B, tiene 35.000 millones de parametros totales con 3.000 millones activos por token, y esta orientado a tareas de agente: uso de herramientas, ficheros, navegadores y aplicaciones de escritorio. Esta version concreta la publica Xylolabs para ejecucion local en Apple Silicon mediante mlx-lm y oMLX, unicamente con pesos de texto.

La compuerta de pesos ocupa 28,67 GB e incluye el drafter MTP (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa. Frente al original en BF16, la cuantizacion a 3 bits presenta una divergencia KL media de 0,2249 y una coincidencia top-1 del 85,5 por ciento, lo que supone una degradacion medible pero contenida respecto a la variante de 4 bits (KL media 0,1305; top-1 89,3 por ciento). Es relevante ahora porque permite desplegar un agente MoE de 35B en portatiles y equipos Mac con memoria unificada, sin depender de GPUs dedicadas de centro de datos.

La relevancia practica esta en la combinacion de tres factores: tamano activo reducido (3B por token), ventana de texto larga suficiente para el bucle agente y cuantizacion agresiva a 3 bits. El modelo hereda capacidades de tool calling y razonamiento multietapa del base, con soporte documentado de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), formato MLX |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (esta variante); existe variante Xylolabs MLX 4-bit |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 28,67 GB; incluye drafter MTP de 913 MB |

Datos adicionales: modelo base `inclusionAI/Agent-Venus-35BA3B` (revision `b462b7c0`), libreria `mlx-lm`, pipeline `text-generation`, solo texto en esta cuantizacion, tags de tipo `agent`, `tool-use`, `moe`, `qwen4`.

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal con 35B de parametros totales y 3B activos por token, construido sobre Qwen4-35B-A3B. Cada token activa solo una fraccion del total, lo que reduce el coste computacional por paso frente a un modelo denso de tamano equivalente. La cuantizacion de Xylolabs es una compresion post-entrenamiento a 3 bits para el backend MLX; no se ha reentrenado el modelo, sino que se han convertido los pesos. El repo incluye un drafter MTP (multi-token prediction) que permite decodificacion especulativa y que oMLX 0.8.6rc1 o posterior puede explotar activando `mtp_enabled = true`.

Los detalles de composicion del dataset de preentrenamiento, numero de tokens vistos, uso de RLHF/DPO o fases de post-entrenamiento no aparecen en la informacion proporcionada; el informe tecnico completo esta referenciado en `arxiv.org/pdf/2612.39625`, no disponible en el material consultado. El autor documenta evaluacion de fidelidad de cuantizacion midiendo divergencia KL frente al original BF16 en cuatro dominios de texto (chat, uso de herramientas, codigo y textos largos) mas WikiText-2 y texto reservado.

## Capacidades

- Generacion de texto conversacional multietapa, orientada a agentes.
- Soporte de tool calling y function calling, con evaluaciones especificas de uso de herramientas.
- Razonamiento multi-paso y ejecucion de tareas acotadas al alcance de la peticion del usuario.
- Trabajo con ficheros, navegadores y aplicaciones de escritorio (documentado para el modelo base; la cuantizacion es solo texto).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Decodificacion especulativa via drafter MTP en oMLX 0.8.6rc1 o superior.
- Capacidades de computer use (CUA Skill) publicadas como skill complementaria en el repositorio de GitHub del modelo base.

## Casos de uso

- Automatizacion de agentes de escritorio locales: el modelo base incluye una CUA Skill con comprobaciones de herramientas de escritorio y demo de clic en macOS. La cuantizacion 3-bit permite ejecutar el bucle de decision en equipos Apple Silicon sin servidores externos, delegando la ejecucion fisica de acciones a capas de herramientas.
- Asistentes de codigo con tool calling: la evaluacion de la cuantizacion incluye un dominio especifico de codigo, y el modelo admite function calling. Se puede integrar en pipelines de edicion asistida (leer fichero, proponer parche, aplicar cambio) donde la latencia frente al BF16 se reduce por el menor tamano de pesos.
- Gestion de tareas sobre ficheros y navegador: el modelo esta entrenado para «trabajar con herramientas, ficheros, navegadores y aplicaciones», segun la model card. Encaja en automatizacion de informes que requieren abrir documentos, extraer datos y dejarlos en disco, con limites explicitos de alcance por peticion.
- Despliegue local en Mac para prototipado de agentes: el flujo de inicio rapido con mlx-lm (PR 2140) permite cargar el modelo con dos comandos y generar respuestas de hasta 2048 tokens, adecuado para equipos de desarrollo que quieran validar prompts de agente antes de pasar a infraestructura.
- Atencion al cliente multilingue ingles/chino: el modelo cubre ambas lenguas segun la model card; puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, aunque la longitud de contexto no esta documentada.
- Evaluacion cuantitativa de fidelidad de cuantizacion: el repo publica un `BENCHMARKS.md` con el protocolo de evaluacion KL y top-1, lo que permite replicar la comparacion entre 3 y 4 bits en textos de chat, herramientas, codigo y textos largos para elegir el compromiso tamano/calidad.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion respecto al original BF16, segun la model card. Menor KL mejor; top-1 es el porcentaje de coincidencia en el siguiente token. Chat y tool use se evaluan sobre todos los turnos, incluidos los prompts.

| Cuantizacion | Tamano | Chat KL | Tool use KL | Codigo KL | Textos largos KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 35,73 GB | 0,1273 | 0,4019 | 0,0268 | 0,0599 | 0,1305 | 89,3% |
| Xylolabs MLX 3-bit | 28,67 GB | 0,2150 | 0,5372 | 0,0679 | 0,1384 | 0,2249 | 85,5% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta variante cuantizada. El modelo base referencia un repositorio de resultados completos en GitHub y el informe tecnico `arxiv.org/pdf/2612.39625`, no incluidos en el material consultado.

## Requisitos de hardware

- Repo de pesos de 28,67 GB; el drafter MTP supone 913 MB adicionales. La memoria necesaria en inferencia sera como minimo equivalente al tamano de los pesos mas el estado de activaciones y KV cache, que no esta cuantificado en la documentacion.
- Orientado a Apple Silicon con memoria unificada (backend MLX); requiere mlx-lm con el PR 2140 para reconocer la arquitectura y, para usar el drafter, oMLX 0.8.6rc1 o superior.
- La cuantizacion a 3 bits esta disenada para equipos Mac con memoria unificada de 32 GB o superior; no se publican cifras de VRAM ni de memoria pico verificadas.
- No se publican GPU CUDA soportadas para esta variante; al ser un repo MLX, el despliegue con vLLM, llama.cpp o TGI no esta documentado.
- Latencia y throughput no disponibles. El drafter MTP indica soporte para decodificacion especulativa, pero el autor no reporta tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MLX-3bit (esta ficha) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, solo texto, 28,67 GB | Cuantizacion post-entrenamiento; KL media 0,2249, top-1 85,5% |
| Xylolabs Agent-Venus-35BA3B-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, solo texto, 35,73 GB | Mejor fidelidad (KL media 0,1305, top-1 89,3%) a cambio de 7 GB mas |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales, multimodal | Modelo base BF16; coste de memoria mayor |
| inclusionAI/Agent-Venus-125BA6B | 125B totales / 6B activos | no disponible | Apache 2.0 | Hugging Face, multimodal | Variante mayor sobre Qwen3.8-Flash-Next |

No se dispone de datos de rendimiento de capacidad del modelo base en la informacion proporcionada, por lo que la comparacion se limita a parametros, cuantizacion y licencia.

## Limitaciones y advertencias

- Cuantizacion con perdida: la KL media de 0,2249 y la coincidencia top-1 del 85,5% implican desviaciones medibles frente al BF16, especialmente en uso de herramientas (KL 0,5372) y textos largos (0,1384). Para tareas criticas puede ser preferible la variante de 4 bits.
- Solo texto: la cuantizacion no conserva capacidades multimodales del modelo base, segun la model card («text only»).
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Longitud de contexto no documentada en la informacion disponible, lo que impide evaluar casos de uso con ventanas prolongadas.
- Sesgos y alucinaciones: no se han publicado analisis especificos en la informacion disponible; el modelo es un agente que actua sobre herramientas y ficheros, por lo que errores de decision pueden tener efectos externos.
- Dependencia de software: requiere mlx-lm con el PR 2140 y, para decodificacion especulativa, oMLX 0.8.6rc1 o posterior; estos requisitos reducen la portabilidad fuera de Apple Silicon.
- Licencia Apache 2.0 (permite uso comercial), pero se debe consultar `LICENSE` y `NOTICE` del repo para condiciones y atribucion.
- Recuento de parametros sin verificar segun la informacion de Hugging Face; no se debe inferir VRAM a partir de el.
- El repo se creo el 28 de diciembre de 2026 con 0 descargas y 0 likes: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico: https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
