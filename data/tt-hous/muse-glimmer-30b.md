# tt-hous/muse-glimmer-30b

## Resumen

`tt-hous/muse-glimmer-30b` es un paquete de despliegue publicado por el usuario `tt-hous` que sirve el decodificador de texto del modelo `meta-models/Muse-Glimmer-30B` (revisión `f84ecc3a`) sobre hardware Tenstorrent, concretamente sobre una malla `p300x2` (dos placas P300, cuatro chips Blackhole). No es un modelo entrenado desde cero: es un contenedor y catálogo de pesos con plugin de vLLM, empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1), pensado para ejecutar inferencia en aceleradores Tenstorrent en lugar de GPU convencionales.

El modelo subyacente es un transformer denso de aproximadamente 29,6 mil millones de parámetros, que incluye un codificador de visión en el checkpoint original, aunque este paquete sirve únicamente la parte de texto. El caso de uso declarado es la programación agéntica con contextos largos, tool calling y salida de razonamiento separada, con una ventana de 131.072 tokens y admisión de hasta 32 secuencias concurrentes según el perfil, aunque las mediciones publicadas son de una sola petición a la vez.

Su relevancia radica en que demuestra la portabilidad de un modelo de ~30B a hardware no-GPU con una API compatible con OpenAI, incluyendo parser de tool calling, parser de razonamiento y caché de prefijos. La licencia es Apache 2.0, lo que facilita el uso comercial, pero el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye datos de entrenamiento ni evaluación propios del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card del paquete; detalles internos no disponibles) |
| Parametros totales | ~29,6B (incluyendo el codificador de visión del checkpoint original) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de `meta-models/Muse-Glimmer-30B` descargados en caché de Hugging Face; el paquete incluye imagen Docker y manifiesto de `tt-model-manager` (tamaño de repo: 9,6 GB) |

## Arquitectura y entrenamiento

La información disponible describe el modelo base como un transformer denso de unos 29,6B parámetros, con codificador de visión incluido en el checkpoint, pero este paquete sirve solo el decodificador de texto como endpoint de vLLM. No se proporcionan detalles sobre el número de capas, dimensión de atención, mecanismo de atención (MHA/GQA/MLA), función de activación ni normalización.

Tampoco hay información sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas del modelo base. La model card remite explícitamente a la card original de `meta-models/Muse-Glimmer-30B` para los detalles de entrenamiento y evaluación, que no están incluidos en la información proporcionada.

Lo que sí documenta el paquete es la capa de servicio: plugin de vLLM para Tenstorrent, parser de tool calling `muse_glimmer`, parser de razonamiento `muse_glimmer` que separa el texto de pensamiento en el campo `reasoning`, caché de prefijos activada por defecto y plantilla de chat con `Reasoning strength: high` como valor por defecto. La configuración de muestreo recomendada es temperatura 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generación de texto con razonamiento separado: el texto de pensamiento se devuelve en el campo `reasoning` y la respuesta final en `content`.
- Tool calling / function calling: al pasar `tools` en la petición, el modelo devuelve `tool_calls` con `finish_reason: tool_calls`.
- Programación agéntica con contextos largos: caso de uso declarado principal, con ventana de 131.072 tokens.
- Razonamiento configurable: `Reasoning strength: high` por defecto; se puede reducir con `Reasoning strength: low` en el system prompt o con `chat_template_kwargs: {"reasoning_strength": "low"}`.
- API compatible con OpenAI: chat completions, completions y `/v1/models` en el puerto 20000 (o el siguiente libre).
- Caché de prefijos activada por defecto para acelerar peticiones con prefijos repetidos.
- Capacidades multilingües: no disponible.
- Visión: no servida en este paquete (el codificador de visión del checkpoint no se expone).
- Audio: no disponible.

## Casos de uso

