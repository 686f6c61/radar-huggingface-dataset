# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs, especificamente empaquetada para su ejecucion en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint de Meta, cuyos pesos de atencion y MLP han sido cuantizados a formatos de coma flotante por bloques (block floating point, BFP) de 4 y 8 bits y almacenados como tiles nativos de Tensix (TT-NN), de modo que el hardware pueda consumirlos directamente sin conversion en tiempo de ejecucion.

El modelo base es un transformer decoder-only de 3.200 millones de parametros, con 128.000 tokens de contexto y ajuste por instrucciones, orientado a generacion de texto, razonamiento ligero, codigo y dialogo multilingue. La aportacion de Xylolabs es el pipeline de cuantizacion (tensix-bfp-gptq) y el runtime de inferencia (tensix-runner), que permiten desplegar el modelo en aceleradores Tenstorrent con perdida de calidad medida y documentada frente a BF16 (KL medio de 0,0442 para BFP4 y 0,0008 para BFP8).

Es relevante ahora porque amplia el ecosistema de hardware no-GPU para inferencia de LLM: ofrece una ruta concreta para ejecutar un modelo de 3B en silicio de Tenstorrent con metricas de rendimiento publicadas (9.472 tok/s de prefill y 58,2 tok/s de decode en un chip Blackhole) y con un consumo declarado de 65,2 W en decode, lo que lo hace interesante para despliegues en el borde o en entornos con restricciones energeticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados a block floating point (BFP4/BFP8) y empaquetados como tiles Tensix |
| Parametros totales | 3.200 millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, ko (segun la model card; el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); convertible a bf16 safetensors mediante tensix_bfp.packed |
| Tamano del repositorio | 5,4 GB |
| Variantes incluidas | bfp4-packed/ (2,383 GB empaquetado) y bfp8-packed/ (3,792 GB empaquetado) |
| Runtime requerido | tensix-runner e4361257 o posterior; TT-NN 0.83.0 |
| Hardware objetivo | NPUs Tenstorrent Wormhole y Blackhole (probado en TT-QuietBox 2, placa p300c) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta con ajuste supervisado y optimizacion por preferencias (RLHF/DPO) sobre el checkpoint base. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre formatos block floating point) que reduce la precision de las capas de atencion y MLP a bfloat4_b o bfloat8_b, manteniendo el resto de tensores en bf16.

La innovacion tecnica esta en el empaquetado: los pesos cuantizados se almacenan como bytes de tiles Tensix nativos, con metadatos en tensix_pack.json y quant4.json, de modo que el runtime tensix-runner los carga sin reordenacion ni conversion. Segun la model card, las carpetas empaquetadas contienen valores identicos a la rejilla sin empaquetar salvo por el signo del cero (-0,0 se carga como +0,0). La validacion incluye comparacion de 32 tokens greedy contra transformers sobre los mismos pesos y coincidencia de las capas 0, 14 y 27 con PCC de al menos 0,99995.

## Capacidades

- Generacion de texto y dialogo multi-turno con formato de chat instructivo (heredado de Llama 3.2 Instruct).
- Razonamiento basico y respuesta a preguntas sobre contexto largo, hasta 128.000 tokens.
- Generacion y explicacion de codigo en lenguajes habituales.
- Aritmetica y problemas matematicos de complejidad moderada.
- Multilingue limitado: la model card declara en y ko; el modelo base cubre ocho idiomas, aunque la cuantizacion no anade idiomas nuevos.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito, vision ni audio.
- Inferencia determinista en el dispositivo: la model card reporta coincidencia con transformers en 32 tokens greedy.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en Wormhole o Blackhole usando tensix-runner, apropiado cuando ya se dispone de hardware Tenstorrent y se busca evitar GPUs.
- Asistentes conversacionales de dominio acotado: chat multi-turno con prompts de hasta 128.000 tokens, util para bases de conocimiento internas o documentacion tecnica extensa.
- Generacion de codigo en entornos de borde: el tamano de 3B y el consumo declarado de 65,2 W en decode permiten integraciones en estaciones de trabajo con NPU dedicada.
- Procesamiento por lotes de texto a gran escala: con 9.472 tok/s de prefill en Blackhole, es adecuado para clasificacion, resumen o extraccion sobre corpus medianos.
- Prototipado de pipelines de cuantizacion: las carpetas BFP4 y BFP8 sirven para evaluar el impacto de la precision reducida (KL de 0,0442 frente a 0,0008) antes de desplegar en produccion.
- Educacion e investigacion en hardware alternativo: permite estudiar el comportamiento de LLM en NPUs Tensix con metricas reproducibles y comparables a BF16.
- Traduccion y generacion en ingles y coreano: unico par de idiomas declarado explicitamente en la model card.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decode sin MTP, clocks de stock, media de 3 ejecuciones con tensix-runner f46e7e1 sobre TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 (bfp8-packed/) |
|---|---|
| Prefill pp512 (tok/s) | 9.472 |
| Primer token con prompt de 512 tokens (ms) | 54,0 |
| Decode tg128 (tok/s) | 58,2 |
| Decode a profundidad 4096 (tok/s) | 52,1 |
| Potencia en decode (W) | 65,2 |

