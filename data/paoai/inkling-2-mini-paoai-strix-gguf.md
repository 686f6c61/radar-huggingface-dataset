# PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF

## Resumen

Inkling-2-Mini-PaoAI-STRIX-GGUF es una cuantizacion comunitaria del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por PaoAI. El modelo base es un MoE hibrido de 26,4B parametros fisicos con 5,4B parametros activos por token, atencion de ventana deslizante combinada con atencion global de sesgo relativo, y capacidad de vision (image-text-to-text). Esta publicacion ofrece dos niveles de cuantizacion ("STRIX-NVFP4-1.0" de 17,63 GB y "STRIX-Q3-1.0" de 13,58 GB) junto con drafters de decodificacion especulativa (DFlash2 y DSpark) y un proyector multimodal F16.

La relevancia de esta ficha reside en que el autor afirma haber optimizado el modelo especificamente para AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con un contexto cualificado de 262.144 tokens y un motor propio de inferencia (ghcr.io/guevae2/paoai-engine:2.2.0, de codigo cerrado). Se trata de una cuantizacion de nicho orientada a hardware concreto, no de un modelo nuevo: la arquitectura, el entrenamiento y las capacidades subyacentes pertenecen al modelo base de Thinking Machines Lab.

El repositorio tiene 32,7 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, lo que sugiere una publicacion muy reciente o de difusion limitada. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con atencion de ventana deslizante + atencion global de sesgo relativo; multimodal (vision) |
| Parametros totales | 494.983.424 (dato de safetensors del repo); el autor declara 26,4B fisicos / 5,4B activos en el modelo base |
| Parametros activos | 5,4B (segun model card del autor, modelo base) |
| Longitud de contexto | 262.144 tokens (256K), cualificado por el autor para Strix Halo |
| Tipos de cuantizacion | NVFP4 (L0-19) + Q8_0/MXFP8 (L20-23) + F32 (loop/conv/norm/sink) en STRIX-NVFP4-1.0; Q3 en STRIX-Q3-1.0; drafters Q4_K_M y Q8_0; proyector vision F16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados de drafter y mmproj |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido segun la model card del autor: 26,4B parametros fisicos con 5,4B activos por token, atencion de ventana deslizante combinada con atencion global de sesgo relativo, y un bucle ("looped MoE"). Incluye vision multimodal mediante un proyector mmproj separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos se consideran no disponibles.

La innovacion de esta publicacion concreta no esta en el entrenamiento sino en la cuantizacion y el motor de inferencia: el autor empaqueta dos niveles ("tiers") con mezclas de precision por capas (NVFP4 pass-through nativo en las capas L0-19, Q8_0/MXFP8 en L20-23 y F32 para capas de bucle, convolucion, normalizacion y sink), y anade decodificacion especulativa sin perdida (DFlash2 / DSpark) con verificacion. El motor paoai-engine 2.2.0 es de codigo cerrado, lo que limita la reproducibilidad independiente de las cifras declaradas.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Generacion y edicion de codigo (el autor reporta picos de 70,5 t/s en codigo y 92,7 t/s en edicion a temp=0 en 8K).
- Razonamiento extendido con modo "think" (el autor menciona "8K Think" en sus benchmarks; la model card base no se detalla en la informacion disponible).
- Vision image-text-to-text mediante el proyector Inkling-2-Mini-mmproj-F16.gguf.
- Decodificacion especulativa con drafters DFlash2 (por defecto) y DSpark (opcional).
- Soporte de contexto largo: el autor cualifica 262.144 tokens con prueba de aguja ("needle") superada.
- Idiomas: solo ingles declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Strix Halo: el tier NVFP4-1.0 con DFlash2 ofrece 41,7 t/s en codigo a 8K y 63,2 t/s a 64K, lo que lo hace viable para autocompletado y edicion en IDE sin depender de la nube.
- Procesamiento de documentos largos: con 262.144 tokens de contexto cualificado, permite resumir o consultar manuales, expedientes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con texto: al incluir proyector mmproj F16, puede describir capturas, diagramas o documentos escaneados en flujos image-text-to-text.
- Despliegue en equipos de 32 GB: el autor verifica que NVFP4-1.0 + DFlash2 + vision cabe en un Strix Halo de 32 GB con swap cero, lo que habilita estaciones de trabajo modestas para inferencia local.
- Prototipado de agentes con contexto largo: la ventana de 256K y el modo think permiten mantener estado de conversacion y trazas de herramientas durante sesiones prolongadas (siempre que se confirme el soporte de tool calling en el modelo base).
- Investigacion sobre cuantizacion: los datos de KLD (0,003119 en NVFP4, 0,014560 en Q3) y de coincidencia Top-1 (97,85% y 95,13%) sirven como referencia para estudiar el impacto de NVFP4 y Q3 en modelos MoE.
- Evaluacion de decodificacion especulativa: la comparativa frente a llama.cpp estandar (hasta 8,86x en prefill a 64K) es util para quienes investigan tecnicas de aceleracion en hardware AMD.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se midieron en un Strix Halo de 128 GB (gfx1151, 120 W STAPM, contexto 262144, DFlash2 n_max=5).

