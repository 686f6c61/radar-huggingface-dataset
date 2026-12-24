# zhyGuGu/Tacit-Qwen3-8B-r256

## Resumen

Tacit-Qwen3-8B-r256 es un adaptador de parametros entrenado con el metodo Tacit para internalizar documentos en el modelo base Qwen/Qwen3-8B mediante pases forward sin retropropagacion. Lo desarrollan Zhiyuan Gu, Xinxin Hu y colaboradores de Xiaohongshu y Georgia Institute of Technology, y se publica junto al articulo arXiv:2612.23880, "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization".

El adaptador (rank r=256 y K=4 pasos internos con blanqueado) permite compilar un documento en un estado por documento de 75,5 MB en BF16, constante hasta mas de 60K tokens, y responder preguntas sobre el sin retener el documento ni su cache KV. Resuelve el problema de la internalizacion de documentos largos con un coste de memoria acotado: el peso del escritor compartido ocupa 1,21 GB y el pico de compilacion medido en H800 es de 21,8 GiB.

Es relevante porque propone un paradigma de test-time training en modo solo forward (sin backpropagation) sobre un host congelado, con metrica propia de F1 y Binding. El modelo base Qwen3-8B se carga por separado desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Tacit (TacitWriter) sobre Qwen/Qwen3-8B congelado; formato tacit_writer_v1 |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el estado por documento es constante hasta 60K+ tokens |
| Tipos de cuantizacion | No disponible; pesos del escritor en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo base Qwen/Qwen3-8B bajo Apache-2.0) |
| Formato de pesos | safetensors (model.safetensors, BF16) y tacit_config.json |

## Arquitectura y entrenamiento

Tacit es un esquema de meta-aprendizaje y test-time training en modo forward-only. El host, Qwen/Qwen3-8B, permanece congelado con el modo thinking desactivado; el componente entrenado es un TacitWriter compartido de rango 256 que ejecuta K=4 pasos internos con blanqueado. La compilacion de un documento produce un estado por documento B en BF16 de 75,5 MB, que se usa como adaptador (LoRA) en la generacion, de modo que las preguntas se responden sin conservar el documento original ni su cache KV.

El entrenamiento se describe en el articulo como aprendizaje a partir de un gradiente pobre para la internalizacion de documentos en modo forward-only. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Los pesos publicados ocupan 1,21 GB en BF16 con el identificador de formato tacit_writer_v1.

## Capacidades

- Compilacion de documentos extensos (hasta 60K+ tokens) en un estado por documento de tamano constante (75,5 MB en BF16).
- Respuesta a preguntas sobre el documento compilado sin retener el documento ni su cache KV.
- Internalizacion en modo forward-only, sin retropropagacion durante la compilacion.
- Integracion como adaptador LoRA sobre Qwen/Qwen3-8B congelado.
- Evaluacion con metricas propias F1 y Binding en dominios in-domain, LongBench y cross-domain.
- Capacidades de generacion de texto heredadas del host Qwen3-8B (modo thinking desactivado en esta configuracion).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion sobre documentacion tecnica extensa: se compila el manual o la base de conocimiento en un estado B de 75,5 MB y se responde a consultas sin reenviar el documento en cada peticion, lo que reduce el coste de cache KV hasta 60K+ tokens.
- Analisis de contratos y documentacion legal: se internaliza el contrato y el modelo responde sobre clausulas concretas manteniendo el estado constante, adecuado para flujos de revision por lotes.
- Procesamiento de informes financieros o regulatorios largos: la compilacion forward-only permite ingerir el documento una vez y consultar multiples preguntas sin backpropagation.
- Sistemas de QA sobre corpus internos: el estado por documento de 75,5 MB se almacena por documento y se reutiliza en consultas posteriores, util para bases de conocimiento corporativas.
- Investigacion en test-time training: sirve como referencia reproducible con configuracion r=256 y K=4 para estudiar internalizacion forward-only.
- Despliegue con huella de memoria acotada: el pico de compilacion de 21,8 GiB en H800 hasta 60K tokens permite operar sobre documentos largos en GPUs de un solo nodo.

## Benchmarks y rendimiento

| Benchmark | F1 | Binding |
|---|---|---|
| In-Domain Val | 56,15 | 37,92 |
| In-Domain Test | 53,83 | 40,51 |
| LongBench Zero-Shot | 24,45 | 9,72 |
| Cross-Domain Zero-Shot | 45,07 | 36,17 |
| Media de 4 benchmarks | 44,87 | 31,08 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas F1 y Binding son las definidas por los autores del articulo.

## Requisitos de hardware

- Pico de compilacion medido: 21,8 GiB en H800 hasta 60K tokens.
- Pesos del escritor compartido: 1,21 GB en BF16; el modelo base Qwen/Qwen3-8B se carga aparte en BF16.
- Estado por documento: 75,5 MB en BF16, constante hasta 60K+ tokens.
- GPU recomendadas: H800 segun la medicion publicada; GPU de datacenter con al menos 24-32 GiB de VRAM para el host Qwen3-8B en BF16 mas el escritor y el estado.
- No se confirma compatibilidad con GPU de consumo en la informacion disponible.
- Opciones de despliegue: repositorio oficial tacit con PyTorch y transformers; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado resultados de modelos comparables de la misma categoria (internalizacion de documentos o test-time training forward-only) en la informacion disponible.

## Limitaciones y advertencias

- El modelo base Qwen/Qwen3-8B se distribuye bajo Apache-2.0; el adaptador bajo MIT, pero el uso combinado queda sujeto a ambas licencias.
- El modo thinking del host esta desactivado en esta configuracion.
- El rendimiento en LongBench zero-shot es bajo (F1 24,45, Binding 9,72) frente a in-domain y cross-domain, lo que indica degradacion fuera de dominio.
- Los pesos del escritor son especificos de r=256 y K=4; otras configuraciones del articulo no estan cubiertas por estos pesos.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- El proyecto no tiene descargas ni likes registrados en el momento de la consulta; es un modelo reciente (creado el 15 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Qwen3-8B-r256
- Articulo: https://arxiv.org/abs/2612.23880
- PDF: https://arxiv.org/pdf/2612.23880
- Repositorio de codigo: https://github.com/zhyGuGu/Tacit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
