# Theunixroot/Qwen3.5-4B-KLQAT-PQ2_0

## Resumen

Qwen3.5-4B-KLQAT-PQ2_0 es una cuantizacion ternaria del modelo base Qwen/Qwen3.5-4B, publicada por el usuario Theunixroot dentro de su coleccion "Edge & MoE Compression Lab". El objetivo es comprimir un transformer de 4.205.751.296 parametros hasta un fichero GGUF de 1,07 GiB mediante una receta que combina rotacion de Hadamard por bloques, inicializacion ternaria con GPTQ y un entrenamiento de cuantizacion consciente de la divergencia KL (KL-QAT) contra el profesor BF16 congelado.

La relevancia del artefacto es metodologica: demuestra que con 400 pasos de optimizacion sobre una sola H100 (2,97 horas, unos 8,5 EUR de coste estimado) se puede reducir la divergencia KL frente a la referencia Q8_0 de 1,436 a 0,807 y elevar el acuerdo top-1 del 51,7 % al 64,0 % respecto a la version ternaria sin entrenar. No supera en calidad a Ternary-Bonsai-2-4B (KLD 0,506), pero es un 10 % mas pequeno y totalmente reproducible con datos abiertos.

Se trata de un artefacto de investigacion, no de un modelo de produccion. Solo se midieron perplejidad y KLD sobre WikiText-2; no hay resultados de GSM8K, IFEval ni MMLU. La torre de vision del modelo base no esta incluida: el GGUF es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; incluye tensores SSM con `ssm_alpha`/`ssm_beta`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | Ternaria `PQ2_0` (201 tensores ternarios); `ssm_alpha`/`ssm_beta` en F32; estado de entrenamiento en int8 con escalas fp16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-N3A1-KLQAT-PQ2_0.gguf`, 1,07 GiB) y safetensors (`training_state/Qwen3.5-4B-N3A1-KLQAT-pack.safetensors`, 3,99 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y aplica una rotacion de Hadamard por bloques de tamano 512 con signos explicitos, registrada en los metadatos `prism.hadamard`. Sobre los pesos rotados se ejecuta una inicializacion ternaria mediante GPTQ (receta N3A) que sirve de arranque en caliente. Posteriormente se aplica un entrenamiento de cuantizacion consciente de la divergencia KL contra el profesor BF16 congelado: 400 pasos de optimizador, 32 secuencias de 2048 tokens por paso, temperatura T=2, funcion de perdida 0,85·T²·KL + 0,15·CE, AdamW de 8 bits y estimador straight-through exacto sobre la rejilla `PQ2_0`. El entrenamiento se ejecuto en una H100 de 80 GB durante 2,97 horas.

Los datos de entrenamiento suman 27,99 millones de tokens compuestos por FineWeb-Edu, codigo con licencia permisiva, chat de SmolTalk y OpenMathReasoning, renderizados con la plantilla de chat oficial de Qwen3.5. Los splits de validacion y fuera de distribucion se verificaron disjuntos. La cuantizacion final a GGUF se realizo con `llama-quantize` usando `--output-tensor-type pq2_0`, `--token-embedding-type pq2_0` y manteniendo `ssm_alpha`/`ssm_beta` en F32.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-4B.
- Razonamiento y matematicas basicas, con datos de OpenMathReasoning en el entrenamiento de calibracion.
- Generacion de codigo, con codigo de licencia permisiva en el corpus de entrenamiento.
- Soporte de plantilla de chat oficial de Qwen3.5 (formato conversacional).
- Inferencia compatible con `llama.cpp` mediante forks especificos (PrismML o TheUnixRoot).
- Capacidades de vision: no incluidas (la torre de vision no forma parte de este GGUF).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no verificadas ni documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el efecto de KL-QAT sobre modelos ternarios, comparando directamente con la revision `ptq-n3a1` sin entrenar del mismo repositorio y con Ternary-Bonsai-2-4B.
- Despliegue en hardware de gama muy baja: con 1,07 GiB de pesos cabe holgadamente en GPUs consumer antiguas; el autor reporta 27,9 tokens/s de decodificacion y 1737 MiB de VRAM pico en una GTX 1050 de 2 GB.
- Experimentos de destilacion y QAT: el fichero `training_state/` en safetensors (int8 con escalas fp16) permite continuar el entrenamiento o inspeccionar los tensores ternarios.
- Prototipado de asistentes conversacionales en ingles sobre CPU o GPU integrada, aceptando la perdida de calidad frente al modelo base.
- Evaluacion comparativa de recetas de compresion: util para medir el impacto de la rotacion de Hadamard, la inicializacion GPTQ y el numero de pasos de KL-QAT sobre perplejidad y KLD.
- Docencia y divulgacion: ejemplo completo y documentado de un pipeline de compresion (rotacion, GPTQ, QAT, cuantizacion GGUF) con scripts, curvas de entrenamiento y JSON de evaluacion publicos.
- Pruebas de integracion en `llama.cpp`: validacion de los kernels `PQ2_0` y de los kernels CUDA Pascal `sm_61` del fork del autor.

## Benchmarks y rendimiento

Medido sobre WikiText-2 test, 32 fragmentos de 512 tokens. Referencia para KLD y acuerdo top-1: Qwen3.5-4B en Q8_0 (PPL 8,15 sobre los mismos fragmentos).

| Modelo | Fichero | PPL | KLD (media) | Mismo top-1 |
|---|---|---|---|---|
| Ternary-Bonsai-2-4B (PrismML, referencia) | 1,19 GiB | 14,45 | 0,506 | 71,5 % |
| Ternario sin entrenar (misma receta, solo PTQ; revision `ptq-n3a1`) | 1,07 GiB | 32,73 | 1,436 | 51,7 % |
| KL-QAT, 400 pasos (este modelo) | 1,07 GiB | 16,53 | 0,807 | 64,0 % |

El error estandar de la PPL con 32 fragmentos es de aproximadamente ±1 punto; KLD y acuerdo top-1 son mas estables. Solo se midieron PPL y KLD sobre WikiText-2: no hay resultados de GSM8K, IFEval ni MMLU.

Rendimiento de inferencia reportado por el autor en una GeForce GTX 1050 (2 GB, Pascal `sm_61`): 27,9 tokens/s en `tg128` (`llama-bench`), 256 tokens/s en procesamiento de prompt (`pp512`) y 1737 MiB de VRAM pico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,8 GiB segun contexto y backend; el autor mide 1737 MiB pico en GTX 1050 con `-ngl 99 -fa on -c 2048`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valida explicitamente la GTX 1050 (Pascal `sm_61`) con sus kernels CUDA personalizados. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y en GPUs antiguas de 2 GB con el fork adecuado.
- Opciones de despliegue: `llama.cpp` exclusivamente, y solo mediante el fork de PrismML (rama `prism`, commit `43f31f4` como referencia) o el fork de TheUnixRoot (rama `prism`, con kernels CUDA Pascal `sm_61` para `PQ2_0`). El `llama.cpp` upstream no soporta `PQ2_0` ni los metadatos `prism.hadamard`.
- Latencia y throughput: 27,9 tokens/s de decodificacion y 256 tokens/s de procesamiento de prompt en GTX 1050 segun `llama-bench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-KLQAT-PQ2_0 (este) | 4,2 B (ternario) | no disponible | 16,53 | 0,807 | apache-2.0 | GGUF en HF; requiere fork de llama.cpp |
| Ternary-Bonsai-2-4B (PrismML) | 4 B aprox. (ternario) | no disponible | 14,45 | 0,506 | no disponible | GGUF; requiere fork de llama.cpp |
| Ternario sin entrenar (`ptq-n3a1`, misma receta) | 4,2 B (ternario) | no disponible | 32,73 | 1,436 | apache-2.0 | GGUF en el mismo repositorio |
| Qwen3.5-4B Q8_0 (referencia) | 4,2 B | no disponible | 8,15 | 0 (referencia) | apache-2.0 | GGUF estandar |

