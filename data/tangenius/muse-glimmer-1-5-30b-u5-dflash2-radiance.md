# Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance es una conversión cuantizada a 5 bits del modelo Muse-Glimmer-1.5-30B de Meta, empaquetada en un único archivo `.rad` para el motor de inferencia Radiance. La conversión la firma el usuario Tangenius y no es un lanzamiento oficial de Meta. El paquete incluye también el drafter DFlash2 (Muse-Glimmer-1.5-30B-assistant) para decodificación especulativa, lo que permite acelerar la generación sin salir del mismo archivo.

El objetivo del paquete es ejecutar un modelo de 30B en una sola GPU de 32 GB con margen para una caché KV de aproximadamente 1,2 millones de tokens. El tronco usa cuantización asimétrica de 5 bits en grupos de 128, la cabeza de salida está en int8 y el drafter usa int8 rotado con una cabeza de borrador de 2 bits. El repositorio ocupa 27,6 GB (25,7 GiB).

Es relevante para desarrolladores que trabajan con aceleradores AMD (gfx1201, tarjetas como la Radeon AI PRO R9700) y necesitan un despliegue de un solo archivo con decodificación especulativa integrada. La licencia es Apache 2.0, sujeta además a la política de uso de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 30B; el paquete añade un drafter DFlash2) |
| Parámetros totales | 30B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la caché KV medida soporta aproximadamente 1,2 millones de tokens en 32 GB |
| Tipos de cuantización | Tronco: 5 bits asimétrico (`u5`, grupos de 128). Cabeza de salida: int8. Drafter: int8 rotado con cabeza de borrador de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (aplica además `USAGE_POLICY.md` de Meta) |
| Formato de pesos | `.rad` (Radiance), archivo único `muse15-u5.rad` de 27,6 GB (25,7 GiB), SHA-256 `82b58b688885b2d785cf24ffc86b011c328937642941fa2f336990730a6b305e` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Lo que sí detalla es la receta de cuantización aplicada: tronco en 5 bits asimétrico con grupos de 128, cabeza de salida en int8 y un drafter DFlash2 en int8 rotado con cabeza de borrador de 2 bits. La receta completa está en el archivo `muse15-u5.recipe` incluido en el repositorio.

La innovación técnica principal es la integración de decodificación especulativa mediante el drafter DFlash2, que se ejecuta como parte del mismo archivo `.rad`. El ejemplo de configuración usa 7 borradores por paso; las mediciones de velocidad se hicieron con 15 borradores por paso, y 7 resultó entre un 11 % y un 22 % más rápido entre 20K y 60K tokens de conversación. La torre de visión está incluida en el paquete, pero solo se ha probado con texto. También se incluye una plantilla de chat (`muse15.jinja`) adaptada porque la plantilla original de Meta usa sintaxis Jinja que Radiance 2.10.1 no parsea; la plantilla adaptada produjo el mismo texto que la de Meta en 93 conversaciones de prueba.

## Capacidades

- Generación de texto en inglés, según los benchmarks publicados (LiveCodeBench, MBPP+, HumanEval+, IFEval, BFCL, MMLU-Pro, GSM8K).
- Razonamiento con modo de pensamiento activado y esfuerzo alto (la model card menciona "thinking on, effort high", con etiquetas think).
- Generación de código: HumanEval+ 17/17 y LiveCodeBench 15/18 en la ejecución rápida de QualityBench 0.4.0.
- Matemáticas: GSM8K 131/132 (recuento manual; el evaluador automático informó 97/132 por un error al leer respuestas con LaTeX).
- Seguimiento de instrucciones: IFEval 52/55.
- Uso de herramientas y llamadas a funciones: BFCL 36/40.
- Razonamiento multilingüe: no disponible (los idiomas no están declarados).
- Visión: la torre de visión está incluida, pero no se ha probado con imágenes.
- Decodificación especulativa con drafter DFlash2 integrado en el mismo archivo.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque BFCL sugiere capacidad de function calling.

## Casos de uso

