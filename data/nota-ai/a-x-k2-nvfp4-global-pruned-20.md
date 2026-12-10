# nota-ai/A.X-K2-NVFP4-Global-Pruned-20

## Resumen

A.X-K2-NVFP4-Global-Pruned-20 es una variante comprimida del modelo A.X K2 de SK Telecom, desarrollada por Nota Inc. (nota-ai) mediante una técnica de poda no uniforme de expertos enrutados. Concretamente, se elimina el 20 % de los expertos enrutados del modelo base skt/A.X-K2-NVFP4, reduciendo el número de expertos de 15.360 a 12.288, lo que se traduce en un checkpoint un 19,1 % más pequeño (de 371 GiB a 300 GiB). El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original y está cuantizado en NVFP4 (formato de 4 bits de NVIDIA), con pesos en safetensors y soporte para vLLM.

El modelo resuelve el problema del coste de despliegue de modelos MoE de gran escala: mantiene prácticamente intacto el rendimiento en tareas de instrucción y agentes (con variaciones de entre -2,55 y +0,66 puntos en los benchmarks publicados) mientras mejora el throughput y, especialmente, la latencia de cola (P99 TPOT un 21,2 % menor a concurrencia 64). Está pensado para servir en 4× NVIDIA B200 con tensor parallelism 4 y expert parallelism.

Con 556.376.738.048 parámetros totales (dato real de safetensors), licencia Apache 2.0 y soporte para inglés, coreano, chino, japonés y español, es relevante para equipos que necesitan desplegar un MoE de gran tamaño con restricciones de memoria y latencia, y que quieren evitar el coste completo del modelo original. El modelo se enmarca en el proyecto AI for All de Corea del Sur, con apoyo de NIPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, basada en A.X K2 de SK Telecom |
| Parametros totales | 556.376.738.048 (556,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prompts de entrada de 16K tokens en pruebas de serving, pero no especifica la ventana máxima) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), formato 8-bit en compressed-tensors segun tags |
| Idiomas soportados | en, ko, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una versión podada del A.X K2 de SK Telecom, un transformer MoE con capas densas y capas MoE. La poda aplicada por Nota Inc. es no uniforme: se eliminan 3.072 expertos enrutados (de 15.360 a 12.288), quedando entre 192 y 216 expertos por capa. Las dos primeras y las dos últimas capas MoE conservan los 256 expertos originales, y la capa 0 es densa. Además de eliminar expertos, se recortan los pesos del router en consecuencia; el resto de pesos permanece sin cambios. El modelo base ya estaba cuantizado en NVFP4, por lo que esta variante hereda esa cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO en la model card proporcionada. Los datasets citados como referencia (nvidia/Nemotron-CC-v2.1, nvidia/Nemotron-Pretraining-Code-v2, HuggingFaceFW/fineweb-2) corresponden al modelo base, no a un reentrenamiento de esta variante podada. La innovación técnica principal es la poda global de expertos con conservación de las capas extremas, junto con un fichero de tácticas de autotuning para FlashInfer en vLLM que optimiza el rendimiento en B200.

## Capacidades

- Generación de texto conversacional y de instrucciones en inglés, coreano, chino, japonés y español.
- Modo de razonamiento (thinking mode) con longitud máxima de generación de 32.768 tokens, según la configuración de evaluación.
- Tool calling y function calling, con parser `hermes` en vLLM y soporte de `--enable-auto-tool-choice`.
- Razonamiento multi-turno y uso en agentes, evaluado con BFCL v4 y TelAgentBench (incluye conversaciones de tres turnos en coreano).
- Seguimiento de instrucciones, evaluado con IFBench.
- Capacidades de agente telefónico y acciones en coreano (TelAgentBench Action, 18 categorías).
- No se mencionan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Atención al cliente automatizada en coreano e inglés: el modelo puede gestionar conversaciones multi-turno y seguir instrucciones complejas, como demuestran TelAgentBench IF (81,70) y TelAgentBench Action (64,20). Es adecuado para agentes telefónicos y de chat con acciones concretas.
- Agentes de tool calling en producción: con soporte de function calling y parser Hermes en vLLM, se puede integrar en pipelines que requieran invocar APIs externas, consultar bases de datos o ejecutar acciones estructuradas. BFCL v4 de 72,78 lo sitúa como opción viable, aunque con una ligera pérdida frente al modelo sin podar.
- Servicio de generación de texto a gran escala con latencia ajustada: gracias a la reducción de tamaño (300 GiB) y a la mejora de throughput (+6,1 % a concurrencia 64) y P99 TPOT (-21,2 %), es adecuado para despliegues con muchos usuarios concurrentes en 4× B200.
- Resumen de documentos largos: las pruebas de serving usan prompts de 16K tokens de entrada para resumen de documentos en coreano e inglés, lo que indica que el modelo puede manejar entradas de contexto medio-largo en esas lenguas.
- Asistentes multilingües para el mercado asiático y español: al soportar en, ko, zh, ja y es, puede emplearse en productos que atiendan a usuarios de Corea, China, Japón y España con un único modelo.
- Razonamiento con modo thinking para tareas que requieren cadenas de pensamiento largas: con hasta 32.768 tokens de generación en modo razonamiento, es útil para análisis, planificación y resolución de problemas complejos.
- Sustitución de modelos MoE más grandes en entornos con VRAM limitada: al reducir el checkpoint un 19,1 %, permite liberar memoria en el clúster y aumentar el número de réplicas o la concurrencia sin cambiar de hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando antes y después de la poda, ambos sobre NVIDIA B200 × 4 (TP4 + expert parallel):

