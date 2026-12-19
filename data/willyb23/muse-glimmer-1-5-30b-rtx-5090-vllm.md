# willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta, publicado en formato NVFP4 (cuantización de 4 bits nativa para GPU Blackwell) y con una ventana de contexto de 262.144 tokens. Esta ficha corresponde a una receta de despliegue de terceros (willyb23) que empaqueta un Dockerfile, dos parches y pruebas para servir el modelo en una única RTX 5090 de 32 GB mediante vLLM, con decodificación especulativa DFlash.

La receta no redistribuye los pesos: descarga los checkpoints oficiales de Meta (modelo principal y modelo asistente/drafter) y aplica optimizaciones de caché KV en 4 bits (`nvfp4_swa_fp8`) y decodificación especulativa con 11 tokens candidatos. El resultado declarado es de 296-310 tok/s escribiendo código con una petición y hasta 692 tok/s agregados con ocho peticiones concurrentes, con una calidad de benchmarks prácticamente idéntica al modo sin drafts.

Es relevante porque demuestra que un modelo de 30B con contexto de 262K y capacidades de agente de código puede servirse en una GPU de consumo de gama alta, con un consumo sostenido de unos 28,4 GiB de VRAM y 422 W en carga tras undervolt a 425 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (pesos), caché KV `nvfp4_swa_fp8` o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 (checkpoints de Meta); el repositorio contiene Dockerfile, parches y tests, no pesos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, composición del dataset o si hubo RLHF/DPO). Lo que sí se documenta es el esquema de inferencia: el modelo principal se combina con un modelo asistente DFlash-2 que propone hasta 15 tokens candidatos por paso, de los cuales la receta verifica 11 (`num_speculative_tokens: 11`). La caché KV usa cuantización NVFP4 con ventana deslizante en FP8 (`nvfp4_swa_fp8`), lo que reduce la huella de memoria y permite alojar la ventana completa de 262K tokens en 32 GB.

El modelo dispone de cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto de Meta) y siempre razona antes de responder. La receta incluye parsers específicos para razonamiento y tool calling (`--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`) y soporte de elección automática de herramientas.

## Capacidades

- Generación de texto y razonamiento con cuatro niveles de esfuerzo configurables.
- Generación de código y tareas de agente de programación (leer módulos, editar y ejecutar tests).
- Entrada de imágenes (pipeline image-text-to-text).
- Tool calling / function calling con parser dedicado y `--enable-auto-tool-choice`.
- Salida estructurada con JSON schema.
- Razonamiento multi-paso y flujos de agente con múltiples herramientas.
- Recuperación precisa en contextos largos: 30 de 30 aciertos localizando una línea en listas de 7K a 95K tokens.
- Ventana de 262.144 tokens operativa en la configuración servida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de código sobre repositorios medianos: con un repositorio de 38K tokens en contexto y tres herramientas, la receta completa tareas de lectura, corrección y ejecución de tests en 3,7-3,9 s por tarea con un agente y 4,9-5,2 s con cuatro agentes concurrentes, con 60 de 60 tareas superadas.
- Servidor de código para equipos pequeños: con ocho peticiones simultáneas alcanza 675-692 tok/s agregados en una sola RTX 5090, suficiente para un equipo de desarrollo compartiendo un endpoint local.
- Asistente de razonamiento matemático: GSM8K al 97,6% y MMLU-Pro al 83,3% en la configuración con drafts, lo que permite usarlo para resolución de problemas con verificación posterior.
- Procesamiento de documentos largos con imagen: la ventana de 262K tokens y la entrada multimodal permiten analizar informes extensos con figuras en una sola pasada.
- Búsqueda y extracción en contextos masivos: los 30 aciertos sobre 30 en listas de hasta 95K tokens lo hacen adecuado para localizar información exacta en logs o documentación extensa.
- Automatización con salida estructurada: el soporte de JSON schema y tool calling permite integrarlo en pipelines que requieren respuestas parseables, como extracción de datos o clasificación con formato fijo.
- Despliegue local con privacidad de datos: al caber en una GPU de consumo con 28,4 GiB de VRAM, permite servir el modelo en estaciones de trabajo sin enviar código o documentos a la nube.

## Benchmarks y rendimiento

Rendimiento medido por el autor de la receta el 2026-12-19 en una RTX 5090 con undervolt a 425 W (422 W de media en carga, temperatura ≤ 58 °C):

| Metrica | Sin drafts (caché BF16) | Esta receta |
|---|---|---|
| Escritura de código, 1 petición | 83 tok/s | 296-310 tok/s |
| Escritura de prosa, 1 petición | 83 tok/s | 164-167 tok/s |
| 4 peticiones concurrentes, total | No disponible | 517-521 tok/s |
| 8 peticiones concurrentes, total | No disponible | 675-692 tok/s |
| GSM8K (500) | 98,0% | 97,6% |
| MMLU-Pro (300) | 82,3% | 83,3% |
| Búsqueda de una línea en listas de 7K-95K tokens (30) | No disponible | 30 aciertos |

