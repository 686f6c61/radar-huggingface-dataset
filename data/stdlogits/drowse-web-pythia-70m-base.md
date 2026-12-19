# stdlogits/drowse-web-pythia-70m-base

## Resumen

`stdlogits/drowse-web-pythia-70m-base` es un checkpoint base de tipo raw-completion derivado de `EleutherAI/pythia-70m-deduped`, publicado por stdlogits para el proyecto drowse.ai. Se trata de un modelo de 70 millones de parametros (70.426.624 segun los metadatos del Hub) con arquitectura GPT-NeoX, pesos en float16 y una ventana de contexto de 2048 tokens, pensado para ejecutarse en el navegador mediante WebGPU a traves del motor propio `melatonin`.

Su proposito no es el de un asistente conversacional, sino el de servir como modelo interpretable y manipulable en tiempo de generacion: drowse lee el residual stream del modelo y aplica direcciones de conceptos (manifolds) para observar y dirigir el comportamiento. El repositorio incluye los pesos, el tokenizador y un "core geometry pack" con estadisticas neutras y manifolds de conceptos por defecto para cada contexto; no incluye lens ni units packs.

La relevancia actual radica en su enfoque: interpretabilidad mecanicista y steering en el dispositivo, sin servidor, sobre un modelo pequeno y abierto. Es un artefacto de investigacion y demostracion mas que un modelo de produccion, con licencia mixta por componentes y muy poca traccion en el Hub (159 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), segun tag `gpt_neox` |
| Parametros totales | 70.426.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible; el repo distribuye pesos float16 con computo en float32 |
| Idiomas soportados | no disponible |
| Licencia | `mixed-artifact-licenses` (licencia por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers en float16) |
| Modelo base | EleutherAI/pythia-70m-deduped |
| Tamano del repositorio | 0.5 GB |
| Motor de ejecucion | melatonin (WebGPU, drowse.ai) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-NeoX con 70 millones de parametros, heredado directamente de `EleutherAI/pythia-70m-deduped`. La unica transformacion aplicada por stdlogits es la conversion del checkpoint original a pesos float16 con computo en float32, realizada mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`. No se ha realizado ningun ajuste adicional (fine-tuning) sobre el modelo base: la etiqueta `base-model` y la ausencia de datos de entrenamiento propios en la model card lo confirman.

Los datos de entrenamiento corresponden, por tanto, a los de Pythia 70M deduped: un corpus deduplicado de The Pile, con 300B tokens de entrenamiento en el caso de la familia Pythia completa. La model card de este repositorio no detalla la composicion del dataset ni si hubo fases de RLHF o DPO, y no se menciona ninguna innovacion arquitectonica propia. La innovacion del artefacto es externa al modelo: el "core geometry pack" con estadisticas neutras y manifolds de conceptos ajustados sobre melatonin mediante `webui/scripts/build-hosted-whitener.mjs`, que permite leer y dirigir el residual stream durante la generacion.

## Capacidades

- Generacion de texto por completado (raw completion), sin formato de chat ni plantilla de instrucciones.
- Razonamiento y conocimiento factual muy limitados, propios de un modelo de 70M de parametros.
- Generacion de codigo y matematicas: capacidad residual, no fiable para tareas reales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el modelo base Pythia esta entrenado predominantemente en ingles.
- Capacidad especial: lectura y steering del residual stream en tiempo de generacion mediante drowse, con manifolds de conceptos por defecto y estadisticas neutras.
- Ejecucion en el dispositivo via WebGPU con el motor melatonin, sin backend remoto.
- Modo thinking: no disponible.

## Casos de uso

- Interpretabilidad mecanicista en el navegador: cargar los pesos en drowse.ai y leer el residual stream para inspeccionar como se representan conceptos en un modelo de 70M, sin necesidad de infraestructura GPU dedicada. Es adecuado porque el repo incluye el core geometry pack con estadisticas neutras y manifolds ya ajustados.
- Steering de generacion en demos educativas: aplicar direcciones de conceptos sobre el residual stream para mostrar como cambia la salida al empujar la representacion en una direccion concreta, con la ventaja de que la ventana de 2048 tokens permite prompts de demostracion largos.
- Prototipado de interfaces de interpretabilidad: usar el checkpoint como banco de pruebas para desarrollar visores de activaciones y controles de steering antes de portarlos a modelos mayores, dado su bajo coste de ejecucion (0.5 GB de repo, inferencia en WebGPU).
- Validacion de pipelines de artefactos reproducibles: el repositorio fija una revision inmutable del modelo base, publica digests SHA-256 por archivo y documenta los scripts de conversion y de ajuste de manifolds, lo que permite auditar la cadena de procedencia en entornos de investigacion.
- Educacion sobre modelos de lenguaje: explicar tokenizacion, prediccion del siguiente token y geometria de representaciones con un modelo que cabe en cualquier portatil con WebGPU, evitando costes de API.
- Pruebas de regresion de motores de inferencia: servir como checkpoint minimo para verificar que una implementacion WebGPU (melatonin u otra) reproduce las salidas esperadas en float16 con computo float32.
- Generacion de texto de relleno o completado trivial en entornos sin red: util para tareas de autocompletado muy acotadas donde no se requiere calidad, aunque no se recomienda para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este checkpoint ni para su modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.15 GB en float16 para los pesos (70M parametros), mas overhead de activaciones y KV cache; el computo en float32 anade margen adicional. En la practica, cabe en cualquier GPU integrada moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en WebGPU sobre iGPU y GPU de consumo. Para servidor, cualquier A100, H100, L4 o RTX 4090 es sobredimensionada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con soporte WebGPU (incluidas integradas), y tambien en CPU.
- Opciones de despliegue: motor melatonin (WebGPU, drowse.ai); al ser un checkpoint Transformers estandar en safetensors, es compatible con transformers, text-generation-inference y, tras conversion, con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en WebGPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-pythia-70m-base | 70M | 2048 | Base para interpretabilidad y steering en WebGPU | mixed-artifact-licenses | Hugging Face, catalogo de drowse.ai |
| EleutherAI/pythia-70m-deduped | 70M | 2048 | Modelo base de investigacion (The Pile deduped) | Apache 2.0 (modelo base) | Hugging Face |
| EleutherAI/pythia-160m-deduped | 160M | 2048 | Modelo base de investigacion, mayor capacidad | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | Modelo base de generacion de texto | MIT (pesos) | Hugging Face |

El checkpoint de stdlogits no mejora el rendimiento de su base: su diferencial es el empaquetado float16, el core geometry pack y la integracion con el motor WebGPU melatonin. Frente a Pythia 70M original, la licencia deja de ser Apache 2.0 unica y pasa a ser mixta por componente, lo que exige revisar LICENSES.md antes de reutilizarlo.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de The Pile y del modelo base Pythia 70M; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: alto en terminos relativos, dado que un modelo de 70M tiene capacidad factual muy limitada; no debe usarse para respuestas factuales.
- Limitaciones de contexto o idioma: ventana de 2048 tokens; el modelo base esta entrenado principalmente en ingles y no hay idiomas declarados en el Hub.
- Restricciones de licencia: la licencia es `mixed-artifact-licenses` y se aplica por componente; es obligatorio consultar LICENSES.md antes de cualquier uso comercial o redistribucion.
- Es un modelo base de completado: no sigue instrucciones ni tiene plantilla de chat, por lo que no es adecuado como asistente sin un ajuste previo.
- Dependencia del ecosistema drowse: el valor anadido (geometry pack, steering) solo es aprovechable con el motor melatonin y el catalogo de drowse.ai, que fija revisiones y verifica SHA-256; fuera de ese entorno se reduce a un Pythia 70M en float16.
- Madurez del proyecto: 159 descargas y 0 likes en el Hub; el proyecto drowse se describe como escrito por a9lim con Claude, lo que conviene tener en cuenta para evaluar su soporte a largo plazo.
- Caveat de produccion: no hay benchmarks publicados ni datos de latencia, y el computo en float32 sobre pesos float16 puede introducir diferencias numericas respecto al checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m-deduped
- Revision fijada del modelo base: https://huggingface.co/EleutherAI/pythia-70m-deduped/tree/e93a9faa9c77e5d09219f6c868bfc7a1bd65593c
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- drowse (repositorio): https://github.com/stdlogits/drowse
- drowse.ai (edicion web): https://drowse.ai
- Repositorio de la edicion web: https://github.com/stdlogits/drowse.ai