- Asistente de programación agéntica en IDE: el modelo puede mantener sesiones largas de edición de código con historial de hasta 131.072 tokens, invocar herramientas (lectura de ficheros, ejecución de tests, búsqueda en repositorio) mediante tool calling y separar el razonamiento intermedio de la respuesta final, lo que facilita mostrar solo la acción al usuario.
- Automatización de tareas de refactorización multi-fichero: con contextos de decenas de miles de tokens, el modelo puede recibir varios ficheros relevantes a la vez y emitir llamadas a herramientas para aplicar cambios, ejecutar linters y verificar resultados en varios pasos.
- Agente de soporte técnico con acceso a herramientas: integrado en un backend que expone APIs de consulta de estado, tickets y documentación, el modelo decide cuándo llamar a cada herramienta y devuelve respuestas finales tras el razonamiento interno.
- Evaluación de modelos y pipelines de CI: el servidor compatible con OpenAI permite ejecutar suites de evaluación como lm-eval o `vllm bench serve` contra el endpoint para medir calidad y latencia en hardware Tenstorrent antes de desplegar.
- Procesamiento de documentos largos con preguntas y respuestas: la ventana de 131.072 tokens permite introducir contratos, informes o expedientes completos y hacer preguntas concretas, con la caché de prefijos reduciendo el coste de TTFT cuando el mismo documento se consulta repetidamente.
- Generación de código con razonamiento controlado: en entornos donde el presupuesto de tokens es limitado, se puede activar `Reasoning strength: low` para obtener respuestas más cortas y directas, útil en autocompletado o en pipelines de generación masiva.
- Prototipado de agentes sobre hardware Tenstorrent: equipos que quieran validar flujos agénticos sin GPU pueden usar `tt serve tt-hous/muse-glimmer-30b` para levantar un endpoint local con tool calling y razonamiento separado.

## Benchmarks y rendimiento

Evaluaciones de calidad publicadas por el paquete (contexto de 131.072 tokens, muestreo temperatura 1.0, top_p 0.95, top_k 64, ejecutadas con el flujo de evaluación de tt-inference-server):

| Evaluación | Este paquete | Referencia | Prompts | Notas |
|---|---:|---:|---:|---|
| GPQA Diamond, CoT zero-shot, exact match (extracción flexible) | 77,27 | 83,5 | 198 | Referencia: fila "GPQA Diamond (AA)" de la card original, columna de razonamiento alto, con harness distinto; 30 de 198 respuestas sin respuesta extraíble o sin detenerse |
| IFEval, prompt-level strict | 88,72 | — | 541 | La card original reporta IFBench, un benchmark distinto |

Rendimiento de inferencia en `p300x2` (dos placas P300, cuatro chips Blackhole), una petición a la vez, 512 tokens de salida, longitud de entrada barrida hasta el contexto completo:

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| default | 128 | 512 | 1 | 1 | 70 | 1.842 | 42,4 | 12,10 |
| default | 1.024 | 512 | 1 | 1 | 145 | 7.082 | 40,0 | 12,90 |
| default | 4.096 | 512 | 1 | 1 | 454 | 9.012 | 37,5 | 14,10 |
| default | 8.192 | 512 | 1 | 1 | 913 | 8.975 | 35,9 | 15,10 |
| default | 16.384 | 512 | 1 | 1 | 2.080 | 7.877 | 33,0 | 17,50 |
| default | 32.768 | 512 | 1 | 1 | 4.480 | 7.314 | 28,3 | 22,50 |
| default | 65.536 | 512 | 1 | 1 | 10.170 | 6.444 | 22,2 | 33,20 |
| default | 130.560 | 512 | 1 | 1 | 25.120 | 5.197 | 15,4 | 58,20 |

Caché de prefijos (`vllm bench serve --dataset-name prefix_repetition`, ocho prefijos de 4.096 tokens reutilizados ocho veces cada uno, una petición a la vez):

| Caché de prefijos | TTFT mediana (ms) | TTFT p99 (ms) |
|---|---:|---:|
| Activada (por defecto) | 98 | 952 |
| Desactivada | 496 | 526 |

