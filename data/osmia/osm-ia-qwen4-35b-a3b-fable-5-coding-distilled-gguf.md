# OSMIA/OSM-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

OSM-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es un reempaquetado en formato GGUF del modelo Qwen4-35B-A3B-Fable-5-Coding-Distilled, un ajuste fino (LoRA de 1 época en BF16) sobre el modelo base Qwen/Qwen4-35B-A3B, destilado a partir de trazas de codificación y depuración generadas por el profesor Fable 5 (dataset DSFFGFG456/fable-5-coding-and-debugging-traces). Lo publica el usuario OSMIA en Hugging Face como re-upload del repositorio original de banyohavlusu23, con licencia Apache 2.0.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B). Su objetivo es reproducir localmente el flujo de trabajo de codificación y depuración del profesor Fable 5: leer el problema, razonar, corregir y explicar. El repositorio incluye 7 cuantizaciones GGUF (desde Q8_0 de 39,6 GB hasta IQ2_XXS de 13,7 GB) y el adaptador LoRA BF16 original.

Es relevante porque demuestra que un MoE de 35B con solo 3B activos puede ejecutarse en GPUs de consumo (incluso de 8 GB de VRAM con descarga de expertos a RAM) mediante llama.cpp, manteniendo un estilo de codificación destilado de un profesor de mayor capacidad y soporte nativo de tool calling en formato `<tool_call>` de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + adaptador LoRA BF16 (adapter_bf16.safetensors) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Dataset de destilacion | DSFFGFG456/fable-5-coding-and-debugging-traces |
| Tamano del repo | 157,6 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino nativo de 1 época con LoRA en BF16 sobre Qwen/Qwen4-35B-A3B, fusionado en FP32 a shards BF16 y exportado a GGUF. La arquitectura base es un transformer Mixture-of-Experts con 35.896.231.808 parámetros totales y aproximadamente 3B activos por token. Una particularidad técnica destacable es que Qwen4-35B-A3B incorpora una tabla de embeddings n-gram por capa (engram / PLE, `per_layer_token_embd.weight`) con 20.5B valores; como el ajuste fino no la modifica, los GGUF de este repositorio la omiten para ahorrar unos 22 GB por descarga y debe pasarse externamente con `--ple` en llama.cpp.

El entrenamiento se realizó sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, compuesto por trazas de codificación y depuración generadas por el profesor Fable 5. No se documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO. El repositorio incluye el adaptador LoRA BF16 (`adapter_bf16.safetensors`) para permitir fusionar el destilado en otras builds de Qwen4-35B-A3B.

## Capacidades

