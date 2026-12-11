# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Mistral-7B-v0.3 (transformer decoder-only denso de 7.248 millones de parametros) pero sustituye los pesos de las capas de atencion y MLP por representaciones en punto flotante por bloques (block floating point) de 4 bits, manteniendo el resto de tensores en bf16.

El problema que resuelve es la ejecucion eficiente de un LLM de 7B en hardware acelerador no-GPU, concretamente las NPU Tensix, donde el formato nativo de tiles (bfloat4_b / bfloat8_b) permite reducir el peso de los pesos de aproximadamente 14 GB en bf16 a unos 4,46 GB empaquetados en BFP4. Esto habilita el despliegue en dispositivos con memoria DRAM limitada y con soporte de la pila tt-metal / ttnn.

Es relevante ahora porque el ecosistema Tenstorrent esta creciendo como alternativa abierta a GPUs para inferencia, y este repositorio ofrece pesos ya cuantizados con verificacion de calidad (KL respecto a bf16) y utilidades de empaquetado en tiles. El modelo es de tipo base, sin plantilla de chat, orientado a continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); versiones empaquetadas en tiles Tensix (bfp4-packed, bfp8-packed) |
| Idiomas soportados | no disponibles (el modelo base es multilingue, pero no se detalla en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion de multiples cabezas y capas MLP con activacion SwiGLU. Xylolabs no reentrena el modelo; aplica cuantizacion por bloques en punto flotante (block floating point) sobre los pesos de atencion y MLP, dejando el resto de tensores en bf16. La cuantizacion se presenta en dos variantes, BFP4 y BFP8, con tamanos empaquetados de 4,463 GB y 7,953 GB respectivamente, y con divergencia KL media frente a bf16 de 0,01882 (BFP4) y 0,00040 (BFP8).

La evaluacion de la cuantizacion se realizo sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. Las versiones empaquetadas (packed) almacenan los mismos valores que las no empaquetadas en formato de tiles Tensix, con identidad tensor a tensor salvo el signo del cero, y se cargan con tensix-runner (commit 1cd8d64 o posterior). No se detalla en la informacion proporcionada si hubo ajuste fino adicional, RLHF o DPO; se trata de una cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3.
- Generacion de codigo y matematicas (capacidad heredada del modelo base).
- Soporte multilingue heredado del modelo base (no detallado en la ficha).
- Inferencia en NPU Tensix mediante ttnn (bfloat4_b / bfloat8_b) y en GPU/CPU mediante transformers con dtype bfloat16.
- No se documenta tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en NPU Wormhole o Blackhole usando la carpeta bfp4-packed y tensix-runner, aprovechando el formato nativo de tiles para reducir el uso de DRAM.
- Servicio de generacion de texto en entornos con memoria limitada: la variante BFP4 ocupa unos 4,46 GB empaquetados, lo que permite ejecutar un 7B en dispositivos con poca memoria frente a los ~14 GB en bf16.
- Prototipado de pipelines de continuacion de texto: al ser un modelo base, encaja en tareas de autocompletado, resumen extractivo o generacion de borradores sin necesidad de plantilla de chat.
- Evaluacion de calidad de cuantizacion: las utilidades pack_tensix.py y verify_grid.py permiten verificar la equivalencia tensor a tensor y medir la KL frente a bf16, util para validar despliegues.
- Investigacion en cuantizacion BFP: sirve como referencia reproducible para comparar BFP4 y BFP8 en un mismo modelo base con metricas KL publicadas.
- Integracion en transformers para pruebas en GPU: la carpeta bfp4 se carga con AutoModelForCausalLM y dtype bfloat16, lo que facilita validar el modelo antes de migrar a Tensix.

## Benchmarks y rendimiento

La informacion proporcionada incluye metricas de divergencia KL frente a bf16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4) | 4,463 | 0,01882 |
| BFP4 packed (bfp4-packed) | 4,466 | 0,01882 |
| BFP8 (bfp8) | 7,953 | 0,00040 |
| BFP8 packed (bfp8-packed) | 7,956 | 0,00040 |

La KL se midio sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: BFP4 empaquetado ~4,46 GB; BFP8 empaquetado ~7,95 GB; en bf16 (carga via transformers) ~14 GB.
- GPU recomendadas: no especificadas; el modelo esta pensado para NPU Tensix (Wormhole, Blackhole). Para la carga en transformers se requiere una GPU con al menos ~14 GB de VRAM en bf16.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas para la variante bf16; las variantes cuantizadas reducen el requisito, aunque su destino principal es Tensix.
- Opciones de despliegue: ttnn / tt-metal y tensix-runner (commit 1cd8d64 o posterior) para Tensix; transformers para GPU/CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 (este) | 7,25B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7,25B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Mistral-7B (p. ej. GGUF Q4_K_M) | 7,25B | no disponible | Q4_K_M y otras | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones estandar; no se dispone de datos de rendimiento de tareas para comparar directamente.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no esta ajustado para instrucciones ni dialogos.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,01882 frente a bf16, superior a la de BFP8 (0,00040); puede degradar la calidad en tareas sensibles.
- Los pesos estan orientados a NPU Tensix; fuera de ese hardware se cargan via transformers en bf16, perdiendo la ventaja de tamano.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion proporcionada; se heredan los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribucion al modelo base.
- Las versiones packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlas.
- No se dispone de datos de latencia ni throughput para planificar produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
