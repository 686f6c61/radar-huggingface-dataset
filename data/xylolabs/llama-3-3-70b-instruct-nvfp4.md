# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen

Xylolabs/Llama-3.3-70B-Instruct-NVFP4 es una cuantizacion de precision NVFP4 (formato de 4 bits con micro-escalas E4M3) del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso en memoria del modelo original de 141,11 GB en BF16 a 42,71 GB, manteniendo una fidelidad de salida muy alta respecto al modelo de referencia. Se distribuye en 9 shards de safetensors y utiliza el formato compressed-tensors con esquema W4A16 (pesos a 4 bits, activaciones a 16 bits).

El modelo base, Llama 3.3 70B Instruct, es un transformer denso de 70 mil millones de parametros desarrollado por Meta, orientado a generacion de texto, razonamiento, codigo y conversacion multi-turno, con una ventana de contexto de 128 000 tokens. Esta version cuantizada conserva la tokenizacion, el chat template y el comportamiento conversacional del original, por lo que es un sustituto directo en pipelines existentes que ya sirvan Llama 3.3 70B.

La relevancia de esta ficha radica en que NVFP4 es un formato nativo de las GPU NVIDIA Blackwell y esta soportado en Hopper y Ada mediante kernels de vLLM, lo que permite desplegar un modelo de 70B en una sola GPU de 48-80 GB con un coste de memoria aproximadamente 3,3 veces menor que BF16. La model card reporta una divergencia KL media de 0,0419 frente al BF16 y un 93,50% de coincidencia top-1, lo que lo hace adecuado para produccion cuando el presupuesto de VRAM es limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), decoder-only |
| Parametros totales | 70 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits E2M1 con micro-escalas E4M3, group_size=16); embeddings, lm_head y RMSNorm en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta principalmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (compressed-tensors), 9 shards, 42,71 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 70B parametros con atencion por grupos (GQA) y RoPE, entrenado por Meta con un corpus multilingue a gran escala y posteriormente alineado mediante RLHF y DPO para instrucciones y conversacion. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento a los 560 pesos lineales de atencion y MLP, convirtiendolos a 4 bits E2M1 con micro-escalas E4M3 de grupo 16. Los embeddings de tokens, la cabeza lm_head y todas las normalizaciones RMSNorm se mantienen en BF16 exacto respecto al checkpoint upstream, lo que preserva la fidelidad en las capas mas sensibles.

La innovacion tecnica principal es el uso de NVFP4, un formato de coma flotante de 4 bits disenado para acelerar matmul en hardware NVIDIA reciente (Blackwell nativo, Hopper y Ada via kernels de vLLM). El esquema W4A16 implica que solo los pesos se almacenan a 4 bits mientras las activaciones se computan en 16 bits, lo que reduce el ancho de banda de memoria sin degradar la precision del calculo de activaciones. La model card no detalla el dataset de calibracion ni el numero de muestras usadas para derivar las escalas.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Llama 3.3.
- Razonamiento y resolucion de problemas de nivel medio-alto (matematicas, logica, sentido comun).
- Generacion y comprension de codigo en multiples lenguajes, incluida finalizacion y explicacion.
- Soporte de tool calling y function calling mediante el formato de Llama 3.3 Instruct.
- Capacidad de razonamiento multi-paso y uso como agente en pipelines con herramientas externas.
- Capacidades multilingues heredadas del modelo base (principalmente ingles, con soporte secundario de varios idiomas europeos y asiaticos).
- No incluye vision, audio ni modo thinking explicito; es un modelo exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: con 128 000 tokens de contexto puede gestionar historiales largos de conversacion y documentacion de soporte en una sola pasada, manteniendo coherencia entre turnos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores de compilacion, con coste de VRAM reducido frente a BF16.
- Asistentes de documentacion tecnica: indexacion y resumen de bases de conocimiento extensas aprovechando la ventana de 128k tokens para responder preguntas sobre manuales completos.
- Agentes autonomos multi-paso: uso como planificador o ejecutor en frameworks de agentes (LangGraph, AutoGen) que requieren llamadas a herramientas y razonamiento encadenado.
- Analisis de contratos y textos legales: extraccion de clausulas y comparacion de documentos largos en un solo contexto, con la fidelidad de salida reportada frente al BF16.
- Despliegue en una sola GPU: al ocupar 42,71 GB, cabe en una H100 80GB, H200 o en dos RTX 4090 de 24 GB, lo que abarata el serving de un 70B en entornos con presupuesto limitado.
- Prototipado rapido de aplicaciones LLM: su compatibilidad con vLLM y text-generation-inference permite levantar un endpoint compatible con la API de OpenAI en minutos.