- Generación de texto con estilo de codificación y depuración destilado de Fable 5: leer el problema, razonar, corregir y explicar.
- Razonamiento y resolución de problemas de programación en flujos multi-paso.
- Tool calling / function calling nativo mediante el formato `<tool_call>` de Qwen4, compatible con `llama-server --jinja` y clientes OpenAI-compatible (OpenCode, Cline, Roo).
- Soporte para agentes y razonamiento multi-paso (tags: agentic, reasoning).
- Capacidades conversacionales (tag: conversational).
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Capacidades especiales: no se mencionan vision, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de codificación en IDE: el modelo puede integrarse en clientes OpenAI-compatible como Cline, Roo o OpenCode mediante `llama-server --jinja`, aprovechando el tool calling nativo en formato `<tool_call>` para leer archivos, editar código y ejecutar comandos durante sesiones de depuración.
- Depuración automática de errores: dado su entrenamiento en trazas de depuración de Fable 5, es adecuado para recibir un stack trace y un fragmento de código y devolver una hipótesis de causa raíz, un parche y una explicación del cambio.
- Agentes de refactorización multi-paso: con 3B parámetros activos y soporte de agentes, puede orquestar tareas de refactorización divididas en pasos (leer, analizar, editar, verificar) en pipelines locales sin depender de la nube.
- Ejecución en portátiles con GPU de 8 GB: con `Q4_K_M` y `--n-cpu-moe 99`, la atención se mantiene en GPU y los expertos en RAM del sistema (48 GB+), lo que permite usar el modelo en equipos de desarrollo modestos.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, el modelo permite asistencia de código sin enviar el código fuente a servicios externos.
- Evaluación de destilados y experimentación con LoRA: el adaptador `adapter_bf16.safetensors` incluido permite fusionar el destilado en otras builds de Qwen4-35B-A3B para comparar estilos de codificación o continuar el ajuste fino.
- Servidores de inferencia autoalojados: puede desplegarse con llama.cpp/llama-server en estaciones de trabajo de 48 GB+ VRAM con `Q8_0` para obtener la máxima calidad del destilado en un endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaños de archivo del repo): Q8_0 39,6 GB; Q6_K 30,5 GB; Q4_K_M 22,0 GB; IQ4_XS 19,7 GB; Q3_K_M 17,4 GB; IQ2_XS 14,7 GB; IQ2_XXS 13,7 GB. A estos tamaños hay que añadir el espacio de contexto/KV cache y, si se usa, la tabla engram.
- Tabla engram (obligatoria, pasada con `--ple`): Q8_0 de 21,8 GB (recomendada) o IQ4_NL de 11,5 GB; reside en RAM del sistema (`-ot per_layer_token_embd=CPU`), no en VRAM.
- GPU recomendadas por el autor: 48 GB+ VRAM para Q8_0; 32 GB para Q6_K; 24 GB para Q4_K_M; 20 GB para IQ4_XS; 16 GB para Q3_K_M con `--n-cpu-moe 8`.
- Cabe en GPU de consumo: sí, con configuraciones mixtas. En 12–16 GB o solo CPU se recomienda IQ2_XS/IQ2_XXS con tabla engram IQ4_NL; en portátil de 8 GB, Q4_K_M con `--n-cpu-moe 99` y 48 GB+ de RAM del sistema.
- Opciones de despliegue: llama.cpp / llama-server (`--jinja` para tool calling), compatible con endpoints OpenAI; no se documentan otros motores (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF + LoRA BF16 | Destilado de Fable 5 en codificacion/depuracion; requiere tabla engram externa |
| Qwen/Qwen4-35B-A3B (base) | 35,9B | ~3B | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin destilado de codificacion; misma arquitectura MoE |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones del base; incluye tabla engram IQ4_NL reutilizable con `--ple` |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF + LoRA BF16 | Repositorio original del que este es re-upload |

## Limitaciones y advertencias

- La tabla engram (`per_layer_token_embd.weight`) se omite en los GGUF de este repo; sin descargarla y pasarla con `--ple`, llama.cpp no arranca. Hay que presupuestar 21,8 GB (Q8_0) o 11,5 GB (IQ4_NL) de RAM del sistema adicional.
- El modelo es un re-upload de terceros (OSMIA sobre banyohavlusu23); el autor original de la ficha no es el desarrollador del modelo base ni del destilado, por lo que la trazabilidad y el soporte pueden ser limitados.
- No se documentan idiomas soportados; el comportamiento multilingüe no está verificado.
- No se han publicado benchmarks, por lo que el rendimiento real frente al base o a otros destilados de codificación no está cuantificado.
- Riesgo de alucinación en código y explicaciones: al ser un destilado de trazas de un profesor, puede reproducir errores o estilos del profesor sin verificación; conviene validar el código generado en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B y el dataset de destilación tengan condiciones compatibles.
- El tamaño del repo (157,6 GB) implica descargas grandes si se quieren todas las cuantizaciones; conviene descargar solo la cuantización y la tabla engram necesarias.
- Al requerir una tabla engram externa y flags específicos (`--ple`, `--n-cpu-moe`, `-ot per_layer_token_embd=CPU`), la configuración de despliegue es más compleja que la de un GGUF estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Repositorio original (re-upload): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones Unsloth (tabla engram IQ4_NL): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Coleccion Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Coleccion Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Coleccion Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Discord del re-uploader: https://discord.gg/hKrYsatX9X