## Limitaciones y advertencias

- Artefacto de investigacion, no un modelo de produccion; el propio autor lo declara explicitamente.
- Calidad claramente inferior al modelo base: PPL 16,53 frente a 8,15 del Q8_0 y KLD 0,807 frente a la referencia.
- Inferior a Ternary-Bonsai-2-4B en calidad (KLD 0,807 frente a 0,506; top-1 64,0 % frente a 71,5 %), aunque un 10 % mas pequeno (1,07 frente a 1,19 GiB).
- Entrenamiento con una sola semilla y una sola ejecucion; sin busqueda de hiperparametros (las tasas de aprendizaje se heredan de la ejecucion con Qwen3.5-2B).
- Evaluacion limitada a WikiText-2 (PPL y KLD); no hay benchmarks de tareas (GSM8K, IFEval, MMLU) ni evaluacion de preferencia humana.
- Solo ingles segun la model card; sin capacidades multilingues documentadas.
- Sin torre de vision: el GGUF es exclusivamente de texto.
- No compatible con `llama.cpp` upstream: requiere forks especificos (PrismML o TheUnixRoot), lo que limita el despliegue en infraestructura estandar (vLLM, TGI, Ollama no soportan `PQ2_0`).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base y se agravan por la cuantizacion ternaria.
- La prueba de humo cualitativa (10 prompts greedy, 10/10 salidas no vacias) no constituye una evaluacion de calidad.
- Licencia apache-2.0, que permite uso comercial, pero la calidad del modelo desaconseja su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-4B-KLQAT-PQ2_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion "Edge & MoE Compression Lab": https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Repositorio del autor (codigo, scripts, mediciones): https://github.com/TheUnixRoot/AI-infra-study
- Fork de llama.cpp de PrismML (implementacion de referencia de `PQ2_0`, rama `prism`): https://github.com/PrismML-Eng/llama.cpp/tree/prism
- Fork de llama.cpp de TheUnixRoot (kernels CUDA Pascal `sm_61`, rama `prism`): https://github.com/TheUnixRoot/llama.cpp/tree/prism
