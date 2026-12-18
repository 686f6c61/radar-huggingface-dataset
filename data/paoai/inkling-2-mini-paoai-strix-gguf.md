# PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF

## Resumen

Inkling-2-Mini-PaoAI-STRIX-GGUF es una cuantización comunitaria en formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por PaoAI y optimizada específicamente para el hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un MoE híbrido de 26,4B parámetros físicos con 5,4B parámetros activos efectivos, atención híbrida de ventana deslizante más sesgo relativo global, y capacidad de visión mediante un proyector multimodal separado.

El repositorio unifica dos niveles de cuantización del tronco (STRIX-NVFP4-1.0 de 17,63 GB y STRIX-Q3-1.0 de 13,58 GB), dos borradores para decodificación especulativa (DFlash2-Q4_K_M y DSpark-Q8_0) y el proyector de visión mmproj-F16. El objetivo es habilitar inferencia con contexto de 262.144 tokens (256K) en equipos Strix Halo de 32 GB sin swap, con velocidades de lectura superiores a 1.900 t/s y generación de 41,7-85,3 t/s según la carga de trabajo.

La relevancia actual radica en que demuestra que un modelo MoE de 26B con visión y contexto de 256K puede ejecutarse íntegramente en memoria unificada de un SoC de consumo, gracias a una combinación de cuantización NVFP4 nativa en las primeras capas, decodificación especulativa sin pérdida y un motor de inferencia dedicado (paoai-engine).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención de ventana deslizante + sesgo relativo global, looped MoE, multimodal (visión) |
| Parametros totales | 26,4B (físicos del modelo base) |
| Parametros activos | 5,4B (efectivos, MoE con loop) |
| Longitud de contexto | 262.144 tokens (256K), cualificado |
| Tipos de cuantizacion | NVFP4 (capas 0-19), Q8_0/MXFP8 (capas 20-23), F32 (loop/conv/norm/sink); tier alternativo Q3; borradores Q4_K_M y Q8_0; proyector visión F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 32,7 GB |
| Tamano del tronco | 17,63 GB (NVFP4) / 13,58 GB (Q3) |
| Borradores | DFlash2-Q4_K_M (0,30 GB), DSpark-Q8_0 (0,50 GB) |
| Proyector visión | mmproj-F16 (0,64 GB) |
| Motor recomendado | paoai-engine 2.2.0 / 2.3.0 (contenedor ghcr.io/guevae2/paoai-engine) |
| Hardware objetivo | AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture-of-Experts con mecanismo de loop, lo que da lugar a 26,4B parámetros físicos pero solo 5,4B activos por token. La atención combina ventanas deslizantes locales con sesgo relativo global, un diseño que reduce el coste cuadrático en contextos largos y permite alcanzar 262.144 tokens de ventana cualificada. El componente multimodal se gestiona mediante un proyector de visión independiente (mmproj-F16) que se carga junto al tronco.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La cuantización comunitaria de PaoAI introduce varias innovaciones técnicas: cuantización NVFP4 nativa en las capas 0-19 con passthrough, Q8_0/MXFP8 en las capas 20-23, y F32 para componentes sensibles (loop, convoluciones, normalizaciones y sinks de atención). Además, el repositorio incluye decodificación especulativa sin pérdida (verificación exacta con 0,000000 de deriva del sampler) mediante dos borradores alternativos, DFlash2 y DSpark, y un motor de inferencia dedicado (paoai-engine) con kernels optimizados para gfx1151 y soporte opcional de prefill en la NPU XDNA2 (0x01), que añade entre un 1,5% y un 3,9% de rendimiento en pruebas controladas a 120 W.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-F16.
- Razonamiento multi-paso y tareas de código, con rendimiento medido específicamente en cargas de código y edición.
- Decodificación especulativa sin pérdida con borradores DFlash2 y DSpark, que acelera la generación manteniendo verificación exacta.
- Contexto largo cualificado de 262.144 tokens, con pruebas de needle-in-a-haystack superadas (PASS) tanto en el tier NVFP4 como en Q3.
- Soporte de agentes y flujos multi-turno gracias a la ventana de 256K y a la velocidad de prefill superior a 1.000 t/s en contextos largos.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de código en local sobre Strix Halo: el tier NVFP4-1.0 alcanza 70,5 t/s en modo greedy para código a 8K y 63,2 t/s a 64K, lo que permite integrarlo en editores o pipelines de CI/CD sin depender de la nube.
- Edición de código a gran escala: con 92,7 t/s en tareas de edición a 8K y 44,0 t/s a 256K, el modelo puede reescribir ficheros completos o aplicar parches sobre repositorios extensos manteniendo el contexto del proyecto.
- Análisis de documentos largos con visión: la combinación de contexto de 256K y proyector multimodal permite procesar informes, contratos o documentación técnica con imágenes incrustadas en una sola pasada.
- Atención al cliente multi-turno: la ventana de 262.144 tokens y la velocidad de prefill (1.098,6 t/s a 256K) hacen viable mantener historiales extensos de conversación sin truncar.
- Razonamiento con modo think en equipos de 32 GB: el tier Q3-1.0 (13,58 GB) deja margen para multitarea en PCs Strix Halo de 32 GB, ejecutando tareas de razonamiento a 45,4 t/s en 8K.
- Investigación sobre cuantización y decodificación especulativa: el repositorio sirve como referencia reproducible para estudiar NVFP4, imatrix y verificación sin pérdida en hardware AMD.
- Despliegue en contenedor sellado: el motor paoai-engine 2.2.0 permite empaquetar el modelo y los borradores en un contenedor con swap cero, útil para entornos de laboratorio o demostraciones reproducibles.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor en un Strix Halo de 128 GB (gfx1151, 120 W STAPM, configuración -c 262144 -b 2048 -ub 2048, DFlash2 n_max=5, temp=1.0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Tier | 8K Prosa (pp/tg) | 8K Código (pp/tg) | 8K Edición (pp/tg) | 64K Needle (pp/tg) | 256K (pp/tg) |
|---|---|---|---|---|---|
| Q3-1.0 + DFlash2 (Q8_0 KV) | 1.543,9 / 36,2 | 1.379,0 / 35,5 | 1.281,6 / 86,9 | 1.359,2 / 25,0 | 960,8 / 14,1 |
| NVFP4-1.0 + DFlash2 (Q8_0 KV) | 1.901,8 / 42,3 | 1.655,0 / 41,7 | 1.567,6 / 85,3 | 1.629,0 / 28,8 | 1.098,6 / 20,1 |
| NVFP4-1.0 + DFlash2 (F16 KV) | 1.911,7 / 38,0 | 1.649,1 / 34,0 | 1.587,6 / 78,8 | 1.661,2 / 22,1 | 1.110,9 / 12,9 |

| Métrica de calidad | NVFP4-1.0 | Q3-1.0 |
|---|---|---|
| KLD vs BF16 (Q8 KV) | 0,003119 | 0,014560 |
| KLD vs BF16 (F16 KV) | 0,002907 | 0,014709 |
| Same Top-1 (Q8 KV) | 97,85% | 95,13% |
| Same Top-1 (F16 KV) | 97,92% | 95,14% |

| Contexto | llama.cpp stock (pp/tg) | paoai-engine (pp/tg) | Aceleración pp | Aceleración tg |
|---|---|---|---|---|
| 8K | 584,7 / 32,7 | 1.901,8 / 42,3 | 3,25x | 1,29x |
| 64K | 183,8 / 13,5 | 1.629,0 / 28,8 | 8,86x | 2,13x |
| 256K | Timeout (>1,1 h) | 1.098,6 / 20,1 | Desbloqueado | Desbloqueado |

En modo greedy (temp=0) sobre NVFP4-1.0 con Q8_0 KV se midieron 70,5 t/s en código a 8K, 92,7 t/s en edición a 8K, 63,2 t/s en código a 64K y 44,0 t/s en código a 256K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 23,0 GiB para NVFP4-1.0 con DFlash2, visión y KV Q8_0 a 256K; aproximadamente 19,0 GiB para Q3-1.0 en la misma configuración.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) es el objetivo principal. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en PC Strix Halo de 32 GB: verificado con MemorySwapMax=0 y swap=0B a contexto completo de 262.144 tokens (NVFP4: 1.645,0 pp / 23,6 tg; Q3: 1.343,7 / 22,6 a 64K).
- También validado en configuraciones de 64 GB y 128 GB de Strix Halo.
- Opciones de despliegue: motor paoai-engine 2.2.0 o 2.3.0 (contenedor ghcr.io/guevae2/paoai-engine, licencia MIT, repositorio github.com/guevae2/paoai-engine); compatible con llama.cpp (el rendimiento stock es notablemente inferior en contextos largos).
- Aceleración opcional: prefill en NPU XDNA2 (flag 0x01), con +1,5-3,9% en pruebas ABBA a 120 W.
- Latencia y throughput: prefill de 1.901,8 t/s a 8K y 1.098,6 t/s a 256K; generación de 42,3 t/s a 8K y 20,1 t/s a 256K en el tier NVFP4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparativas directas con modelos de la misma categoría en la información proporcionada. La única comparación documentada es frente a llama.cpp stock ejecutando el mismo NVFP4, donde paoai-engine logra entre 3,25x y 8,86x de aceleración en prefill y hasta 2,13x en decodificación a 64K.

