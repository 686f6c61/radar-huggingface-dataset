# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantizacion y reempaquetado de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila de software tt-metal, ttnn y tt-forge. El repositorio contiene unicamente el decodificador de texto y la cabeza LM en formato tile-packed; el codificador de vision del modelo original queda omitido, de modo que la inferencia disponible en este paquete es solo de texto.

La cuantizacion emplea block floating point (BFP) en dos variantes: `bfloat4_b` para las matrices de atencion y el down-projection del MLP (excepto en las capas 0-2, que usan `bfloat8_b`) y `bfloat8_b` para gate/up del MLP, dejando el resto de tensores en `bf16`. El resultado ocupa 9,430 GB en disco y se distribuye como safetensors con tiles propios de Tensix, pensado para el runner `tensix-runner` de Xylolabs o para ser desempaquetado a `bf16` y cargado con Transformers.

El interes de esta ficha es acotado pero relevante para quien trabaja con hardware Tenstorrent: es un ejemplo real de cuantizacion de 4 bits por bloques aplicada a un modelo multimodal de la familia GLM-4.6V, con metricas de degradacion (KL medio 0,02167 y Top-1 del 92,8 % sobre 16.256 posiciones de WikiText-2 y Wikipedia en coreano) y medidas de rendimiento en un chip Blackhole p300c. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base GLM-4.6V-Flash (solo decodificador de texto en este paquete); pesos en tiles Tensix |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atencion y MLP down; `bfloat8_b` en capas 0-2), `bfloat8_b` (MLP gate/up), `bf16` (resto); empaquetado `bfp4-mix-packed` |
| Idiomas soportados | zh, en (segun metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors con tiles Tensix (carpeta `bfp4-mix-packed/`), desempaquetable a `bf16` para Transformers |

## Arquitectura y entrenamiento

El paquete deriva de zai-org/GLM-4.6V-Flash, un modelo image-text-to-text de la familia GLM-4V. Xylolabs no ha entrenado el modelo: ha aplicado una cuantizacion post-entrenamiento de tipo GPTQ con representacion block floating point (BFP) y ha reorganizado los tensores en tiles nativos de Tensix para que `tensix-runner` pueda ejecutarlos directamente sobre chips Tenstorrent. La asignacion de precision es mixta: las proyecciones de atencion y el down-projection del MLP usan `bfloat4_b`, salvo en las tres primeras capas donde se mantiene `bfloat8_b` para preservar calidad; gate y up del MLP usan `bfloat8_b`; el resto de parametros permanece en `bf16`. El codificador de vision no esta incluido en el repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La unica evaluacion de la cuantizacion publicada es la degradacion frente al modelo original: KL medio de 0,02167 y acierto Top-1 del 92,8 % medidos sobre 16.256 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). El rendimiento medido en un Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager con ttnn 0.83.0) es de 3.934 tok/s en prefill pp512, 11,57 tok/s en tg128 con distancia 0 y 11,58 tok/s con distancia 4096, con 50,0 W de consumo y 3,931 J/token, y paridad greedy 32/32 en la ruta de texto.

## Capacidades