## Benchmarks y rendimiento

La model card reporta una evaluacion de fidelidad frente al modelo upstream BF16 (commit 6f6073b42301) medida en una NVIDIA H200 SXM:

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 NVFP4 | 42,71 GB | 0,0789 | 0,0186 | 0,0281 | 0,0419 | 93,50% | 33/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden divergencia respecto al BF16, no rendimiento absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 43 GB solo para pesos; con cache KV para 128k tokens se recomienda al menos 60-70 GB en total.
- GPU recomendadas: NVIDIA H200 SXM (usada en la evaluacion), H100 80GB, B200, y GPUs Ada como L40S o RTX 6000 Ada con suficiente VRAM.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB); requiere al menos dos RTX 4090 o una RTX 5090/6000 con 32-48 GB, dependiendo de la longitud de contexto.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (soporte nativo de NVFP4), text-generation-inference y transformers con kernels compatibles. No se menciona soporte en llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.3-70B-Instruct-NVFP4 | 70B | 128k | NVFP4 W4A16 (42,71 GB) | Llama 3.3 | Hugging Face, vLLM |
| meta-llama/Llama-3.3-70B-Instruct (BF16) | 70B | 128k | BF16 (141,11 GB) | Llama 3.3 | Hugging Face |
| Cuantizaciones GGUF/AWQ/GPTQ de Llama 3.3 70B | 70B | 128k | 4-8 bits (varia) | Llama 3.3 | Hugging Face, llama.cpp, vLLM |

La ventaja frente al BF16 es el menor footprint (3,3x menos) con divergencia KL baja; frente a GGUF/AWQ/GPTQ, NVFP4 esta optimizado para hardware NVIDIA reciente y no es portable a CPU ni a GPUs sin soporte de kernels NVFP4. No se dispone de datos comparativos de rendimiento absoluto en benchmarks de tareas.

## Limitaciones y advertencias

- Hereda los sesgos del modelo base Llama 3.3, incluidos sesgos de genero, raza y geograficos presentes en el corpus de entrenamiento.
- Riesgo de alucinacion en tareas factuales, especialmente en dominios especializados no cubiertos por el entrenamiento.
- La cuantizacion a 4 bits introduce una divergencia medible (KL media 0,0419) que puede afectar a tareas de alta precision como matematicas o generacion de codigo muy sensible.
- El soporte de NVFP4 esta limitado a hardware NVIDIA Blackwell, Hopper y Ada con kernels compatibles; no funciona en CPU, AMD ni GPUs mas antiguas.
- La licencia Llama 3.3 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales), obligacion de atribucion "Built with Llama" y cumplimiento de la Acceptable Use Policy.
- No se dispone de informacion sobre el dataset de calibracion ni sobre evaluaciones de seguridad especificas de esta cuantizacion.
- La model card no documenta el rendimiento en idiomas distintos del ingles; el soporte multilingue es el del modelo base y puede degradarse con la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como URL publica en la informacion proporcionada
- Licencia Llama 3.3: incluida en el repositorio del modelo (LICENSE)
- Acceptable Use Policy: incluida en el repositorio del modelo (USE_POLICY.md)
