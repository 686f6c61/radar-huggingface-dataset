# Xylolabs/gemma-4-26B-A4B-it-tt-model

## Resumen
`Xylolabs/gemma-4-26B-A4B-it-tt-model` es un paquete de despliegue (`tt-model`) publicado por Xylolabs que permite servir la ruta de texto de `google/gemma-4-26B-A4B-it` sobre un único chip Tenstorrent Blackhole. No es un modelo entrenado desde cero: es un artefacto de inferencia que empaqueta los pesos cuantizados en formato BFP4 (`bfp4-packed`) junto con los metadatos y kernels necesarios para ejecutarlos con el stack `tt-model`.

El valor principal reside en la cuantización BFP4 y en la integración con `tenstorrent/tt-model-manager`, que permite descargar el bundle, arrancar un servidor HTTP compatible con la API de modelos (`/v1/models`) y enviar peticiones de chat desde otro terminal. El bundle corresponde a la versión `bb575287f6e4` de los pesos publicados en `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix`.

Es relevante ahora porque demuestra la ejecución de un modelo MoE de 26B parámetros totales (con 4B activos segun el nombre) en un único acelerador Blackhole, una alternativa a las GPU de NVIDIA para despliegues de inferencia de texto con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en el modelo base `google/gemma-4-26B-A4B-it` (arquitectura interna no detallada en la información disponible) |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (formato `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | Paquete `tt-model` con pesos BFP4 empaquetados (`bfp4-packed/`) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE): el nombre `26B-A4B` indica 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones, cabeza de atencion, numero de expertos ni funcion de activacion.

El artefacto distribuido aqui no aporta entrenamiento propio: es una cuantizacion post-entrenamiento en BFP4 del modelo base `google/gemma-4-26B-A4B-it`, empaquetada para el runtime Tensix de Xylolabs. La ejecucion se realiza mediante `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), con TT-NN 0.83.0 y SFPI 7.96.0 sobre x86-64 Linux. El changelog de 2026-12-30 indica mejoras en la preservacion de tipos de argumentos en tool calls, en el manejo de listas en streaming y en la ocultacion de cadenas de parada, ademas de la deteccion de puertos ocupados antes de cargar los pesos.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`) en formato de chat.
- Tool calling / function calling: el changelog menciona explicitamente que los argumentos de las llamadas a herramientas conservan sus tipos.
- Streaming de respuestas con soporte para listas y cadenas de parada ocultas.
- Razonamiento y matematicas basicas (la verificacion `tt-model check --no-tools "What is 17 * 24?"` forma parte del quickstart).
- No se especifican capacidades multimodales, de vision ni de audio en la informacion disponible.

## Casos de uso
- **Asistente conversacional local sobre hardware Blackhole**: servir un endpoint de chat compatible con `/v1/models` para aplicaciones internas que prefieren inferencia en hardware Tenstorrent sin GPU NVIDIA.
- **Agentes con uso de herramientas**: aprovechar el soporte de tool calling para conectar el modelo a funciones externas (bases de datos, APIs) manteniendo tipos de argumentos correctos, segun el changelog.
- **Evaluacion de inferencia en hardware especializado**: investigadores que comparan rendimiento y calidad de la cuantizacion BFP4 frente a cuantizaciones INT8/FP8 ejecutadas en otras plataformas.
- **Prototipos de razonamiento y calculo**: usar la verificacion de matematicas del quickstart (`17 * 24`) como prueba basica de integracion en pipelines de validacion.
- **Despliegue en entornos con un unico chip**: el modelo cabe en un Blackhole, por lo que es adecuado para servidores compactos con un solo acelerador.
- **Integracion con flujos de agentes de codigo**: el propio quickstart ofrece un prompt para que un agente de codigo ejecute el paquete en `tt-model`, lo que facilita la automatizacion del despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Un chip Tenstorrent Blackhole (un solo chip sirve la ruta de texto del modelo).
- Plataforma x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh` del bundle.
- Despliegue mediante `tt-model` (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`).
- No se especifica VRAM ni memoria de dispositivo requerida, ni latencia o throughput medidos, en la informacion disponible.
- El servidor arranca las capas de expertos antes de responder OK en el endpoint de salud, lo que implica un tiempo de carga inicial significativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-tt-model` | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face, via `tt-model` |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | no disponible en la informacion | Hugging Face |
| `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` | 26B totales / 4B activos (pesos BFP4 y pack) | no disponible | Apache-2.0 (segun el bundle) | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La ruta servida es solo la de texto; no se menciona soporte multimodal.
- La cuantizacion BFP4 puede degradar la calidad respecto a los pesos originales en tareas sensibles (matematicas complejas, codigo largo); no hay evaluaciones publicadas que lo cuantifiquen.
- El despliegue esta atado al stack Tenstorrent (Blackhole, TT-NN 0.83.0, SFPI 7.96.0) y a x86-64 Linux: no es portable a GPU convencional sin convertir los pesos.
- El modelo depende de commits fijados de `tensix-runner` y `tensix-kernels`, lo que introduce riesgo de rotura en actualizaciones del stack.
- El autor declara que es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.; las marcas mencionadas pertenecen a dicha empresa.
- No se especifican idiomas soportados ni longitud de contexto, por lo que las aplicaciones multilingues o de contexto largo requieren verificacion propia.
- Riesgo de alucinacion estandar en modelos generativos: no hay evaluaciones publicadas de fidelidad.

## Enlaces
- [Hugging Face: Xylolabs/gemma-4-26B-A4B-it-tt-model](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-tt-model)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Pesos BFP4 y pack: Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix/tree/bb575287f6e4009c0757864b522f706cb779e803/bfp4-packed)
- [Guia del Model Zoo](https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-tt-model/)
- [tenstorrent/tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
