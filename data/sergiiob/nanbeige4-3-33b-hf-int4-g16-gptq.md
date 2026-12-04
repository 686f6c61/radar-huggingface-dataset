# SergiioB/Nanbeige4.3-33B-HF-INT4-G16-GPTQ

## Resumen

Nanbeige4.3-33B-HF-INT4-G16-GPTQ es una cuantización de 4 bits del modelo Nanbeige4.3-33B (desarrollado por Nanbeige), publicada por el usuario SergiioB. No se trata de un modelo nuevo, sino de un checkpoint convertido para inferencia eficiente en hardware Intel Arc mediante un formato propietario denominado HF-INT4-G16 (`hf_int4_g16/1`, `xe2_dpas_native_v1`). El modelo base es un transformer de aproximadamente 33.000 millones de parámetros lógicos; el repositorio empaqueta los pesos INT4 en tensores `int32` (8 valores por cada `int32`), por lo que el Hub muestra unos 6.700 millones de elementos físicos aunque el recuento lógico sea el del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización GPTQ con rotación Had128 y grupo de tamaño 16 sobre las 364 capas lineales del decodificador (embeddings y `lm_head` se mantienen en BF16); por otro, sirve como referencia de despliegue en GPUs Intel Arc Pro B70 (32 GB) mediante un plugin fuera del árbol de vLLM XPU. La licencia del modelo base es Apache 2.0, lo que facilita su uso comercial, si bien el formato de pesos es incompatible con motores estándar como llama.cpp, GPTQ nativo o AWQ.

El checkpoint está pensado para servir únicamente a través del plugin `vllm-hf-int4-g16-xpu` sobre vLLM XPU, con soporte de tool calling y modo de razonamiento. No es un formato de intercambio: otros motores no pueden cargarlo. Esta restricción, junto con la ausencia de resultados en tensor-parallel o en hardware distinto del B70, delimita claramente su ámbito de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-33B); cuantización GPTQ con rotación Had128 y grupo de tamaño 16 |
| Parametros totales | ~33.000 millones lógicos (6.717.873.152 elementos físicos en safetensors por el empaquetado INT4) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | hasta 36.864 tokens en la configuración de servicio documentada (`--max-model-len 36864`); no se han probado contextos superiores a 32K |
| Tipos de cuantizacion | W4A16 y W4A8 (prefill), grupo de tamaño 16, Had128, sin `bias_corr`; embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado propietario `hf_int4_g16` (INT4 en `int32`); no compatible con GPTQ o AWQ estándar |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer decoder-only de aproximadamente 33.000 millones de parámetros. Esta publicación no entrena el modelo: aplica una conversión GPTQ secuencial de Hessiana completa (`full_h_uncentered_gptq_v1`) sobre las 364 capas lineales del decodificador, dejando embeddings y `lm_head` en BF16. La cuantización emplea grupo de tamaño 16 y una rotación Had128, y no incluye tensores `bias_corr`. El corpus de calibración se construyó con el plugin 0.4.0, cuyas filas no llevaban token BOS; el plugin 0.4.1 posterior añade BOS y rechaza corpus heredados sin BOS, por lo que no se ha repetido la calibración con BOS para este checkpoint.

La innovación técnica principal no está en el modelo sino en el formato: `hf_int4_g16` empaqueta ocho pesos INT4 en cada `int32` (`q_pack`), lo que reduce el tamaño físico y permite aprovechar las DPAS nativas de las GPUs Intel Xe2 (Battlemage). El checkpoint solo se sirve a través del plugin `vllm-hf-int4-g16-xpu` sobre vLLM XPU estándar. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona muestreo con `temperature 0.6`, `top_p 0.95` y etiquetas think).
- Generación de código: la batería de calidad incluye 2/2 en pruebas de código.
- Soporte de tool calling / function calling: el servicio documentado usa `--enable-auto-tool-choice --tool-call-parser qwen3_coder`; la batería reporta 9/12 en herramientas.
- Conversaciones multiturno: 3/3 en la batería determinista.
- Respuestas exactas y transformaciones de cadenas: 2/5 en respuestas exactas, con fallos en aritmética larga y una transformación de cadena.
- Capacidades multilingües: no disponibles en la documentación (la batería menciona un fallo con un carácter cirílico en una dirección de correo, pero no se detallan idiomas soportados).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y parser `qwen3_coder`, por lo que puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de test; su cuantización W4A16 permite servirlo en una única GPU Arc Pro B70.
- Automatización de atención al cliente multiturno: con hasta 36.864 tokens de contexto y buen rendimiento en pruebas multiturno (3/3), puede gestionar conversaciones largas con historial extenso.
- Agentes con razonamiento multi-paso: el modo thinking y el soporte de tool calling permiten encadenar llamadas a herramientas; conviene validar el parser y el formato de las respuestas de herramienta, dado el fallo observado en una dirección de correo con carácter cirílico.
- Generación de documentación técnica y resúmenes: el modelo mantiene buena fidelidad de logprobs (4/4 en la batería) y perplejidad servida cercana a la referencia offline (WT2 34,42 frente a 34,62; código 6,797 frente a 6,780).
- Despliegue en infraestructura Intel Arc: es una de las pocas opciones documentadas para servir un modelo de 33B en una GPU Arc Pro B70 de 32 GB con vLLM XPU y caché KV en FP8.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible (manifiesto SHA-256 de 1.199 tensores) para comparar GPTQ frente a RTN en KL y top-1 sobre ventanas de texto y código.
- Prototipado de asistentes con contexto largo: la configuración documentada admite 36.864 tokens, útil para análisis de documentos extensos, aunque no se han validado contextos por encima de 32K.