La concurrencia superior a 1 no fue medida.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent `p300x2` (malla `P300x2`, dos placas P300, cuatro chips Blackhole). Probado únicamente en esta configuración.
- VRAM estimada: no disponible (no es un despliegue sobre GPU con memoria unificada convencional; el paquete está empaquetado para aceleradores Tenstorrent).
- GPU recomendadas: no aplica para este paquete; para el modelo base en GPU no hay datos en la información proporcionada.
- Despliegue: `tt serve tt-hous/muse-glimmer-30b` mediante Tenstorrent CLI (`uv tool install tenstorrent`), o `tt-model serve tt-hous/muse-glimmer-30b` sin tt-cli. Requiere Docker. El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando aparece `Application startup complete`.
- Endpoint: API compatible con OpenAI en `http://127.0.0.1:20000/v1` (o el siguiente puerto libre). El campo `model` debe ser `meta-models/Muse-Glimmer-30B` (el ID de los pesos, no el nombre del paquete).
- Latencia y throughput: ver tablas de la sección anterior. TTFT de 70 ms con 128 tokens de entrada hasta 25.120 ms con 130.560 tokens; decode entre 42,4 y 15,4 tok/s por usuario según longitud de entrada; E2EL de 12,10 s a 58,20 s para 512 tokens de salida.
- Concurrencia: el perfil admite hasta 32 secuencias concurrentes, pero no se midió rendimiento con concurrencia superior a 1. Para contextos largos se recomienda servir una petición a la vez, ya que la admisión está limitada por la caché KV.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos de la misma categoría en la información proporcionada. La única referencia cuantitativa es la comparación interna del propio paquete frente a la card original de `meta-models/Muse-Glimmer-30B` en GPQA Diamond (77,27 frente a 83,5, con harness distinto). No hay datos de parámetros, contexto, licencia ni disponibilidad de alternativas comparables.

## Limitaciones y advertencias

- Solo entrada de texto: el codificador de visión del checkpoint no se sirve.
- Probado únicamente en dos placas P300 (`p300x2`); no hay validación en otras configuraciones de hardware.
- Rendimiento medido solo con una petición a la vez; las 32 secuencias concurrentes del perfil no están evaluadas.
- No apto para servicio concurrente con contextos largos: la admisión está limitada por la caché KV, por lo que se recomienda una petición a la vez en contexto largo.
- Si un presupuesto `max_tokens` se agota dentro del razonamiento, la respuesta devuelve el razonamiento en `reasoning` y una cadena vacía en `content`.
- Con `tools` y `tool_choice: "none"` no se devuelven llamadas a herramientas, pero si el modelo escribe una igualmente, en respuestas no streaming el marcado aparece en `content`.
- El razonamiento puede extenderse sin llegar a una respuesta: en la tarea `aime25` de lm-eval, 18 de 30 respuestas no tuvieron respuesta extraíble y una alcanzó 294.912 caracteres.
- La caché de prefijos empeora el TTFT p99 en prefijos fríos (952 ms frente a 526 ms sin caché).
- En GPQA Diamond, 30 de 198 respuestas no tuvieron respuesta extraíble o no se detuvieron.
- El razonamiento por defecto es `high`, por lo que una pregunta factual corta requiere entre 500 y 700 tokens de finalización; conviene bajar `reasoning_strength` si el presupuesto es limitado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque las métricas de GPQA e IFEval sugieren que una fracción no trivial de respuestas no termina o no produce respuesta extraíble.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; revisar las condiciones del modelo base `meta-models/Muse-Glimmer-30B` por si impone requisitos adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El paquete no contiene los pesos en la imagen Docker: se descargan de Hugging Face en el primer arranque, lo que requiere acceso a red y espacio en la caché local.

## Enlaces

- Repositorio del paquete: https://huggingface.co/tt-hous/muse-glimmer-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revisión de pesos: `f84ecc3a0ea984a4c04542a84269e3d065350a6e`
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
