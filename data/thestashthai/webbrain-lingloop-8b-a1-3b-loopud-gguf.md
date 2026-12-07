# thestashthai/WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF

## Resumen

WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF es una coleccion de cuantizaciones GGUF experimentales del modelo base webbrain-one/WebBrain-LingLoop-8B-A1.3B, un transformer con bucles (looped transformer) construido sobre los pesos MoE de inclusionAI/Ling-3.0-tiny. El autor de la cuantizacion es thestashthai (proyecto Canopy Seed), mientras que el modelo original lo desarrolla el equipo WebBrain (esokullu) a partir de los pesos base de inclusionAI / Ant Group bajo licencia MIT.

El modelo resuelve el problema del coste de despliegue en inferencia local: aplica una tecnica propia denominada LoopUD v2 (Loop-Aware Dynamic Quantization), que combina un imatrix multidominio (WikiText-2, Python y JSON sintetico de tool-calling) con un barrido de sensibilidad por capa para asignar tipos de tensor de forma no uniforme. El resultado son ficheros entre 4,64 GB y 6,04 GB que reducen el tamano entre un 17 % y un 37 % respecto a las cuantizaciones oficiales Q6_K y Q4_K_M, manteniendo divergencia KL (KLD) y acuerdo top-1 cercanos al BF16 de referencia.

Es relevante ahora porque demuestra que las arquitecturas con bucles (loop count T=2) admiten estrategias de cuantizacion especificas que superan a las recetas genericas de llama.cpp en el eje tamano/calidad/velocidad. El modelo tiene 7.906.024.864 parametros totales (aproximadamente 7,9 B) y requiere un parche especifico de llama.cpp (bailingmoe3_loop) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre MoE base Ling-3.0-tiny; tipo de grafo bailingmoe3_loop en llama.cpp |
| Parametros totales | 7.906.024.864 (7,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan ctx=512) |
| Tipos de cuantizacion | LoopUD-Q6_v2, LoopUD-Q6_v2b, LoopUD-Q4_Match, LoopUD-Q6_v1, LoopUD-IQ3_Compact (probe) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base dispone de BF16 GGUF oficial |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: el bloque de capas se ejecuta repetidamente (loop count T=2 en la configuracion entrenada), lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Los pesos proceden del MoE inclusionAI/Ling-3.0-tiny de inclusionAI / Ant Group, sobre el que WebBrain aplica el esquema de bucles. En llama.cpp se representa mediante el tipo de grafo bailingmoe3_loop, que anade el parametro LLAMA_LOOP_COUNT=N y que requiere aplicar un parche sobre master d4adfb4 (140 KB) para poder cargar los pesos.

El entrenamiento original del modelo base no esta documentado en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si esta documentado es el proceso de cuantizacion: LoopUD v2 realiza un barrido de sensibilidad de 47 sondas por capa (Q6_K frente a IQ3_S, midiendo KLD y top-1 en wiki y code), construye un imatrix balanceado de 800 chunks (WikiText-2 + Python stdlib + JSON de tool-calling) y genera recetas exactas de --tensor-type-file para llama-quantize. La innovacion clave es tratar de forma asimetrica las capas del bucle y dejar output.weight en F32 (~965 MB) mientras se comprimen token_embd, attn_*, ssm_* y ffn_*_shexp.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso mediante la profundidad efectiva que aporta el bucle T=2.
- Tool calling / function calling: el imatrix de calibracion incluye JSON sintetico de llamadas a herramientas y la cuantizacion se evalua especificamente en ese dominio.
- Generacion de codigo: se evalua KLD y top-1 sobre un corpus de Python (stdlib).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir via API.

## Casos de uso

- Despliegue local en GPU de consumo: el fichero LoopUD-Q4_Match (4,64 GB) cabe en GPUs de 8 GB VRAM y permite ejecutar el modelo con -ngl 99 en una RTX 4070 Ti SUPER a 181,9 tok/s de generacion, adecuado para asistentes personales offline.
- Servicio de agentes con tool calling: el imatrix incluye JSON de llamadas a herramientas y la variante Q6_v2 mejora la KLD en el slice de tools (0,0300 frente a 0,0344 de Q6_K), por lo que es la opcion recomendada para pipelines de function calling donde la fidelidad en la estructura JSON es critica.
- Generacion de codigo en produccion: con KLD de 0,0124 en el corpus Python y 96,8 % de acuerdo top-1, el modelo es apto para autocompletado y generacion de scripts en entornos con VRAM limitada, integrable en editores via llama.cpp.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye las recetas .rules, el barrido de sensibilidad (sensitivity_optA.tsv) y el imatrix, lo que permite reproducir el experimento y comparar estrategias de cuantizacion en arquitecturas con bucles.
- Prototipado de bajo coste en CPU/GPU mixto: las variantes Q4_Match y Q6_v2b (5,79 GB) permiten servir el modelo en estaciones de trabajo sin GPU dedicada usando llama.cpp con offload parcial.
- Chat multi-turno con contexto moderado: los benchmarks se ejecutan a ctx=512, por lo que el modelo es adecuado para conversaciones cortas y tareas de clasificacion o extraccion, no para contextos largos sin validacion adicional.

## Benchmarks y rendimiento

