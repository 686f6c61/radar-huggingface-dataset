# tensorwire/UI-Mate-27B-int5k32

## Resumen

UI-Mate-27B-int5k32 es una cuantización a 5 bits del modelo multimodal UI-Mate-27B de Tencent, realizada por Tensorwire. El modelo original resuelve tareas de interacción con interfaces gráficas: a partir de una captura de pantalla y una instrucción en lenguaje natural, es capaz de identificar elementos de la interfaz y ejecutar acciones de ratón y teclado sobre un ordenador. Su relevancia radica en que habilita el uso de agentes informáticos visuales sobre hardware más modesto al reducir el formato de los pesos.

Esta versión concreta no es un modelo nuevo ni un ajuste: es una transformación de formato y precisión del repositorio original `tencent/UI-Mate-27B` (revisión `3ade2378fc84032d5017c1a9c93c4eaa77d65e57`). La model card indica que el conjunto completo ocupa 21,66 GB, con 64 capas de texto, una torre de visión en FP16 y una capa de salida cuantizada. Los archivos emplean un formato propietario denominado `int5k32` que solo puede cargar el motor Tensorwire.

El punto crítico para evaluar este repositorio es la compatibilidad: aunque los archivos son `.safetensors` legibles por cualquier lector, ni `transformers` ni vLLM pueden cargarlos como modelo. Requiere Tensorwire 1.0.3 o posterior. Para uso con las herramientas habituales del ecosistema hay que acudir al repositorio original de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capas de atención lineal; el modelo base declara `qwen3_5` como arquitectura y una capa draft MTP en `mtp_num_hidden_layers` de `config.json` |
| Parametros totales | 27B segun el nombre del modelo; el recuento de parametros del repo de cuantizacion no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `int5k32` (5 bits por peso, 5,5 bits efectivos; bloques de 32 con escala y minimo de 6 bits y factores FP16 por grupo de 256), FP16 para embeddings, normas y torre de visión, FP32 para cuatro tensores pequenos por capa de atención lineal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Tensorwire: un archivo por capa (`L00000.safetensors` a `L00063.safetensors`), `skeleton.safetensors`, `vision.safetensors`, `chain-freeze.json`, `model.safetensors.index.json` y `MANIFEST.md5` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que combina una torre de visión (almacenada en FP16 en el archivo `vision.safetensors`) con 64 capas de texto. Entre esas capas hay capas de atención lineal, cada una con cuatro tensores pequeños en FP32. El repositorio incluye además una capa draft para decodificación especulativa (MTP, `mtp_num_hidden_layers` en `config.json`), aunque la model card de la cuantización aclara que esa capa no está presente en este conjunto. No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

La transformación aplicada por Tensorwire es íntegramente de cuantización y reempaquetado: las capas lineales y la cabeza de salida del modelo de texto pasan a `int5k32`, cuyo esquema de bloques replica la estructura de `Q5_K` de llama.cpp pero con un orden de bytes propio; el embedding, las normas de atención y MLP y la torre de visión se convierten de BF16 a FP16, con pérdida de precisión en valores muy pequeños; y los tensores se reorganizan en un archivo por capa. Del conjunto de 21,66 GB, 17,62 GB corresponden a 497 tensores en `int5k32`, 3,47 GB a 495 tensores en FP16 y 0,01 GB a 192 tensores en F32. Tencent no ha revisado estos cambios.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto, con pipeline `image-text-to-text`.
- Comprensión de capturas de pantalla de interfaces gráficas: localización de elementos y generación de acciones.
- Ejecución de acciones de ratón y teclado sobre un ordenador, es decir, comportamiento de agente informático.
- Soporte de flujos agénticos de varios pasos orientados a completar tareas en aplicaciones reales.
- Capacidades de visión según la torre de imagen incluida en el repositorio.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en aplicaciones de escritorio: el modelo recibe la captura de pantalla del estado actual y la instrucción, y devuelve clics, escritura o desplazamiento para completar el flujo, siempre que se ejecute en un entorno aislado.
- Testing de interfaces gráficas: se puede integrar como agente que recorre una aplicación y verifica que los elementos esperados aparecen y responden, usando las capturas como fuente de verdad.
- Asistencia a usuarios no técnicos: un asistente que observa la pantalla y guía o ejecuta los pasos de una tarea en un programa concreto, con validación humana en los pasos sensibles.
- Rellenado de formularios web a partir de datos estructurados: el modelo localiza campos en la captura y ejecuta la escritura, eliminando trabajo manual en procesos administrativos.
- Extracción de información de interfaces heredadas sin API: en aplicaciones de escritorio antiguas, el modelo puede leer valores mostrados en pantalla y transcribirlos a un sistema destino.
- Automatización de flujos de compra o reserva con confirmación humana: el agente completa la navegación y se detiene antes de acciones irreversibles, tal como recomienda la model card original.
- Investigación en agentes visuales: sirve como base para experimentar con estrategias de planificación y control sobre escritorios reales, siempre con la salvedad de que esta versión cuantizada puede diferir de la original en sus respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización advierte explícitamente de que las puntuaciones publicadas en la tarjeta del modelo original corresponden a los pesos originales con el software de Tencent, no a este formato.

