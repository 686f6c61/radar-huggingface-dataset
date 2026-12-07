# SergiioB/Nanbeige4.3-33B-HF-INT4-G16-GPTQ

## Resumen

Nanbeige4.3-33B-HF-INT4-G16-GPTQ es una cuantización de 4 bits del modelo Nanbeige/Nanbeige4.3-33B, publicada por el usuario SergiioB. No se trata de un modelo nuevo, sino de un checkpoint convertido con GPTQ de Hessiana completa secuencial (full_h_uncentered_gptq_v1) a un formato propietario denominado HF-INT4-G16 (hf_int4_g16/1, xe2_dpas_native_v1), pensado específicamente para servir el modelo sobre GPUs Intel Arc mediante el runtime Xe y el binario nativo xe-serve o el plugin vLLM XPU.

El checkpoint mantiene los pesos lógicos completos del modelo base de 33B, aunque el badge de Hugging Face muestra solo unos 6.700 millones de elementos físicos porque el formato empaqueta 8 pesos INT4 en cada int32 (q_pack). Las 364/364 capas lineales del decodificador están cuantizadas a 4 bits con tamaño de grupo 16 y rotación Had128; los embeddings y el lm_head permanecen en BF16.

Su relevancia es acotada pero clara: permite ejecutar un modelo de 33B en una única Intel Arc Pro B70 de 32 GB con velocidades de decodificación medidas de 23-27 tok/s según la longitud del prompt, algo que no es posible con los formatos estándar GGUF, AWQ o GPTQ de intercambio. El repositorio tiene 55 descargas y ninguna interacción social, lo que indica un proyecto de nicho orientado a hardware Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-33B); cuantizacion GPTQ de Hessiana completa secuencial |
| Parametros totales | 33B logicos (6.717.873.152 elementos fisicos en safetensors por el empaquetado INT4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens configurables via `--max-seq` (por defecto 32.768; probado a 36.864 en vLLM) |
| Tipos de cuantizacion | INT4 con group size 16 y rotacion Had128 en las 364 capas lineales del decoder; embeddings y lm_head en BF16; W4A16 y W4A8 en prefill |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propietario HF-INT4-G16 (no es GGUF, AWQ ni GPTQ estandar) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer decoder-only de 33.000 millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este checkpoint es el proceso de cuantizacion: GPTQ de Hessiana completa secuencial (full_h_uncentered_gptq_v1) con calibracion en corpus sin token BOS (generado con el plugin 0.4.0). Todas las 364 capas lineales del decodificador se cuantizan a 4 bits con grupo de 16 y rotacion Had128, sin tensores bias_corr. El resultado se empaqueta en el formato hf_int4_g16, que agrupa 8 pesos INT4 por cada int32 para aprovechar las DPAS nativas de las GPUs Intel Xe2 (Battlemage). El checkpoint incluye un manifiesto tensor_sha256_manifest.json con los SHA-256 de los 1.199 tensores y de todos los ficheros no-peso para verificacion de integridad.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card menciona etiquetas think y muestreo con temperature 0.6 y top_p 0.95).
- Generacion de codigo: la bateria de calidad interna obtiene 2/2 en tareas de codigo.
- Soporte de tool calling / function calling: 9/12 en la bateria interna, con parser qwen3_coder en vLLM.
- Razonamiento multi-turno: 3/3 en la bateria interna.
- Respuestas exactas y transformaciones de cadenas: 2/5, con fallos en aritmetica larga y una transformacion de cadena.
- Capacidades multilingues: no disponibles en la informacion proporcionada (un fallo detectado fue introducir un caracter cirilico "а" en una direccion de correo).
- Capacidad especial: integracion nativa con Intel Xe2 mediante xe-serve y vLLM XPU; decodificacion especulativa Suffix-4 en xe-serve.

## Casos de uso

- Despliegue de un modelo de 33B en una unica GPU Intel Arc Pro B70 de 32 GB: el formato HF-INT4-G16 permite cargar los pesos completos en 21,1 GB de repositorio y servir con xe-serve (6,3 s de carga en caliente desde NVMe) o vLLM XPU, sin necesidad de multi-GPU.
- Generacion de codigo en pipelines internos: la bateria interna obtiene 2/2 en tareas de codigo y el modelo soporta tool calling, por lo que puede integrarse en flujos de autocompletado o generacion de funciones Python con contexto de hasta 32.768 tokens.
- Asistentes conversacionales multi-turno: 3/3 en la bateria de multiturno y contexto configurable hasta 131.072 tokens permiten mantener conversaciones largas con historial extenso.
- Agentes con llamadas a herramientas: 9/12 en tool calling y soporte de `--enable-auto-tool-choice` con parser qwen3_coder en vLLM permiten construir agentes que invocan APIs externas, con la cautela de los 3 fallos detectados en la bateria.
- Evaluacion de cuantizacion en hardware Intel: el checkpoint incluye metricas KL frente a BF16 (0,0477 en WT2 y 0,0458 en codigo) y un manifiesto de hashes, lo que lo hace util como referencia reproducible para comparar estrategias de cuantizacion en GPUs Xe2.
- Prototipado en entornos con GPU Intel Battlemage: xe-serve ofrece una API compatible con OpenAI (HTTP/SSE) en un unico binario C++20 sin Python, adecuado para entornos de produccion ligeros donde no se quiere desplegar el stack de vLLM.
- Inferencia con prompts largos en local: con 32.578 tokens de prompt el modelo mantiene 23,19 tok/s de decodificacion y 27,85 s de TTFT en una B70, lo que permite procesar documentos extensos en una sola GPU de consumo profesional.

## Benchmarks y rendimiento

Calidad frente a BF16 (offline, causal, ventanas retenidas de 2 x 2.044 tokens puntuados, intervalos bootstrap del 95%):

| Arm | WT2 KL | WT2 top-1 | Code KL | Code top-1 |
|---|---:|---:|---:|---:|
| RTN W4A16 | 0,1277 | 84,78% | 0,1195 | 88,55% |
| Este checkpoint, W4A16 | 0,0477 | 90,75% | 0,0458 | 92,47% |
| Este checkpoint, W4A8 (prefill) | 0,0644 | 89,29% | 0,0538 | 91,88% |

Frente a RTN, GPTQ reduce la KL un 62,6% (WT2) y un 61,7% (codigo) en W4A16, y un 49,6% / 55,0% en W4A8. Todos los intervalos excluyen el cero. La perplejidad servida en modo auto coincide con el brazo W4A8 offline dentro del margen del 1%: WT2 34,42 servido frente a 34,62 offline (0,58%), codigo 6,797 frente a 6,780 (0,26%).

Bateria de calidad determinista de 26 items (greedy, thinking off): 20/26. Codigo 2/2, logprob 4/4, multiturno 3/3, herramientas 9/12, respuestas exactas 2/5. No se ejecuto una bateria BF16 en la misma sesion, por lo que los fallos no se atribuyen a la cuantizacion.

Velocidad en una Intel Arc Pro B70 (32 GB) a 230 W, vLLM XPU v0.31.0, plugin commit f55e547, concurrencia 1, `--max-model-len 36864`, KV fp8, prefix cache off, 512 tokens de salida, n=3:

| Prompt tokens | Decode tok/s | TTFT |
|---:|---:|---:|
| 92 | 27,63 | 0,10 s |
| 8.002 | 26,35 | 4,35 s |
| 32.578 | 23,19 | 27,85 s |

Todas las celdas se detuvieron en el limite de 512 tokens dentro del razonamiento, por lo que son tasas de decodificacion de tokens de razonamiento, no throughput de respuesta final. Con xe-serve: 26,3 tok/s en serie y 29,8 tok/s con `--suffix-draft 4`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB; con KV cache fp8 y contexto de 36.864 tokens cabe en una GPU de 32 GB con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) es la unica hardware con mediciones publicadas. No existe resultado para B60 ni para otras GPUs en este checkpoint.
- Cabe en GPU de consumo: si, en Intel Arc Pro B70; no hay datos para GPUs de consumo de NVIDIA o AMD, ya que el formato es especifico de Intel Xe2.
- Opciones de despliegue: xe-serve v0.2.0+ (binario C++20 nativo, sin Python, API compatible con OpenAI) y vLLM XPU con el plugin vllm-hf-int4-g16-xpu. No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,3 s de carga en caliente desde NVMe en xe-serve; 26,3 tok/s en serie y 29,8 tok/s con Suffix-4; en vLLM, 27,63 tok/s con prompt de 92 tokens y 23,19 tok/s con prompt de 32.578 tokens.
- Requisitos de sistema: Linux con runtime de computo Intel (intel-level-zero-gpu / libze-dev), cmake >= 3.20, g++ con C++20 y huggingface_hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-HF-INT4-G16-GPTQ | 33B | hasta 131.072 (probado 36.864) | INT4 g16 GPTQ propietario | Apache 2.0 | Intel Arc Pro B70 |
| Nanbeige/Nanbeige4.3-33B (BF16) | 33B | no disponible | BF16 | Apache 2.0 | Multi-GPU |
| RTN W4A16 (referencia de la model card) | 33B | no disponible | INT4 RTN | no disponible | no disponible |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La bateria de calidad de 26 items obtiene 20/26; la propia model card lo califica como "no un aprobado limpio". Los fallos incluyen dos respuestas de aritmetica larga, una transformacion de cadena, dos respuestas post-herramienta que reformatearon un numero y una llamada a herramienta que introdujo un caracter cirilico en una direccion de correo.
- No se ejecuto una bateria BF16 en la misma sesion, por lo que los fallos no pueden atribuirse a la cuantizacion ni descartarse.
- El formato HF-INT4-G16 no es interoperable: no es GGUF, AWQ ni GPTQ estandar. Solo funciona con xe-serve y el plugin vLLM XPU, ambos del mismo autor.
- Solo hay mediciones en una Intel Arc Pro B70 a 230 W; no hay datos para B60 ni otras GPUs.
- El corpus de calibracion se construyo con el plugin 0.4.0, sin token BOS; el plugin 0.4.1 rechaza corpus sin BOS, lo que limita la reproducibilidad con versiones nuevas.
- Las tasas de decodificacion publicadas corresponden a tokens de razonamiento dentro del limite de 512 tokens, no a throughput de respuestas completas.
- Idiomas soportados no disponibles; el fallo con caracteres cirilicos sugiere posibles problemas en la generacion de texto no latino.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un formato y un runtime propietarios de facto condiciona el despliegue en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Nanbeige4.3-33B-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Plugin vLLM XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
