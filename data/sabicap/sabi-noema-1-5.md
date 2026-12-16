# sabicap/sabi-noema-1.5

## Resumen

Sabi-Noema-1.5 es un modelo de lenguaje de 27B parametros desarrollado por Sabi (autoria de Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee) mediante un finetune del modelo base Qwen3.8-27B. Su propuesta central es aplicar una modificacion arquitectonica denominada LoopRes (`R=2`), que anade una segunda pasada enrutada a traves de las capas intermedias con cache KV y estados Gated DeltaNet independientes por pasada, manteniendo el contexto nativo de 256K tokens del modelo base. Se distribuye en BF16 y GGUF bajo licencia Apache 2.0.

El modelo esta orientado a tareas agenticas y de programacion de largo horizonte: su post-entrenamiento prioriza la verificacion, la escritura de tests y la iteracion sobre feedback, lo que se traduce en sesiones autonomas de varias horas en entornos como Terminal-Bench 2.1. Ademas, incluye 23 tensores de router en FP32 bajo `loopres_adapter/` y es compatible con decodificacion especulativa DFlash2 sin reentrenamiento.

Es relevante ahora porque compite en la franja sub-30B con modelos como Qwen3.8-27B, Inkling 2 Mini y Gemma 4 31B, y segun los datos publicados por el autor supera a los dos ultimos en todas las filas reportadas de su tabla de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (Gated DeltaNet) y LoopRes (`R=2`), derivada de Qwen3.8-27B |
| Parametros totales | 27B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | BF16 y GGUF (variantes GGUF disponibles en repo aparte) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF; router en FP32 (`loopres_adapter/`) |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B (64 capas, 256K de contexto nativo) y le aplica LoopRes con `R=2`: una segunda pasada enrutada por las capas intermedias, con cache KV separada por pasada y estados Gated DeltaNet propios. Los 23 tensores del router se distribuyen en FP32 dentro del directorio `loopres_adapter/`. La combinacion de atencion hibrida (Gated DeltaNet) con el loop enrutado es la innovacion tecnica principal del modelo.

El proceso de post-entrenamiento parte de Sabi-Noema: se entrena el router y se realiza supervised fine-tuning sobre datos open source y sinteticos internos, seguido de model merging. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. El enfasis del entrenamiento esta en verificacion, testing y exploracion del espacio de diseno, orientado a runs multi-turno largos. El modelo es compatible con el draft model `incoai/Qwen3.8-27B-DFlash2` para decodificacion especulativa sin reentrenamiento, aunque ese draft fue entrenado para el Qwen3.8-27B sin loop.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Programacion y ingenieria de software: resolucion de tareas de terminal, cross-compilacion, compilacion de proyectos complejos desde fuente.
- Uso de herramientas (tool calling / function calling), con soporte de llamadas paralelas y multi-turno.
- Comportamiento agentico y razonamiento multi-paso en sesiones prolongadas (episodios de cientos de pasos).
- Razonamiento de contexto largo (hasta 256K tokens).
- Instrucciones y seguimiento de instrucciones (IFBench).
- Capacidades multilingues en tareas de SWE (SWE-bench Multilingual), aunque el listado de idiomas no esta disponible.
- Compatibilidad con decodificacion especulativa DFlash2 para acelerar la inferencia.

## Casos de uso

