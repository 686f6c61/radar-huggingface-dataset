# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion de los pesos de meta-llama/Llama-3.1-8B publicada por Xylolabs, orientada especificamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversion de los pesos originales en tiles Tensix empaquetados con precisiones de bloque (block floating point), pensada para ejecutarse con el stack tt-metal / TT-NN mediante el runner tensix-runner.

La variante BFP4 almacena la atencion y las proyecciones gate/up del MLP en `bfloat4_b`, la proyeccion down del MLP en `bfloat8_b` y el resto de tensores en `bf16`, ocupando 6,985 GB empaquetados frente a los 9,535 GB de la variante BFP8 completa. La model card reporta una divergencia media de KL de 0,03860 para BFP4 y 0,00095 para BFP8 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia radica en que demuestra la viabilidad de inferencia de un modelo de 8B en hardware NPU no-GPU con cuantizacion de 4 bits por bloque; el autor publica metricas de throughput y consumo energetico en Blackhole (TT-QuietBox 2) con 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama 3.1 8B) |
| Parametros totales | 8B (heredados del modelo base; recuento exacto no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (tiles Tensix empaquetados); resto en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder-only de Llama 3.1 8B, con atencion por grupos (GQA) y MLP SwiGLU. Este repositorio no entrena el modelo: aplica un pipeline de cuantizacion de tipo GPTQ a bloques con precision de bloque (`bfloat4_b` / `bfloat8_b`) y reorganiza los tensores en tiles compatibles con el formato de los NPU Tensix, de modo que puedan consumirse directamente en tt-metal sin conversion en tiempo de ejecucion.

La innovacion tecnica principal es la asignacion diferenciada de precision por capa: en la variante BFP4, las proyecciones gate/up del MLP y la atencion usan 4 bits por bloque, mientras que la proyeccion down del MLP (la mas sensible a la cuantizacion) se mantiene en 8 bits por bloque, y el resto de tensores (embeddings, normalizaciones, cabezal) permanece en `bf16`. El autor documenta que la decodificacion greedy con 32 tokens coincide con la de transformers en configuraciones de 1, 2 y 4 chips BFP4, con PCC minimo por capa de 0,999978. Los pesos pueden desempaquetarse de vuelta a BF16 mediante la herramienta `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto autoregresiva en ingles y, segun los metadatos de idioma, tambien en aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas basicas segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del formato de chat de Llama 3.1.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal / TT-NN y tensix-runner.
- Decodificacion greedy verificada con coincidencia exacta 32/32 frente a transformers en configuraciones 1c, 2c y BFP4 4c.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un modelo de 8B en Wormhole o Blackhole sin GPU, usando los pesos empaquetados directamente con tensix-runner y tt-metal.
- Servicios de generacion de texto con restricciones de consumo: en Blackhole p300c con limite de 180 W, la variante BFP4 alcanza 72,53 tokens/s en regimen estable con 1 chip y 1,101 J/token, lo que la hace apta para entornos con presupuesto energetico estricto.
- Escalado multi-chip: con 4 chips BFP4 se obtienen 124,96 tokens/s estables y 8.649,45 tokens/s de prefill (pp512), adecuado para cargas de batch 1 con prompts largos.
- Evaluacion de cuantizacion en produccion: la variante BFP8 (KL 0,00095) sirve como referencia de alta fidelidad frente a BFP4 (KL 0,03860) para decidir el compromiso precision/rendimiento.
- Investigacion en cuantizacion de bloque: el repositorio y la herramienta tensix-bfp-gptq permiten reproducir el pipeline, desempaquetar a BF16 y comparar divergencias KL sobre WikiText-2.
- Prototipado de aplicaciones de chat multi-idioma: los metadatos declaran ocho idiomas, lo que permite experimentar con asistentes en espanol, aleman, frances, italiano, portugues, hindi y tailandes ademas de ingles.
- Integracion en pipelines de generacion de codigo: al conservar el comportamiento del modelo base Llama 3.1 8B, puede sustituir a este en entornos Tenstorrent sin cambiar la logica de aplicacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Calidad de cuantizacion (KL medio sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 6,985 | 0,03860 |
| BFP8 (`bfp8-packed/`) | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en TT-QuietBox 2 con Blackhole p300c).
- No es un modelo para GPU convencional: los pesos estan empaquetados como tiles Tensix y requieren tt-metal / TT-NN o desempaquetado previo a BF16 con tensix-bfp-gptq para su uso en transformers.
- Tamano en disco: 6,985 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repositorio completo ocupa 14,4 GB.
- Configuraciones verificadas: 1, 2 y 4 chips Blackhole; coincidencia greedy 32/32 con transformers en 1c, 2c y BFP4 4c (PCC minimo por capa >= 0,999978).
- Consumo: 79,8 W (1 chip BFP4), 139,3 W (2 chips BFP4), 236,7 W (4 chips BFP4); 84,4 W, 153,8 W y 224,1 W en las mismas configuraciones BFP8.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con kernels Tensix; guia de ejecucion en modelzoo.xylolabs.com.
- Eficiencia energetica: 1,101 J/token en 1 chip BFP4 frente a 1,564 J/token en BFP8, y 1,894 J/token en 4 chips BFP4.
- Latencia y throughput: los valores de la tabla de benchmarks (tg128, d4096, Steady) son las unicas cifras publicadas; no hay datos para GPU ni para otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8 | 8B (base) | No disponible | Tiles Tensix BFP4/BFP8, NPU Tenstorrent | Llama 3.1 Community | Hugging Face (49 descargas) |
| meta-llama/Llama-3.1-8B | 8B | 128K (segun model card original) | safetensors BF16, GPU/CPU | Llama 3.1 Community | Hugging Face, ampliamente adoptado |
| Xylolabs/Llama-3.1-8B-Tensix-BFP8 | 8B (base) | No disponible | Tiles Tensix BFP8, NPU Tenstorrent | Llama 3.1 Community | Misma familia, variante de mayor fidelidad (KL 0,00095) |

Frente al modelo base, esta variante reduce el peso empaquetado de los 16 GB aproximados en BF16 a 6,985 GB (BFP4) o 9,535 GB (BFP8), a cambio de una divergencia KL medible y de quedar restringida al ecosistema Tenstorrent. Frente a la variante BFP8 del mismo autor, BFP4 sacrifica fidelidad (KL 0,03860 frente a 0,00095) pero mejora el throughput estable (72,53 frente a 54,03 tokens/s con 1 chip) y la eficiencia energetica (1,101 frente a 1,564 J/token). No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent Tensix: los pesos no son directamente utilizables en GPU ni en llama.cpp/Ollama sin desempaquetar a BF16, lo que anula la ventaja de tamano.
- Divergencia de cuantizacion no trivial en BFP4 (KL medio 0,03860), que puede degradar tareas sensibles a la precision; BFP8 es la opcion conservadora.
- El modelo base Llama 3.1 8B puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; la cuantizacion puede amplificarlos.
- Los metadatos de idioma listan ocho idiomas, pero la evaluacion de calidad KL solo cubre ingles (WikiText-2) y coreano (Wikipedia); no hay validacion publicada para espanol, aleman, frances, italiano, portugues, hindi ni tailandes.
- La licencia Llama 3.1 Community impone restricciones de uso comercial, obligaciones de atribucion y cumplimiento de la Acceptable Use Policy; las modificaciones deben documentarse en NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks publicados corresponden a batch 1 con decodificacion trazada y MTP desactivado en TT-NN 0.83.0; el rendimiento en otros escenarios (batch mayor, MTP activo, otras versiones del stack) no esta documentado.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repositorio con muy baja adopcion (49 descargas, 0 likes), sin senales de mantenimiento comunitario ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio
