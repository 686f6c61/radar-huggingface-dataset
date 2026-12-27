# Xylolabs/Qwen3.5-0.8B-QC

## Resumen

Qwen3.5-0.8B-QC es una distribucion cuantizada del modelo Qwen/Qwen3.5-0.8B preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN. No se trata de pesos en formato safetensors o GGUF, sino de binarios de contexto QNN particionados que compilan el grafo para la unidad de proceso neural Hexagon (HTP), lo que permite inferencia local en hardware movil o embebido sin GPU dedicada.

El modelo base es un decodificador hibrido de 24 capas y 0.8B de parametros que combina 18 capas de Gated DeltaNet con 6 capas de atencion GQA con Partial-RoPE, una arquitectura disenada para reducir el coste de atencion en contextos largos. La distribucion divide el modelo en dos binarios context W8A16 con pesos compartidos (AR=8 y AR=1), con estado recurrente en UINT16 y cache KV en UINT8, mas una cabeza LM W8A16 separada, repartidos entre dos dominios de proteccion FastRPC y con una longitud de contexto de 1024 tokens.

Su relevancia actual radica en que demuestra que un LLM moderno de 0.8B puede ejecutarse en la NPU de un SoC como el QCS6490 DragonWing: la ficha del autor reporta 18.07 tok/s de prefill y 14.19 tok/s de decodificacion con un consumo de memoria RSS de 428 MB y 55.1 °C de temperatura. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial y su integracion en aplicaciones de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador hibrido causal: 18 capas Gated DeltaNet + 6 capas GQA con Partial-RoPE; 24 capas totales |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B; dimension oculta 1024) |
| Parametros activos | No disponible (la informacion proporcionada no indica configuracion MoE para el tamano 0.8B) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones 16 bits); estado recurrente UINT16 y cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (la ficha del modelo base declara cobertura global ampliada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); repo de 1.3 GB; libreria onnxruntime |

## Arquitectura y entrenamiento

La distribucion reproduce el decodificador hibrido del Qwen3.5-0.8B: un bloque repetido 6 veces con la estructura 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention), totalizando 24 capas. Las Gated DeltaNet son una variante de modelos de estado recurrente con compuerta que sustituye la atencion completa en dos tercios de las capas, mientras que las 6 capas restantes usan atencion GQA con Partial-RoPE. El modelo base tiene 248320 entradas de embedding (con padding), dimension oculta 1024 y un codificador de vision, aunque esta distribucion es solo para generacion de texto.

Xylolabs no entrena el modelo: cuantiza y empaqueta el checkpoint `2fc06364715b` de Qwen/Qwen3.5-0.8B en dos binarios de contexto QNN con pesos compartidos para los modos AR=8 y AR=1, mas una cabeza LM W8A16, distribuidos en dos dominios de proteccion FastRPC. Segun el base model card, Qwen3.5 se entreno con pre-training multimodal de fusion temprana, post-training con RL escalado en entornos multiagente y soporte para 201 idiomas; no se detallan el numero de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y otros idiomas segun la cobertura declarada del modelo base.
- Razonamiento de uso general y conocimiento basico hasta la escala de 0.8B parametros.
- Resolucion de operaciones aritmeticas simples y copia de lineas: la verificacion del pack evalua sumas, conocimiento general y copia literal.
- Prefill acelerado con `--use-ar-prefill`, que procesa 8 tokens a la vez y multiplica por casi cuatro la velocidad de lectura de prompt.
- Ejecucion en NPU Hexagon (HTP v68) mediante ONNX Runtime QNN, sin GPU.
- Capacidades de vision, tool calling, function calling y razonamiento multi-paso no estan documentadas para esta distribucion cuantizada en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos moviles y IoT: el pack cabe en 428 MB de RSS y se ejecuta en la NPU de un SoC QCS6490, lo que permite respuestas locales sin conexion en telefonos, wearables o paneles industriales.
- Clasificacion y enrutado de intenciones en el borde: con contexto de 1024 tokens y 14.19 tok/s de decodificacion, puede resolver tareas cortas de extraccion de etiquetas, resumen o categorizacion donde no se requiere conectividad a la nube.
- Prototipado rapido de agentes embebidos: los binarios AR=8 permiten prefill a 69.43 tok/s, adecuado para iterar sobre prompts de menos de mil tokens antes de portar la logica a produccion.
- Educacion y tutoria sin conexion: las pruebas de sumas, conocimiento general y copia literal indican un uso viable como asistente de ejercicios basicos en entornos con privacidad estricta.
- Automatizacion industrial en robots y equipos de campo: al ejecutarse en NPU con bajo consumo termico (55.1 °C en las pruebas), se integra en controladores que no pueden montar GPUs.
- Evaluacion y benchmarking de herramientas de cuantizacion: el repositorio sirve como referencia tecnica de como empaquetar modelos hibridos DeltaNet en contextos QNN partidos con pesos compartidos.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia en QCS6490 DragonWing (Hexagon HTP v68 en modo `burst`, un nucleo Cortex-A78 con `taskset -c 4`, `pp128`/`tg32`, `ctx_len=1024`, 2-PD):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 | 767.3 MB | 18.07 / 69.43 tok/s | 14.19 tok/s | 428 MB / 55.1 °C |

