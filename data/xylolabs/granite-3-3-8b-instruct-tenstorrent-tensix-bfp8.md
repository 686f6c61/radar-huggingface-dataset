# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Este repositorio contiene una versión cuantizada del modelo `ibm-granite/granite-3.3-8b-instruct` de IBM, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La cuantización emplea el formato block floating point `bfloat8_b` (BFP8) en las capas de atención y MLP, manteniendo el resto de pesos en bf16. El objetivo es reducir la huella de memoria del modelo (de aproximadamente 16 GB en bf16 a 8,87 GB empaquetado) para hacer viable su despliegue en NPUs con memoria limitada, con una degradación de calidad medida y acotada.

El modelo base es un transformer denso de 8.372.219.904 parámetros (8B), entrenado por IBM para generación de texto, razonamiento, código y soporte de tool calling, con una ventana de contexto de 128.000 tokens según la documentación del modelo original. Esta variante no modifica la arquitectura ni el entrenamiento: solo re-codifica los pesos en un formato numérico compatible con el hardware Tensix y con `ttnn`/`tt-metal`.

La relevancia de esta ficha radica en que es un ejemplo concreto de cuantización orientada a hardware específico (no a GPUs convencionales), con métricas de fidelidad publicadas (KL medio de 0,00262 frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano) y con dos carpetas de artefactos: `bfp8/` (carga con Transformers estándar) y `bfp8-packed/` (tiles Tensix listos para `tensix-runner`). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: granite-3.3-8b-instruct); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.372.219.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base declara 128.000 tokens en su model card original, no verificable aqui) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en atención y MLP; resto en bf16. Dos variantes: `bfp8/` y `bfp8-packed/` (tiles Tensix) |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; `bfp8-packed/` en bytes de tiles Tensix; scripts `pack_tensix.py` y `verify_grid.py` incluidos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `granite-3.3-8b-instruct` de IBM: un transformer denso decoder-only de 8B parámetros. Esta variante no introduce cambios estructurales ni re-entrena el modelo; su aportación es la re-codificación de pesos en formato `bfloat8_b` (block floating point de 8 bits con exponente compartido por bloque) para las matrices de atención y MLP, dejando el resto en bf16. El formato BFP8 es el que soportan de forma nativa los núcleos Tensix de Tenstorrent a través de `ttnn`, lo que permite almacenar y operar las matrices directamente en la NPU sin conversión en tiempo de ejecución.

La fidelidad de la cuantización se documenta con una métrica de divergencia: KL medio de 0,00262 frente a BF16, calculado sobre 15.840 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat. El límite declarado es 1,5 veces la KL de referencia de Q4_K_M. La carpeta `bfp8-packed/` contiene los mismos valores almacenados como bytes de tiles Tensix y se verifica idéntica tensor a tensor (salvo el signo del cero, `-0.0` que carga como `+0.0`). No se proporcionan datos sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO; esa información corresponde a la model card del modelo base de IBM, no incluida en la información proporcionada.

## Capacidades