## Requisitos de hardware

- El conjunto de archivos ocupa 21,66 GB, de los cuales 17,62 GB son tensores en `int5k32` y 3,47 GB en FP16; el pico de memoria en inferencia será al menos del orden de esa suma más el overhead de activaciones, que no está documentado.
- El recuento de parámetros del repositorio no está verificado, por lo que no se puede estimar con precisión el impacto extra de la capa de salida y de la torre de visión.
- GPU recomendadas: no disponibles. Por volumen de pesos, encajaría en GPUs con más de 24 GB de VRAM en configuraciones de servidor (A100, H100, L40S), pero es una inferencia a partir del tamaño de archivos, no un dato publicado.
- Cabeza de gama de consumo: no confirmado; con 21,66 GB de archivos es dudoso en tarjetas de 24 GB una vez contado el overhead, y no hay datos de ejecución real.
- Opciones de despliegue: exclusivamente el motor Tensorwire (versión 1.0.3 o posterior), en formato `.safetensors` con layout propio. No es un GGUF y no funciona con llama.cpp; `transformers` y vLLM no pueden cargar este layout. Para esos motores hay que usar `tencent/UI-Mate-27B`.
- Latencia y throughput: no disponibles.
- Integridad: el repositorio incluye `MANIFEST.md5` para verificar la copia con `md5sum -c MANIFEST.md5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/UI-Mate-27B-int5k32 | 27B (segun nombre) | no disponible | safetensors con layout Tensorwire + `int5k32` | Apache-2.0 | 0 descargas, 0 likes; requiere motor Tensorwire |
| tencent/UI-Mate-27B (original) | 27B (segun nombre) | no disponible | safetensors estandar, BF16 | Apache-2.0 | Repositorio oficial de Tencent; carga en transformers y vLLM |
| Alternativas de agentes de interfaz gráfica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son idénticos; la model card advierte de que las respuestas pueden diferir de las del modelo fuente.
- La conversión de BF16 a FP16 pierde bits en valores muy pequeños, lo que afecta a tensores de embedding, normas y torre de visión.
- El formato `int5k32` es propietario de Tensorwire: sin ese motor (1.0.3 o posterior) el repositorio es inutilizable. No es GGUF ni compatible con transformers o vLLM.
- Faltan `preprocessor_config.json` y `processor_config.json` del autor original; el motor de Tensorwire aplica los mismos ajustes de imagen de forma interna, lo que dificulta replicar el preprocesado en otros frameworks.
- `config.json` es el archivo исходного de Tencent y declara una capa draft en `mtp_num_hidden_layers`, pero esta cuantización no contiene ninguna capa draft: la decodificación especulativa no está disponible aquí.
- El modelo ejecuta clics y escritura sobre un ordenador. La model card recomienda ejecutarlo en un entorno aislado y confirmar manualmente los pasos sensibles; no debe concederse acceso sin supervisión a sistemas con datos críticos.
- Riesgo de alucinación no cuantificado para este formato; las limitaciones, sesgos y riesgos del modelo original se aplican también.
- Tencent no ha revisado ni validado esta cuantización; es trabajo de Tensorwire.
- La licencia sigue siendo Apache-2.0, pero el repositorio no contiene archivo `LICENSE` propio: la tarjeta enlaza al `LICENSE` del repositorio de UI-Mate en GitHub de Tencent, que también enumera componentes de terceros y sus licencias.
- Idiomas soportados y longitud de contexto no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/UI-Mate-27B-int5k32
- Modelo base: https://huggingface.co/tencent/UI-Mate-27B
- Repositorio GitHub de Tencent UI-Mate: https://github.com/Tencent/UI-Mate
- Licencia: https://github.com/Tencent/UI-Mate/blob/main/LICENSE
- Revisión del modelo base citada: `3ade2378fc84032d5017c1a9c93c4eaa77d65e57`