## Benchmarks y rendimiento

Calidad frente a BF16 (offline, causal; KL sobre ventanas retenidas, 2 x 2.044 tokens puntuados, intervalos bootstrap del 95% por bloques de 32 tokens):

| Arm | WT2 KL | WT2 top-1 | Code KL | Code top-1 |
|---|---:|---:|---:|---:|
| RTN W4A16 | 0,1277 | 84,78% | 0,1195 | 88,55% |
| Este checkpoint, W4A16 | 0,0477 | 90,75% | 0,0458 | 92,47% |
| Este checkpoint, W4A8 (prefill servido) | 0,0644 | 89,29% | 0,0538 | 91,88% |

Frente a RTN, GPTQ reduce KL un 62,6% (WT2) y un 61,7% (código) en W4A16, y un 49,6% / 55,0% en W4A8. Todos los intervalos excluyen cero. La perplejidad servida en `HF_INT4_G16_MODE=auto` coincide con el brazo W4A8 offline dentro del margen del 1%: WT2 34,42 servido frente a 34,62 offline (0,58%), código 6,797 frente a 6,780 (0,26%).

Batería determinista de 26 ítems (greedy, thinking off): 20/26. Código 2/2, logprob 4/4, multiturno 3/3, herramientas 9/12, respuestas exactas 2/5. No se ejecutó una batería BF16 en la misma sesión, por lo que los fallos no se atribuyen a la cuantización.

Velocidad (una B70 a 230 W, vLLM XPU v0.31.0, plugin `f55e547`, concurrencia 1, `--max-model-len 36864`, KV FP8, sin prefix cache, 512 tokens de salida, n=3):

| Prompt tokens | Decode tok/s | TTFT |
|---:|---:|---:|
| 92 | 27,63 | 0,10 s |
| 8.002 | 26,35 | 4,35 s |
| 32.578 | 23,19 | 27,85 s |

Todas las celdas se detuvieron en el límite de 512 tokens dentro del razonamiento, por lo que son tasas de decodificación de tokens de razonamiento, no de respuesta finalizada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB; en una Arc Pro B70 de 32 GB se sirve con `--gpu-memory-utilization 0.90` y caché KV en FP8.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) es la única validada. No hay resultados en B60, tensor-parallel ni otras GPUs.
- GPU de consumo: no se ha validado en GPUs de consumo; el formato requiere el plugin XPU y DPAS nativas de Xe2.
- Opciones de despliegue: exclusivamente vLLM XPU con el plugin `vllm-hf-int4-g16-xpu` (versión documentada v0.4.1, commit `f55e547`). No es compatible con llama.cpp, Ollama, TGI, GPTQ nativo ni AWQ.
- Latencia y throughput: 23,19-27,63 tok/s de decodificación y TTFT de 0,10 s a 27,85 s según longitud de prompt (concurrencia 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-HF-INT4-G16-GPTQ | ~33B lógicos | 36.864 (probado hasta 32K) | `hf_int4_g16` propietario | Apache 2.0 | Solo vLLM XPU + plugin |
| Nanbeige4.3-33B (BF16) | ~33B | no disponible | safetensors BF16 | Apache 2.0 | vLLM, TGI y otros motores estándar |
| Cuantizaciones GPTQ/AWQ estándar de modelos de ~33B | ~33B | según modelo base | GPTQ/AWQ | según modelo base | llama.cpp, vLLM, TGI, etc. |

No se dispone de datos de benchmarks del modelo base BF16 en la información proporcionada, por lo que no es posible comparar rendimiento absoluto entre alternativas.

## Limitaciones y advertencias

- El formato `hf_int4_g16` es propietario: no es un formato de intercambio GPTQ o AWQ y otros motores no pueden cargarlo.
- Solo se ha validado en una Intel Arc Pro B70 (32 GB) a 230 W; no hay resultados en B60, tensor-parallel ni contextos superiores a 32K.
- La calibración se hizo sin token BOS (plugin 0.4.0); no se ha repetido con BOS para este checkpoint, aunque la perplejidad de referencia BF16 (WT2 32,47) indica un régimen normal.
- La batería de 26 ítems da 20/26 y no es un aprobado limpio: fallos en aritmética larga, una transformación de cadena, dos respuestas post-herramienta que reformatearon un número y una llamada a herramienta con un carácter cirílico en una dirección de correo.
- No se ejecutó una batería BF16 en la misma sesión, por lo que los fallos no se atribuyen a la cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse por separado para el modelo base.
- Idiomas soportados: no disponibles en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del plugin y del hardware Intel limita la portabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Nanbeige4.3-33B-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Plugin de vLLM: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Receipts de evaluación: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook/tree/master/results/nanbeige43-33b/hf-int4-g16-v2-20261130