- Generacion de texto en chino e ingles a partir del decodificador de GLM-4.6V-Flash.
- Razonamiento y respuesta a preguntas de proposito general (la model card muestra un ejemplo de pregunta abierta: "How do tides work?").
- Capacidad multimodal del modelo base no utilizable en este paquete: el codificador de vision ha sido omitido, por lo que no hay entrada de imagen.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think) del modelo base: no confirmado para este paquete.
- Ejecucion nativa en Tenstorrent Tensix mediante `tensix-runner` (commit `fc5416c` o posterior) y conversion a `bf16` para Transformers con `python -m tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia de texto sobre hardware Tenstorrent: el paquete esta disenado para ejecutarse en chips Blackhole o Wormhole con `tensix-runner`, lo que permite desplegar un modelo de la familia GLM-4.6V sin GPU convencional y con un consumo medido de 50 W en un Blackhole p300c.
- Evaluacion de cuantizacion BFP de 4 bits: sirve como referencia reproducible para medir la degradacion de `bfloat4_b` frente a `bf16` (KL 0,02167, Top-1 92,8 %) en un modelo real y comparar asignaciones de precision por capa.
- Prototipado de pipelines de decodificacion en tt-metal: los benchmarks de prefill (3.934 tok/s) y decode (11,57 tok/s) permiten dimensionar aplicaciones de generacion de texto en lote 1 sobre un unico chip.
- Generacion de texto en chino e ingles en entornos de investigacion: el modelo base cubre ambos idiomas y la evaluacion de la cuantizacion incluye Wikipedia en coreano como conjunto de control, lo que resulta util para validar calidad multilingue tras la cuantizacion.
- Base para reempaquetados y experimentos de GPTQ: el repositorio `tensix-bfp-gptq` y las utilidades de empaquetado/desempaquetado permiten reutilizar el flujo con otros modelos de la misma familia.
- Integracion en Transformers tras desempaquetado: al poder convertirse a `bf16`, el modelo puede cargarse con la libreria `transformers` para comparar resultados entre la ruta Tensix y la ruta GPU/CPU estandar.

## Benchmarks y rendimiento

Calidad de la cuantizacion (KL medio y Top-1 sobre 16.256 posiciones en ingles y coreano; WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Atencion y MLP down `bfloat4_b` (`bfloat8_b` en capas 0-2); MLP gate/up `bfloat8_b`; resto `bf16` | 9,430 | 0,02167 | 92,8 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager, ttnn 0.83.0, paridad greedy 32/32, ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este paquete ni para el modelo base.

## Requisitos de hardware

- VRAM: no aplica en la ruta nativa; el paquete esta pensado para aceleradores Tenstorrent Tensix. El tamano en disco es de 9,430 GB para `bfp4-mix-packed/` (9,4 GB de repositorio).
- Hardware recomendado: un chip Tenstorrent Blackhole p300c (medido en TT-QuietBox 2, 180 W TDP). El repositorio cita tambien Tensix, Blackhole y Wormhole como plataformas objetivo.
- GPU consumer: no disponible; no hay datos de ejecucion en GPU para este paquete. Tras desempaquetar a `bf16`, el modelo podria cargarse con Transformers, pero no se proporcionan requisitos de VRAM.
- Despliegue: `tensix-runner` (commit `fc5416c` o posterior) para la ruta nativa; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para obtener `bf16` y usar Transformers.
- Latencia y throughput: 3.934 tok/s en prefill pp512 y 11,57-11,58 tok/s en decode tg128 (distancias 0 y 4096) en un Blackhole p300c con batch 1; 3,931 J/token y 50,0 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8 | no disponible | no disponible | KL 0,02167, Top-1 92,8 %; 11,57 tok/s decode en Blackhole p300c | MIT | Hugging Face, 92 descargas |
| zai-org/GLM-4.6V-Flash (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT (segun la model card del paquete) | Hugging Face |
| Otras cuantizaciones de GLM-4.6V-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El codificador de vision ha sido omitido: el paquete solo permite inferencia de texto, aunque el modelo base sea image-text-to-text.
- Los pesos estan en tiles Tensix propietarios y no se cargan directamente en Transformers sin desempaquetar a `bf16`.
- La cuantizacion a `bfloat4_b` introduce degradacion medible (KL medio 0,02167, Top-1 92,8 %); no se han publicado evaluaciones en tareas de razonamiento, codigo o matematicas.
- Los benchmarks de rendimiento son de un unico chip Blackhole p300c con batch 1 y decodificacion eager; no hay datos de escalado multi-chip ni de batching.
- Idiomas declarados: zh y en; no hay informacion sobre otros idiomas.
- Licencia MIT heredada del modelo base; el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La model card original menciona una carpeta `bfp4-mix-packed/` y un comando de descarga con el nombre `Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix`, distinto del ID del repositorio; conviene verificar el identificador antes de automatizar descargas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en contexto largo para este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
- Aviso de cambios y licencia: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8/blob/main/NOTICE
