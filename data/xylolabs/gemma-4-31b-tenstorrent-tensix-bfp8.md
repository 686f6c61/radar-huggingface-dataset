# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 31B Tenstorrent Tensix BFP8 es una version cuantizada del modelo multimodal google/gemma-4-31B, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la funcionalidad image-text-to-text del original, pero redistribuye los pesos en formatos de coma flotante por bloques (block floating point) que el hardware Tensix procesa de forma nativa mediante las librerias tt-metal, ttnn y tt-forge.

La cuantizacion aplica bfloat8_b a las capas de atencion y MLP, manteniendo el resto de tensores en bf16. Segun la model card, esta variante BFP8 ocupa 33,938 GB empaquetada y presenta una divergencia media de KL de 0,00154 frente a BF16, medida sobre 8.184 posiciones de texto en ingles y coreano. El repositorio incluye tambien una variante BFP4 (23,534 GB, KL media de 0,02813) en la carpeta `bfp4/`.

El modelo es relevante para quienes despliegan inferencia en hardware Tenstorrent y necesitan reducir huella de memoria sin salir del ecosistema tt-metal. La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en safetensors con metadatos auxiliares (`quant4.json`, `model.safetensors.index.json`) que describen el formato por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 32.682.375.020 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (atencion y MLP), bfloat4_b (MLP en variante BFP4), bf16 (resto de tensores) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con indexado por capas; carpetas separadas `bfp8/` y `bfp4/` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B es un transformer multimodal de la familia Gemma 4, descrito en el informe tecnico arXiv:2607.02770. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica si emplea attention lineal, decodificacion especulativa u otras innovaciones del modelo original.

La aportacion de Xylolabs es un pipeline de cuantizacion post-entrenamiento orientado a Tensix. Cada matriz se empaqueta en el formato block floating point que el NPU consume directamente (`ttnn.bfloat8_b` o `ttnn.bfloat4_b`), con layout TILE y memoria DRAM. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar el round-trip de los pesos contra la representacion en torch. La asignacion de formato por capa se documenta en `quant4.json`, lo que permite reconstruir la politica de cuantizacion capa a capa.

## Capacidades

- Generacion de texto y continuacion de secuencias: el modelo es la version preentrenada, sin plantilla de chat.
- Procesamiento image-text-to-text, heredado del pipeline del modelo base.
- Razonamiento, codigo y matematicas: capacidades del modelo base Gemma 4 31B, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion de KL usa texto en ingles y coreano, lo que sugiere cobertura al menos de esos idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion nativa en NPU Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con Wormhole o Blackhole pueden cargar los pesos directamente en formato bfloat8_b, evitando conversion en tiempo de ejecucion y aprovechando el pipeline tt-metal.
- Inferencia multimodal en el borde: la variante BFP4 (23,5 GB empaquetados) permite servir tareas image-text-to-text en nodos con memoria DRAM limitada del acelerador.
- Prototipado de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia para adaptar otros modelos al formato block floating point de Tensix.
- Evaluacion comparativa de precision: el calculo de KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano permite medir el impacto de la cuantizacion antes de pasar a produccion.
- Generacion de texto en lote sobre NPU: al ser un modelo preentrenado, encaja en tareas de continuacion, resumen o extraccion sobre corpus grandes donde no se requiere plantilla de chat.
- Investigacion en hardware alternativo: util para estudiar el rendimiento real de un modelo de 32,7 mil millones de parametros sobre aceleradores no GPU y comparar con implementaciones CUDA.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados en tareas estandar.

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 23,534 | 0,02813 |
| BFP8 | 33,938 | 0,00154 |

La medicion cubre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP8 ocupa 33,938 GB empaquetados y la BFP4 23,534 GB; el espacio real en el acelerador depende del layout TILE y de la memoria de trabajo.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole con soporte tt-metal, ttnn y tt-forge.
- GPU consumer: no es el objetivo del modelo; la cuantizacion block floating point no es estandar en CUDA y requeriria conversion previa a bf16.
- Opciones de despliegue: transformers para carga en bf16, ttnn para ejecucion nativa en Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8 | 32,68 mil millones | no disponible | bfloat8_b / bfloat4_b | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 32,68 mil millones (mismo base) | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Variante BFP4 del mismo repo | 32,68 mil millones | no disponible | bfloat4_b en MLP | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento funcional con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- La cuantizacion BFP8 introduce una divergencia medible (KL media 0,00154) frente a BF16; la variante BFP4 eleva esa divergencia a 0,02813 y puede degradar tareas sensibles.
- La evaluacion de KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- El modelo esta pensado para hardware Tenstorrent; fuera de Tensix requiere conversion de formato y pierde la ventaja de la cuantizacion.
- Riesgo de sesgos y alucinaciones heredado del modelo base Gemma 4, no evaluado de forma especifica en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso `NOTICE` del repositorio y la licencia del modelo base.
- No se publican resultados de benchmarks de tareas ni datos de latencia o throughput, lo que dificulta estimar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
