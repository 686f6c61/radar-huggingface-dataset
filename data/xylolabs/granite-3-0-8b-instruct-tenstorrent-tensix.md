# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

Granite-3.0-8b-instruct-Tenstorrent-Tensix es una distribución cuantizada del modelo ibm-granite/granite-3.0-8b-instruct de IBM, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer densa del original, con 8.000 millones de parámetros, y se distribuye en tres formatos de precisión: BF16 con escala residual plegada, BFP8 y BFP4, además de variantes "packed" almacenadas como tiles Tensix para carga directa con tensix-runner.

El problema que resuelve es la falta de pesos optimizados para las NPU de Tenstorrent: el formato block-floating-point (bfloat8_b y bfloat4_b) no es compatible con las herramientas estándar de cuantización (GPTQ, AWQ, GGUF), por lo que Xylolabs publica pesos ya convertidos y verificados tensor a tensor, junto con scripts de empaquetado y verificación. La relevancia actual radica en que permite desplegar un modelo de 8B con licencia Apache 2.0 en hardware Tenstorrent sin necesidad de recompilar ni reconvertir los pesos.

La model card reporta métricas de divergencia KL frente a la referencia BF16 (0,06716 para BFP4 y 0,00120 para BFP8), lo que da una medida objetiva de la pérdida de calidad por cuantización. El repositorio ocupa 62,4 GB e incluye los cinco conjuntos de pesos (bf16, bfp4, bfp4-packed, bfp8, bfp8-packed).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-3.0-8b-instruct) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (con escala residual plegada), BFP8 (bfloat8_b), BFP4 (bfloat4_b); variantes packed en tiles Tensix |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, BFP4, BFP8) y tiles Tensix empaquetados (packed) |

## Arquitectura y entrenamiento

El modelo es una conversión del transformer denso de IBM Granite 3.0 de 8B parámetros en su variante instruct. Xylolabs no reentrena ni ajusta el modelo: aplica cuantización block-floating-point sobre las capas de atención y MLP, manteniendo el resto de tensores en BF16. En la variante BF16 se pliega la escala residual en los pesos para facilitar la carga en Tensix. Los formatos bfloat8_b y bfloat4_b son nativos del hardware Tensix y no equivalen a los esquemas de cuantización habituales (int8/int4 con escalas por grupo), lo que justifica la publicación de pesos ya convertidos.

La innovación técnica principal es el empaquetado en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`), que permite cargar los pesos directamente con tensix-runner (commit 1cd8d64 o posterior) sin conversión en tiempo de ejecución. La model card indica que los valores empaquetados son idénticos tensor a tensor a los de las carpetas sin empaquetar, salvo el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de las carpetas grid aplican también a las packed. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), que corresponden a la model card de IBM.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct (chat template).
- Razonamiento y respuesta a preguntas, heredados del modelo base Granite 3.0 8B instruct.
- Generación de código y tareas de matemáticas, según las capacidades del modelo original.
- Soporte de tool calling y function calling (capacidad del modelo base; no verificada explícitamente en esta conversión).
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga estándar vía transformers con `AutoModelForCausalLM` en BF16 (device_map auto).
- Idiomas: la evaluación KL cubre inglés y coreano; el resto de idiomas del modelo base no se detalla en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 8B instruct sobre NPU Wormhole o Blackhole usando los pesos BFP8 packed y tensix-runner, sin conversión previa, para inferencia de texto en entornos con aceleradores Tenstorrent.
- Evaluación de precisión de cuantización: usar las métricas KL publicadas (0,06716 en BFP4, 0,00120 en BFP8) para decidir qué formato emplear según la tolerancia a la pérdida de calidad en una aplicación concreta.
- Prototipado con transformers: cargar la carpeta `bfp8/` o `bf16/` con `AutoModelForCausalLM` y `device_map="auto"` para validar prompts y plantillas de chat antes de portar el modelo a Tensix.
- Asistente conversacional autoalojado: al ser Apache 2.0 y un modelo instruct de 8B, es adecuado para chatbots internos con requisitos de soberanía de datos, ejecutados en infraestructura propia con aceleradores Tenstorrent.
- Generación de código en pipelines: integrar el modelo en flujos de asistencia a programadores o revisión de código, aprovechando las capacidades del modelo base y su licencia permisiva para uso comercial.
- Investigación en cuantización block-floating-point: utilizar los scripts `pack_tensix.py` y `verify_grid.py` como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo, comparando con la referencia BF16.
- Benchmarking de hardware: medir latencia y throughput de un 8B en Tensix frente a GPU, usando las cinco variantes de pesos como línea base reproducible.

## Benchmarks y rendimiento

La model card solo publica divergencia KL media frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BF16 (escala residual plegada) | 16,34 | 0,000832725213 |
| BFP8 | 8,871 | 0,00120 |
| BFP8 packed | 9,277 | 0,00120 |
| BFP4 | 4,886 | 0,06716 |
| BFP4 packed | 5,292 | 0,06716 |

La evaluación KL cubre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el peso en BF16 ocupa 16,34 GB; BFP8 8,871 GB (9,277 GB packed); BFP4 4,886 GB (5,292 GB packed). A ello hay que sumar memoria para el KV cache y activaciones.
- GPU: no se documentan requisitos para GPU; el modelo está orientado a NPU Tenstorrent Tensix (Wormhole, Blackhole). La carga vía transformers con BF16 requiere una GPU con al menos ~17-18 GB de memoria para los pesos, por lo que encajaría en RTX 4090 (24 GB) o A100/H100 en BF16, aunque no es el objetivo declarado.
- Consumer GPU: la variante BFP4 (4,886 GB) podría caber en GPUs de 8 GB o más si se soporta el formato; no obstante, el formato block-floating-point es específico de Tensix y no se indica compatibilidad con CUDA.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para las variantes packed; ttnn/tt-metal para cargar tensores en dispositivo; transformers para BF16/BFP8/BFP4 en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B | No disponible | Apache 2.0 | Hugging Face (148 descargas) | Cuantizado BFP4/BFP8 para Tensix |
| ibm-granite/granite-3.0-8b-instruct | 8B | No disponible | Apache 2.0 | Hugging Face | Modelo base en BF16 |
| Llama 3.1 8B Instruct | 8B | 128K (según model card de Meta) | Llama 3.1 Community License | Hugging Face | Alternativa generalista; licencia con restricciones |
| Mistral 7B Instruct | 7B | 32K (según model card de Mistral) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

La comparación con Llama 3.1 8B y Mistral 7B se ofrece como referencia de categoría; no se dispone de benchmarks de tareas de esta conversión para comparar rendimiento real.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,06716 frente a BF16, notablemente superior a la de BFP8 (0,00120); para tareas sensibles a la precisión conviene usar BFP8 o BF16.
- El formato block-floating-point es específico del hardware Tensix; no es portable a CUDA, ROCm ni a motores como llama.cpp, vLLM o TGI sin conversión adicional.
- No se documentan en la información disponible los sesgos del modelo base ni su comportamiento en idiomas distintos del inglés y el coreano.
- Riesgo de alucinación inherente al modelo base Granite 3.0 8B instruct; no se han publicado evaluaciones específicas tras la cuantización.
- Los pesos empaquetados requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargarán las carpetas `-packed`.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- El repositorio tiene 148 descargas y 0 likes, lo que indica una validación comunitaria limitada; conviene verificar los pesos con `verify_grid.py` antes de usarlos en producción.
- La model card no detalla la longitud de contexto soportada ni los idiomas oficiales del modelo base; hay que consultar la model card de IBM para esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
