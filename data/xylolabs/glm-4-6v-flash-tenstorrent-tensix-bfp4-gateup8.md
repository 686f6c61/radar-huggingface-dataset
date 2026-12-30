# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantizacion especializada de zai-org/GLM-4.6V-Flash, un modelo multimodal de tipo image-text-to-text, publicada por Xylolabs (proyecto comunitario independiente no afiliado a Tenstorrent Inc.). El paquete contiene los pesos del decodificador de texto y de la LM head empaquetados en mosaicos (tiles) de Tenstorrent Tensix, en precision mixta de punto flotante de bloque (block floating point) orientada a la ejecucion con el runtime tensix-runner (v0.4.0 o superior).

La propuesta resuelve un problema muy concreto: permitir desplegar un modelo base de la familia GLM-4.6V sobre aceleradores Tenstorrent (Tensix, Blackhole, Wormhole) empleando bfloat4_b y bfloat8_b, formatos soportados nativamente por tt-metal, ttnn y tt-forge, y no precisiones convencionales de GPU. Segun la model card, el mezclado de precision concentra bfloat4_b en atencion y MLP down (bfloat8_b en las capas 0-2), bfloat8_b en MLP gate/up y bf16 en el resto, con un tamano de repositorio de 9.4 GB y una divergencia media KL de 0.02167 y top-1 del 92.8 % frente al modelo original sobre 16.256 posiciones en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder basado en transformer (derivada del modelo base GLM-4.6V-Flash, multimodal image-text-to-text); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4-mix: `bfloat4_b` (atencion y MLP down, salvo capas 0-2 en `bfloat8_b`), `bfloat8_b` (MLP gate/up), `bf16` (resto); formatos block floating point de Tenstorrent |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix dentro de `bfp4-mix-packed/`; posibilidad de desempaquetar a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento nuevo, sino una cuantizacion (post-entrenamiento) del modelo base zai-org/GLM-4.6V-Flash, identificado en los metadatos como `base_model:quantized`. Los pesos se reorganizan en tiles Tensix y se representan con formatos de bloque de punto flotante (BFP) que agrupan un conjunto de valores en un exponente compartido, lo que permite reducir el ancho de bit efectivo manteniendo el rango dinamico. La politica de precision es heterogenea: capas de atencion y la proyeccion down del MLP usan `bfloat4_b` (con `bfloat8_b` en las tres primeras capas), las proyecciones gate/up del MLP usan `bfloat8_b` y el resto de tensores permanecen en `bf16`.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. Si se aporta una evaluacion de la degradacion de calidad frente al original: divergencia media KL de 0.02167 y top-1 del 92.8 % sobre 16.256 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). La model card remite a `BENCHMARKS.md` del repositorio para las tablas completas.

## Capacidades

