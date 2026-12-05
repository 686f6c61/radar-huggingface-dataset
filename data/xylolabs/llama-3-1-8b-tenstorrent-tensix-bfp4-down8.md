# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una distribucion cuantizada del modelo meta-llama/Llama-3.1-8B, preparada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El problema que resuelve es la falta de pesos nativos en formatos block-floating-point (BFP) que el hardware Tensix consume de forma eficiente: el repositorio empaqueta matrices en bfloat4_b y bfloat8_b por capa, de modo que el operador puede cargarlas directamente en DRAM del dispositivo sin conversion previa.

La variante concreta de este repositorio (sufijo Down8) aplica bfloat4_b a las proyecciones de atencion y a las proyecciones gate y up del MLP, bfloat8_b a la proyeccion down del MLP y mantiene el resto de tensores en bf16. El resultado es un paquete de aproximadamente 6,967 GB que ocupa un 43 % del tamano del modelo en BF16 (16,06 GB) y presenta una divergencia media de KL de 0,03860 frente a BF16, ligeramente superior a la referencia Q4_K_M de llama.cpp (0,03478).

Es relevante porque demuestra una ruta practica de cuantizacion de 4 bits orientada a hardware especifico, con verificacion de empaquetado incluida (pack_tensix.py y verify_grid.py) y con una comparacion cuantitativa de fidelidad frente a BF16 y frente a una cuantizacion de referencia en CPU. El modelo base tiene 8.030.261.248 parametros y una ventana de contexto de 128.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B) |
| Tipos de cuantizacion | bfloat4_b (atencion, gate y up del MLP), bfloat8_b (down del MLP), bf16 (resto); carpeta alternativa bfp8 con bfloat8_b en atencion y MLP |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy); scripts de empaquetado Apache-2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json por capa), mas scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Llama 3.1 con 8.030 millones de parametros, entrenado por Meta con el pipeline estandar de Llama 3.1 (pretraining a gran escala seguido de alineamiento con SFT y RLHF/DPO). Este repositorio no reentrena ni modifica el comportamiento del modelo: es una conversion post-entrenamiento que reempaqueta los pesos originales en formatos block-floating-point que el hardware Tensix interpreta de forma nativa.

La innovacion tecnica esta en la cuantizacion por bloques con precision mixta: las proyecciones q, k, v, o y las gate/up del MLP se almacenan en bfloat4_b (4 bits por valor con exponente compartido por bloque), mientras que la proyeccion down del MLP se mantiene en bfloat8_b, presumiblemente para limitar la perdida de fidelidad en la capa de salida del bloque. El repositorio incluye metadatos por capa (quant4.json) que indican el formato de cada matriz, junto con herramientas de empaquetado y verificacion que permiten comprobar el round-trip de los valores empaquetados contra el tensor original en torch. La fidelidad se mide con KL divergence sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo preentrenado, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Generacion de codigo y matematicas, heredada del modelo base Llama 3.1-8B.
- Soporte de tool calling y function calling segun el formato del modelo base (no se documenta plantilla de chat en este repositorio).
- Capacidad de agentes y razonamiento multi-paso en la medida en que lo permite el modelo base.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante ttnn, con layouts TILE_LAYOUT y memoria DRAM del dispositivo.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar los pesos bfp4 directamente en NPU Wormhole o Blackhole para inferencia de texto con menor huella de memoria que BF16, aprovechando el soporte nativo de bfloat4_b y bfloat8_b en ttnn.
- Servicio de generacion de texto en ingles y lenguas europeas: el modelo cubre en, de, fr, it, pt y es, adecuado para asistentes de redaccion o resumen en productos multilingues europeos.
- Prototipado de pipelines de cuantizacion: usar pack_tensix.py y verify_grid.py como referencia para empaquetar otros modelos Llama en formatos BFP y validar la fidelidad con KL divergence antes de desplegar.
- Generacion de codigo en entornos con aceleradores Tenstorrent: integrable en flujos de autocompletado o generacion de tests donde el hardware objetivo sea una NPU Tensix y no una GPU.
- Investigacion en cuantizacion de bajo bit: la comparacion explicita de KL frente a Q4_K_M permite estudiar el compromiso entre compresion (6,967 GB frente a 4,921 GB de Q4_K_M) y fidelidad en un hardware concreto.
- Atencion al cliente y procesamiento de documentos largos: la ventana de 128.000 tokens del modelo base permite manejar conversaciones o documentos extensos, siempre que el runtime de Tensix soporte esa longitud de contexto.
- Evaluacion comparativa de backends: util para medir latencia y throughput de un mismo modelo Llama-3.1-8B en NPU Tensix frente a GPU o CPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta fidelidad de cuantizacion medida como divergencia KL media frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (atencion y gate/up en bfloat4_b, down en bfloat8_b) | 6,967 | 0,03860 |
| bfp8 (atencion y MLP en bfloat8_b) | 9,517 | 0,00095 |
| BF16 (unsloth/Llama-3.1-8B) | 16,06 | 0 |
| Q4_K_M (llama.cpp) | 4,921 | 0,03478 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,967 GB para la carpeta bfp4 y 9,517 GB para bfp8 (pesos empaquetados); el modelo completo en BF16 ocupa 16,06 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con el stack tt-metal y la libreria ttnn.
- No esta pensado para GPU consumer convencional: los pesos estan en formatos block-floating-point especificos de Tensix; la carga en transformers se hace con dtype bfloat16 y device_map auto, lo que implica de-cuantizacion a bf16 en memoria.
- Despliegue: ttnn (open_device, as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG), scripts pack_tensix.py y verify_grid.py; tambien carga via transformers AutoModelForCausalLM.
- vLLM, llama.cpp, Ollama y TGI no se documentan para estos pesos; la comparacion con Q4_K_M es solo de fidelidad, no de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8) | 8.030 M | 128.000 | bfloat4_b / bfloat8_b para Tensix | Llama 3.1 | Hugging Face, 157 descargas |
| meta-llama/Llama-3.1-8B | 8.030 M | 128.000 | BF16 | Llama 3.1 | Hugging Face oficial |
| unsloth/Llama-3.1-8B | 8.030 M | 128.000 | BF16 (referencia del autor) | Llama 3.1 | Hugging Face |
| Llama-3.1-8B en Q4_K_M (llama.cpp) | 8.030 M | 128.000 | 4 bits K-quant | Llama 3.1 | Ampliamente disponible |

No se dispone de comparativas de rendimiento en tareas frente a estos modelos en la informacion proporcionada; la unica metrica comparable es la KL frente a BF16 recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no sigue instrucciones de forma fiable sin un ajuste posterior o un prompt adecuado.
- La cuantizacion bfp4 introduce una divergencia de KL de 0,03860 frente a BF16, superior a la de Q4_K_M (0,03478); puede degradar tareas sensibles a precision como matematicas o codigo.
- La medicion de fidelidad solo cubre ingles y coreano; el comportamiento en espanol, hindi o tailandes no esta evaluado.
- Los pesos estan atados al hardware Tensix: fuera de ttnn requieren de-cuantizacion a bf16, lo que anula la ventaja de memoria.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.1-8B, no mitigados en esta conversion.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: restricciones para uso comercial a gran escala y obligacion de cumplir la politica de uso aceptable de Meta.
- El repositorio tiene 157 descargas y 0 likes, con actualizacion reciente (2026-12-04); la validacion en produccion por terceros es escasa.
- La ventana de 128.000 tokens depende de que el runtime de Tensix y la memoria del dispositivo la soporten; no se documenta el limite practico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Referencia BF16: https://huggingface.co/unsloth/Llama-3.1-8B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
