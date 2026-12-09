# RedHatAI/DeepSeek-V4-Flash-NVFP4-FP8

## Resumen

DeepSeek-V4-Flash-NVFP4-FP8 es una cuantización del modelo DeepSeek-V4-Flash desarrollada por Red Hat AI (RedHatAI) mediante LLM Compressor, la herramienta de compresión de pesos del ecosistema vLLM. El modelo base, DeepSeek-V4-Flash, es un transformer de 148.669.630.418 parámetros (aproximadamente 148,7 mil millones) publicado por DeepSeek, y esta versión lo redistribuye en formatos NVFP4 (pesos en FP4 con escalas de bloque) y FP8, con el objetivo de reducir el espacio en disco y la memoria necesaria para inferencia en GPUs Blackwell de NVIDIA.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones públicas de un modelo de la familia DeepSeek V4 orientada a NVFP4, un formato nativo de las GPUs B200/B100 que permite ejecutar modelos de gran tamano con menor huella de VRAM que FP8 puro. El repositorio ocupa 659,6 GB, lo que refleja que los pesos se almacenan en precisión mixta y que el despliegue requiere hardware de centro de datos con paralelismo tensorial (el autor documenta `--tensor-parallel-size 4`).

La model card advierte explícitamente de una recuperación de precisión inferior a la del modelo base, atribuida a que el modelo original ya se publicó en formato cuantizado y a las diferencias entre MXFP4 y NVFP4. Aun así, los resultados reportados en GSM8K Platinum, MATH-500 y MMLU-CoT muestran una recuperación entre el 91 % y el 98 % en la mayoría de benchmarks, con una anomalía notable en AIME 2025 (136 % de recuperación), probablemente por variabilidad estadística en un conjunto de evaluación pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4, tag `deepseek_v4`); detalles internos no disponibles |
| Parametros totales | 148.669.630.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos) + FP8 (KV cache y componentes asociados); esquema `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `deepseek-ai/DeepSeek-V4-Flash`, un transformer de aproximadamente 148,7 mil millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones ocultas, mecanismo de atención, si emplea MoE o atención lineal), por lo que esos datos deben consultarse en la ficha del modelo original de DeepSeek. El tag `deepseek_v4` indica que vLLM y transformers incorporan un parser y tokenizer específicos para esta familia.

El proceso de cuantización se realizó con LLM Compressor, usando una rama específica (PR #2647 del repositorio vllm-project/llm-compressor) que introduce soporte para NVFP4. Los pesos se almacenan con cuantización NVFP4 y una parte en FP8, y el despliegue requiere una rama de vLLM (PR #41276) con soporte para el formato y para `--kv-cache-dtype fp8`. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que esta ficha cubre únicamente la versión cuantizada; esa información corresponde al modelo base.

La innovación técnica principal es el uso de NVFP4, un formato de coma flotante de 4 bits con escalas de bloque disenado para las GPUs Blackwell, que permite reducir el espacio de pesos frente a FP8 a costa de cierta pérdida de precisión. El autor reconoce que la recuperación de precisión es "notablemente inferior" a la del modelo base y sugiere que técnicas más avanzadas como GPTQ podrían mejorar la recuperación.

## Capacidades

- Generación de texto y razonamiento en modo thinking (razonamiento activado) y nonthinking (razonamiento desactivado), según la metodología de evaluación del autor.
- Tool calling / function calling: soportado explícitamente (`tool_calling_supported: true`), con parser `deepseek_v4` y validado en tareas de tool-calling.
- Razonamiento multi-paso y modo de razonamiento extendido, evaluado en AIME 2025, MATH-500 y GSM8K Platinum.
- Generación de código, evaluada en LiveCodeBench CodeGen v6.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Integración con vLLM para servir el modelo con `--enable-auto-tool-choice` y tokenizer específico.

## Casos de uso

- Despliegue de inferencia a gran escala en GPUs Blackwell: el formato NVFP4 reduce la huella de memoria frente a FP8, lo que permite servir un modelo de ~148,7 B parámetros con paralelismo tensorial en 4 GPUs B200, tal como documenta el autor.
- Asistentes con tool calling en producción: al estar validado en tool-calling y soportar `--enable-auto-tool-choice`, puede integrarse en agentes que invocan APIs externas, bases de datos o funciones internas.
- Razonamiento matemático y resolución de problemas: los resultados en GSM8K Platinum (94,07 en modo instruct, 94,13 en modo reasoning) y MATH-500 (89,73 / 89,87) lo hacen adecuado para tutores automáticos o verificación de soluciones.
- Generación de código asistida: con un 48,00 en LiveCodeBench CodeGen v6, puede usarse en pipelines de revisión de código, generación de tests o autocompletado en entornos con requisitos de latencia moderados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la pérdida de precisión de NVFP4 frente al modelo base en cargas de trabajo reales (MMLU-CoT, GSM8K, MATH-500).
- Investigación en compresión de modelos: al estar construido con LLM Compressor y publicar los scripts de evaluación, es útil para reproducir experimentos de cuantización y comparar NVFP4 con MXFP4 o GPTQ.
- Backend de chat multi-turno: aunque la longitud de contexto no está documentada, el modelo base de la familia V4 está pensado para conversaciones largas; conviene verificar el contexto real antes de desplegarlo en atención al cliente.

## Benchmarks y rendimiento

Resultados reportados por el autor en 8×B200 con vLLM y KV cache en FP8. Los benchmarks instruct se ejecutan con razonamiento desactivado; los de reasoning y coding, con razonamiento activado. Las puntuaciones se promedian sobre varias semillas (3 en la mayoría, 8 en AIME 2025).

| Categoria | Benchmark | DeepSeek-V4-Flash (base) | NVFP4-FP8 (este modelo) | Recuperacion |
|---|---|---|---|---|
| Instruct | MMLU-CoT (5-shot) | 86,10 | 78,39 | 91,05 % |
| Instruct | GSM8K Platinum (5-shot) | 96,99 | 94,07 | 96,99 % |
| Instruct | MATH-500 | 91,93 | 89,73 | 97,61 % |
| Reasoning | GSM8K Platinum (0-shot) | 95,62 | 94,13 | 98,44 % |
| Reasoning | MATH-500 | 91,67 | 89,87 | 98,04 % |
| Reasoning | AIME 2025 | 52,92 | 72,08 | 136,22 % |
| Coding | LCB CodeGen v6 | 51,81 | 48,00 | 92,65 % |

Además, el autor publica dos evaluaciones puntuales ejecutadas con los scripts del repositorio:

| Evaluacion | Accuracy | Invalid responses | Latencia total | Preguntas/s | Tokens de salida/s |
|---|---|---|---|---|---|
| GSM8K | 0,910 | 0,000 | 173,006 s | 7,624 | 671,752 |
| MMLU-Pro | 0,554 | 0,000 | 112,065 s | 107,366 | 214,840 |

El resultado de AIME 2025 (136 % de recuperación) debe interpretarse con cautela: un conjunto de evaluación pequeno y con alta varianza puede producir diferencias de esta magnitud entre semillas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 659,6 GB, por lo que la inferencia requiere al menos esa cantidad de memoria distribuida entre GPUs; con KV cache en FP8 y contexto largo, el requisito efectivo es mayor.
- GPUs recomendadas: NVIDIA B200 (el autor valida en 8×B200); el formato NVFP4 es nativo de Blackwell. No se documenta soporte en arquitecturas anteriores.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, 5090, etc.) por el tamano del modelo (~148,7 B parámetros y 659,6 GB de pesos).
- Despliegue: vLLM con la rama del PR #41276 y dependencias `tilelang==0.1.10` y `apache-tvm-ffi==0.1.10`. Comando documentado: `vllm serve RedHatAI/DeepSeek-V4-Flash-NVFP4-FP8 --tensor-parallel-size 4 --port 8089 --kv_cache_dtype="fp8"`, con `--trust-remote-code`, `--block-size 256`, `--tokenizer-mode deepseek_v4` y `--enable-auto-tool-choice`.
- Throughput observado: 671,752 tokens/s de salida en GSM8K y 214,840 tokens/s en MMLU-Pro, medidos en la configuración del autor.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles; el formato compressed-tensors NVFP4 está orientado a vLLM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se comparan únicamente los aspectos documentados frente al modelo base y frente a la alternativa de cuantización mencionada por el autor.

| Modelo | Parametros | Formato | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash (base) | ~148,7 B | Cuantizado original (MXFP4 según la model card) | no disponible | MIT | vLLM / transformers |
| DeepSeek-V4-Flash-NVFP4-FP8 (este) | ~148,7 B | NVFP4 + FP8 | no disponible | MIT | vLLM (rama PR #41276) |
| Alternativa GPTQ (sugerida por el autor) | ~148,7 B | GPTQ | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pérdida de precisión documentada: el autor indica que la recuperación es "notablemente inferior" a la del modelo base, con caídas de hasta ~9 puntos en MMLU-CoT (86,10 → 78,39).
- El modelo base ya se publicó en formato cuantizado, lo que limita la recuperación máxima alcanzable; el autor sugiere GPTQ para mejorarla.
- Diferencias entre MXFP4 y NVFP4 pueden introducir sesgos adicionales no cuantificados.
- El resultado anómalo en AIME 2025 (136 % de recuperación) sugiere alta varianza en ese benchmark; no debe tomarse como evidencia de mejora real.
- Requiere una rama no fusionada de vLLM (PR #41276) y versiones específicas de `tilelang` y `apache-tvm-ffi`; la estabilidad en producción no está garantizada.
- Dependencia de hardware Blackwell: no hay soporte documentado para GPUs Ampere, Hopper o consumer.
- Longitud de contexto e idiomas soportados no documentados; verificar antes de desplegar en cargas multilingües o de contexto largo.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de los modelos generativos.
- Sesgos conocidos: no documentados en la model card.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base de DeepSeek por si imponen restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-V4-Flash-NVFP4-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- PR de LLM Compressor con soporte NVFP4: https://github.com/vllm-project/llm-compressor/pull/2647
- PR de vLLM con soporte del modelo: https://github.com/vllm-project/vllm/pull/41276
- Repositorio de LLM Compressor: https://github.com/vllm-project/llm-compressor
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Slack de desarrolladores de vLLM: https://communityinviter.com/apps/vllm-dev/join-vllm-developers-slack
- Licencia MIT: https://choosealicense.com/licenses/mit/