- Atención al cliente automatizada: el paquete permite mantener conversaciones muy largas gracias a la caché KV de aproximadamente 1,2 millones de tokens en una sola GPU de 32 GB, lo que evita truncar historiales de clientes.
- Generación de código en producción: con HumanEval+ 17/17 y soporte de function calling (BFCL 36/40), el modelo puede integrarse en pipelines de revisión de código o asistentes de IDE desplegados en hardware AMD.
- Asistentes de razonamiento con modo de pensamiento: el modo "thinking on, effort high" y los resultados en MMLU-Pro (80/100) y GSM8K (131/132) lo hacen adecuado para tareas de análisis y resolución de problemas matemáticos.
- Despliegue en un solo acelerador AMD: el formato `.rad` y el soporte de gfx1201 permiten servir el modelo en una Radeon AI PRO R9700 (32 GB) sin sharding, con 171 ms hasta el primer token y 93,9 tok/s en una petición.
- Servicio de alto rendimiento con batching: con 16 peticiones simultáneas el rendimiento total medido es de 318,6 tok/s, útil para APIs internas con carga moderada.
- Procesamiento de documentos largos: la lectura de prompts a 64K alcanza 1.843 tok/s, lo que facilita tareas de resumen o extracción sobre contextos extensos.
- Evaluación de modelos cuantizados: el paquete incluye receta (`muse15-u5.recipe`) y benchmarks, por lo que sirve como referencia para estudiar el impacto de la cuantización de 5 bits en un modelo de 30B.

## Benchmarks y rendimiento

Rendimiento medido en una Radeon AI PRO R9700 (32 GB), con 15 borradores por paso:

| Métrica | Resultado |
|---|---|
| BetterBench, una petición, combinado | 93,9 tok/s |
| BetterBench, 16 peticiones, total | 318,6 tok/s |
| Primer token | 171 ms |
| Lectura de prompt a 64K | 1.843 tok/s |

Calidad (QualityBench 0.4.0, ejecución rápida, una décima de cada tarea, modo de pensamiento activado, esfuerzo alto):

| Tarea | Resultado |
|---|---|
| LiveCodeBench | 15/18 |
| MBPP+ | 30/38 |
| HumanEval+ | 17/17 |
| IFEval | 52/55 |
| BFCL | 36/40 |
| MMLU-Pro | 80/100 |
| GSM8K | 131/132 (recuento manual; el evaluador informó 97/132) |

No se ha medido la divergencia KL respecto al modelo de precisión completa ni ningún resultado con imágenes.

## Requisitos de hardware

- VRAM: el archivo ocupa 27,6 GB (25,7 GiB), diseñado para caber en una GPU de 32 GB con margen para aproximadamente 1,2 millones de tokens de caché KV.
- GPU probada: Radeon AI PRO R9700 (32 GB, gfx1201).
- GPU recomendadas: cualquier acelerador AMD gfx1201 con 32 GB o más; no se documenta soporte para NVIDIA ni para GPU de consumo con menos de 32 GB.
- Cabe en GPU de consumo: no disponible (el paquete requiere el motor Radiance y al menos 32 GB de VRAM).
- Despliegue: motor Radiance (probado con una build basada en Radiance 2.10.1; la versión estándar 2.10.1 acepta el archivo en su comprobación offline). Se ejecuta con `radiance --config muse15.yaml` usando la configuración de ejemplo incluida, cambiando antes las dos rutas.
- Latencia y throughput: primer token 171 ms, 93,9 tok/s con una petición, 318,6 tok/s con 16 peticiones, 1.843 tok/s leyendo prompts de 64K.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance | 30B | no disponible (caché KV de ~1,2M tokens en 32 GB) | Apache 2.0 | `.rad` |
| Muse-Glimmer-1.5-30B (base, precisión completa) | 30B | no disponible | Apache 2.0 | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión independiente de Tangenius, no un lanzamiento de Meta; la model card lo advierte explícitamente.
- No se ha medido la divergencia KL frente al modelo de precisión completa, por lo que se desconoce cuánta calidad se pierde con la cuantización de 5 bits.
- La torre de visión está incluida pero no se ha probado con imágenes; no debe asumirse capacidad multimodal funcional.
- Los benchmarks de calidad provienen de una ejecución rápida de una décima de cada tarea, no de una evaluación completa.
- El evaluador automático de GSM8K falla con respuestas que terminan en LaTeX (informó 97/132 frente a 131/132 contados a mano), lo que indica que otras métricas automáticas podrían estar subestimadas.
- Solo se ha probado en gfx1201 con Radiance 2.10.1; no hay datos de otros hardware ni de otros motores de inferencia.
- La plantilla de chat original de Meta no es compatible con Radiance 2.10.1; hay que usar la plantilla `muse15.jinja` incluida.
- La licencia Apache 2.0 está sujeta además a la política de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de un uso comercial.
- Los idiomas soportados no están declarados; los benchmarks y la plantilla de chat están en inglés.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
