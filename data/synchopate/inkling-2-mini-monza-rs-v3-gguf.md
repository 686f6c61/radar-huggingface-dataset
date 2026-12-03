# Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF

## Resumen

Inkling-2-Mini-Monza-RS-v3-GGUF es una cuantizacion y modificacion conductual del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Synchopate. El modelo original es un Mixture of Experts (MoE) con arquitectura de transformer recurrente ("looped transformer") que ejecuta 48 capas logicas a lo largo de 3 pasadas recurrentes, con 26.070.385.152 parametros fisicos. La version Monza-RS v3 reduce el checkpoint de 48,64 GiB en BF16 a 14,34 GiB en GGUF estandar, manteniendo licencia Apache 2.0.

El objetivo declarado del autor no es incrementar la "inteligencia" del modelo, sino eliminar el problema de bucles de razonamiento interno ("thinking loops") que provocaban truncamientos frecuentes bajo presupuestos de generacion realistas. Segun la model card, el BF16 original alcanzaba una media de 1.111 tokens de pensamiento en tareas complejas y truncaba el 18,5% de los casos en su suite Enterprise. Monza-RS v3 reduce esa media a 472 tokens y los truncamientos entre un 41% y un 84% en distintos benchmarks.

La relevancia actual radica en que demuestra una via de compresion agresiva (3,39x menos memoria) combinada con una intervencion conductual ligera, manteniendo paridad estadistica con el modelo original en completaciones sin limite de tokens. Todo el artefacto usa tipos de tensor GGUF estandar (F32, Q8_0, IQ4_NL, MXFP4), por lo que es ejecutable en `llama.cpp` upstream sin parches propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts con transformer recurrente (looped transformer), 48 capas logicas en 3 pasadas recurrentes |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con tipos estandar: F32, Q8_0, IQ4_NL, MXFP4; artefacto principal de 14,34 GiB (15.398.405.888 bytes) |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de transformer recurrente: 48 capas logicas se ejecutan a lo largo de 3 pasadas recurrentes sobre los mismos pesos, lo que explica la diferencia entre parametros fisicos (26,07B) y capas logicas ejecutadas. El autor no detalla en la model card la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base; esa informacion corresponde a `thinkingmachines/Inkling-2-Mini` y no se incluye en la documentacion proporcionada.

La intervencion de Monza-RS v3 sigue un proceso en dos fases. Primero, el autor probo 5 tecnicas de edicion de pesos sin entrenamiento ("weight surgery") contra placebos de norma equivalente; las 5 fallaron el control placebo y fueron descartadas. Despues aplico una "cirugia conductual protegida" mediante un piloto ligero en GPU con proteccion anti-olvido, sin reentrenamiento completo, seguida de una compresion en una sola pasada a GGUF estandar de 14,34 GiB. El autor publica la divergencia KL (KLD) frente al BF16: 0,02490 en total (0,01330 por cuantizacion + 0,01160 por la cirugia), y afirma que el escudo anti-olvido reduce la deriva quirurgica un 53,4% respecto a la version sin proteccion (0,03818). Ademas, el autor ofrece una herramienta opcional de aceleracion en CPU (`llama-modchip v3.2.2`) con una bandera de inferencia llamada LoopCD (Loop Contrastive Decoding) que contrasta logits entre las primeras y las ultimas pasadas recurrentes.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con modo de pensamiento interno delimitado por etiquetas ``.
- Razonamiento con presupuesto de tokens controlado: el ajuste reduce la longitud media de pensamiento de 1.111 a 472 tokens, lo que disminuye los truncamientos bajo limites de 2.048 y 4.096 tokens.
- Generacion de codigo: evaluado en HumanEval+ con 90,24% de exito en el artefacto cuantizado (frente a 87,80% del BF16).
- Tool calling y function calling: evaluado en BFCL-v3 con 83,39% de acierto limpio.
- Seguimiento de instrucciones estrictas: IFEval Strict con 79,67% en el artefacto cuantizado.
- Capacidades multilingues limitadas a ingles e italiano; incluye un control en chino (68,50% en BF16, 69,00% en Monza-RS v3) que sugiere cierta transferencia no declarada oficialmente.
- Inferencia en CPU sin GPU mediante `llama.cpp` upstream (build b12604+ o 46eb1742d+), con soporte para CUDA, Metal y Vulkan.
- Compatibilidad con endpoints estandar de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en servidores sin GPU: el artefacto de 14,34 GiB permite ejecutar un MoE de 26B parametros en CPU con `llama.cpp` upstream, lo que habilita entornos de desarrollo, laboratorios o edge servers donde no hay acelerador dedicado.
- Asistentes conversacionales con presupuesto de tokens acotado: la reduccion del 57,5% en tokens de pensamiento evita que el modelo agote el limite de generacion antes de emitir respuesta, algo critico en APIs con `max_tokens` fijo.
- Generacion de codigo en pipelines de CI/CD: con 90,24% en HumanEval+ y soporte de tool calling, puede integrarse en flujos de autocompletado o revision de parches donde el coste por token importa.
- Automatizacion de agentes con function calling: el rendimiento en BFCL-v3 (83,39%) y la reduccion de truncamientos en llamadas a herramientas (de 27 a 10 en el conjunto de 1.240 casos) lo hacen viable para orquestacion de herramientas en produccion.
- Evaluacion comparativa de tecnicas de compresion: util para investigadores que quieran reproducir el analisis de KLD, placebos de norma y cirugia conductual documentado por el autor.
- Procesamiento de texto en ingles e italiano: adecuado para tareas de resumen, extraccion o clasificacion en esos dos idiomas, con la advertencia de que no hay soporte oficial para otros.
- Experimentacion con decodificacion contrastiva en transformers recurrentes: la herramienta opcional `llama-modchip` permite probar LoopCD como flag de inferencia sin modificar los pesos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, con `T = 0.0`, `seed = 42`, `--dry-multiplier 0`, y limites de 4.096 tokens (IFEval, HumanEval+) y 2.048 tokens (BFCL-v3):

