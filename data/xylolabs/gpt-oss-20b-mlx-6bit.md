# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo openai/gpt-oss-20b, desarrollado originalmente por OpenAI y convertido por Xylolabs. El modelo original es un transformer MoE (mixture of experts) de aproximadamente 21.000 millones de parametros totales con unos 3.600 millones de parametros activos por token, disenado para razonamiento, tareas agenticas y casos de uso generales de desarrollador. OpenAI publico tanto el peso como la receta de cuantizacion MXFP4 de los pesos del MoE, lo que permite ejecutar el modelo dentro de unos 16 GB de memoria.

En esta variante, Xylolabs aplica cuantizacion OBS/GPTQ a las capas de atencion y al `lm_head` en 6 bits afines, mantiene los expertos en MXFP4 nativo (4 bits, group size 32) de forma bit-exacta respecto al original, y conserva embeddings y router en 8 bits. El resultado ocupa 11,8 GB en disco en formato safetensors, con una perdida de divergencia KL frente al modelo de referencia de 0,064 en WikiText-2 y 0,087 en chats, y una tasa de acierto de 7/7 en una prueba de chat greedy. Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento de ~21B parametros en hardware Apple Silicon (serie M) usando mlx-lm, con una licencia Apache 2.0 permisiva para uso comercial y un equilibrio entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con attention sinks |
| Parametros totales | ~21B (modelo base gpt-oss-20b; recuento del hub sin verificar) |
| Parametros activos | ~3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (gs=64) OBS/GPTQ en atencion y `lm_head`; expertos en MXFP4 nativo (4-bit, gs=32); 8-bit affine en embeddings y router; BF16 en RMSNorms, attention sinks y biases |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (library `mlx`) |
| Tamano del repo | 11,8 GB |
| Herramienta de ejecucion | mlx-lm (`mlx_lm.generate`) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 3,6B de sus ~21B parametros por token. Incorpora mecanismos de attention sinks y normas RMSNorm, y fue entrenado con la "harmony response format" de OpenAI, un formato de mensajes estructurados que el modelo espera en sus prompts; segun la model card original, el modelo no funciona correctamente fuera de ese formato. OpenAI realizo cuantizacion MXFP4 de los pesos MoE como parte del post-entrenamiento y realizo todas las evaluaciones con esa cuantizacion.

La variante de Xylolabs aplica cuantizacion post-entrenamiento basada en OBS/GPTQ sobre las capas de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y sobre `lm_head` a 6 bits con group size 64, mientras preserva exactamente los pesos MXFP4 de los expertos (group size 32) y aplica 8 bits a embeddings y al router. Los RMSNorms, biases y attention sinks permanecen en BF16 sin perdida. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, ni si hubo RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idiomas adicionales no disponibles).
- Razonamiento configurable: la model card original menciona tres niveles de esfuerzo de razonamiento (bajo, medio, alto).
- Cadena de pensamiento completa accesible via etiquetas think (segun la model card de OpenAI; no estan pensadas para mostrarse al usuario final).
- Tool calling y function calling nativos, en el formato harmony de OpenAI.
- Capacidades agenticas: navegacion web, ejecucion de codigo Python y salidas estructuradas, segun la model card original.
- Fine-tuning permitido por licencia Apache 2.0 (aunque esta variante MLX-6bit no ha sido pensada necesariamente para fine-tuning; el modelo base si lo esta).
- Soporte de cuantizacion adicional (la ficha del repo presenta variantes 4-bit y 8-bit con tamanos 11,47 GB y 12,08 GB respectivamente).

## Casos de uso

- Ejecucion local en Mac Apple Silicon: al estar empaquetado en mlx-lm y ocupar 11,8 GB, permite razonar, generar codigo y mantener conversaciones en un MacBook o Mac Studio con 16-32 GB de memoria unificada, sin GPU dedicada.
- Asistentes agenticos en local: soporta tool calling y salidas estructuradas en formato harmony, lo que permite construir agentes locales que invocan funciones, navegan y ejecutan codigo Python sin depender de APIs externas.
- Generacion de codigo en un IDE o pipeline local: el modelo base destaca en codigo y razonamiento; la variante 6-bit mantiene un top-1 del 83,55 % en WikiText-2 y 84,29 % en chat respecto al original, suficiente para autocompletado y refactorizacion asistida en local.
- Depuracion y trazabilidad de razonamiento: las etiquetas think exponen la cadena de pensamiento, util para analizar por que el modelo tomo una decision y para construir herramientas de auditoria en pruebas internas.
- Experimentacion con arquitecturas MoE cuantizadas: util como referencia practica de cuantizacion mixta (MXFP4 nativo en expertos + 6-bit GPTQ en atencion), para investigadores que estudian el impacto de la cuantizacion en calidad frente al modelo original.
- Prototipado de clasificadores o evaluadores con salidas estructuradas: la combinacion de salidas JSON y razonamiento permite usarlo como juez o extractor en pipelines locales de evaluacion, sin costo de API.
- Despliegue en entornos con requisitos de privacidad: al ser pesos abiertos y ejecutarse localmente, encaja en flujos donde los datos no pueden salir de la maquina (documentos internos, codigo propietario).

