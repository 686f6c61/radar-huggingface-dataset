# thestashthai/WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF

## Resumen

WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF es un conjunto de cuantizaciones GGUF del modelo base webbrain-one/WebBrain-LingLoop-8B-A1.3B, un transformer con bucles (looped transformer) de arquitectura MoE derivado de inclusionAI/Ling-3.0-tiny. El autor de las cuantizaciones es Travis (thestashthai / Canopy Seed), mientras que el modelo base lo desarrolla el equipo WebBrain. El repositorio aplica una técnica propia denominada LoopUD v2 (Loop-Aware Dynamic Quantization), que ajusta la precision por tensor teniendo en cuenta que solo el nucleo recurrente se ejecuta dos veces.

El problema que aborda es el coste de almacenamiento y la velocidad de inferencia de un modelo de 7.900 millones de parametros totales con aproximadamente 1.300 millones de parametros activos (MoE). Las cuantizaciones LoopUD reducen el tamano entre un 17,5 % y un 36,6 % frente a las cuantizaciones oficiales Q6_K y Q4_K_M, manteniendo o mejorando la divergencia KL en corpus de wiki, codigo y tool calling.

Es relevante ahora porque demuestra que un esquema de cuantizacion sensible a la estructura de bucles permite obtener un GGUF de 6,04 GB que supera al Q6_K oficial de 7,32 GB en calidad de tool calling y en velocidad de generacion (175,0 frente a 152,7 tok/s), lo que abarata el despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) MoE, tipo bailingmoe3_loop |
| Parametros totales | 7.906.024.864 (7,9 B) |
| Parametros activos | Aproximadamente 1,3 B (segun el sufijo A1.3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LoopUD-Q6_v2 (6,04 GB), LoopUD-Q6_v2b (5,79 GB), LoopUD-Q4_Match (4,64 GB), LoopUD-IQ3_Compact (3,96 GB, sonda) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: un nucleo recurrente (bloques 4 a 19) se ejecuta dos veces en la profundidad de bucle entrenada (T=2), mientras que el preludio (bloques 1 a 3) y la coda (bloques 20 a 22) se ejecutan una sola vez. La arquitectura combina componentes de mezcla de expertos (MoE) con capas de atencion y capas de estado (tensores ssm_*), y deriva de inclusionAI/Ling-3.0-tiny de inclusionAI / Ant Group, publicado bajo licencia MIT.

El autor de las cuantizaciones no entrena el modelo, sino que parte del GGUF BF16 oficial y aplica una matriz de importancia (imatrix) equilibrada de varios dominios: WikiText-2, Python de la biblioteca estandar y JSON de tool calling, con 800 fragmentos. La innovacion principal es LoopUD v2, que asigna precision por tensor segun un barrido de sensibilidad de 47 sondas por capa (Q6_K a IQ3_S) midiendo KLD y top-1 en wiki y codigo. La receta fija en Q8_0 toda la infraestructura no experta (token_embd, output, capa densa L0, attn_*, ssm_*, ffn_*_shexp) y mantiene en F32 los tensores loop_*, el router ffn_gate_inp y las normas. Ademas, el autor publica un parche para llama.cpp (bailingmoe3_loop-on-master-d4adfb4.patch) que anade el tipo bailingmoe3_loop y la variable LLAMA_LOOP_COUNT=N.

## Capacidades

- Generacion de texto conversacional en formato GGUF para llama.cpp.
- Soporte de tool calling y function calling, con un corpus de evaluacion especifico de JSON de llamadas a herramientas.
- Razonamiento multi-paso y ejecucion en bucle, gracias a la profundidad de bucle T=2 entrenada.
- Generacion de codigo, con evaluacion sobre Python de la biblioteca estandar.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad de vision o audio: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: la variante Q4_Match de 4,64 GB cabe en GPUs con 8 GB de VRAM y permite ejecutar un MoE de 7,9 B con unos 1,3 B activos en equipos domesticos.
- Servicio de tool calling en produccion: la variante Q6_v2 mejora la KLD de tool calling (0,0300 frente a 0,0344 del Q6_K) y alcanza un top-1 del 95,9 %, lo que la hace adecuada para agentes que emiten JSON de llamadas a funciones.
- Asistente de codigo en IDE: la variante Q6_v2 mantiene top-1 del 96,8 % en codigo, con velocidad de generacion de 175 tok/s en una RTX 4070 Ti SUPER, suficiente para autocompletado interactivo.
- Backend de chatbot multi-turno: el modelo base es conversacional y el GGUF es compatible con endpoints de llama.cpp, por lo que puede servirse con llama-server detras de una API compatible con OpenAI.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repositorio incluye las recetas exactas de llama-quantize, los datos del barrido de sensibilidad y la imatrix, lo que permite reproducir y extender el experimento LoopUD.
- Prototipado de agentes con presupuesto de VRAM limitado: la variante IQ3_Compact de 3,96 GB permite probar flujos de agente en GPUs de 6-8 GB, aceptando mayor perdida de calidad (KLD de wiki 0,2501).
- Inferencia en CPU o entornos sin GPU dedicada: al ser GGUF, puede ejecutarse con llama.cpp en CPU, aunque el rendimiento no se detalla en la informacion disponible.

## Benchmarks y rendimiento

Medidos en RTX 4070 Ti SUPER (16 GB VRAM, CUDA 13.2, sm_89), todas las capas en VRAM (-ngl 99), ctx=512, b=512, T=2. Corpus de test: wiki (64 fragmentos, ~16k tokens), code (32 fragmentos, ~8k tokens), tools (24 fragmentos, ~6k tokens).

| Modelo | Tamano (GB) | vs. Q6_K | Wiki KLD | Wiki Top-1 | Code KLD | Code Top-1 | Tools KLD | Tools Top-1 | tg128 tok/s | pp512 tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 15,85 | — | — | — | — | — | — | — | 117,7 | 3720 |
| Q6_K (oficial) | 7,32 | 0,0 % | 0,0204 | 93,8 % | 0,0112 | 97,0 % | 0,0344 | 95,6 % | 152,7 | 7777 |
| LoopUD-Q6_v2 | 6,04 | −17,5 % | 0,0216 | 93,5 % | 0,0124 | 96,8 % | 0,0300 | 95,9 % | 175,0 | 8291 |
| LoopUD-Q6_v2b | 5,79 | −20,9 % | 0,0336 | 92,3 % | 0,0184 | 96,2 % | 0,0382 | 95,6 % | 177,0 | 8123 |
| LoopUD-Q6_v1 | 5,81 | −20,6 % | 0,0404 | 91,4 % | 0,0213 | 95,9 % | 0,0566 | 94,2 % | 174,5 | 8479 |
| Q4_K_M (oficial) | 5,62 | −23,2 % | 0,1062 | 85,9 % | 0,0623 | 93,1 % | 0,1246 | 91,1 % | 166,3 | 7569 |
| LoopUD-Q4_Match | 4,64 | −36,6 % | 0,1042 | 86,6 % | 0,0567 | 93,6 % | 0,1141 | 92,3 % | 181,9 | 6865 |
| LoopUD-IQ3_Compact | 3,96 | −45,9 % | 0,2501 | 79,3 % | 0,1500 | 89,7 % | 0,2224 | 89,1 % | 185,5 | 7952 |

## Requisitos de hardware

- VRAM estimada: 4,64 GB para Q4_Match, 5,79 GB para Q6_v2b, 6,04 GB para Q6_v2 y 3,96 GB para IQ3_Compact, sin contar el espacio de contexto KV.
- GPU de referencia en las pruebas: RTX 4070 Ti SUPER de 16 GB (sm_89). Con -ngl 99 todas las capas caben en VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas para Q4_Match y Q6_v2b; Q6_v2 requiere unos 8 GB o mas.
- Despliegue: llama.cpp (llama-cli, llama-server) con el parche bailingmoe3_loop para soportar la arquitectura de bucles; requiere la variable LLAMA_LOOP_COUNT=N. Ollama, vLLM o TGI no estan confirmados en la informacion disponible.
- Rendimiento medido: 175,0 tok/s (Q6_v2), 177,0 tok/s (Q6_v2b) y 181,9 tok/s (Q4_Match) en generacion (tg128); 8291, 8123 y 6865 tok/s en prefill (pp512) respectivamente.
- El parche de llama.cpp se aplica sobre el commit master d4adfb4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B LoopUD-Q6_v2 | 7,9 B (1,3 B activos) | No disponible | MIT | GGUF | 6,04 GB, 175 tok/s, mejor tools KLD que Q6_K |
| WebBrain-LingLoop-8B-A1.3B Q6_K oficial | 7,9 B (1,3 B activos) | No disponible | MIT | GGUF | 7,32 GB, 152,7 tok/s |
| WebBrain-LingLoop-8B-A1.3B Q4_K_M oficial | 7,9 B (1,3 B activos) | No disponible | MIT | GGUF | 5,62 GB, 166,3 tok/s, peor KLD en todos los corpus |
| inclusionAI/Ling-3.0-tiny | No disponible | No disponible | MIT | No disponible | Modelo base MoE del que deriva |

## Limitaciones y advertencias

- Las cuantizaciones LoopUD requieren el parche bailingmoe3_loop en llama.cpp; sin el, el modelo no se carga correctamente.
- La calidad se degrada de forma notable en IQ3_Compact (KLD de wiki 0,2501 frente a 0,0204 de Q6_K), por lo que no se recomienda para produccion.
- El modelo base es un derivado experimental de Ling-3.0-tiny; no se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta ninguna mitigacion especifica.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos originales de inclusionAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-12-03) es futura respecto a la redaccion de esta ficha; conviene verificar la vigencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/WebBrain-LingLoop-8B-A1.3B-LoopUD-GGUF
- Modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- GGUF oficial del modelo base: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Pesos MoE originales: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Precedente de arquitectura en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33298
- Perfil del autor: https://huggingface.co/thestashthai
