# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Qwen2.5-7B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen2.5-7B realizada por Xylolabs, especificamente empaquetada en formato MLX para ejecucion nativa en Apple Silicon. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de 7.000 millones de parametros orientado a generacion de texto y conversacion, y esta cuantizacion lo reduce a un repositorio de 4,4 GB, permitiendo su despliegue en equipos Mac con 16 GB o mas de memoria unificada.

La relevancia de esta variante radica en su estrategia de cuantizacion: Xylolabs emplea una mezcla de precisiones (4, 6 y 8 bits) con cuantizacion affine de grupo 64 y parametros de normalizacion/escala en BF16, lo que segun la documentacion del autor mantiene una divergencia KL media de 0,0329 y una coincidencia top-1 del 91,15 % frente a la referencia BF16 en WikiText-2. Esto la convierte en una opcion practica para inferencia local en portatiles Apple sin renunciar demasiado a la fidelidad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7B (modelo base Qwen2.5-7B; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen2.5-7B es un transformer denso con atencion por ventanas y mecanismos de atencion multi-cabeza clasicos de la familia Qwen2, entrenado por Alibaba sobre un corpus a gran escala; esta variante no modifica la arquitectura, solo cuantiza los pesos para su ejecucion con la libreria mlx-lm en Apple Silicon.

La cuantizacion aplicada por Xylolabs utiliza cuantizacion Obstrusive? (OBS, segun la model card) con precisión mixta 4-bit/6-bit/8-bit, granularidad de grupo 64 y parametros auxiliares (normas, escalas y sesgos) mantenidos en BF16. El autor reporta mediciones de fidelidad frente al modelo BF16 de referencia en WikiText-2 y en prosa reservada, presentadas en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas heredados del modelo base Qwen2.5-7B.
- Generacion de codigo (capacidad del modelo base).
- Soporte multilingue: no disponible en la informacion de esta ficha.
- Tool calling / function calling: no confirmado en la informacion proporcionada (capacidad del modelo base no verificada aqui).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Inferencia local en portatiles Mac: con 16 GB de memoria unificada, un MacBook Air o Mac mini puede ejecutar el modelo con contexto de 32K, lo que permite disponer de un asistente de texto sin conexion y sin dependencia de la nube.
- Prototipado de aplicaciones conversacionales en desarrollo: al ejecutarse con `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-MLX-4bit`, el modelo sirve para iterar rapidamente sobre prompts y flujos conversacionales en entornos de desarrollo Mac.
- Generacion de texto en entornos con requisitos de privacidad: al correr completamente en local con pesos de 4,4 GB, evita el envio de datos a servicios externos, adecuado para borradores y resumenes de documentos sensibles.
- Asistente de documentacion tecnica: la ventana de 32K permite procesar fragmentos largos de documentacion o codigo para tareas de explicacion y resumen.
- Educacion y experimentacion: el bajo requisito de memoria (16 GB) facilita que estudiantes y desarrolladores evalúen un modelo de 7B en hardware personal, comparando su comportamiento con las versiones 8-bit o BF16.
- Integracion en pipelines de desarrollo con mlx-lm: al ser compatible con la libreria oficial de Apple, puede incorporarse en scripts de generacion de texto dentro de flujos de trabajo en macOS, siempre que no se requiera tool calling verificado.

## Benchmarks y rendimiento

La model card del autor publica medidas de fidelidad de cuantizacion (divergencia KL y coincidencia top-1) frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,032929 | 91,15 % | 0,015313 | 93,55 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,0011958 | 97,73 % | 0,0008722 | 97,99 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,4 GB de pesos en 4 bits; el autor indica ejecucion con contexto de 32K en equipos desde 16 GB de memoria unificada.
- GPU/equipos recomendados (segun la model card): MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- Cabe en GPU consumer: si, en Apple Silicon con 16 GB o mas; no esta pensado para GPUs NVIDIA/AMD al estar empaquetado en MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-7B-MLX-4bit --prompt "Hello"`). No hay soporte documentado en la informacion disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Diferencia clave |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7B (base) | 32K | safetensors MLX 4-bit | Apache 2.0 | 4,39 GB, KL 0,0329 en WikiText-2 |
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B (base) | 32K | safetensors MLX 8-bit | Apache 2.0 | 8,09 GB, KL 0,0012, top-1 97,73 % |
| Qwen/Qwen2.5-7B (BF16) | 7B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |

Otras alternativas de cuantizacion GGUF del mismo modelo base no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: KL de 0,0329 y coincidencia top-1 del 91,15 % en WikiText-2, inferior al 8-bit (KL 0,0012, top-1 97,73 %).
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA, llama.cpp u Ollama.
- Los idiomas soportados no estan disponibles en la informacion de esta ficha.
- Riesgo de alucinacion inherente a un modelo de 7B; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen2.5-7B (tambien Apache 2.0 segun los metadatos).
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos o VRAM a partir de ese dato.
- No hay evidencia en la informacion proporcionada sobre soporte de tool calling o modo de razonamiento extendido en esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: ./BENCHMARKS.md (en el repositorio del modelo)
