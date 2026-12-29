# stdlogits/drowse-web-olmicro-2.7b-base

## Resumen

drowse-web-olmicro-2.7b-base es una distribución cuantizada de allenai/olmicro-2.7b-base preparada por el usuario stdlogits para su ejecución en navegador mediante WebGPU. No es un modelo nuevo: es un artefacto de despliegue que contiene los pesos en formato q4f32_1 (4 bits con cómputo en float32), el tokenizador y un paquete de geometría base (estadísticas neutras y variedades de conceptos por defecto para cada contexto). El modelo fuente tiene 2.700 millones de parámetros y está orientado a la generación de texto por completado, no a instrucciones.

Su relevancia es de nicho: está pensado para drowse.ai, una herramienta de interpretabilidad que lee y dirige la generación del modelo en tiempo real sobre el propio dispositivo. El motor empleado es melatonin, el motor WebGPU de drowse. El repositorio ocupa 1,6 GB y está destinado a instalarse desde el catálogo de la aplicación, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero.

Al ser un artefacto de navegador carece todavía de "lens packs", por lo que drowse lee el modelo en el residual stream. La licencia es compuesta, con términos por componente detallados en LICENSES.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base incluye DeltaNet, segun los ficheros a_proj y b_proj) |
| Parametros totales | 2,7 mil millones |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | q4f32_1: 4 bits en grupos de 32 con escala float16 y cómputo float32; a_proj y b_proj de DeltaNet en float16 |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia compuesta por componente, ver LICENSES.md) |
| Formato de pesos | pesos cuantizados propios del motor melatonin (q4f32_1) para WebGPU; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa ni los datos de entrenamiento del modelo base; únicamente menciona que la conversión a 4 bits se realizó con GPTQ en grupos de 32 con una escala float16 por grupo, manteniendo a_proj y b_proj de un componente DeltaNet en float16. La referencia a DeltaNet sugiere un bloque recurrente o híbrido dentro del transformer, pero no se confirma su configuración. No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones como decodificación especulativa.

El paquete de geometría base se genera con el motor melatonin: contiene estadísticas neutras y variedades de conceptos ajustadas por el script build-hosted-whitener.mjs. No incluye lens packs, de modo que la herramienta de interpretabilidad opera directamente sobre el residual stream del modelo.

## Capacidades

- Generación de texto por completado (modelo base sin ajuste a instrucciones).
- Lectura y dirección de la generación mediante interpretabilidad sobre el residual stream, a través de drowse.
- Ejecución local en navegador con WebGPU mediante el motor melatonin.
- Contexto configurable de 2048 o 4096 tokens.
- Verificación de integridad de los artefactos por SHA-256 en el catálogo de drowse.ai.
- Tool calling: no disponible.
- Razonamiento multi-paso o modo agentes: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Visión, audio o thinking mode: no disponible.

## Casos de uso

- Experimentos de interpretabilidad en navegador: cargar los artefactos desde drowse.ai y observar el residual stream mientras el modelo completa texto, sin necesidad de infraestructura GPU en servidor.
- Educación en mecánica interna de modelos: el paquete de geometría base (estadísticas neutras y variedades de conceptos) permite ilustrar cómo se estructura el espacio de activaciones en un modelo de 2,7 B.
- Compleción de texto sin red ni backend: al ejecutarse con WebGPU sobre el dispositivo, sirve para prototipos que requieren procesamiento local de texto, con ventanas de 2048 o 4096 tokens.
- Dirección de compuertas de generación: con drowse se pueden aplicar modificaciones sobre el residual stream para estudiar cambios en la salida antes de integrar esos hallazgos en modelos mayores.
- Auditoría reproducible de artefactos cuantizados: el catálogo fija revisiones inmutables y verifica SHA-256, útil para comparar el efecto de la cuantización q4f32_1 frente al modelo allenai/olmicro-2.7b-base en fp.
- Demos interactivas de cuantización en entornos sin GPU dedicada: un modelo de 2,7 B en 4 bits reduce el peso a 1,6 GB de repositorio, viable para clientes WebGPU en portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de artefactos: repositorio de 1,6 GB, coherente con pesos de 2,7 B en 4 bits más tokenizador y geometría base.
- Cómputo: la inferencia utiliza float32 (q4f32_1), por lo que el pico de memoria y el throughput dependen del soporte de WebGPU y de la GPU integrada o dedicada del cliente; no hay cifras de latencia publicadas.
- GPU recomendadas: no disponibles; al ser un motor WebGPU no se especifican modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: el modelo está pensado para ejecutarse en navegador, presumiblemente en GPUs integradas o dedicadas con WebGPU; no se confirma una lista concreta.
- Opciones de despliegue: motor melatonin (WebGPU, en stdlogits/melatonin) dentro de drowse.ai; no se indican soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Motivo de ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-2.7b-base | 2,7 B | 2048 y 4096 | WebGPU en navegador (melatonin) | mixed-artifact-licenses | Hugging Face + catálogo drowse.ai |
| allenai/olmicro-2.7b-base | 2,7 B | no disponible en esta ficha | pesos fuente (fp) | no disponible en esta ficha | Hugging Face (revisión fijada 7a7826f1...) |
| no disponible | - | - | - | - | - |

## Limitaciones y advertencias

- Es un modelo base sin alineación a instrucciones: no esperar respuestas conversacionales ni seguimiento de órdenes.
- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no evaluado; al ser un modelo base de completado, el riesgo existe y no hay benchmarks publicados.
- Idiomas: no se lista ningún idioma soportado.
- Contexto acotado a 2048 o 4096 tokens; tareas que exijan ventanas mayores no son viables.
- La cuantización q4f32_1 introduce degradación respecto a los pesos originales; no se publica una evaluación de la pérdida.
- Licencia compuesta por componente (mixed-artifact-licenses); antes de uso comercial hay que revisar LICENSES.md, que no se detalla en la información disponible.
- El cómputo en float32 sobre WebGPU puede limitar el rendimiento en GPUs modestas; no hay cifras de latencia publicadas.
- Los artefactos están diseñados para instalarse a través de drowse.ai; no se documenta compatibilidad con otros motores.
- No dispone de lens packs: la lectura de interpretabilidad se realiza solo en el residual stream.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-2.7b-base
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base/tree/7a7826f1f95306b8e8f11da69a4ae6905dceab89
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-2.7b-base/blob/main/LICENSES.md
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse: https://github.com/stdlogits/drowse.ai
- Sitio drowse: https://drowse.ai
