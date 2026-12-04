# zhaokeqi/rwkv8-rk3588-r8rk

## Resumen
rwkv8-rk3588-r8rk es un paquete de pesos preempaquetados en formato `.r8rk` (~1,15 GB) derivado de BlinkDL/rwkv-8-pile, pensado para ejecutar RWKV-8 en la NPU del SoC Rockchip RK3588. No es un modelo entrenado desde cero: es una conversion con cuantizacion mixta optimizada para el runtime RKNN, publicada por el usuario zhaokeqi y vinculada al proyecto rwkv8-rk3588-npu de zhaoyilun. El modelo base es un RWKV-8 de 12 capas con `d_model=768`, `head_size=64` y vocabulario de 50.304 tokens, entrenado sobre el dataset Pile (checkpoint `rwkv-8-pile-rc00-20250508.pth`).

La relevancia de esta ficha es practica: demuestra que un modelo RWKV de ~590 M de parametros puede correr en hardware de borde a 51,8-53,7 tokens por segundo con un consumo de memoria de 376 MB, manteniendo paridad numerica casi exacta con la simulacion CPU en int32. RWKV sustituye la atencion cuadratica por una recurrencia lineal (WKV), lo que da coste de decodificacion constante por token, algo especialmente atractivo en NPUs de borde con recursos limitados.