Resultados medidos en RTX 4070 Ti SUPER (16 GB VRAM, CUDA 13.2, sm_89), -ngl 99, ctx=512, b=512, T=2. KLD y top-1 frente a logits BF16 oficiales. Velocidad con llama-bench -p 512 -n 128.

| Modelo | Tamano (GB) | vs Q6_K | Wiki KLD | Wiki Top-1 | Code KLD | Code Top-1 | Tools KLD | Tools Top-1 | tg128 tok/s | pp512 tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 15,85 | — | — | — | — | — | — | — | 117,7 | 3720 |
| Q6_K (oficial) | 7,32 | 0,0 % | 0,0204 | 93,8 % | 0,0112 | 97,0 % | 0,0344 | 95,6 % | 152,7 | 7777 |
| LoopUD-Q6_v2 | 6,04 | -17,5 % | 0,0216 | 93,5 % | 0,0124 | 96,8 % | 0,0300 | 95,9 % | 175,0 | 8291 |
| LoopUD-Q6_v2b | 5,79 | -20,9 % | 0,0336 | 92,3 % | 0,0184 | 96,2 % | 0,0382 | 95,6 % | 177,0 | 8123 |
| LoopUD-Q6_v1 | 5,81 | -20,6 % | 0,0404 | 91,4 % | 0,0213 | 95,9 % | 0,0566 | 94,2 % | 174,5 | 8479 |
| Q4_K_M (oficial) | 5,62 | -23,2 % | 0,1062 | 85,9 % | 0,0623 | 93,1 % | 0,1246 | 91,1 % | 166,3 | 7569 |
| LoopUD-Q4_Match | 4,64 | -36,6 % | 0,1042 | 86,6 % | 0,0567 | 93,6 % | 0,1141 | 92,3 % | 181,9 | 6865 |
| LoopUD-IQ3_Compact | 3,96 | -45,9 % | 0,2501 | 79,3 % | 0,1500 | 89,7 % | 0,2224 | 89,1 % | 185,5 | 7952 |

No se han publicado resultados de benchmarks downstream (BFCL, IFEval, HumanEval, MMLU) en la informacion disponible; las mediciones son exclusivamente a nivel de logits sobre slices pequenos (~16k wiki, ~8k Python, ~6k tools).

## Requisitos de hardware

- VRAM estimada: 4,64 GB (Q4_Match) hasta 6,04 GB (Q6_v2) para los pesos; anadir overhead de contexto KV (a ctx=512 el consumo es bajo, pero crece linealmente con la ventana).
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB (configuracion medida), RTX 4090, A100, H100. Cualquier GPU con al menos 8 GB VRAM puede ejecutar Q4_Match con -ngl 99.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; Q4_Match tambien en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (requiere el parche bailingmoe3_loop sobre master d4adfb4), llama-bench, endpoints compatibles con API; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: 175,0 tok/s (Q6_v2), 177,0 tok/s (Q6_v2b), 181,9 tok/s (Q4_Match) en generacion tg128; prompt processing pp512 entre 6865 y 8291 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B-LoopUD (este) | 7,9 B | no disponible | MIT | GGUF | Cuantizacion LoopUD v2, 4,64-6,04 GB |
| WebBrain-LingLoop-8B-A1.3B (oficial) | 7,9 B | no disponible | MIT | BF16 GGUF | Referencia sin cuantizar, 15,85 GB |
| Ling-3.0-tiny (inclusionAI) | no disponible | no disponible | MIT | safetensors/GGUF | Pesos MoE base del modelo |
| Qwen3-8B (referencia de categoria) | 8 B | no disponible | Apache 2.0 | safetensors/GGUF | Alternativa densa de tamano similar, sin bucles |

La comparativa con modelos densos de 8 B es orientativa: este modelo se distingue por la arquitectura con bucles y por la receta de cuantizacion LoopUD, no por benchmarks downstream publicados.

## Limitaciones y advertencias

- Las mediciones son solo a nivel de logits (KLD y top-1) sobre slices pequenos; no hay benchmarks de tareas downstream (BFCL, IFEval, coding) publicados, por lo que el rendimiento real en produccion no esta validado.
- Requiere un parche especifico de llama.cpp (bailingmoe3_loop + LLAMA_LOOP_COUNT=N); sin el, los ficheros no cargan en versiones estandar.
- Los benchmarks se ejecutan a ctx=512; el comportamiento en contextos largos no esta documentado.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion no cuantificado; el modelo base no documenta proceso de alineacion (RLHF/DPO) en la informacion disponible.
- Sesgos conocidos no disponibles.
- Licencia MIT permite uso comercial, pero el modelo base Ling-3.0-tiny tambien es MIT; verificar la cadena de atribucion en despliegues derivados.
- La variante IQ3_Compact (3,96 GB) muestra degradacion severa (Wiki KLD 0,2501, top-1 79,3 %) y no se recomienda para produccion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/thestashthai/WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- GGUF oficial del modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Pesos MoE base (inclusionAI/Ling-3.0-tiny): https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Proyecto Canopy Seed: https://canopyseeds.com
- Metodo LoopUD: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Repositorio BoB en GitHub: https://github.com/tyoung515-svg/bob
- PR de llama.cpp bailingmoe2_loop: https://github.com/ggml-org/llama.cpp/pull/33298
- Perfil del autor: https://huggingface.co/thestashthai