Pruebas de precision con 96 preguntas cortas en ingles y coreano (sumas, conocimiento general, copia de linea) con decodificacion greedy:

| Modelo | Correctas | Texto identico al original |
| --- | ---: | ---: |
| Qwen/Qwen3.5-0.8B BF16 | 64 de 96 | No disponible |
| Este pack en QCS6490 DragonWing | 64 de 96 | 64 |
| Este pack con `--use-ar-prefill` | 64 de 96 | 74 |

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probada en el SoC QCS6490 DragonWing.
- Tamano de los binarios: 767.3 MB (shards mas cabeza LM), con 1.3 GB de repositorio completo.
- Memoria de trabajo: 428 MB de RSS medidos con `ctx_len=1024` y un nucleo Cortex-A78.
- No se ha verificado ejecucion en GPU convencional ni en Apple Silicon; el backend `onnxruntime-qnn` requiere el SDK y los drivers de Qualcomm.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, `tokenizers<1`, `numpy` y `huggingface-hub`; el script `run_qwen3_5_qcs6490.py` del propio repositorio. No se proporciona conversion a llama.cpp, Ollama, vLLM ni TGI para esta distribucion.
- Latencia y throughput: prefill de 18.07 tok/s token a token o 69.43 tok/s con `--use-ar-prefill`; decodificacion de 14.19 tok/s. No hay mediciones en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relevante |
| --- | --- | --- | --- | --- | --- |
| Qwen3.5-0.8B-QC (este) | 0.8B | 1024 | QNN context binaries | Apache 2.0 | 14.19 tok/s decode en Hexagon NPU; 64/96 correctas |
| Qwen/Qwen3.5-0.8B BF16 | 0.8B | No disponible en la informacion | Safetensors (Transformers) | Apache 2.0 | 64/96 correctas; requiere GPU o CPU con mayor consumo |
| Otros packs QNN de tamano similar | No disponible | No disponible | QNN | No disponible | No disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy por debajo del contexto declarado del modelo original; prompts o historiales mas largos deben recortarse.
- Escala de 0.8B parametros: el riesgo de alucinacion es alto en conocimiento factual y razonamiento complejo.
- Cobertura idiomatica verificada solo en ingles y coreano; el chino y otros idiomas no tienen resultados publicados en este pack.
- Ejecucion unicamente en NPU Hexagon; la dependencia de drivers y del SDK de Qualcomm complica el despliegue en plataformas ajenas.
- Los binarios se sustituyeron el 2026-12-27: quien haya descargado una version anterior tiene un bug en el modo `--use-ar-prefill` que reducia la precision a 63/96, por lo que debe volver a descargar el pack.
- Diferencias de texto identico al original: 64 en modo token a token y 74 con AR=8, indicando que el prefill vectorizado altera ligeramente las salidas.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas dragonwing y Hexagon son propiedad de Qualcomm.
- No se documentan controles de filtrado de seguridad propios de este pack mas alla de los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-5-0-8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.5
- Verificacion detallada: BENCHMARKS.md en el repositorio del modelo
