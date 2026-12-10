# noffy/hastejev-100k

## Resumen

Haste Jev 100k (Nano) es un motor de decisión de tipo System-1 publicado por el desarrollador independiente noffy bajo licencia Apache-2.0. No es un modelo generativo ni un chatbot: su función es emitir decisiones tipadas (elección entre opciones discretas) bajo un presupuesto de latencia estricto, orientado a enrutamiento de agentes, selección de herramientas, clasificación de intención y guardarraíles previos a la ejecución. Su nicho declarado es el borde: WASM, IoT y puertas de decisión ligeras.

El modelo es extremadamente pequeño: 98.127 parámetros totales, de los cuales 73.551 son entrenables y 24.576 corresponden a buffers de tabla hash. La arquitectura interna es un transformer mínimo con d_model de 48, 2 capas y 2 cabezas de atención. El repositorio de Hugging Face ocupa 0,0 GB, lo que refleja un peso en FP32 de aproximadamente 0,4 MB solo para los pesos.

La relevancia de esta ficha es acotada y debe leerse con cautela: el propio autor advierte que los pesos pueden ser prototipos ligeramente entrenados o sin entrenar según la exportación, y que la precisión de comportamiento es desconocida hasta evaluarla con datos etiquetados. La model card distingue explícitamente entre afirmaciones verificadas (sesgo de orden de opciones PICA del 0,0 % por construcción, tabla exacta de parámetros, tamaño en FP32) y no verificadas (p99 inferior a 15 ms, ECE inferior a 0,009, 99,4 % en aritmética), que no deben citarse desde la propia tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mínimo (2 capas, 2 cabezas, d_model 48) con buffers de tabla hash; motor de decisión no generativo |
| Parametros totales | 98.127 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, int8 weight-only, int4 empaquetado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, pytorch_model.bin |

## Arquitectura y entrenamiento

La arquitectura es un transformer de dimensiones mínimas (d_model 48, 2 capas, 2 cabezas) combinado con buffers de tabla hash de 24.576 entradas. El diseño está orientado a la extracción de características y a la producción de una decisión entre un conjunto finito de opciones, no a la generación de texto libre. La innovación técnica destacada por el autor es el sesgo de orden de opciones PICA del 0,0 %, que se presenta como verificado arquitectónicamente: el mecanismo de decisión no depende del orden en que se presentan las opciones candidatas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor indica que los pesos pueden ser prototipos ligeramente entrenados o sin entrenar según la exportación, por lo que el estado real del entrenamiento es incierto. Las cifras de latencia y precisión mencionadas en la model card (p99 inferior a 15 ms, ECE inferior a 0,009, 99,4 % en aritmética) están marcadas como no verificadas y no deben citarse como procedentes de la tarjeta.

## Capacidades

- Decisión tipada entre opciones discretas: el método `choice` devuelve una decisión y una confianza asociada.
- Enrutamiento de agentes y de herramientas (tool routing): selección de la ruta o herramienta adecuada entre un conjunto candidato.
- Clasificación de intención para flujos de software.
- Guardarraíles previos a la ejecución (pre-flight guardrails) en pipelines automatizados.
- Selección de acciones en navegador (browser action selection).
- Ejecución en entornos de borde: WASM, IoT y puertas de decisión ligeras.
- Extracción de características (pipeline `feature-extraction`).
- No es un modelo de chat ni de generación de texto; no se documentan capacidades de tool calling generativo, razonamiento multi-paso autónomo ni visión o audio.

## Casos de uso

- Enrutamiento de agentes en producción: el motor recibe una petición y una lista de rutas candidatas y devuelve la ruta elegida con su confianza, lo que permite despachar a subsistemas especializados sin coste de un LLM generativo.
- Selección de herramientas en un agente: dado un conjunto de herramientas disponibles y una intención, el modelo elige la herramienta adecuada, lo que encaja en arquitecturas de tool routing donde la latencia importa.
- Clasificación de intención en atención al cliente: clasificar tickets o mensajes entrantes en categorías como autoservicio de autenticación, facturación o revisión de seguridad, tal y como muestra el ejemplo de la model card.
- Guardarraíles previos a la ejecución: filtrar o redirigir acciones antes de que se ejecuten en un pipeline, aprovechando que el modelo no genera texto libre y solo emite decisiones acotadas.
- Despliegue en el borde: al ocupar aproximadamente 0,4 MB en FP32, es candidato para ejecutarse en dispositivos con recursos muy limitados, incluidos entornos WASM e IoT.
- Selección de acciones en automatización de navegador: elegir la siguiente acción entre un conjunto predefinido en flujos de navegación automatizada.
- Prototipado rápido de lógica de decisión: sustituir reglas heurísticas por un modelo entrenable de tamaño mínimo en sistemas donde no cabe un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye cifras de latencia y precisión (p99 inferior a 15 ms, ECE inferior a 0,009, 99,4 % en aritmética) pero las marca explícitamente como no verificadas y pide no citarlas desde la propia tarjeta. El autor recomienda medir el rendimiento sobre la carga de trabajo propia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 MB en FP32 solo para los pesos; el consumo total depende del runtime y de los buffers.
- GPU recomendadas: no requiere GPU; por su tamaño puede ejecutarse en CPU, entornos WASM y dispositivos de borde.
- Cabe en cualquier GPU de consumo, incluida la gama más baja, e incluso en microcontroladores con memoria suficiente.
- Opciones de despliegue: la librería propia `hastejev` (instalable desde el repositorio de GitHub) con soporte de cuantización `int4`; los pesos también están en formato transformers con safetensors.
- Latencia y throughput: no disponibles de forma verificada; el autor no aporta mediciones fiables.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de motor de decisión System-1 no generativo con este perfil de tamaño y licencia. Las alternativas habituales serían clasificadores lineales o reglas heurísticas, pero no se dispone de datos comparativos publicados.

## Limitaciones y advertencias

- Estado de entrenamiento incierto: los pesos pueden ser prototipos ligeramente entrenados o sin entrenar según la exportación; la precisión de comportamiento es desconocida hasta evaluarla con datos etiquetados.
- Las cifras de latencia y precisión de la model card están marcadas como no verificadas y no deben citarse como procedentes de la tarjeta.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible; no debe asumirse una ventana amplia.
- No es un modelo de chat ni generativo: no sirve para generación de texto, razonamiento abierto ni conversación.
- Riesgo de alucinación: al emitir decisiones acotadas el riesgo es distinto al de un LLM, pero sin evaluación no puede descartarse un comportamiento errático en la elección de opciones.
- Revisions antiguas de `model_int8` y `model_int4` pueden estar mal etiquetadas como FP32; conviene reexportar o volver a descargar tras el commit indicado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Popularidad mínima (11 descargas, 0 likes) y ausencia de benchmarks independientes: no hay validación externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/noffy/hastejev-100k
- Repositorio GitHub de la librería: https://github.com/racstan/hastejev
- Instalación: `pip install git+https://github.com/racstan/hastejev.git`
