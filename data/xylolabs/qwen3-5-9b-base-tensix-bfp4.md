# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4 es una cuantizacion empaquetada en formatos de bloque de punto flotante (BFP4 y BFP8) del modelo base Qwen/Qwen3.5-9B-Base, preparada por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el ecosistema tt-metal, ttnn y tt-forge. El proyecto resuelve el problema de ejecutar un modelo multimodal de aproximadamente 9.000 millones de parametros sobre hardware Tenstorrent con pesos comprimidos por debajo de 16 bits, manteniendo la fidelidad numerica del modelo original y ofreciendo un runner especifico (`tensix-runner`) para inferencia de texto e imagen.

El modelo hereda la arquitectura hybrida de Qwen3.5, que combina modulos de atencion estandar con Gated Delta Networks y capas MLP, e incorpora un codificador de vision (pipeline image-text-to-text). La cuantizacion usa `bfloat4_b` para atencion y MLP (y `bfloat8_b` para los parametros `a`/`b` de DeltaNet en el paquete BFP4), con el resto en BF16/FP32. El paquete BFP4 ocupa 9,377 GB y el BFP8 12,833 GB, frente a los 16,7 GB del repositorio completo.

Su relevancia ahora es doble: por un lado demuestra que un modelo de la generacion Qwen3.5 puede ejecutarse en hardware alternativo a GPU con decodificacion greedy equivalente a Transformers (32/32 tokens coincidentes); por otro, los benchmarks publicados en Blackhole `p300c` muestran 63,78 tokens/s en estado estacionario con un solo chip en BFP4, lo que lo hace atractivo para despliegues en borde y servidores de bajo consumo (70,6 W por chip).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; modulos Gated Delta Network + MLP en arquitectura hybrida (segun model card de Qwen3.5) |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 9B y el repo pesa 16,7 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block floating point empaquetado) |
| Idiomas soportados | No disponibles en esta ficha; la model card del base Qwen3.5 declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`); despaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un modelo causal con codificador de vision entrenado en dos fases (preentrenamiento y postentrenamiento) sobre tokens multimodales con fusion temprana, segun la model card upstream. La arquitectura es hybrida: combina atencion con Gated Delta Networks y capas MLP, lo que reduce el coste de inferencia respecto a un transformer denso equivalente. La model card del base menciona tambien entrenamiento con RL escalado a entornos con millones de agentes y cobertura de 201 idiomas y dialectos.

La contribucion especifica de Xylolabs es la cuantizacion por bloques a `bfloat4_b` y `bfloat8_b` aplicada a los pesos de atencion, DeltaNet y MLP, manteniendo en BF16/FP32 el resto de tensores. En la carpeta `bfp4-packed/`, los parametros `a` y `b` de DeltaNet permanecen en `bfloat8_b` para preservar precision. La evaluacion de fidelidad usa divergencia KL sobre 8.188 posiciones de texto en ingles y coreano: 0,02453 para BFP4 y 0,00064 para BFP8. En la validacion en Blackhole, las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las configuraciones.

## Capacidades

- Generacion de texto en modo base (no instruido): el repositorio contiene los pesos preentrenados de Qwen3.5-9B-Base, pensados para fine-tuning y experimentos de in-context learning, no para chat directo.
- Razonamiento, codigo, matematicas y comprension visual heredados del base Qwen3.5, segun las capacidades declaradas por Qwen.
- Soporte multimodal image-text-to-text: la inferencia con imagen (`--image`) funciona en Blackhole con `tensix-runner` v0.2.0 o superior.
- Compatibilidad con la plantilla de chat oficial de Qwen para PEFT/LoRA eficiente gracias a los tokens de control entrenados (`<|im_start|>`, `<|im_end|>`).
- Ejecucion en hardware Tenstorrent (Blackhole `p300c`, Wormhole por etiquetas del repo) mediante tt-metal, ttnn y tt-forge.
- Decodificacion trazada de texto con MTP desactivado en los benchmarks publicados.
- Cobertura linguistica declarada por el base: 201 idiomas y dialectos.

## Casos de uso

- Fine-tuning de dominio en hardware Tenstorrent: al ser pesos base empaquetados y despaquetables a BF16, se puede usar como punto de partida para LoRA sobre modelos de 9B sin depender de GPUs NVIDIA.
- Investigacion de cuantizacion BFP: la carpeta `bfp4-packed/` con KL 0,02453 permite estudiar el impacto de 4 bits por bloque en tareas downstream frente al paquete BFP8 (KL 0,00064).
- Despliegue en borde o servidores de bajo consumo: 70,6 W y 63,78 tokens/s en estado estacionario con un solo chip Blackhole lo hacen apto para inferencia local con restricciones energeticas.
- Servicio de inferencia multimodal: el pipeline image-text-to-text y el soporte `--image` en `tensix-runner` permiten descripcion de imagenes y preguntas visuales en entornos con aceleradores Tenstorrent.
- Evaluacion de portabilidad de modelos Qwen3.5: comparar PCC por capa (>= 0,999993 en capas 0, 16, 31) y coincidencia greedy 32/32 sirve como validacion de referencia para otros ports.
- Procesamiento por lotes de investigacion en ingles y coreano: la evaluacion KL cubre posiciones en ambos idiomas, lo que lo hace adecuado para experimentos en esos dos idiomas concretos.
- Escalado multi-chip: los benchmarks con 2 y 4 chips Blackhole (hasta 131,32 tokens/s en BFP4) permiten planificar despliegues en TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP off, ttnn 0.83.0, segun la model card):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| bfp4-packed | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| bfp4-packed | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| bfp8-packed | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| bfp8-packed | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| bfp8-packed | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para este modelo cuantizado.

## Requisitos de hardware

- Tamanos empaquetados: BFP4 9,377 GB y BFP8 12,833 GB; el repo completo ocupa 16,7 GB. La VRAM/DRAM equivalente en GPU no se ha medido en la informacion disponible.
- Hardware objetivo: aceleradores Tenstorrent Blackhole (benchmarks en `p300c` de TT-QuietBox 2, 1, 2 y 4 chips) y, por etiquetas del repositorio, Wormhole mediante tt-metal/ttnn/tt-forge.
- No se proporcionan datos de encaje en GPU de consumo ni de VRAM requerida en GPUs NVIDIA/AMD.
- Software de despliegue: `tensix-runner` v0.2.0 o superior (requerido tambien para entrada de imagen), ttnn 0.83.0 en los benchmarks, y `tensix-bfp-gptq` para despaquetar a BF16.
- Latencia y throughput en Blackhole: ver tabla anterior; en una chip BFP4 se obtienen 56,03 tokens/s en tg128 y 63,78 en estado estacionario.
- No se ha documentado compatibilidad directa con vLLM, llama.cpp, Ollama o TGI para estas carpetas empaquetadas; solo se menciona que el base upstream es compatible con Transformers, vLLM y SGLang antes de empaquetar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4 | ~9B (segun nombre) | No disponible | safetensors BFP4/BFP8 empaquetado | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Xylolabs/Qwen3.5-9B-Base-Tensix-BFP8 (misma familia) | ~9B | No disponible | safetensors BFP8 empaquetado | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3.5-9B-Base (modelo upstream) | ~9B | No disponible | safetensors BF16 en Transformers | Apache 2.0 | GPU/NPU via Transformers, vLLM, SGLang |

El modelo es el mismo Qwen3.5-9B-Base en tres variantes: sin cuantizar (upstream, 16,7 GB de repo), BFP8 (12,833 GB, KL 0,00064) y BFP4 (9,377 GB, KL 0,02453). La diferencia practica es la fidelidad numerica frente a la reduccion de peso y el soporte de hardware Tenstorrent.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un modelo de chat: la model card upstream indica que los casos de uso previstos son fine-tuning, in-context learning e investigacion, no la interaccion directa.
- Los pesos estan empaquetados en formatos propietarios `bfloat4_b`/`bfloat8_b`; requieren `tensix-runner` v0.2.0+ y, para despaquetar, `tensix-bfp-gptq`. No son cargables directamente con Transformers sin ese proceso.
- El paquete BFP4 introduce una divergencia KL media de 0,02453 sobre 8.188 posiciones en ingles y coreano; en tareas sensibles a precision puede ser insuficiente frente a BFP8 (0,00064).
- La evaluacion de fidelidad se limita a ingles y coreano; no se han publicado mediciones en castellano ni en el resto de los 201 idiomas declarados por el base.
- Como proyecto comunitario independiente, no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- No se han publicado benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta variante cuantizada, por lo que su rendimiento frente al base BF16 solo puede estimarse por las metricas KL y PCC publicadas.
- El soporte de imagen en Blackhole depende de `tensix-runner` v0.2.0 o superior; no hay datos de rendimiento multimodal en la informacion disponible.
- Los recuentos de parametros son no verificados segun la informacion proporcionada y no deben usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