- Generacion de texto y comprension de imagen a texto (pipeline `image-text-to-text`) heredadas del modelo base GLM-4.6V-Flash.
- Conversaciones multi-turno y respuestas a instrucciones en chino e ingles.
- Razonamiento y resolucion de problemas en texto, segun las capacidades declaradas por el modelo base.
- El paquete incluye unicamente los pesos del decodificador de texto y de la LM head; las demas componentes del modelo multimodal deben obtenerse del repositorio original.
- Compatibilidad con ejecucion en hardware Tenstorrent mediante tensix-runner y con el entorno oTensix (nombre corto `glm4.6v:flash`).
- Posibilidad de conversión a `bf16` y carga en Transformers mediante el desempaquetado de `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes en la informacion disponible.

## Casos de uso

- Despliegue sobre aceleradores Tenstorrent: ejecutar el decodificador de texto de GLM-4.6V-Flash en una Blackhole p300c sin GPU, cargando `bfp4-mix-packed/` con tensix-runner y obteniendo 3.934 tok/s en prefill pp512 y 11,57 tok/s en generacion tg128 con un solo chip.
- Sistemas con restriccion energetica: la medicion publicada de 50,0 W y 3,931 J/token en Blackhole p300c (TT-QuietBox 2, 180 W TDP) resulta adecuada para entornos con presupuesto termico o energetico estricto, como estaciones de borde o nodos de investigacion.
- Evaluacion de cuantizacion BFP4 en investigacion: el paquete sirve para reproducir el analisis de degradacion (KL 0.02167, top-1 92,8 %) y comparar politicas de precision mixta sobre el mismo modelo base.
- Integracion en pipelines de Transformers tras desempaquetado: usar `tensix_bfp.packed unpack` para obtener `bf16` y cargar el decodificador con la libreria `transformers`, por ejemplo para evaluaciones internas o ajuste superficial.
- Prototipado multimodal en chino e ingles: construir flujos image-text-to-text combinando el decodificador cuantizado con el resto de componentes del modelo base zai-org/GLM-4.6V-Flash.
- Pruebas de portabilidad entre backends: comparar la misma carga de trabajo sobre Tenstorrent (tt-metal/ttnn/tt-forge) y sobre GPU con Transformers, verificando la paridad greedy documentada (32/32 en el camino de texto).
- Entornos de desarrollo en oTensix: invocar el modelo como `glm4.6v:flash` para experimentar con la pila de Xylolabs antes de pasar a produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia media KL frente al modelo original | 0.02167 (16.256 posiciones, WikiText-2 y Wikipedia coreana) |
| Top-1 de coincidencia | 92.8 % |
| Paridad greedy | 32/32 en el camino de texto |
| Prefill pp512 (1 chip Blackhole p300c) | 3.934 tok/s |
| Generacion tg128 d0 (1 chip) | 11.57 tok/s |
| Generacion tg128 d4096 (1 chip) | 11.58 tok/s |
| Consumo | 50.0 W |
| Eficiencia energetica | 3.931 J/token |

Mediciones realizadas sobre una sola chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager sin optimizaciones, ttnn 0.83.0). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (mediciones) y plataformas Tensix compatibles con tt-metal/ttnn; las mediciones se realizaron en un TT-QuietBox 2.
- Tamano del repositorio: 9.4 GB, correspondiente a los pesos empaquetados en `bfp4-mix-packed/`; la memoria real de dispositivo necesaria no se indica en la informacion disponible.
- Inferencia en consumer GPU: no disponible; este paquete esta pensado para Tensix y no incluye pesos en GGUF u otros formatos para GPU.
- Despliegue: tensix-runner (v0.4.0 o superior) para ejecucion nativa; `tensix_bfp.packed unpack` para obtener `bf16` y usar Transformers; integracion en oTensix como `glm4.6v:flash`.
- Rendimiento medido: 3.934 tok/s en pp512 y 11,57-11,58 tok/s en tg128 con batch 1, con 50,0 W y 3,931 J/token.
- Nota de ejecucion: la primera ejecucion compila los kernels y tarda mas de lo habitual.
- VRAM estimada: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Rendimiento | Notas |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 | Cuantizacion BFP4-mix del decodificador de texto para Tensix | MIT | no disponible | KL 0.02167, top-1 92,8 %; 11,57 tok/s tg128 en Blackhole p300c | Solo decodificador de texto y LM head; 9,4 GB |
| zai-org/GLM-4.6V-Flash | Modelo base multimodal image-text-to-text | MIT (segun la model card del paquete) | no disponible | Referencia frente a la cual se mide la cuantizacion | Pesos completos, incluida la parte visual |
| Otras cuantizaciones del mismo modelo base | Packets para GPU/CPU con formatos tipo GGUF o similares | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete contiene unicamente los pesos del decodificador de texto y de la LM head en formato Tensix empaquetado; no es directamente cargable en Transformers sin ejecutar el desempaquetado a `bf16`.
- La cuantizacion introduce degradacion medible frente al modelo original (KL 0.02167 y top-1 92,8 %); la perdida puede ser mayor en tareas fuera de la distribucion evaluada.
- La evaluacion de calidad cubre 16.256 posiciones en ingles y coreano; no se reportan resultados en otros idiomas ni en tareas multimodales.
- El modelo base solo declara soporte de chino e ingles.
- Licencia MIT heredada del modelo base; el paquete incluye un archivo `NOTICE` con los cambios. Se debe citar a zai-org/GLM-4.6V-Flash.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks de rendimiento se limitan a batch 1 con decodificacion eager y una sola chip; no hay datos de throughput con batching ni de concurrencia.
- La primera ejecucion exige compilacion de kernels, con mayor tiempo de arranque.
- Riesgo de alucinacion y sesgos del modelo base: no cuantificados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Tablas completas de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