- Generación de texto en inglés y otros idiomas (el modelo base es multilingüe; la lista exacta no está disponible en la información proporcionada).
- Razonamiento y respuesta a instrucciones en formato chat mediante plantilla de conversación.
- Generación de código y tareas de matemáticas (capacidades heredadas del modelo base granite-3.3-8b-instruct; sin benchmarks específicos en esta ficha).
- Soporte de tool calling / function calling (heredado del modelo base; no verificado en esta variante).
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`.
- Carga estándar con Transformers en GPUs convencionales usando la carpeta `bfp8/` con `dtype="bfloat16"` y `device_map="auto"`.
- Empaquetado en tiles Tensix mediante `pack_tensix.py` para su uso con `tensix-runner`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Cargar `bfp8-packed/` en una NPU Wormhole o Blackhole con `tensix-runner` permite servir el modelo de 8B con 8,87 GB de pesos, ajustándose a la memoria DRAM de estas tarjetas y evitando GPUs dedicadas.
- Inferencia en servidores con Transformers: usar la carpeta `bfp8/` con `AutoModelForCausalLM` y `device_map="auto"` permite ejecutar el modelo en GPU convencional reduciendo la huella de memoria respecto a bf16, con una pérdida de calidad medida de KL 0,00262.
- Prototipado e investigación en hardware alternativo: sirve como referencia para estudiar el impacto de BFP8 frente a bf16 en tareas de generación, gracias a las métricas de KL publicadas y a los scripts de verificación tensor a tensor.
- Asistente conversacional multi-turno: el modelo base soporta plantilla de chat; esta variante puede integrarse en aplicaciones de atención al cliente o asistentes internos donde el coste energético o la disponibilidad de NPUs sea un factor decisivo.
- Generación de código en pipelines de desarrollo: al heredar las capacidades del modelo base, puede integrarse en herramientas de autocompletado o revisión, aunque la validación de tool calling en esta variante no está documentada.
- Evaluación comparativa de cuantizaciones: la carpeta `BENCHMARKS.md` y los scripts permiten reproducir la comparación BFP8 vs Q4_K_M y BF16, útil para equipos que deciden entre formatos de cuantización para hardware Tensix.
- Educación y demos: el tamaño de 8,87 GB empaquetado y la licencia Apache 2.0 facilitan su uso en entornos académicos y demostraciones de inferencia en NPUs.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente una métrica de fidelidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproduce a continuación:

| Metrica | Valor |
|---|---|
| KL medio vs BF16 | 0,00262 |
| Posiciones evaluadas | 15.840 (WikiText-2 test + Wikipedia coreano, plano y en plantilla de chat) |
| Limite de referencia | 1,5x la KL de Q4_K_M |
| Tamano empaquetado `bfp8/` | 8,871 GB |
| Tamano empaquetado `bfp8-packed/` | 9,277 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos en `bfp8/` ocupan 8,871 GB; en `bfp8-packed/` 9,277 GB. A ello hay que sumar la caché KV y overhead del runtime, por lo que se recomienda al menos 12-16 GB de memoria disponible en GPU o NPU.
- GPUs recomendadas: cualquier GPU con al menos 16 GB de VRAM para carga en bf16 vía Transformers (RTX 4090, A100, H100). No se especifican requisitos mínimos exactos en la información proporcionada.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole con soporte `ttnn`/`tt-metal`; la carpeta `bfp8-packed/` requiere `tensix-runner` versión 1cd8d64 o posterior.
- ¿Cabe en GPU consumer? Sí, en tarjetas con 16 GB o más (RTX 4080/4090, por ejemplo), aunque la variante está optimizada para Tensix, no para CUDA.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), `ttnn`/`tt-metal` para Tensix, `tensix-runner` para los pesos empaquetados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8 (este) | 8,37B | No disponible | BFP8 + bf16, safetensors/tiles Tensix | Apache 2.0 | Hugging Face, 171 descargas |
| ibm-granite/granite-3.3-8b-instruct (base) | 8,37B | 128.000 tokens (segun model card original, no verificable aqui) | bf16 safetensors | Apache 2.0 | Hugging Face |
| Cuantizacion Q4_K_M del mismo base (referencia citada) | 8,37B | Igual que el base | GGUF 4-bit | Apache 2.0 | Comunidad (no enlazada en la informacion) |
| Otras variantes BFP8 para Tensix | No disponible | No disponible | BFP8 | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la información proporcionada; la única comparación publicada es la KL frente a BF16 y Q4_K_M.

## Limitaciones y advertencias

- La cuantización BFP8 introduce una divergencia medible (KL 0,00262) respecto a BF16; aunque acotada, puede afectar a tareas sensibles a la precisión numérica (matemáticas exactas, código con requisitos estrictos).
- El modelo está optimizado para hardware Tenstorrent Tensix; en GPUs convencionales funciona vía Transformers, pero no se aprovechan las ventajas del formato BFP8 en cuanto a velocidad.
- La carpeta `bfp8-packed/` requiere una versión concreta de `tensix-runner` (1cd8d64 o posterior); versiones anteriores pueden no cargar los tiles correctamente.
- No se documentan los idiomas soportados ni el comportamiento multilingüe de esta variante; la evaluación KL solo cubre inglés y coreano.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) específicos para esta variante; el rendimiento en tareas debe inferirse del modelo base.
- Riesgo de alucinación y sesgos: heredados del modelo base de IBM, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` para conocer los cambios introducidos por Xylolabs.
- El repositorio tiene 0 likes y 171 descargas en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.
- La fecha de creación (2026-11-11) y actualización (2026-12-10) son las registradas en Hugging Face; verificar que los artefactos correspondan a la versión esperada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de código `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `tensix-runner` (versión 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