| Tier | Tamano | KLD vs BF16 | Top-1 igual | 64K pp/tg | 256K pp/tg |
|---|---|---|---|---|---|
| STRIX-NVFP4-1.0 | 17,63 GB | 0,003119 (Q8) / 0,002907 (F16) | 97,85% / 97,92% | 1.629,0 / 28,8 t/s | 1.098,6 / 20,1 t/s |
| STRIX-Q3-1.0 | 13,58 GB | 0,014560 (Q8) / 0,014709 (F16) | 95,13% / 95,14% | 1.359,2 / 25,0 t/s | 960,8 / 14,1 t/s |

Cargas de trabajo a 8K (pp/tg en t/s):

| Tier + drafter | Prosa | Codigo | Edicion | Think |
|---|---|---|---|---|
| Q3-1.0 + DFlash2 (KV Q8_0) | 1.543,9 / 36,2 | 1.379,0 / 35,5 | 1.281,6 / 86,9 | 1.492,1 / 45,4 |
| NVFP4-1.0 + DFlash2 (KV Q8_0) | 1.901,8 / 42,3 | 1.655,0 / 41,7 | 1.567,6 / 85,3 | 1.826,3 / 43,6 |
| NVFP4-1.0 + DFlash2 (KV F16) | 1.911,7 / 38,0 | 1.649,1 / 34,0 | 1.587,6 / 78,8 | 1.876,8 / 45,0 |

Comparativa del autor frente a llama.cpp estandar (NVFP4):

| Profundidad | llama.cpp (pp/tg) | paoai-engine (pp/tg) | Aceleracion pp | Aceleracion tg |
|---|---|---|---|---|
| 8K | 584,7 / 32,7 | 1.901,8 / 42,3 | 3,25x | 1,29x |
| 64K | 183,8 / 13,5 | 1.629,0 / 28,8 | 8,86x | 2,13x |
| 256K | Timeout (>1,1 h) | 1.098,6 / 20,1 | Desbloqueado | Desbloqueado |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el tier NVFP4-1.0 con DFlash2, vision y KV Q8_0 a 256K ocupa aproximadamente 23,0 GiB; el tier Q3-1.0, aproximadamente 19,0 GiB.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). El autor declara compatibilidad verificada con equipos de 32 GB, 64 GB y 128 GB de memoria unificada.
- Cabe en consumer GPU: si, en configuraciones Strix Halo de 32 GB o mas con swap cero (verificado por el autor a 30 GB de tope). No hay datos para GPUs NVIDIA consumer como RTX 4090.
- Opciones de despliegue: llama.cpp (formato GGUF) y el motor propietario paoai-engine 2.2.0 (imagen ghcr.io/guevae2/paoai-engine:2.2.0). vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: segun el autor, 1.901,8 t/s de prefill y 42,3 t/s de decodificacion en prosa a 8K; 1.098,6 / 20,1 t/s a 256K; picos de 70,5 t/s en codigo y 92,7 t/s en edicion a temp=0 en 8K. El motor admite prefill opcional en NPU XDNA2 con una mejora declarada del 1,5-3,9%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B fisicos / 5,4B activos | 262.144 (cualificado por PaoAI) | Apache 2.0 | safetensors (presumible) | Modelo original de Thinking Machines Lab |
| Inkling-2-Mini-PaoAI-STRIX (esta ficha) | 26,4B fisicos / 5,4B activos | 262.144 | Apache 2.0 | GGUF | Cuantizacion optimizada para Strix Halo con motor cerrado |
| Qwen4-35B-A3B (mencionado en la model card) | 35B (A3B) | no disponible | no disponible | GGUF (soportado por el mismo motor) | Alternativa MoE de mayor tamano citada por el autor |
| Qwen3.8-27B (mencionado en la model card) | 27B | no disponible | no disponible | GGUF (soportado por el mismo motor) | Alternativa densa citada por el autor |

La comparativa con alternativas de la misma categoria es limitada: los modelos Qwen citados aparecen solo como compatibilidades del motor, sin datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- El motor paoai-engine 2.2.0 es de codigo cerrado, por lo que las cifras de rendimiento y las ganancias frente a llama.cpp no son reproducibles de forma independiente.
- El modelo esta optimizado especificamente para AMD Strix Halo (gfx1151); el rendimiento en otras GPUs no esta documentado.
- Los datos de parametros son contradictorios: safetensors del repo indica 494.983.424 parametros, mientras la model card declara 26,4B fisicos. Conviene verificar el modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del motor propietario y de los drafters deben revisarse por separado.
- El repositorio registra 0 descargas y 0 likes, lo que indica escasa validacion comunitaria.
- La calidad de la cuantizacion Q3-1.0 es notablemente inferior a NVFP4-1.0 en KLD (0,014560 frente a 0,003119) y en coincidencia Top-1 (95,13% frente a 97,85%).
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia: ghcr.io/guevae2/paoai-engine:2.2.0
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
