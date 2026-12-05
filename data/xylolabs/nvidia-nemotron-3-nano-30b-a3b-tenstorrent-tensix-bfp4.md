# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs, orientada especificamente a la ejecución en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un mixto de expertos híbrido Mamba-Transformer desarrollado por NVIDIA, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B indica 3B activos), diseñado para razonamiento agéntico eficiente.

La contribución de esta ficha no es un modelo nuevo, sino un formato de pesos empaquetado en block floating point (bfloat4_b y bfloat8_b) que reduce el checkpoint de 63,16 GB en BF16 a 18,985 GB empaquetados, con una divergencia media de KL de 0,0543 frente al modelo BF16 de referencia. Esto lo sitúa en una calidad de cuantización cercana a la de Q4_K_M de llama.cpp (KL 0,0407), pero con un formato nativo para el hardware Tensix.

Es relevante porque permite desplegar un MoE de 30B con capacidades de razonamiento y agentes sobre aceleradores Tenstorrent, una alternativa de hardware a GPU convencionales, con un coste de memoria sustancialmente inferior al BF16 y sin requerir conversión a GGUF ni a otros formatos intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer con mezcla de expertos (MoE), según el modelo base |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para Mamba-2 in y expertos enrutados/compartidos up/down; BFP8 (bfloat8_b) para atención y Mamba-2 out; resto en bf16/float32. Referencia comparativa Q4_K_M |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código de herramientas bajo Apache-2.0) |
| Formato de pesos | safetensors con empaquetado Tensix (carpeta bfp4/), más scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atención Transformer, organizadas como un MoE con expertos enrutados y compartidos. La nomenclatura A3B confirma que, pese a los 31,58B parámetros totales, solo unos 3B se activan por token, lo que reduce el coste computacional por paso de decodificación. NVIDIA publica un informe técnico (arXiv:2512.20848) titulado como modelo abierto y eficiente para razonamiento agéntico, aunque esta ficha no dispone de los detalles de composición del dataset ni del volumen de tokens de entrenamiento.

La innovación de esta versión concreta reside en la cuantización block floating point para Tensix: las matrices se empaquetan en formatos bfloat4_b y bfloat8_b nativos de tt-metal/ttnn, con verificación de ida y vuelta (round-trip) mediante los scripts incluidos. El proceso de cuantización se documenta en el repositorio tensix-bfp-gptq v0.1.0. La evaluación de calidad se realizó sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Nemotron 3 Nano.
- Razonamiento agéntico y multi-step, según la orientación declarada del informe técnico de NVIDIA.
- Capacidades multilingües en inglés, español, francés, alemán, japonés e italiano.
- Ejecución nativa en NPUs Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con Transformers 4.57.6 y mamba-ssm 2.3.2.post1 para ejecución en CUDA como referencia.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta variante.
- Capacidades de visión o audio: no disponibles en esta variante (pipeline text-generation).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: equipos con NPUs Wormhole o Blackhole pueden ejecutar el modelo directamente desde la carpeta bfp4/, aprovechando el empaquetado nativo sin conversión a GGUF, con un checkpoint de 18,985 GB en lugar de 63,16 GB.
- Inferencia de razonamiento en entornos con VRAM limitada: al reducir el peso a menos de un tercio del BF16 y activar solo ~3B parámetros por token, encaja en configuraciones de memoria moderada manteniendo calidad cercana a Q4_K_M.
- Servicio multilingüe de atención al cliente: cubre seis idiomas europeos y japonés, adecuado para conversaciones multi-turno en inglés, español, francés, alemán, italiano y japonés.
- Prototipado de agentes: la orientación agéntica del modelo base permite construir pipelines de razonamiento multi-paso, aunque conviene validar el soporte de tool calling en esta cuantización antes de producción.
- Evaluación comparativa de hardware: sirve como banco de pruebas para medir latencia y throughput de un MoE de 30B en Tensix frente a GPU, usando los scripts pack_tensix.py y verify_grid.py para validar la integridad de los pesos.
- Investigación en cuantización block floating point: el par de formatos bfloat4_b/bfloat8_b y la métrica de KL publicada permiten estudiar el compromiso entre compresión y fidelidad en hardware no convencional.

## Benchmarks y rendimiento

| Metrica | BFP4 (Tensix) | Q4_K_M (llama.cpp) | BF16 (referencia) |
|---|---|---|---|
| Tamano empaquetado (GB) | 18,985 | 24,515 | 63,16 |
| KL medio vs BF16 | 0,0543 | 0,0407 | 0 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia coreano) | 8.188 | 8.188 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,985 GB empaquetados para la carpeta bfp4/, más overhead de activaciones y caché; el BF16 de referencia requiere 63,16 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Ejecución de referencia en CUDA: requiere Transformers 4.57.6 (no Transformers 5), mamba-ssm 2.3.2.post1 y trust_remote_code=True.
- GPU consumer: no se especifica compatibilidad; el tamaño de 19 GB empaquetados sugiere que podría caber en GPUs de 24 GB solo si el runtime soporta los formatos Tensix, lo cual no está confirmado.
- Opciones de despliegue: ttnn/tt-metal en Tensix; Transformers con device_map="auto" en CUDA; no se documenta soporte para vLLM, llama.cpp u Ollama en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 31,58B totales, ~3B activos | no disponible | safetensors Tensix bfp4 | nvidia-nemotron-open-model-license | Hugging Face, 161 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,58B totales, ~3B activos | no disponible | safetensors BF16 | nvidia-nemotron-open-model-license | Hugging Face (base) |
| Q4_K_M (llama.cpp) del mismo base | 31,58B totales, ~3B activos | no disponible | GGUF | nvidia-nemotron-open-model-license | Distribución comunitaria |

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.
- La calidad medida (KL 0,0543) es superior a la de Q4_K_M (0,0407), es decir, ligeramente peor en fidelidad, aunque dentro del límite declarado de 1,5 veces la referencia.
- La evaluación de KL se limita a 8.188 posiciones de inglés y coreano; no cubre el resto de idiomas declarados ni tareas de razonamiento o código.
- El formato está atado al hardware Tensix: no es portable a GPU sin herramientas adicionales, y el quickstart en CUDA exige versiones muy concretas de Transformers y mamba-ssm.
- Requiere trust_remote_code=True; el autor recomienda revisar el código del checkpoint antes de habilitarlo.
- La licencia nvidia-nemotron-open-model-license no es de código abierto estándar; conviene revisar sus restricciones para uso comercial antes de desplegar.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en esta variante.
- No se confirma soporte de tool calling, visión ni contexto largo en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe técnico (arXiv): https://arxiv.org/abs/2512.20848
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