| Benchmark | BF16 original (48,64 GiB) | Solo compresion (14,34 GiB) | Monza-RS v3 (14,34 GiB) | Veredicto vs BF16 |
|---|---|---|---|---|
| Tamano del checkpoint | 48,64 GiB | 14,34 GiB | 14,34 GiB | -70,5% (3,39x menor) |
| KLD (102k tokens vs BF16) | 0,00000 | 0,01330 | 0,02490 | Deriva quirurgica -53,4% vs sin proteccion |
| IFEval Strict (n=541) | 74,86% (93 trunc) | 76,34% | 79,67% (55 trunc) | +4,81 pp (p=0,0049; p_HB=0,0243) |
| BFCL-v3 Clean (n=1.240, cap 2K) | 81,69% (27 trunc) | 83,71% | 83,39% (10 trunc) | +1,69 pp (p=0,059; paridad) |
| HumanEval+ (n=164, sandbox) | 87,80% (15 trunc) | 87,19% (15 trunc) | 90,24% (5 trunc) | +2,44 pp (p=0,289; paridad) |
| IT-1500 General MCQA (n=1.500) | 77,73% | 77,27% | 77,60% | -0,13 pp (p=0,906; paridad exacta) |
| Chinese Control (n=200) | 68,50% | 68,50% | 69,00% | +0,50 pp (p=1,0) |

El autor declara que, en completaciones sin limite de tokens, Monza-RS v3 iguala al BF16: 96,27% en Enterprise, 96,64% en HumanEval+, -0,92 pp no significativo en IFEval, -0,13 pp en IT-1500 y +0,50 pp en el control chino. La evaluacion opcional de LoopCD (herramienta de runtime, no pesos) anade +3,37 pp micro sobre n=563 en eleccion multiple ciega, con p=0,0271 nominal no ajustada.

## Requisitos de hardware

- VRAM estimada: el artefacto GGUF pesa 14,34 GiB (15,40 GB); con overhead de contexto y cache KV, se recomienda al menos 16-18 GB de VRAM para GPU o de RAM para CPU.
- GPU recomendadas: tarjetas con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4) para el artefacto completo en GPU; A100 o H100 si se busca throughput alto con contexto largo.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y RTX 5090 con 24 GB o mas; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no publicadas en la informacion disponible.
- Opciones de despliegue: `llama.cpp` upstream (build b12604+ o 46eb1742d+), con backend CPU, CUDA, Metal y Vulkan; herramienta opcional `llama-modchip v3.2.2` para aceleracion en CPU y flag LoopCD. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: el autor menciona una mejora de 2,4x en prefill en CPU con `llama-modchip`, pero no se publican cifras absolutas de tokens por segundo ni latencias concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (BF16 original) | 26,07B | no disponible | Apache 2.0 | safetensors | 48,64 GiB; sufre truncamientos por bucles de pensamiento bajo limites de 4K |
| Inkling-2-Mini-Monza-RS-v3 | 26,07B | no disponible | Apache 2.0 | GGUF | 14,34 GiB; paridad estadistica con BF16 en completaciones sin limite |
| Alternativas de 26B-30B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos de tamano o categoria similares en la documentacion facilitada; la comparativa se limita al propio modelo base y su version comprimida.

## Limitaciones y advertencias

- Solo soporta oficialmente ingles e italiano; el control en chino existe pero no esta declarado como idioma soportado.
- El autor reconoce explicitamente que las ganancias de rendimiento provienen de eliminar truncamientos, no de una mejora de capacidad cognitiva: en completaciones sin limite de tokens, el modelo iguala al BF16.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- La intervencion quirurgica introduce una divergencia KL de 0,02490 frente al BF16, superior a la de la compresion sola (0,01330); puede afectar a comportamientos fuera de los benchmarks evaluados.
- Los resultados de IFEval y LoopCD se marcan con advertencias estadisticas: el autor indica que pueden no sobrevivir a correcciones mas estrictas por comparaciones multiples.
- El tag `verified-sandbox` sugiere que la evaluacion se realizo en un entorno aislado, pero no se detalla el alcance de esa verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios no evaluados.
- El modelo base no detalla su dataset de entrenamiento en la informacion disponible, lo que impide evaluar sesgos de origen.
- El uso de la herramienta opcional `llama-modchip` requiere compilacion desde fuente y no forma parte del artefacto GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del acelerador CPU: https://github.com/synchopate/llama-modchip
- Informe de campo cruzado de arquitecturas: https://huggingface.co/spaces/Synchopate/neural-surgery
- Informe de cirugia de pesos: https://synchopate.github.io/surgery/