Las diferencias en los benchmarks están dentro del margen aleatorio según el autor (p = 0,69 en ambos).

Comparación con cifras publicadas por Meta por longitud de entrada (el autor advierte que los textos difieren y que su tarjeta está limitada a 425 W):

| Entrada | Meta, escritura | Esta receta, temp 0 | Esta receta, temp 1 | Meta, lectura | Esta receta, lectura |
|---|---|---|---|---|---|
| 128 tokens | 259 tok/s | 243 | 193 | No disponible | No disponible |
| 8K | 246 tok/s | 262 | 198 | 11.600 tok/s | 8.600 |
| 32K | 227 tok/s | 276 | 188 | 10.000 tok/s | 7.700 |
| 128K | 162 tok/s | 199 | 179 | 6.800 tok/s | 5.400 |

Con `num_speculative_tokens` variable, el autor reporta para una petición: 293 tok/s con 15 drafts, 296 con 11 y 263 con 8; con ocho peticiones concurrentes el orden se invierte: 625, 675-692 y 773 tok/s totales respectivamente.

## Requisitos de hardware

- VRAM: aproximadamente 28,4 GiB en la configuración servida (pesos NVFP4 + caché KV `nvfp4_swa_fp8` de 7.516.192.768 bytes + overhead), con `--gpu-memory-utilization 0.85`.
- GPU objetivo: una RTX 5090 de 32 GB (Blackwell, necesaria para NVFP4). No se documenta soporte en otras GPU.
- Cabe en GPU de consumo de gama alta (RTX 5090) con margen para un escritorio en la misma tarjeta, pero no para un segundo modelo.
- Despliegue: vLLM dentro de un contenedor Docker construido desde el repositorio; descarga de pesos con `hf download` y ejecución offline (`HF_HUB_OFFLINE=1`).
- Arranque: la primera vez compila kernels de GPU y tarda unos cinco minutos; con el volumen `glimmer-cache` persistido, los arranques posteriores tardan uno o dos minutos.
- Consumo: 422 W de media en carga con undervolt a 425 W (el stock de la RTX 5090 es 575 W).
- Throughput: 296-310 tok/s escribiendo código con una petición; 675-692 tok/s totales con ocho peticiones; lectura de prompts nuevos entre 5.400 y 8.600 tok/s según longitud.
- Muestreo recomendado por Meta: `temperature 1.0`, `top_p 0.95`, `top_k 64`.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM (esta receta) | 30B | 262.144 | 296-310 tok/s en código (1 petición); 675-692 tok/s (8 peticiones) | Apache 2.0 | Hugging Face (receta vLLM) |
| JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE | 30B (mismos pesos) | Hasta 1,79M tokens en caché | Mediana de 320,9 tok/s en su test de código; 7.009 tok/s leyendo 128K | Apache 2.0 (según pesos base) | Hugging Face |
| Meta Muse-Glimmer-1.5-30B-NVFP4 (referencia oficial) | 30B | 262.144 | 259 tok/s a 128 tokens; 162 tok/s a 128K (escritura) | Apache 2.0 | Hugging Face |

El autor señala que la receta de JMNI-Labs no es directamente comparable porque los tests difieren, su página no indica el límite de potencia de la tarjeta y no la ha ejecutado. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; los benchmarks de razonamiento (97,6% en GSM8K, 83,3% en MMLU-Pro) no eliminan el riesgo en producción.
- El modelo siempre razona antes de responder, lo que añade tokens de pensamiento y latencia; el nivel se controla con `reasoning_effort` (`low` a `xhigh`).
- La receta está ligada a hardware concreto: NVFP4 requiere GPU Blackwell y la configuración está dimensionada para una única RTX 5090 de 32 GB; no se documenta funcionamiento en otras GPU.
- El rendimiento depende del límite de potencia: las cifras se midieron con undervolt a 425 W; con el stock de 575 W los resultados pueden variar.
- La comparación con las cifras de Meta es orientativa: los textos de prueba difieren y Meta no declara la potencia de su tarjeta.
- Con prompts cortos y temperatura 1, la receta rinde por debajo de las cifras de Meta en lectura de prompts nuevos (8.600 frente a 11.600 tok/s a 8K).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los checkpoints base de Meta y del modelo asistente.
- El repositorio no contiene pesos: requiere descargar dos checkpoints de Meta con revisiones fijadas y construir la imagen Docker; la primera compilación de kernels tarda unos cinco minutos.
- Idiomas soportados no documentados: no hay garantía de cobertura multilingüe más allá del inglés.

## Enlaces

- Repositorio de la receta: https://huggingface.co/willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM
- Modelo base (NVFP4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo asistente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Blog de Meta sobre Muse Glimmer 1.5: https://research.meta.ai/blog/muse-glimmer-1-5
- Paquete alternativo FLARE: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