| Benchmark | Antes de poda | Después de poda | Δ |
|---|---|---|---|
| IFBench (inglés) | 72,50 | 72,00 | -0,50 |
| TelAgentBench IF (coreano) | 81,27 | 81,70 | +0,43 |
| TelAgentBench Action (coreano) | 63,54 | 64,20 | +0,66 |
| BFCL v4 (inglés) | 75,33 | 72,78 | -2,55 |

Rendimiento de serving (`vllm bench serve`, entrada 16K tokens, salida 1K tokens, prefix caching desactivado, B200 × 4):

| Concurrencia | Output tok/s | TTFT P50 (ms) | TTFT P99 (ms) | TPOT P50 (ms) | TPOT P99 (ms) |
|---|---|---|---|---|---|
| 32 | 669,5 → 679,8 (+1,5 %) | 6.464 → 5.662 (+12,4 %) | 25.872 → 25.848 (+0,1 %) | 41,43 → 41,48 (-0,1 %) | 46,76 → 46,06 (+1,5 %) |
| 64 | 709,8 → 753,1 (+6,1 %) | 18.625 → 15.423 (+17,2 %) | 78.535 → 74.812 (+4,7 %) | 59,52 → 59,14 (+0,6 %) | 76,96 → 60,65 (+21,2 %) |

A concurrencia 1-16, el throughput de salida es equivalente al del modelo base (+0,4 % a +0,8 %). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 300 GiB, por lo que se necesita un mínimo de 4 GPUs con al menos 80 GB cada una para tensor parallelism 4, o GPUs de mayor capacidad como B200 (192 GB). No cabe en una sola GPU consumer.
- GPU recomendadas: NVIDIA B200 × 4 (configuración probada y validada por el autor). No se han validado otras configuraciones en la información disponible.
- No cabe en GPUs consumer (RTX 4090, 24 GB) ni en configuraciones de una o dos GPUs de gama alta; requiere un clúster multi-GPU.
- Opciones de despliegue: vLLM 0.29.0 con el parche incluido en la carpeta `patch/` del repositorio, torch 2.13.0, flashinfer-python 0.6.18, CUDA 13.0, Python 3.12 y nvidia-cudnn-frontend 1.31.0. Se requiere `--tensor-parallel-size 4 --enable-expert-parallel`, backend de atención `FLASHINFER_MLA_SPARSE`, `--max-num-seqs` múltiplo de 8 y, opcionalmente, el fichero de tácticas `axk2_tactics.json` para el entorno B200/CUDA 13.
- Latencia y throughput: ver tabla de serving. A concurrencia 64 se alcanzan 753,1 tok/s de salida con TTFT P50 de 15,4 s y TPOT P99 de 60,65 ms. A concurrencia 32, 679,8 tok/s con TTFT P50 de 5,66 s.
- No se dispone de estimaciones para llama.cpp, Ollama o TGI; el modelo está orientado a vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| A.X-K2-NVFP4-Global-Pruned-20 (este) | 556,4 mil M | no disponible | Apache 2.0 | safetensors NVFP4 | 12.288 expertos enrutados, 300 GiB, 4× B200 |
| skt/A.X-K2-NVFP4 (base) | no disponible en la información | no disponible | Apache 2.0 | safetensors NVFP4 | 15.360 expertos enrutados, 371 GiB, 4× B200 |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables de otros autores |

La comparativa directa disponible se limita al modelo base sin podar. No se han proporcionado resultados de benchmarks de modelos alternativos de la misma categoría (por ejemplo, otros MoE de más de 500 mil millones de parámetros) en la información disponible.

## Limitaciones y advertencias

- La poda introduce una pérdida de rendimiento medible en tool calling: BFCL v4 cae 2,55 puntos (de 75,33 a 72,78) y IFBench baja 0,50 puntos. En tareas de agentes en inglés conviene validar el impacto antes de producción.
- El modelo solo ha sido validado en una configuración de hardware muy concreta (B200 × 4, CUDA 13.0, flashinfer 0.6.18, vLLM 0.29.0 con parche). Fuera de ese entorno, el fichero de tácticas no aplica y el rendimiento puede degradarse.
- El parche de vLLM es necesario para soportar A.X K2 y el recuento de expertos por capa; sin él, el modelo no se sirve correctamente en vLLM 0.29.0.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no se han documentado en la model card; al entrenarse sobre datasets web (Nemotron-CC, fineweb-2) y de código, es probable que herede sesgos de esas fuentes, pero no hay datos concretos.
- Idiomas: aunque soporta cinco idiomas, los benchmarks publicados se centran en inglés y coreano; el rendimiento en chino, japonés y español no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero Nota Inc. solicita contacto previo (contact@nota.ai) para uso comercial de los componentes comprimidos u optimizados, y para acuerdos de soporte técnico u optimizaciones adicionales. La model card aclara que esto no restringe la licencia.
- No se debe usar el modelo de forma que infrinja derechos de terceros, incluida propiedad intelectual.
- La ventana de contexto máxima no está especificada; las pruebas usan 16K tokens de entrada, pero no se confirma que sea el límite.
- El repositorio tiene 0 descargas y 11 likes en el momento de la consulta, lo que indica un despliegue muy reciente y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/A.X-K2-NVFP4-Global-Pruned-20
- Modelo base: https://huggingface.co/skt/A.X-K2-NVFP4
- Informe técnico de A.X K2 (SK Telecom): https://github.com/SKT-AI/A.X-K2/blob/main/A_X_K2_Tech_Report.pdf
- Repositorio de A.X K2 en GitHub: https://github.com/SKT-AI/A.X-K2
- Contacto de Nota Inc.: contact@nota.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
