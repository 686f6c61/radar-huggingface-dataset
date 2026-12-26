# nif0/NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw

## Resumen

NemoChonk Nano 95B A7B T-REX 2.5bpw es una cuantizacion en formato T-REX, desarrollada por el usuario nif0, del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de Mistral. El modelo original tiene 95.2B parametros totales con 6.7B activos por token. Esta version comprime los pesos del modelo de texto de aproximadamente 58 GB a 32.5 GB mediante cuantizacion trellis de 2.5 bits por peso (bpw) en los expertos enrutados, con cuantizacion mayor (4.5-6 bpw) en el resto de capas.

El modelo es solo de texto: el codificador de vision y la cabeza MTP (multi-token prediction) del modelo base no estan incluidos. El formato T-REX es compatible con la filosofia de EXL3 pero no es binariamente compatible con ExLlamaV3 estandar, vLLM, Transformers ni llama.cpp; requiere un fork especifico de ExLlamaV3. El repositorio contiene unicamente la model card en el momento de la ultima actualizacion; el archivo de pesos no habia sido subido aun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformador del modelo base NemoChonk-Nano-95B-A7B-Preview (Mistral) |
| Parametros totales | 95.2B (modelo base) |
| Parametros activos | 6.7B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | T-REX (formato trellis, estilo EXL3), 2.5 bpw promedio en expertos enrutados (2.0-3.5 bpw); 4.5-6 bpw en el resto de capas de texto; embedding en DF11 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | Un unico archivo `.trex` de 32.5 GB (tokenizer y config incluidos), no compatible con safetensors, GGUF, EXL3 ni ExLlamaV3 estandar |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.2B parametros totales con 6.7B activos, atribuido a Mistral. La cuantizacion T-REX reparte bits de forma variable: los expertos enrutados (28 capas x 512 expertos) se almacenan entre 2.0 y 3.5 bpw, con media de 2.5 bpw y un total de 28.5 GB; el resto del modelo de texto (atencion, embeddings, capas no expertas) se cuantiza mayoritariamente entre 4.5 y 6 bpw (2.9 GB); los embeddings de tokens usan formate DF11 (1.1 GB). La calibracion se realizo con mitad WikiText y codigo, mitad salidas de chat y razonamiento generadas por el propio modelo.

