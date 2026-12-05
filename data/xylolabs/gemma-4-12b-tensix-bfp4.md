# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Gemma-4-12B-Tensix-BFP4 es una versión cuantizada del modelo google/gemma-4-12B, desarrollada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent (familia de aceleradores con arquitectura tt-metal/ttnn). El modelo aplica cuantización de bloque en punto flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto de los pesos en bf16, con el objetivo de reducir el espacio en memoria y adaptar el cómputo al formato nativo de las unidades Tensix (bfloat4_b y bfloat8_b).

El modelo base es un transformer de 12.966.363.184 parámetros (aproximadamente 13B) publicado por Google bajo licencia Apache 2.0. Esta variante conserva la licencia del modelo original y se distribuye en dos carpetas con formatos distintos: BFP4 (8,146 GB empaquetado) y BFP8 (13,596 GB empaquetado). Es relevante para equipos que despliegan inferencia en hardware Tenstorrent y necesitan pesos ya empaquetados para ttnn, evitando la conversión manual desde safetensors en bf16.

La ficha se centra en las características técnicas documentadas por el autor; el modelo base es de tipo any-to-any según el pipeline declarado, aunque la model card solo demuestra generación de texto con `AutoModelForCausalLM` y advierte que se trata del modelo preentrenado sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B); pesos cuantizados con block floating point para Tensix |
| Parametros totales | 12.966.363.184 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / quant8.json e índice de shards); empaquetado adicional para ttnn |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 13B parámetros. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento de tipo block floating point (BFP) sobre las matrices de atención y MLP, dejando el resto de pesos en bf16. Los formatos bfloat4_b y bfloat8_b son nativos de las NPU Tensix y se empaquetan mediante las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0, que realizan una comprobación de ida y vuelta (round-trip) de los valores empaquetados.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí. La innovación técnica destacable es el esquema de cuantización por bloques con dos niveles de precisión (BFP4 y BFP8) y la validación mediante divergencia KL frente a BF16: 0,07334 para BFP4 y 0,00201 para BFP8, medidas sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autoregresiva: la model card demuestra continuación de texto con `AutoModelForCausalLM` y `max_new_tokens`.
- Modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones; no se garantiza comportamiento conversacional.
- Pipeline declarado any-to-any en Hugging Face, aunque no se documentan en la información disponible las modalidades concretas soportadas ni ejemplos de uso multimodal.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, pero no se declara una lista oficial de idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` y empaquetar las matrices con ttnn para ejecutar inferencia en hardware Tensix, aprovechando que los pesos ya están en el formato nativo bfloat4_b o bfloat8_b.
- Investigación en cuantización BFP: usar las dos variantes para estudiar el compromiso entre tamaño (8,1 GB frente a 13,6 GB) y degradación medida por KL (0,07334 frente a 0,00201) en tareas de generación.
- Generación de texto en entornos con memoria limitada: la variante BFP4 reduce el peso empaquetado a 8,146 GB, lo que facilita su ajuste en aceleradores con DRAM restringida frente a los 47,8 GB del repositorio completo.
- Validación de pipelines de empaquetado: emplear `pack_tensix.py` y `verify_grid.py` como referencia para comprobar la integridad de pesos cuantizados antes de desplegarlos en producción.
- Evaluación comparativa de precisión: comparar la salida BFP4 y BFP8 con la del modelo base en bf16 para decidir qué formato usar según la tolerancia a la pérdida de calidad.
- Base para ajuste fino posterior: partir de los pesos cuantizados como referencia de despliegue y contrastar con el modelo original google/gemma-4-12B cuando se requiera máxima fidelidad.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 8,146 | 13,596 |
| KL media frente a BF16 | 0,07334 | 0,00201 |
| Posiciones evaluadas | 8.184 (WikiText-2 test, Wikipedia coreano) | 8.184 (WikiText-2 test, Wikipedia coreano) |
| Limite de referencia | 1,5 x Q4_K_M | 1,5 x Q4_K_M |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada. El autor remite a BENCHMARKS.md para la comparación completa con rivales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño empaquetado es de 8,146 GB (BFP4) y 13,596 GB (BFP8), a lo que hay que sumar activaciones y caché KV en tiempo de ejecución.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte ttnn y tt-metal; el empaquetado se realiza con `ttnn.open_device` y DRAM del dispositivo.
- GPU consumer: no es el objetivo del modelo; la model card solo muestra ejecución en bf16 con `device_map="auto"`, sin cifras de VRAM para GPU.
- Opciones de despliegue: ttnn / tt-metal (formato nativo), transformers con `AutoModelForCausalLM` para la variante en bf16; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tensix-BFP4 | 12,97B | no disponible | BFP4 y BFP8 para Tensix | Apache 2.0 | Hugging Face, 136 descargas |
| google/gemma-4-12B (base) | 12,97B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada por el autor | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos de ~13B cuantizados para hardware específico) no está disponible en la información proporcionada más allá de la referencia Q4_K_M usada como umbral de KL.

## Limitaciones y advertencias

- Modelo preentrenado: no tiene plantilla de chat ni ajuste por instrucciones; su uso conversacional directo puede producir respuestas incoherentes.
- Pérdida de calidad medible: la variante BFP4 presenta una KL media de 0,07334 frente a BF16, muy superior a la de BFP8 (0,00201); conviene validar la tarea concreta antes de elegir BFP4.
- Dependencia de hardware: los pesos están pensados para NPU Tensix; fuera de ese entorno se pierde la ventaja de formato y hay que recurrir a la variante en bf16.
- Idiomas: la evaluación KL solo cubre inglés y coreano; no hay lista oficial de idiomas soportados.
- Sesgos y alucinaciones: no se documentan análisis específicos para esta variante; los riesgos del modelo base (sesgos, alucinación) se heredan.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y la lista de cambios en NOTICE.
- Fecha de creación y actualización: el repositorio se creó el 2026-11-13 y se actualizó el 2026-12-05; la model card menciona correcciones recientes, por lo que conviene revisar BENCHMARKS.md antes de desplegar.
- Descargas y adopción bajas (136 descargas, 0 likes): menor validación comunitaria frente a alternativas más establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
