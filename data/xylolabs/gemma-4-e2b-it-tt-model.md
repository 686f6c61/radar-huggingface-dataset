# Xylolabs/gemma-4-E2B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E2B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo `google/gemma-4-E2B-it` de Google sobre un chip Tenstorrent Blackhole, exponiendo una API de chat compatible con clientes OpenAI por HTTP. No se trata de un modelo entrenado desde cero: es un artefacto de inferencia que referencia pesos cuantizados en formato `bfp8` (block floating point de 8 bits) alojados en el repositorio `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix`, cargados con `tt-model` (tenstorrent/tt-model-manager).

Su relevancia es acotada pero concreta: demuestra la puesta en producción de un modelo Gemma de la generación 4 (variante "E2B", orientada a tamaño reducido) sobre aceleradores Tenstorrent en lugar de GPUs NVIDIA/AMD, con un consumo medido de 57 W de media y 0,58 J por token durante una decodificación de 512 tokens. El repositorio no documenta arquitectura, número de parámetros, longitud de contexto ni composición de entrenamiento; esa información pertenece al modelo base de Google y no está disponible en la información proporcionada.

La ficha, por tanto, documenta el bundle de despliegue y sus cifras operativas verificables, y marca explícitamente como "no disponible" todo lo relativo a especificaciones internas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el bundle no documenta la arquitectura del modelo base) |
| Parametros totales | no disponible (identificador "E2B" de la variante del modelo base; cifra no publicada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la medicion de throughput cubre hasta 4.096 tokens de prompt) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, pesos en `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos, segun la model card) |
| Formato de pesos | bfp8-packed referenciados desde `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (revision `edba1876f0c7`) |
| Modelo base | google/gemma-4-E2B-it |
| Pipeline | text-generation |
| Plataforma de ejecucion | Tenstorrent Blackhole (p150, p300c; TT-QuietBox 2) |
| Dependencias | TT-NN 0.83.0, SFPI 7.96.0, tensix-runner y tensix-kernels v0.4.0 (commits fijados en `install.sh`) |
| Entorno so | x86-64 Linux |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la documentacion disponible del bundle. El repositorio es un artefacto de despliegue para hardware Tenstorrent: no describe si `google/gemma-4-E2B-it` usa transformer denso, mezcla de expertos o arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

Lo unico verificable a nivel tecnico es el pipeline de ejecucion: los pesos se sirven en formato `bfp8-packed` con kernel Tensix provistos por `tensix-kernels` y un launcher `tensix-runner`, invocados por `tt-model-manager`. El bundle usa la plantilla de chat de Gemma para mensajes de texto y traza la decodificacion (traced decode) para reducir overhead en el bucle autorregresivo. La actualizacion del 2026-12-30 anade que las llamadas a herramientas conservan los tipos de argumento y que los streams mantienen listas y ocultan cadenas de parada.

## Capacidades

- Generacion de texto conversacional mediante la plantilla de chat de Gemma.
- Servidor HTTP con endpoint de chat compatible con clientes OpenAI.
- Soporte de llamadas a herramientas (tool calling), con conservacion de tipos de argumento de los argumentos segun la ultima entrada del changelog.
- Transmision en streaming de la respuesta, con manejo especifico de cadenas de parada.
- Razonamiento aritmetico elemental validado por el ejemplo de la guia de inicio (multiplicacion 17 * 24).
- Ejecucion local sobre un unico chip Blackhole, sin GPU externa.
- Capacidades multilingues: no disponible.
- Vision, audio y otros modales: no disponible.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: desplegar un asistente de chat en un TT-QuietBox 2 con una API compatible con OpenAI, evitando GPUs externas y manteniendo el consumo en torno a 57 W medios.
- Automatizacion de agentes de codigo: la guia de inicio proponiendo un prompt a un agente para ejecutar el bundle encaja con flujos de desarrollo asistido que necesitan un modelo de chat ligero en local.
- Integracion con agentes que usan tool calling: el soporte de argumentos con tipos conservados permite conectar el endpoint con frameworks que esperan JSON tipado en las llamadas a herramientas.
- Prototipos de CI/CD y pruebas de integracion: un endpoint compatible con OpenAI permitido por `tt-model` reduce el coste de validar clientes y prompts sin consumir tiempo de GPU.
- Evaluacion de hardware y benchmarking de infraestructura: las cifras publicadas de prompt (5.281 tok/s) y decodificacion (89,8 tok/s) sirven como referencia reproducible para comparar configuraciones de chip y versiones de TT-NN.
- Procesamiento de prompts largos en local: con 5.281 tok/s de prefill y decodificacion sostenida tras 4.096 tokens (85,3 tok/s), es viable cargar documents largos en entornos de baja potencia.
- Entornos aislados o sin acceso a la nube: el despliegue en un chip local con un servidor HTTP propio encaja en escenarios de privacidad de datos donde el trafico no puede salir de la red interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas mediciones publicadas son de rendimiento del serve, tomadas el 2026-12-28 en un chip Blackhole p300c de un TT-QuietBox 2 con limite de 180 W, `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn` 0.83.0, un usuario, decodificacion trazada y CPU boost desactivado; mediana de tres ejecuciones sobre tres textos en prosa, con el rango minimo y maximo entre parentesis:

| Prueba | tok/s |
|---|---:|
| Prompt, 512 tokens | 5.281 (5.031 a 5.309) |
| Decodificacion, 128 tokens desde el inicio | 89,8 (89,8 a 90,0) |
| Decodificacion, 128 tokens tras 4.096 tokens | 85,3 (84,7 a 85,3) |

Consumo: 57 W de media durante una decodificacion de 512 tokens, equivalente a 0,58 J por token.

## Requisitos de hardware

- VRAM o memoria: no aplica en el sentido habitual; el modelo se ejecuta sobre la memoria y los tensores del propio chip Tenstorrent. No se publica la cantidad de memoria ocupada en el chip.
- GPU compatibles: no aplica; el bundle esta dirigido a Tenstorrent Blackhole (p150, p300c; TT-QuietBox 2).
- Compatibilidad con GPU de consumo: no disponible; el repositorio no documenta ejecucion sobre RTX, A100 u H100.
- Plataforma: x86-64 Linux con `install.sh` como instalador, que fija TT-NN 0.83.0 y SFPI 7.96.0.
- Opciones de despliegue: `tt-model pull Xylolabs/gemma-4-E2B-it-tt-model --with-weights` y `tt-model serve Xylolabs/gemma-4-E2B-it-tt-model --port 20000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Comprobacion: `tt-model check --no-tools "What is 17 * 24?"` desde una segunda terminal, enviando el prompt por el mismo endpoint de chat que un cliente OpenAI.
- Latencia y throughput: 5.281 tok/s de prefill y 89,8 tok/s de decodificacion (85,3 tok/s tras 4.096 tokens de contexto), con 57 W de media y 0,58 J por token en un Blackhole p300c.
- Dependencia critica: `tensix-runner` y `tensix-kernels` v0.4.0 fijados por commit en `install.sh`; el changelog del 2026-12-30 indica que hay que volver a descargar el bundle para aplicar correcciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de rendimiento publicados en el mismo hardware, y el bundle no aporta resultados de calidad que permitan situarlo frente a alternativas. La unica referencia coherente es el propio modelo base `google/gemma-4-E2B-it`, del que este repo es un artefacto de despliegue y no una variante reentrenada.

| Aspecto | Xylolabs/gemma-4-E2B-it-tt-model | google/gemma-4-E2B-it |
|---|---|---|
| Naturaleza | Bundle de despliegue en Tenstorrent | Modelo base de Google |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Cuantizacion | bfp8 | no disponible |
| Licencia | Apache-2.0 | no disponible en la informacion |
| Hardware | Blackhole (p150, p300c, TT-QuietBox 2) | no disponible |
| Rendimiento | 89,8 tok/s decode, 5.281 tok/s prefill | no disponible |

## Limitaciones y advertencias

- El bundle no documenta arquitectura, parametros, ventana de contexto, idiomas ni datos de entrenamiento; cualquier evaluacion de calidad requiere consultar la model card del modelo base.
- No hay resultados de benchmarks de calidad publicados, solo mediciones de throughput en un unico hardware y una unica configuracion.
- El rendimiento medido depende de condiciones muy especificas (p300c con limite de 180 W, `ttnn` 0.83.0, kernels v0.4.0, un usuario, decodificacion trazada, CPU boost desactivado, mediana de tres ejecuciones); extrapolar a otras cargas u otros chips no esta respaldado por datos.
- La decodificacion cae de 89,8 a 85,3 tok/s al pasar de un prompt corto a 4.096 tokens, lo que indica sensibilidad al contexto largo.
- Requiere x86-64 Linux y un chip Tenstorrent; no es portable a entornos con GPU convencionales.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; debe asumirse el comportamiento del modelo base.
- Restricciones de licencia: la model card declara Apache-2.0 tanto para el codigo del bundle como para los pesos, pero conviene verificar los terminos aplicables al modelo base `google/gemma-4-E2B-it` antes de un uso comercial.
- El bundle esta sujeto a actualizaciones que requieren volver a descargarlo; el changelog del 2026-12-30 corrige el manejo de tipos de argumento en tool calls, de listas en streaming y deteccion de puerto ocupado, errores que presumiblemente afectaban a versiones anteriores.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa compania.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que el respaldo operativo de la comunidad es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix/tree/edba1876f0c7003ab7952e1f74763d2d55cb7c7b/bfp8-packed
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
