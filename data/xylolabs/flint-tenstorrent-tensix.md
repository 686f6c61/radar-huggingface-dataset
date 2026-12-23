# Xylolabs/flint-Tenstorrent-Tensix

## Resumen

flint-Tenstorrent-Tensix es una cuantización del modelo base RecursiveSI/flint, publicada por Xylolabs, específicamente empaquetada para su ejecución en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea block floating point de 4 bits (bfloat4_b) en las capas de atención, MLP y expertos enrutados/compartidos, manteniendo el resto de los pesos en bf16, lo que reduce el tamaño del repositorio a 23,3 GB empaquetados.

El problema que resuelve es la brecha entre los modelos de texto de gran tamaño y el hardware de inferencia no-GPU: al cuantizar a un formato compatible con el stack tt-metal/ttnn/tt-forge de Tenstorrent, permite desplegar el modelo en aceleradores Tensix con una degradación controlada de calidad (KL medio de 0,374 frente a BF16 sobre 16.320 posiciones de inglés y coreano).

Es relevante porque el ecosistema de cuantizaciones para NPUs de Tenstorrent es todavía incipiente y esta publicación incluye herramientas de empaquetado/desempaquetado (tensix_bfp, pack_tensix.py, verify_grid.py) y un runner asociado, lo que facilita la reproducibilidad. La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atención, MLP y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado en tiles para Tensix (carpeta `bfp4-packed/`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base RecursiveSI/flint ni sus datos de entrenamiento. La referencia a "expertos enrutados/compartidos" en la descripción de la cuantización sugiere una arquitectura con mezcla de expertos (MoE), pero no se confirma ni se detallan número de expertos, parámetros o tokens de entrenamiento.

La innovación técnica de esta publicación es el pipeline de cuantización: se aplica block floating point bfloat4_b a las capas de atención, MLP y expertos, dejando el resto en bf16, y se empaqueta en tiles específicos para el formato de memoria de Tensix. El repositorio incluye un script `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la rejilla, y el comando `python -m tensix_bfp.packed unpack` para reconstruir una rejilla BF16 en safetensors utilizable con Transformers (se recomienda Transformers 5.22.2 o superior). La métrica de calidad reportada es KL media de 0,374 frente a BF16 sobre 16.320 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto (pipeline `text-generation`).
- Inferencia cuantizada en NPUs Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Conversión a rejilla BF16 para su uso en Transformers mediante la herramienta de desempaquetado incluida.
- Evaluación de calidad en inglés y coreano según la métrica KL reportada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Despliegue de generación de texto en aceleradores Tenstorrent: el modelo está empaquetado específicamente para Tensix, por lo que se usaría con el runner XylolabsInc/tensix-runner en Wormhole o Blackhole para servir texto sin GPU.
- Evaluación de hardware NPU en laboratorio: útil para medir el rendimiento real de tt-metal/ttnn con un modelo cuantizado a 4 bits y comparar frente a BF16.
- Investigación en cuantización block floating point: el repo incluye scripts de empaquetado y verificación que permiten reproducir el pipeline bfloat4_b sobre el modelo base.
- Prototipado de pipelines de generación de texto en entornos con restricciones de memoria: 23,3 GB empaquetados frente al modelo base en BF16 permite ajustar el modelo a dispositivos con menos memoria.
- Integración en Transformers tras desempaquetado: usando `tensix_bfp.packed unpack` se obtiene una rejilla BF16 que puede cargarse con Transformers 5.22.2+ para pruebas funcionales.
- Benchmarking de degradación por cuantización: la métrica KL sobre inglés y coreano permite validar si el modelo cumple el umbral de calidad antes de desplegarlo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,374 |
| Conjunto de evaluación KL | 16.320 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, con y sin plantilla de chat |
| Umbral de referencia | KL media <= 1,5 veces la de Q4_K_M |
| Tamano empaquetado | 23,330 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 23,3 GB para los pesos empaquetados en bfloat4_b; el modelo base en BF16 ocuparía considerablemente más, pero no se dispone de la cifra exacta.
- GPU: no aplica como objetivo principal; el modelo está diseñado para NPUs Tensix de Tenstorrent (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no está documentada; el formato empaquetado requiere desempaquetado previo para usarse en Transformers.
- Opciones de despliegue: XylolabsInc/tensix-runner sobre tt-metal/ttnn/tt-forge; Transformers 5.22.2+ tras desempaquetar a rejilla BF16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | bfloat4_b + bf16 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| RecursiveSI/flint (base) | no disponible | no disponible | BF16 | Apache 2.0 | GPU/CPU genérica |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU genérica |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la cuantización.
- Riesgo de alucinación: no evaluado en la información disponible.
- La cuantización introduce una degradación medible (KL media 0,374 frente a BF16); no se garantiza equivalencia funcional con el modelo base.
- El formato empaquetado está atado al hardware Tensix; para otros entornos es necesario desempaquetar a BF16, lo que incrementa el uso de memoria.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de NOTICE y las marcas registradas de Tenstorrent.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.
- No se especifican idiomas soportados oficialmente; la evaluación KL solo cubre inglés y coreano.
- Requiere Transformers 5.22.2 o superior para el quickstart, lo que puede limitar la compatibilidad con entornos más antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