T-REX es un formato de cuantizacion "trellis" inspirado en EXL3: trabaja sobre mosaicos reduciendo la probabilidad conjunta con estados trellis, pero el bitstream no es compatible con ExLlamaV3 estandar. La evaluacion del autor usa 10.720 tokens de un conjunto de retencion (no empleado en calibracion); mas de la mitad son prompt de chat. No se documentan detalles de entrenamiento del modelo base (numero de tokens, dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo chat y con modo pensamiento (etiquetas think), segun los conjuntos de prueba mencionados.
- Generacion de codigo: el autor incluye codigo en calibracion y evaluacion (conjunto Code and prose).
- Razonamiento por cadenas de pensamiento generado por el propio modelo (multi-step reasoning).
- Razonamiento de tipo MoE con 6.7B parametros activos: se espera velocidad y memoria cercanas a un modelo denso de ~7B.
- No soporta vision: el codificador de vision del modelo base esta excluido.
- No se mencionan tool calling, function calling ni capacidades de agente en la informacion disponible.
- Idiomas no disponibles: no se especifican.

## Casos de uso

- Asistente de chat local en GPU consumer: el modelo ocupa hasta ~5.7 GB de VRAM en una RTX 3060 Ti (8 GB) segun el autor, con 32.5 GB de disco para el archivo `.trex` y ~64 GB de RAM para cachearlo. Adecuado para usuarios con un PC de escritorio y no con un portatil de VRAM limitada.
- Experimentacion con cuantizacion trellis en investigacion: permite evaluar la calidad de una cuantizacion de 2.5 bpw frente a EXL3-SC 2.60 y EXL3-KFC 2.63 en KL divergence y top-token misses.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL divergence (0.036 global para T-REX frente a 0.048 SC y 0.063 KFC) que sirven como referencia practica para benchmarks propios.
- Prototipado de aplicaciones de chat y programacion offline: los conjuntos de prueba incluyen chat, pensamiento, codigo y prosa, lo que sugiere uso en asistentes de programacion autohospedados en entornos sin conexion.
- Redaccion y resumen de documentos tecnicos: la cuantizacion mantiene el modelo de texto completo, adecuado para tareas de generacion de texto largo.
- Creacion de derivados cuantizados sobre el modelo base: disponer de una version T-REX documentada con pipeline reproducible (fork de ExLlamaV3, `build_trex.bat`) facilita construir variantes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad de cuantizacion sobre 10.720 tokens de retencion:

| Metrica | T-REX 2.5bpw | EXL3-SC 2.60bpw | EXL3-KFC 2.63bpw |
|---|---:|---:|---:|
| KL divergence global (menor mejor) | 0.036 | 0.048 | 0.063 |
| Top-token misses por 1.000 tokens (menor mejor) | 76 | 93 | 93 |
| KL Chat + thinking | 0.031 | 0.041 | 0.081 |
| KL Code + prose | 0.038 | 0.054 | 0.040 |
| KL Short passages | 0.038 | 0.046 | 0.043 |
| KL WikiText | 0.049 | 0.062 | 0.035 |
| Tamano del modelo de texto | 32.5 GB | 31.9 GB | 31.3 GB |

El conjunto de prueba tiene tamano reducido; mas de la mitad son tokens de chat.

## Requisitos de hardware

- VRAM: el autor reporta hasta 5.7 GB de VRAM en una RTX 3060 Ti (8 GB) por capa/enrutado; no especifica el total de memoria para cargar todo el modelo, que depende de la gestion de pesos del fork.
- GPU recomendadas: NVIDIA con soporte CUDA 12.9. El build por defecto apunta a `sm_86` (RTX 30-series); para otras arquitecturas hay que fijar `TORCH_CUDA_ARCH_LIST` antes de compilar.
- GPU consumer: si, cabe en una RTX 3060 Ti de 8 GB segun el autor.
- Espacio en disco: 32.5 GB para el archivo `.trex`.
- Memoria de sistema: 64 GB probados por el autor; se requiere suficiente RAM para cachear el archivo.
- Despliegue: solo mediante el fork de ExLlamaV3 con soporte T-REX (rama `trex`). No compatible con vLLM, TGI, Ollama, llama.cpp ni ExLlamaV3 estandar.
- Entorno: PyTorch 2.10.0+cu128, CUDA toolkit 12.9, MSVC 2022 build tools; probado en Windows 11, Linux sin probar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano texto | bpw | KL global | Contexto | Licencia | Compatibilidad |
|---|---:|---:|---:|---|---|---|
| T-REX (este) | 32.5 GB | 2.5 (expertos) | 0.036 | No disponible | Mistral 5 Ecosystem Open-Weight | Solo fork ExLlamaV3-TREX |
| EXL3-SC (turboderp) | 31.9 GB | 2.60 | 0.048 | No disponible | Mistral 5 Ecosystem Open-Weight | ExLlamaV3 |
| EXL3-KFC (spiritbuun) | 31.3 GB | 2.63 | 0.063 | No disponible | Mistral 5 Ecosystem Open-Weight | ExLlamaV3 |

Los tres derivan del mismo modelo base (NemoChonk-Nano-95B-A7B-Preview). T-REX obtiene la mejor KL global a costa de mayor tamano, mejor top-token miss rate (76 frente a 93) y peor KL en WikiText (0.049 frente a 0.035 de KFC).

## Limitaciones y advertencias

- Los pesos no estaban subidos al repositorio en la ultima actualizacion (solo model card): no es descargable aun.
- No compatible con tools estandar: requiere compilar el fork de ExLlamaV3-TREX, con CUDA 12.9, MSVC 2022 y build manual; Linux no esta probado.
- Excluye vision y la cabeza MTP: no sirve como sustituto completo del modelo base en tareas multimodales ni de decodificacion especulativa multi-token.
- Calidad evaluada sobre conjuntos pequenos (10.720 tokens): conclusiones no extrapolables a produccion sin validacion propia.
- Idioma: no se especifican idiomas soportados.
- Sesgos y datos de entrenamiento del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo generativo; no hay evaluacion especifica.
- Licencia Mistral 5 Ecosystem Open-Weight: los negocios de Model-as-a-Service y las empresas con mas de 1.000 millones de dolares de ingresos anuales requieren acuerdo separado con Mistral.
- Solo texto: no se deben asumir capacidades de agente o tool calling sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/nif0/NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork ExLlamaV3-TREX: https://github.com/Nif00/exllamav3-trex/tree/trex
- Documentacion T-REX: https://github.com/Nif00/exllamav3-trex/blob/trex/TREX.md
- Cuantizacion EXL3-SC: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Cuantizacion EXL3-KFC: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