- Agentes de ingenieria de software autonoma: ejecutar tareas de compilacion, testing y verificacion en entornos de terminal durante horas, aprovechando su disciplina de verificacion y su capacidad de iterar sobre feedback en runs multi-turno largos.
- Asistente de programacion en IDE y pipelines de CI/CD: el soporte de tool calling y la ventana de 256K permiten integrarlo en flujos donde debe leer repositorios completos, ejecutar comandos y corregir errores de forma iterativa.
- Automatizacion de tareas de terminal (Terminal-Bench): scripts de administracion de sistemas, compilaciones cruzadas y tareas de build complejas donde el modelo debe mantener el estado a lo largo de muchos episodios.
- Atencion al cliente con uso de herramientas: conversaciones multi-turno con llamadas a APIs internas (τ²-bench), gracias a su rendimiento en tool use y su ventana de contexto amplia.
- Analisis y razonamiento sobre documentos largos: tareas de long-context reasoning (AA-LCR) como revision de contratos, analisis de codigo base extenso o sintesis de documentacion tecnica.
- Generacion de codigo asistida con verificacion: el modelo escribe tests y comprueba resultados antes de dar una solucion por buena, lo que reduce el riesgo de commits prematuros en entornos de produccion.
- Orquestacion de agentes con MCP: integracion en flujos que requieren llamadas a servidores MCP locales (MCPMark) y coordinacion de multiples herramientas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todos los modelos, salvo Gemma 4 31B y Beam 1.0, se evaluaron con el mismo harness por benchmark (Terminal-Bench 2.1 bajo `terminus-2`, DeepSWE bajo `mini-swe-agent`). Los modelos cerrados se ejecutaron via OpenRouter con maximo esfuerzo de razonamiento.

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78.7 | 73.0 | 68.5 | 71.6 | 43.4 | **80.1** | 71.9 | 70.8 |
| DeepSWE | 50.4 | 42.5 | 52.7 | 48.2 | 0.3 | 44.4 | **62.0** | 51.3 |
| SWE-bench Multilingual | 77.3 | 70.0 | **79.1** | 73.7 | 43.0 | 78.0 | 70.7 | 79.0 |
| LiveCodeBench v6 | 87.4 | **90.3** | 78.3 | 82.3 | 80.0 | - | 88.6 | 76.6 |
| GPQA-Diamond | **90.9** | 90.4 | 86.6 | 86.6 | 85.7 | 90.5 | 89.4 | 89.4 |
| Long-context reasoning (AA-LCR) | **83.0** | 82.0 | 82.3 | 80.0 | 69.7 | 79.3 | **83.0** | 81.0 |
| Instruction following (IFBench) | 79.3 | **83.7** | 54.3 | 72.7 | - | - | 70.3 | 66.7 |
| τ²-bench | **92.1** | 83.8 | 80.6 | 86.3 | 76.9 | - | 73.0 | 86.0 |
| BFCL v4 parallel | 81.8 | 84.6 | **86.4** | 81.1 | - | - | 73.9 | 83.9 |
| BFCL v4 multi-turn | 55.3 | **58.0** | 56.5 | 34.6 | - | - | 43.0 | 48.9 |
| MCPMark (55 local tasks) | 76.4 | 74.1 | **83.6** | 70.9 | - | - | 72.7 | 67.3 |
| Flagged as Chinese state propaganda (%) ↓ | 0.07 | 20.6 | 17.4 | 0.20 | - | - | 0.02 | **0.00** |
| Factuality score ↑ | 59.3 | 45.5 | 41.8 | 33.7 | - | - | **66.9** | 51.9 |

Segun el autor, Sabi-Noema-1.5 supera a Inkling 2 Mini y Gemma 4 31B en todas las filas reportadas, y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad. Tambien se reportan dos ejecuciones largas en Terminal-Bench 2.1 sin limite de 2 horas: 5.45 horas (193 episodios) compilando y verificando CompCert desde fuente, y 9.73 horas (209 episodios) en `make-doom-for-mips` hasta renderizar un frame que pasa el 95% de similitud de referencia.

## Requisitos de hardware