La licencia Apache 2.0 y el formato empaquetado lo hacen directamente desplegable en placas RK3588 (Orange Pi 5, Radxa Rock 5, placas industriales), aunque el ecosistema de herramientas es especifico y no hay benchmarks de calidad publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-8 (recurrencia lineal WKV7, sin atencion cuadratica) |
| Parametros totales | ~590 M (463,6 M en la tabla DeepEmbed `ffn.enn.weight`; resto en capas densas y pesos auxiliares) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RWKV tiene estado recurrente de tamano fijo; no se especifica ventana en la model card) |
| Tipos de cuantizacion | Mixta: INT8 W8A8 en capas densas (R, K, V, O, FFN_K, FFN_V, Head), FP16 en tabla DeepEmbed, FP32 en LayerNorm, GroupNorm, LoRA y estado WKV7 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.r8rk` (bundle preempaquetado para RKNN); el modelo base original esta en `.pth` |
| Capas | 12 |
| Dimension del modelo (`d_model`) | 768 |
| `head_size` | 64 |
| Vocabulario | 50.304 tokens |
| Tamano del bundle | ~1,15 GB (123,6 MB densas INT8 + 927 MB DeepEmbed FP16 + 21,2 MB FP32) |
| Runtime objetivo | RKNN (`librknnrt.so.2.4.1b0`), NPU RK3588 a 1000 MHz |
| Checksum SHA-256 | `177500b25fd2b6dd3fb47cab75883d29bfc5761318a708334af91623e0562912` |

## Arquitectura y entrenamiento
El modelo base es RWKV-8, una arquitectura recurrente con mecanismo WKV7 que sustituye la atencion por una recurrencia de estado fijo. En esta variante el estado WKV7 tiene forma `[12, 64, 64]` y se mantiene en FP32 durante la inferencia para preservar estabilidad numerica. La capa `ffn.enn.weight` es una tabla DeepEmbed de 463,6 M parametros que se transpone a `[vocab_size, n_layer, n_embd]` para que cada token lea un slice contiguo de 18 KB por paso, con un coste medido de 0,10 ms por token.

El entrenamiento original corresponde a BlinkDL/rwkv-8-pile, entrenado sobre el dataset Pile (checkpoint `rwkv-8-pile-rc00-20250508.pth`). La model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La contribucion de este repositorio no es el entrenamiento sino la conversion: cuantizacion INT8 por canal simetrica para las capas densas, empaquetado en layout `NATIVE` de 3 nucleos NPU, y verificacion de paridad numerica contra la simulacion CPU exacta en int32 (320/320 continuaciones greedy identicas bit a bit, coseno de 1,0 en prefill de 10 pasos y 0,9999676 en 41 pasos, 32/32 coincidencias greedy frente a la referencia PyTorch).

## Capacidades
- Generacion de texto autoregresiva en ingles con decodificacion greedy verificada.
- Razonamiento y modelado de lenguaje general, heredados del entrenamiento sobre Pile.
- Decodificacion con coste constante por token gracias a la recurrencia WKV (sin cache KV creciente).
- Estado recurrente de tamano fijo, adecuado para streaming y conversaciones de duracion indefinida sin crecimiento de memoria.
- Ejecucion en NPU de borde con cuantizacion mixta y paridad numerica verificada frente a CPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso
- Inferencia de borde en placas RK3588: desplegar generacion de texto en Orange Pi 5, Radxa Rock 5 u homologas industriales con 376 MB de RSS, sin GPU dedicada.
- Asistentes embebidos offline: un dispositivo sin conectividad puede mantener conversaciones multi-turno gracias al estado recurrente de tamano fijo, que no crece con la longitud del historial.
- Procesamiento de texto en tiempo real en kioscos o paneles: a 51,8-53,7 tok/s la latencia por token (17,2-18,4 ms) permite respuestas percibidas como instantaneas.
- Clasificacion y etiquetado de texto en el dispositivo: usar el modelo como base para tareas de NLP ligero en gateways IoT, evitando enviar datos a la nube.
- Prototipado de investigacion en arquitecturas RWKV: el bundle permite validar paridad numerica NPU vs CPU int32 con checksums verificables, util para estudiar cuantizacion en hardware de borde.
- Educacion y demos de IA de borde: bajo coste de hardware y licencia Apache 2.0 facilitan talleres y pruebas de concepto en entornos con recursos limitados.
- Sustitucion de modelos transformer pequenos en pipelines con restricciones de memoria: el estado fijo y la tabla DeepEmbed mapeada en `mmap` reducen la presion de RAM frente a caches KV convencionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de rendimiento y paridad numerica en RK3588:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 51,8-53,7 tok/s (17,2-18,4 ms/token) |
| Memoria residente (VmRSS) | 376 MB |
| Coste de lookup DeepEmbed | 0,10 ms/token |
| Paridad greedy NPU vs CPU int32 | 320/320 continuaciones identicas bit a bit |
| Coseno de prefill (10 pasos) | 1,0 |
| Coseno de prefill (41 pasos) | 0,9999676 |
| Coincidencia greedy vs referencia PyTorch | 32/32 |
| Configuracion de medida | `librknnrt.so.2.4.1b0`, NPU 1000 MHz, DMC 1968-2400 MHz, prompt de 10 tokens + decodificacion de 100 tokens |

## Requisitos de hardware
- VRAM/RAM estimada: 376 MB de VmRSS en ejecucion segun la model card; el bundle en disco ocupa ~1,15 GB (927 MB corresponden a la tabla DeepEmbed en FP16, mapeada con `mmap`).
- GPU recomendadas: no aplica; el objetivo es la NPU integrada del RK3588. No se documenta soporte para A100, H100 ni RTX 4090 en esta informacion.
- Cabe en hardware de consumo: si, en placas SBC con RK3588 (Orange Pi 5, Radxa Rock 5, etc.), no en GPU de escritorio por la naturaleza del formato `.r8rk`.
- Opciones de despliegue: runtime RKNN con `librknnrt.so.2.4.1b0` y el proyecto rwkv8-rk3588-npu; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,2-18,4 ms por token de decodificacion, 51,8-53,7 tok/s, con NPU a 1000 MHz y DMC entre 1968 y 2400 MHz bajo carga.
- Dependencias no incluidas en el repo: `20B_tokenizer.json` y la libreria Rockchip `librknnrt.so` deben obtenerse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rwkv8-rk3588-r8rk (este) | ~590 M | no disponible (estado recurrente fijo) | 51,8-53,7 tok/s en RK3588, 376 MB RSS | Apache 2.0 | Hugging Face, formato `.r8rk` |
| BlinkDL/rwkv-8-pile (base) | ~590 M | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face, `.pth` |
| Modelos transformer pequenos en RK3588 (p. ej. variantes de <1 B) | del orden de 100 M-1 B | tipicamente 2 K-8 K tokens | no disponible | variable | variable; requieren conversion propia a RKNN |
| Modelos de borde tipo Llama 3.2 1B / Qwen2.5 0.5B | 0,5-1,2 B | 32 K-128 K tokens | no disponible en esta informacion | licencias comunitarias | amplia, con soporte en llama.cpp y Ollama |

La comparativa es cualitativa: no hay benchmarks de calidad publicados para este bundle, y los modelos transformer de referencia no se han medido en la misma placa en la informacion disponible.

## Limitaciones y advertencias
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No hay benchmarks de calidad publicados: se desconoce el rendimiento real en MMLU, HumanEval, GSM8K u otras tareas frente a alternativas.
- El formato `.r8rk` es propietario del proyecto rwkv8-rk3588-npu y no es portable a otros runtimes sin conversion.
- Requiere la libreria Rockchip `librknnrt.so.2.4.1b0` y el tokenizador `20B_tokenizer.json`, que no se incluyen en el repositorio.
- La cuantizacion INT8 en capas densas puede degradar la calidad frente al modelo en FP32; la paridad verificada es numerica frente a la simulacion int32, no una evaluacion de calidad linguistica.
- Riesgo de alucinacion inherente a un modelo de lenguaje de ~590 M entrenado sobre Pile; no se documentan mitigaciones.
- Sesgos: no se documenta analisis de sesgos; el dataset Pile tiene sesgos conocidos de fuentes web.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base BlinkDL/rwkv-8-pile y del dataset Pile para el caso concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion comunitaria independiente.
- No se documenta soporte de tool calling, agentes, vision ni audio; no asumir estas capacidades en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/zhaokeqi/rwkv8-rk3588-r8rk
- Proyecto de inferencia rwkv8-rk3588-npu: https://github.com/zhaoyilun/rwkv8-rk3588-npu
- Modelo base: https://huggingface.co/BlinkDL/rwkv-8-pile
- Checksum SHA-256 del bundle: `177500b25fd2b6dd3fb47cab75883d29bfc5761318a708334af91623e0562912`