## Benchmarks y rendimiento

Resultados publicados por Xylolabs frente al modelo original (expertos MXFP4 nativos + capas no expertas BF16) medidos en mlx-lm:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (esta) | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada concretamente.

## Requisitos de hardware

- Huella de pesos: 11,8 GB en safetensors MLX; segun la model card original de OpenAI, gpt-oss-20b se ejecuta en unos 16 GB de memoria con cuantizacion MXFP4, por lo que esta variante 6-bit encaja en el mismo perfil.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 o M4 y variantes Pro/Max/Ultra) con al menos 16 GB de memoria unificada es el objetivo natural para MLX; el formato no esta pensado para CUDA.
- Cabe en consumer GPU: si, en Mac con 16-32 GB de memoria unificada. No aplica a GPUs Nvidia consumer por el formato MLX (seria necesario reconvertir o usar la version original Transformers).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-6bit --prompt "Hello"`). Para servidores en CUDA habria que usar el modelo base `openai/gpt-oss-20b` con Transformers o vLLM; no hay soporte documentado de llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-6bit | ~21B totales, ~3,6B activos | no disponible | MLX safetensors, 6-bit GPTQ + MXFP4 | Apache 2.0 | Variante para Apple Silicon, 11,77 GB |
| Xylolabs/gpt-oss-20b-MLX-8bit | ~21B totales, ~3,6B activos | no disponible | MLX safetensors, 8-bit | Apache 2.0 | 12,08 GB; mejor KL (0,051) que 6-bit |
| Xylolabs/gpt-oss-20b-MLX-4bit | ~21B totales, ~3,6B activos | no disponible | MLX safetensors, 4-bit | Apache 2.0 | 11,47 GB; peor KL (0,090) |
| openai/gpt-oss-20b | ~21B totales, ~3,6B activos | no disponible | Transformers safetensors, MXFP4 nativo | Apache 2.0 | Modelo base oficial; requiere ~16 GB con cuantizacion MXFP4 |
| openai/gpt-oss-120b | ~117B totales, ~5,1B activos | no disponible | Transformers safetensors, MXFP4 nativo | Apache 2.0 | Version mayor, disenada para una GPU H100 de 80 GB |

No hay datos en la informacion disponible sobre otros modelos comparables de terceros del mismo tamano (p. ej., Llama o Qwen) con los que contrastar esta variante.

## Limitaciones y advertencias

- Requiere usar el formato harmony de OpenAI: segun la model card original, fuera de ese formato el modelo no funciona correctamente; hay que aplicar el chat template o el paquete `openai-harmony`.
- La cuantizacion a 6 bits introduce una divergencia medible frente al original (KL de 0,064 en WikiText-2, top-1 83,55 %); quien necesite maxima fidelidad deberia usar la variante 8-bit o el modelo base.
- La variante 6-bit no es compatible con GPUs Nvidia; esta orientada a Apple Silicon (MLX).
- La cadena de pensamiento (etiquetas think) no deberia mostrarse al usuario final segun la model card original.
- No hay datos de sesgos, idiomas soportados ni del comportamiento del modelo fuera del ingles en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas especificas para esta variante; el comportamiento heredado del base debe validarse antes de poner en produccion.
- La ficha del hub no verifica el recuento de parametros; el tamano del repo (11,8 GB) es el dato mas fiable para estimar recursos.
- Licencia Apache 2.0 permite uso comercial y modificaciones; no hay restricciones copyleft documentadas, pero conviene revisar la `LICENSE` del repo para detalles sobre atribuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper (model card arxiv): https://arxiv.org/abs/2508.10925
- Pagina del modelo en OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guia gpt-oss (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Repositorio harmony: https://github.com/openai/harmony
- Sitio de gpt-oss: https://gpt-oss.com
- BENCHMARKS.md del repo: ./BENCHMARKS.md (referenciado en la model card, dentro del repositorio en Hugging Face)