- VRAM estimada: no se proporciona una tabla de VRAM por cuantizacion en la informacion disponible. El repo ocupa 109.5 GB, lo que corresponde a pesos BF16 de un modelo de ~27B junto con los tensores del adaptador LoopRes.
- GPU recomendadas: se menciona 1x B200 en BF16 para las mediciones de decodificacion especulativa. No se detallan otras GPU recomendadas.
- Consumer GPU: no disponible. El tamano del repo (109.5 GB) sugiere que en BF16 no cabe en GPU de consumo; las variantes GGUF del repo `sabicap/sabi-noema-1.5-GGUF` estan pensadas para llama.cpp y podrian reducir el requisito, pero no se publican cifras concretas.
- Opciones de despliegue: vLLM y SGLang para pesos BF16; llama.cpp para los pesos GGUF. Tambien se mencionan servidores de inferencia locales AMD Strix Halo y Gorgon Halo.
- Latencia y throughput: en 1x B200 en BF16 con DFlash2 y `k=7` tokens draft por paso, genera 3.93 tokens por paso de verificacion de media, lo que supone 2.95x de decodificacion mas rapida por peticion y 2.10x de throughput a concurrencia 16. En servidores locales AMD Strix Halo y Gorgon Halo decodifica a 12-13 tok/s nativos y 36-40 tok/s con DFlash2. No se publican cifras de latencia sin DFlash2 en B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Sabi-Noema-1.5 | 27B | 256K | Apache 2.0 | Pesos abiertos (BF16 y GGUF) | Terminal-Bench 2.1: 78.7; GPQA-Diamond: 90.9; τ²-bench: 92.1 |
| Qwen3.8-27B (base) | 27B | 256K | No disponible en la informacion | Pesos abiertos | Terminal-Bench 2.1: 73.0; LiveCodeBench v6: 90.3; IFBench: 83.7 |
| Inkling 2 Mini | No disponible | No disponible | No disponible | Pesos abiertos | Terminal-Bench 2.1: 71.6; DeepSWE: 48.2; τ²-bench: 86.3 |
| Gemma 4 31B | 31B | No disponible | No disponible | Pesos abiertos (Google) | Terminal-Bench 2.1: 43.4; GPQA-Diamond: 85.7; DeepSWE: 0.3 |
| Qwen4 35B-A3B | 35B totales (MoE) | No disponible | No disponible | Pesos abiertos | Terminal-Bench 2.1: 68.5; SWE-bench Multilingual: 79.1; MCPMark: 83.6 |

Sabi-Noema-1.5 destaca frente a Qwen3.8-27B en Terminal-Bench 2.1 (+5.7), DeepSWE (+7.9), SWE-bench Multilingual (+7.3) y τ²-bench (+8.3), aunque queda por debajo en LiveCodeBench v6 (-2.9), IFBench (-4.4) y BFCL v4 multi-turn (-2.7). Frente a Qwen4 35B-A3B, el modelo de Qwen es superior en SWE-bench Multilingual, BFCL v4 parallel y MCPMark.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor reporta un factuality score de 59.3 en Nous Research Propaganda Eval, por debajo de GPT-6 Luna (66.9) y por encima de Qwen3.8-27B (45.5). No es un modelo libre de alucinaciones.
- Sesgos conocidos: la evaluacion de propaganda estatal china reporta un 0.07% de respuestas marcadas, frente al 20.6% del modelo base Qwen3.8-27B; no se detallan otros sesgos.
- Idiomas: la lista de idiomas soportados no esta disponible; solo hay evidencia indirecta de capacidades multilingues via SWE-bench Multilingual.
- Contexto: el contexto nativo es de 256K, pero el rendimiento en tareas de contexto largo (AA-LCR 83.0) no garantiza calidad uniforme en toda la ventana.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia, cuyo texto no se reproduce en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- Dependencia de LoopRes: el modelo requiere los 23 tensores del router en FP32 (`loopres_adapter/`) y el soporte de la arquitectura loop en el runtime de inferencia; no es un transformer estandar.
- Decodificacion especulativa: el draft model DFlash2 fue entrenado para el Qwen3.8-27B sin loop, por lo que su compatibilidad con LoopRes es declarada por el autor pero no se detallan posibles degradaciones de calidad.
- Evaluacion: los benchmarks de modelos cerrados se ejecutaron via OpenRouter con maximo esfuerzo de razonamiento, y los de Gemma 4 31B y Beam 1.0 provienen de model cards de terceros con setups de evaluacion que pueden variar; las comparaciones no son estrictamente homogeneas.
- Recuento de parametros no verificado: el dato de 27B procede del nombre del modelo base, no de un recuento verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabicap/sabi-noema-1.5
- Pesos GGUF: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo predecesor (Sabi-Noema): https://huggingface.co/sabicap/sabi-noema
- Draft model DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Blog de lanzamiento: https://www.sabi.com/blog/sabi-noema-1-5
- Paper de LoopRes: https://arxiv.org/abs/2611.31094
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
