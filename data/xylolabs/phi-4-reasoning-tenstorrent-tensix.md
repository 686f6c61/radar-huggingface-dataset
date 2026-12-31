# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una cuantizacion de los pesos de microsoft/Phi-4-reasoning empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole), publicada por Xylolabs. No es un modelo nuevo entrenado desde cero, sino una conversion de los pesos del modelo de razonamiento de Microsoft a un formato de bloque en coma flotante (block-floating-point) que las unidades Tensix pueden ejecutar directamente mediante la pila tt-metal/ttnn de Tenstorrent.

El modelo resuelve un problema concreto de despliegue: llevar un modelo de razonamiento de ~14 mil millones de parametros a aceleradores Tensix con cuantizacion agresiva pero controlada. La carpeta principal `bfp4-packed/` usa `bfloat4_b` para las capas MLP, `bfloat8_b` para la atencion y `bf16` para el resto, con un tamano empaquetado de 11,042 GB y una divergencia KL media de 0,01581 frente a BF16 (medida sobre 14.528 posiciones en ingles y coreano).

Es relevante ahora porque documenta cifras de rendimiento reales sobre hardware Tenstorrent Blackhole (TT-QuietBox 2) con configuraciones de 1, 2 y 4 chips, incluyendo prefill, decode y consumo energetico por token, lo que permite evaluar el coste real de servir un modelo de razonamiento en silicio alternativo a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de razonamiento (base: microsoft/Phi-4-reasoning), cuantizado en bloque para Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Phi-4-reasoning usa ~14B, segun la referencia de nombre corto `phi4-reasoning:14b`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto); empaquetado en tiles Tensix (`bfp4-packed`), con opcion de desempaquetado a BF16 |
| Idiomas soportados | Ingles (etiqueta `language: [en]`; las metricas KL se evaluaron tambien sobre texto coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`), desempaquetables a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del Phi-4-reasoning de Microsoft, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base de razonamiento de Phi-4; esta publicacion no documenta detalles del entrenamiento original (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles aqui y deben consultarse en la model card de microsoft/Phi-4-reasoning.

La innovacion tecnica de esta publicacion esta en la cuantizacion: cuantizacion por bloques en formato de coma flotante de bloque (`bfloat4_b` para MLP y `bfloat8_b` para atencion) empaquetada como tiles Tensix, con una perdida medida de 0,01581 KL media frente a BF16 sobre 14.528 posiciones mixtas en ingles y coreano. El paquete incluye kernels propios (`tensix-kernels` v0.4.0) y un runner (`tensix-runner`) para ejecutar sobre Wormhole y Blackhole con tt-metal/ttnn.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Phi-4-reasoning.
- Soporte de modo de razonamiento con etiquetas think (caracteristica del modelo base; la model card de esta conversion no detalla su manejo en tiempo de ejecucion).
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base.
- Ejecucion local en NPU Tensix con prefill y decode trazados (plain traced decode, MTP desactivado en las mediciones publicadas).
- Coincidencia con transformers en decodificacion greedy de 32 tokens (32/32 exactos, PCC por capa >= 0,999992).
- Capacidad de desempaquetado a BF16 para inspeccion o reutilizacion de pesos.
- No se documentan capacidades de vision, audio, tool calling ni function calling especificas en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de razonamiento de ~14B en TT-QuietBox 2 (Blackhole): con 4 chips se obtienen 4.198 tok/s de prefill (pp512) y hasta 75,80 tok/s sostenidos de decode, adecuado para servir un asistente de razonamiento on-premise sin GPU.
- Evaluacion de silicio alternativo a NVIDIA: el paquete permite comparar rendimiento y eficiencia energetica (2,194 J/token con 1 chip, 2,351 con 2 y 3,285 con 4) de forma reproducible frente a baselines GPU.
- Despliegue de bajo consumo en borde o servidores compactos: 91,2 W a 1 chip con 41,60 tok/s sostenidos facilita integrar razonamiento en entornos con presupuesto termico limitado.
- Investigacion sobre cuantizacion de modelos de razonamiento: la metrica KL frente a BF16 (0,01581 sobre 14.528 posiciones) proporciona un baseline replicable para probar otras combinaciones `bfloat4_b`/`bfloat8_b`.
- Integracion en pipelines de agentes de codigo: el flujo de quickstart con agentes permite automatizar la descarga, compilacion de kernels y ejecucion de preguntas de prueba para validar el entorno antes de produccion.
- Prototipado con oTensix: el nombre corto `phi4-reasoning:14b` permite incorporar el modelo en aplicaciones basadas en ese framework sin gestionar manualmente los tiles.
- Desarrollo de kernels propios: el repositorio `tensix-kernels` y el runner permiten iterar sobre kernels Tensix usando este modelo como carga de trabajo de referencia con salida trazada (`--trace`).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decode trazado, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Metricas de fidelidad y tamano:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`, MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`) | 11,042 | 0,01581 |

La KL se calculo sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Aceleradores objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); las cifras publicadas corresponden a Blackhole p300c en TT-QuietBox 2 con 1, 2 y 4 chips.
- Huella de pesos: 11,042 GB empaquetados en `bfp4-packed/`; el repo completo ocupa 11,0 GB.
- Memoria por chip: no disponible en la informacion proporcionada; la distribucion por chip de las configuraciones multi-chip no se detalla.
- GPU: no aplica; este paquete esta pensado para ejecutarse en Tensix mediante tt-metal/ttnn, no en CUDA.
- Opciones de despliegue: `tensix-runner` (CLI y uso con agentes), `tensix-kernels` v0.4.0, y `oTensix` con el nombre corto `phi4-reasoning:14b`. El primer arranque compila los kernels y tarda mas.
- Rendimiento y latencia: ver tabla de benchmarks; con 1 chip se alcanzan 41,60 tok/s sostenidos y 2,194 J/token, y con 4 chips 75,80 tok/s sostenidos a 3,285 J/token.
- Desempaquetado: `tensix-bfp-gptq` permite convertir `bfp4-packed` a `bfp4-bf16` (BF16) para inferencia con mayor fidelidad o para analisis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix | Base ~14B (no confirmado en la card) | No disponible | Tiles Tensix BFP4/BFP8 empaquetados | 41,60-75,80 tok/s sostenidos en Blackhole (1-4 chips) | MIT | Hugging Face, via tensix-runner |
| microsoft/Phi-4-reasoning | Base ~14B (no confirmado en la card) | No disponible | safetensors BF16 | No comparable directamente (hardware GPU) | MIT | Hugging Face |
| Cuantizaciones GGUF/AWQ de Phi-4-reasoning | Base ~14B | No disponible | GGUF, AWQ, etc. | No disponible | Segun autoria | Hugging Face y llama.cpp |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Es una cuantizacion: la perdida de fidelidad frente a BF16 es medible (KL media 0,01581), con mayor impacto potencial en tareas sensibles al detalle numerico o a razonamientos largos.
- Solo esta etiquetado para ingles (`language: [en]`); aunque se evaluo en texto coreano para la metrica KL, no hay garantia de calidad multilingue.
- El modelo esta empaquetado para Tensix y requiere tt-metal/ttnn y kernels especificos; no es directamente ejecutable en GPU o CPU con vLLM, llama.cpp u Ollama sin desempaquetar a BF16 y reprocesar.
- La primera ejecucion compila los kernels y tiene una latencia inicial elevada.
- La longitud de contexto no se documenta en esta publicacion; debe consultarse en la card del modelo base antes de planificar tareas de contexto largo.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero las modificaciones deben quedar documentadas (fichero `NOTICE`) y se debe citar a microsoft/Phi-4-reasoning.
- Los datos de rendimiento proceden de versiones concretas de software (tt-metal/ttnn 0.83.0, tensix-runner de 2026-12-15/16 y tensix-kernels de 2026-12-14); otras versiones pueden variar.
- No se han publicado benchmarks de calidad estandar (MMLU, HumanEval, GSM8K), por lo que las cifras de tok/s no garantizan que la calidad se mantenga tarea a tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Framework oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
