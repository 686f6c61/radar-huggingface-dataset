# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 es una cuantizacion de precision NVFP4 del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen, publicada por Xylolabs. No es un modelo entrenado desde cero, sino un checkpoint cuantizado con ModelOpt en formato W4A16_NVFP4 (pesos de 4 bits, activaciones de 16 bits), manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16. El resultado son 10,548 GB distribuidos en 3 shards, frente a los aproximadamente 28 GB del modelo BF16 original, lo que reduce drasticamente los requisitos de memoria para inferencia.

El modelo hereda las capacidades del Qwen2.5-Coder-14B-Instruct original: generacion de codigo, razonamiento sobre repositorios, math y soporte de tool calling, con una ventana de contexto de 32.768 tokens (ampliable a 131.072 mediante YaRN segun el modelo base). La relevancia de esta publicacion radica en que permite desplegar un modelo de codigo de 14B en hardware con VRAM limitada manteniendo una fidelidad alta respecto al BF16: la model card reporta una divergencia KL de 0,012 en WikiText-2 y un 94,77% de coincidencia top-1.

La licencia es Apache 2.0, igual que el modelo base, lo que facilita su uso comercial. El checkpoint esta pensado para entornos con GPUs NVIDIA que soporten NVFP4 (arquitecturas Blackwell y posteriores) o para pipelines de transformers con soporte de ModelOpt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado NVFP4 W4A16 |
| Parametros totales | 14B (heredados del modelo base; recuento sin verificar en la ficha de HF) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base; ampliable a 131.072 con YaRN) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); embed_tokens, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base Qwen2.5-Coder esta orientado a codigo y multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-14B-Instruct: un transformer decoder-only denso con atencion causal estandar, RoPE y las innovaciones habituales de la familia Qwen2 (QKV bias, RMSNorm, SwiGLU). El entrenamiento original del modelo base incluyo preentrenamiento sobre un corpus masivo con enfasis en codigo, seguido de instruccion tuning y alignment. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt en el esquema W4A16_NVFP4 sobre la revision `aedcc2d42b` del modelo base.

La innovacion tecnica de este checkpoint es precisamente el esquema de cuantizacion: NVFP4 emplea bloques de cuantizacion con escalas compartidas y microescalas para minimizar el error en pesos de 4 bits, mientras mantiene las activaciones en 16 bits para preservar la fidelidad numerica. Las capas mas sensibles (`embed_tokens`, `lm_head`, layer norms) se dejan en BF16. La model card documenta la fidelidad mediante divergencia KL y coincidencia top-1 frente al BF16 en tres conjuntos (WikiText-2, chat y texto held-out), con cero regresiones en la comprobacion de respuestas (31/33 frente a 31/33 del BF16).

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con especial enfasis en Python, JavaScript, TypeScript, Java, C++, Go y Rust.
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de tests.
- Razonamiento matematico y resolucion de problemas paso a paso.
- Soporte de tool calling y function calling, heredado del modelo base Instruct.
- Capacidad de agentes y razonamiento multi-paso, adecuada para pipelines que encadenan llamadas a herramientas.
- Generacion de texto general y conversacion multi-turno.
- Capacidades multilingues (el modelo base Qwen2.5 soporta decenas de idiomas, aunque la model card no detalla la lista).
- Relleno de codigo (fill-in-the-middle) segun las capacidades del modelo base Qwen2.5-Coder.
- No incluye vision ni audio.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y generar funciones completas con un contexto de 32.768 tokens, suficiente para incluir varios ficheros de un proyecto en la ventana y mantener coherencia entre ellos.
- Generacion de tests unitarios en CI/CD: integrado en pipelines que reciben un diff y generan pruebas automaticas, aprovechando el soporte de tool calling para invocar frameworks de test.
- Refactorizacion y migracion de codigo legacy: con contexto largo puede procesar modulos enteros y proponer cambios estructurales, reduciendo el coste de memoria frente al BF16 gracias a los 10,5 GB del checkpoint cuantizado.
- Atencion al cliente tecnica: gestion de conversaciones multi-turno sobre documentacion de APIs y resolucion de dudas de integracion, con capacidad de consultar herramientas externas mediante function calling.
- Agentes de automatizacion de tareas de desarrollo: encadenamiento de pasos (leer repositorio, identificar bug, proponer parche, ejecutar tests) gracias a las capacidades de razonamiento multi-paso.
- Despliegue en GPUs de consumo o nodos con VRAM limitada: al ocupar 10,5 GB, cabe en una RTX 4090 (24 GB) o incluso en GPUs de 16 GB con margen para el contexto KV, algo inviable con el BF16 de ~28 GB.
- Generacion de documentacion tecnica a partir de codigo fuente, con contexto suficiente para abarcar modulos completos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| Divergencia KL | 0,012107 | 0,010388 | 0,010525 |
| Coincidencia top-1 | 94,77% | 96,22% | 95,27% |
| Answer check | 31/33 | — | — |

El answer check compara contra el BF16 (31/33), con cero regresiones. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para este checkpoint cuantizado; para esos datos habria que consultar la model card del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,5 GB solo para pesos; anadir el cache KV. Con contexto de 32.768 tokens y atencion estandar, el cache KV puede anadir varios GB segun el batch.
- GPUs recomendadas: NVIDIA H200 (usada para las mediciones de la model card), H100, y GPUs Blackwell (B200) que soportan NVFP4 de forma nativa. En arquitecturas anteriores (Ampere, Ada) el soporte NVFP4 depende del runtime y puede requerir emulacion o no estar disponible.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB, siempre que el runtime soporte NVFP4.
- Opciones de despliegue: transformers (probado con `transformers 5.27.0` segun la model card), text-generation-inference (tag `text-generation-inference`), y pipelines compatibles con ModelOpt. No se documenta soporte de llama.cpp ni Ollama para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B | 32.768 | NVFP4 W4A16 (10,5 GB) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct (BF16) | 14B | 32.768 | BF16 (~28 GB) | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | BF16, GPTQ, AWQ, GGUF | apache-2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128.000 | BF16, GPTQ | deepseek-license | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de benchmarks de tareas en la informacion disponible para establecer una comparacion de rendimiento entre estos modelos. La ventaja principal del checkpoint NVFP4 es el tamano reducido (10,5 GB) frente al BF16, a costa de requerir hardware o runtime con soporte NVFP4.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar codigo o APIs inexistentes; requiere validacion en produccion.
- Sesgos: no se documentan sesgos especificos en la model card; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: la model card no detalla los idiomas soportados; el modelo base esta optimizado para codigo y su rendimiento en lenguas distintas del ingles puede variar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor.
- Dependencia de hardware: NVFP4 no esta soportado de forma nativa en todas las GPUs; en arquitecturas anteriores a Blackwell el rendimiento o la compatibilidad pueden verse afectados.
- Fidelidad: aunque la coincidencia top-1 es alta (94-96%), existe una divergencia pequena frente al BF16 que puede acumularse en generaciones largas o tareas de razonamiento complejo.
- Recuento de parametros sin verificar: la ficha de Hugging Face advierte que el recuento no esta verificado; el tamano real de pesos es 10,548 GB.
- Madurez: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision del modelo base: `aedcc2d42b622764e023cf882b6652e646b95671`