Calidad de cuantizacion frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (bfp4-packed/) | 2,383 | 0,0442 |
| Xylolabs BFP8 (bfp8-packed/) | 3,792 | 0,0008 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a BENCHMARKS.md para la comparativa completa.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No esta pensado para GPU ni CPU.
- Huella de almacenamiento: 2,383 GB para BFP4 empaquetado y 3,792 GB para BFP8 empaquetado; el repositorio completo ocupa 5,4 GB.
- Despliegue: exclusivamente mediante tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0; no compatible con vLLM, llama.cpp, Ollama ni TGI en su formato nativo.
- Conversion a GPU/CPU: es posible desempaquetar a bf16 con tensix_bfp.packed de tensix-bfp-gptq y cargar el resultado en transformers, pero se pierde la ventaja de rendimiento del hardware Tensix.
- Consumo declarado: 65,2 W en decode sobre un chip Blackhole de una placa p300c.
- Throughput de referencia: 58,2 tok/s en decode (batch 1) y 9.472 tok/s en prefill pp512 sobre Blackhole.
- No se dispone de datos de rendimiento en Wormhole en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix | 3,2B | 128.000 | BFP4/BFP8 empaquetado para Tensix | Llama 3.2 Community | Hugging Face (127 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | bf16 safetensors, GPU/CPU | Llama 3.2 Community | Hugging Face (oficial) |
| Llama-3.2-3B-Instruct en GGUF (comunidad) | 3,2B | 128.000 | GGUF Q4/Q8, llama.cpp/Ollama | Llama 3.2 Community | Multiples repos comunitarios |
| Llama-3.2-3B-Instruct en AWQ/GPTQ (comunidad) | 3,2B | 128.000 | 4 bits, GPU | Llama 3.2 Community | Multiples repos comunitarios |

La diferencia principal frente a las alternativas no esta en capacidad del modelo, sino en el destino de ejecucion: esta variante solo aporta ventaja si se dispone de hardware Tenstorrent. Para GPU, las versiones GGUF, AWQ o GPTQ del mismo checkpoint son la opcion natural.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el formato empaquetado solo se carga con tensix-runner sobre NPUs Tenstorrent; no es portable a otros aceleradores sin desempaquetar a bf16.
- Perdida de calidad en BFP4: el KL medio de 0,0442 frente a BF16 es apreciable y puede degradar tareas sensibles a la precision; BFP8 (KL 0,0008) es la opcion conservadora.
- Idiomas declarados limitados: la model card solo lista en y ko, pese a que el modelo base cubre ocho idiomas; el rendimiento multilingue tras la cuantizacion no esta documentado.
- Sesgos y alucinaciones heredados del modelo base Llama 3.2, sin mitigaciones adicionales documentadas por parte de Xylolabs.
- Licencia Llama 3.2 Community: restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligacion de atribucion "Built with Llama" y sujecion a la Acceptable Use Policy.
- Madurez del ecosistema: 127 descargas y 0 likes en el momento de la consulta; el runtime requiere una version concreta de commit o posterior, lo que anade fragilidad operativa.
- Cambios recientes en el repositorio: las carpetas sin empaquetar (bfp4/, bfp8/) se eliminaron el 2026-12-12, por lo que scripts antiguos que las referencien fallaran.
- No se documentan capacidades de tool calling, agentes ni function calling, lo que limita su uso en pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runtime de inferencia tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Commit de referencia del runtime: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
