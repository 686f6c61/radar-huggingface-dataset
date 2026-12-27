# Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX

## Resumen

Qwen2.5-Coder-3B-Instruct-DEEPX es una compilación en grafos DXNN de 8 bits del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Cloud, publicada por Xylolabs para ejecutarse sobre el acelerador de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. Reproduce el modelo base de 3,09 mil millones de parámetros como 56 grafos (capa QKV inicial, 36 bloques transformer fusionados y 19 fragmentos de LM head) que permanecen residentes en 2,90 GiB de DRAM del NPU sin intercambios de banco de memoria.

El objetivo es ofrecer inferencia de un LLM especializado en código sobre hardware NPU de bajo consumo en lugar de GPU, con cuantización de 8 bits en el NPU y soporte de caché KV en FP32, int8 o cuantización bit-exacta. En pruebas sobre un DX-M1 M.2 (PCIe 3.0 x4) y Ryzen 5 9600X alcanza 11,10-11,29 tokens por segundo y una divergencia KL de 0,0248 frente al modelo en FP32 en WikiText-2.

Su relevancia actual reside en que demuestra que modelos de código de 3B pueden desplegarse íntegramente en memoria de NPU de borde con degradación de calidad medida y cuantificada, un caso de uso poco frecuente fuera de los ecosistemas NVIDIA y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con RoPE, SwiGLU, RMSNorm, bias en QKV y embeddings atados; 36 capas, GQA 16 Q / 2 KV |
| Parametros totales | 3,09 mil millones (2,77 mil millones sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; los ejemplos de ejecución del runtime usan ventanas de 512 tokens |
| Tipos de cuantizacion | Grafos DXNN en 8 bits para pesos y activaciones del NPU; caché KV en FP32, int8 o modo async-reap bit-exacto vs FP32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License, heredada del modelo base) |
| Formato de pesos | Grafos DXNN específicos del NPU DEEPX DX-M1 (librería dxrt, pack con tokenizer.json), sin safetensors ni GGUF |
| Tamano del repositorio | 3,7 GB |
| Numero de grafos | 56 (l00_qkv, 36 bloques fusionados, 19 fragmentos de LM head) |
| Huella en NPU | 2,90 GiB residentes, sin intercambio de bancos |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen2.5-Coder-3B-Instruct: 36 capas, atención con RoPE y atención de grupo (GQA) con 16 cabezas de consulta y 2 de clave-valor, FFN con SwiGLU, normalización RMSNorm, bias en QKV y embeddings de entrada y salida atados. El modelo base se entrenó con 5,5 billones de tokens incluyendo código fuente, pares texto-código y datos sintéticos, en dos etapas de preentrenamiento y post-entrenamiento según la model card original; no se detalla si el post-entrenamiento incluyó RLHF, DPO u otros métodos concretos.

La aportación específica de Xylolabs es la compilación a grafos DXNN de 8 bits para el NPU DEEPX DX-M1, con fusión de bloques transformer y particionado del LM head en 19 fragmentos. El proyecto procede de la línea de trabajo tensix-bfp-gptq de Xylolabs y se distribuye con el runtime dx-open-runtime, que expone dx_open_llm para ejecutar el pack y los grafos con control de tamaño de contexto, muestreo greedy y modos de gestión asíncrona de la cola de ejecución (fast, async-reap, int8 KV).

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-3B-Instruct para generación, razonamiento y corrección de código.
- Razonamiento matemático y tareas generales: la model card del modelo base cita mantenimiento de competencias matemáticas y generales además de código.
- Instrucciones conversacionales: variante Instruct con plantilla de chat de Qwen (etiquetas im_start, im_end).
- Ejecución sobre NPU: único backend soportado: grafos DXNN sobre DEEPX DX-M1 con dx-open-runtime.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; las pruebas de respuesta en silicio citan ítems en inglés y coreano sin detallar cobertura formal.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Asistentes de código en dispositivos de borde: ejecutar autocompletado y explicación de código en equipos con NPU DX-M1 sin GPU dedicada, usando el pack de 8 bits con 2,90 GiB de huella.
- Automatización de CI/CD en estaciones de trabajo: el runtime permite invocar dx_open_llm con prompts tokenizados y salida a fichero, encajando en scripts de revisión de código o generación de tests.
- Atención a desarrolladores con baja latencia local: 11 tokens por segundo permiten respuestas interactivas a preguntas cortas de hasta unos cientos de tokens con una ventana de contexto de 512 en el ejemplo publicado.
- Prototipado de agentes de código off-line: entorno sin acceso a la nube donde el modelo corre íntegramente en memoria del NPU, útil para entornos con requisitos de privacidad.
- Evaluación comparativa de cuantización: la model card reporta divergencia KL y top-1 frente a FP32, lo que permite usar el paquete como referencia en estudios de degradación de cuantización de 8 bits en NPU.
- Despliegue en dispositivos industriales o embebidos con Ubuntu 26.04 x86-64, dentro de los requisitos documentados (AVX2/FMA y DEEPX DX-M1).
- Investigación sobre runtime abierto para NPUs: el repositorio dx-open-runtime y este pack pueden servir como caso de prueba para compiladores de modelos a grafos específicos de acelerador.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, firmware 2.8.1, con prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones a 58-61 °C. La precisión se mide contra PyTorch FP32:

| Metrica | Valor |
|---|---|
| Decode (--fast --spin-us 2000, KV FP32) | 11,10 tok/s (90,1 ms por token) |
| Decode (--async-reap, bit-exacto vs KV FP32) | 11,21 tok/s (89,2 ms por token) |
| Decode (--kv-dtype int8) | 11,29 tok/s (88,6 ms por token) |
| Huella NPU | 2,90 GiB (56 grafos, carga de 1,87-1,92 s) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0248 / 92,1 % |
| Chat KL / top-1 (435 filas) | 0,0124 / 98,2 % |
| Verificación en silicio (33 ítems, EN/KO) | 27/33 (FP32: 26/33, ninguno perdido) |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: DEEPX DX-M1 (mencionado formato M.2, PCIe 3.0 x4) con firmware compatible (2.8.1 en los benchmarks). Sin NPU DX-M1 los grafos DXNN no se pueden ejecutar.
- Memoria del NPU: 2,90 GiB de DRAM dedicada con los 56 grafos residentes, sin intercambios de bancos.
- CPU y sistema: Ubuntu 26.04 x86-64, instrucciones AVX2/FMA; el benchmark se realizó con un Ryzen 5 9600X.
- Software: dx-open-runtime (versión 0.7.2 en el ejemplo de instalación; dx_open_llm desde v0.1.2), paquete dxm1-open y uv 0.14.0 para gestionar la descarga y la tokenización.
- Cuantización: el pack ya está compilado en grafos de 8 bits; no se ofrecen safetensors ni GGUF, por lo que no hay opciones vLLM, llama.cpp, Ollama ni TGI para este paquete.
- VRAM: no aplica en el sentido convencional; la huella de memoria es la indicada en el NPU. No se documenta su ejecución en GPU de consumo.
- Latencia y throughput: 11,10-11,29 tokens por segundo con 89-90 ms por token, tiempo de carga de grafos de 1,87-1,92 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct-DEEPX (este) | 3,09B | 32.768 (512 en ejemplo de ejecución) | 11,10-11,29 tok/s en DX-M1; KL 0,0248 vs FP32 en WikiText-2 | qwen-research | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 | Referencia FP32; no comparable en NPU | qwen-research | Hugging Face, transformers |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B (tamaño de la familia citada en la model card) | 32.768 | no disponible | qwen-research | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B (tamaño de la familia citada en la model card) | 32.768 | no disponible | qwen-research | Hugging Face |

La model card original menciona seis tamaños de la familia Qwen2.5-Coder (0,5, 1,5, 3, 7, 14 y 32B) y describe al 32B como el modelo de código open source de referencia del momento, pero no se aportan cifras comparativas de benchmarks para los otros tamaños en la información disponible.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del runtime dx-open-runtime; no es ejecutable con transformers, llama.cpp, vLLM u otros motores sobre GPU o CPU.
- Licencia qwen-research: es una licencia de investigación de Qwen, con restricciones para uso comercial que deben revisarse en el fichero LICENSE antes de cualquier despliegue en producción.
- Modelo base de 3B: capacidad de razonamiento y código inferior a modelos de la misma familia de 7B, 14B y 32B; no se documentan comparativas de calidad de código en la información disponible.
- Riesgo de alucinación de código y contenido: no se documentan mecanismos mitigadores específicos.
- Idiomas: no hay cobertura documentada; las pruebas en silicio cubren inglés y coreano, sin datos de castellano ni de otras lenguas.
- Rendimiento limitado: alrededor de 11 tokens por segundo y 90 ms por token, adecuado para asistentes interactivos cortos pero no para generación masiva o agentes con muchas iteraciones.
- Los benchmarks miden solo calidad de logits (KL y top-1) y una pequeña verificación de 33 ítems; no hay evaluación en HumanEval, MMLU ni sobre tareas de código reales.
- El ejemplo de ejecución limita la ventana a 512 tokens aunque el modelo base soporta 32.768; no se documenta si el runtime permite ventanas mayores con los grafos actuales.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa compañía.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación externa por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/tree/488639f1ff808d1d3d0ba301aef8c11461451ec5
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper (arXiv 2409.12186): https://arxiv.org/abs/2409.12186
- Paper (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