| Aspecto | Inkling-2-Mini-PaoAI-STRIX (NVFP4) | Inkling-2-Mini-PaoAI-STRIX (Q3) | llama.cpp stock (NVFP4) |
|---|---|---|---|
| Parámetros | 26,4B / 5,4B activos | 26,4B / 5,4B activos | 26,4B / 5,4B activos |
| Contexto | 262.144 | 262.144 | 262.144 (timeout práctico) |
| Prefill 64K | 1.629,0 t/s | 1.359,2 t/s | 183,8 t/s |
| Generación 64K | 28,8 t/s | 25,0 t/s | 13,5 t/s |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | GGUF en HF | GGUF en HF | GGUF en HF |

## Limitaciones y advertencias

- El modelo base solo declara soporte de inglés; no se documentan capacidades multilingües.
- La cuantización NVFP4 y Q3 introduce pérdida de calidad medible: KLD de 0,003119 (NVFP4) y 0,014560 (Q3) frente a BF16, con Same Top-1 del 97,85% y 95,13% respectivamente.
- El rendimiento medido corresponde exclusivamente a hardware AMD Strix Halo (gfx1151); no hay datos de rendimiento en GPUs NVIDIA u otras plataformas.
- El motor paoai-engine es un componente externo al ecosistema llama.cpp estándar; el rendimiento con llama.cpp stock es drásticamente inferior en contextos largos (timeout a 256K).
- Las cifras de rendimiento provienen del autor de la cuantización y no han sido replicadas de forma independiente.
- No se documenta soporte explícito de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas interfaces.
- Riesgo de alucinación inherente a modelos de lenguaje; no se aportan datos específicos sobre tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero la cuantización es comunitaria y no está afiliada a Thinking Machines Lab.
- El contexto de 256K requiere configuración específica (-c 262144 -b 2048 -ub 2048) y memoria suficiente; en equipos de 32 GB el margen es ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor paoai-engine (repositorio MIT): https://github.com/guevae2/paoai-engine/tree/engine-inkling2
- Contenedor del motor: ghcr.io/guevae2/paoai-engine:2.2.0
