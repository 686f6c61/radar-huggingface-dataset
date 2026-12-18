# SZLHOLDINGS/salad-ring-v1

## Resumen

salad-ring-v1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado a generación de texto en inglés. El repositorio se presenta como un artefacto histórico del "estate" interno de SZL Holdings, ya superado por una línea posterior según la propia model card, y no cuenta con descargas ni valoraciones públicas en el momento de la consulta.

El adaptador se distribuye en formato safetensors dentro de la carpeta `final/` del repositorio, con un tamaño total de 1,2 GB. La model card documenta una verificación operativa ejecutada en CPU el 8 de diciembre de 2026, cargando el adaptador junto con el tokenizador y generando texto con el modelo base en precisión bfloat16.

Su relevancia es limitada fuera del ecosistema interno del autor: no se publican datos de entrenamiento, benchmarks ni detalles de la arquitectura del adaptador más allá de su naturaleza PEFT sobre Qwen3-1.7B. Se incluye aquí como ficha técnica de referencia para evaluar su idoneidad en pipelines de generación de texto con un modelo base pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Qwen/Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador se distribuye en 41 ficheros de pesos; el modelo base Qwen3-1.7B tiene 1,7 mil millones de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B, no especificada en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, carpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se carga sobre el modelo base Qwen/Qwen3-1.7B mediante la librería `peft`. La model card no detalla la configuración del adaptador (rango LoRA, módulos objetivo, hiperparámetros de entrenamiento) ni el conjunto de datos utilizado, el número de tokens de entrenamiento o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica del adaptador.

La única evidencia operativa publicada es una ejecución de carga y generación en CPU con fecha 8 de diciembre de 2026, cuyo recibo muestra una salida de ejemplo con etiquetas think vacías seguidas del texto "Per szl-h". El repositorio contiene 115 ficheros y 41 ficheros de pesos según la auditoría interna del autor (lap105, 6 de diciembre de 2026), y se indica que se realizó un escaneo de secretos sobre todos los ficheros de texto y el historial de git sin hallazgos.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen3-1.7B.
- Hereda las capacidades del modelo base Qwen3-1.7B (razonamiento, código, matemáticas, multilingüismo), aunque la card no las documenta ni las verifica para este adaptador.
- La salida de ejemplo incluye etiquetas think vacías, lo que sugiere compatibilidad con el modo de razonamiento del modelo base, sin que se detalle su funcionamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales.
- Idiomas soportados declarados: únicamente inglés.

## Casos de uso

- Evaluación interna de adaptadores PEFT: el repositorio sirve como referencia para reproducir la carga de un adaptador LoRA sobre Qwen3-1.7B con `PeftModel.from_pretrained` y el subfolder `final/`, útil en pipelines de auditoría de modelos del propio estate.
- Generación de texto en CPU para pruebas de integración: la verificación publicada se ejecutó en CPU con bfloat16, por lo que el adaptador puede emplearse en entornos sin GPU para validar el flujo de carga y generación.
- Prototipado de asistentes en inglés sobre un modelo de 1,7 mil millones de parámetros: al ser un adaptador ligero sobre un modelo pequeño, encaja en experimentos de bajo coste donde no se requiere alta calidad.
- Canary o marcador de linaje: la card lo describe como artefacto histórico de linaje interno, por lo que su uso principal documentado es la trazabilidad dentro del estate SZL Holdings.
- Base para comparativas de adaptadores: permite contrastar el comportamiento de distintos adaptadores sobre el mismo modelo base Qwen3-1.7B en tareas de generación de texto.
- Reproducción de auditorías de seguridad: el escaneo de secretos y la auditoría de ficheros documentados facilitan tareas de verificación de procedencia en repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB solo para pesos, más memoria para el adaptador y la caché KV. La verificación publicada se ejecutó en CPU.
- GPU recomendadas: no especificadas en la card. Por el tamaño del modelo base, cabe en GPUs consumer con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, aunque la card no lo confirma.
- Opciones de despliegue: carga mediante `transformers` + `peft` según el quickstart de la card. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-v1 (adaptador sobre Qwen3-1.7B) | No disponible (base 1,7B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | No disponible en esta ficha | Benchmarks públicos del autor del modelo base | Apache 2.0 | Hugging Face, ampliamente descargado |
| Otros adaptadores PEFT sobre Qwen3-1.7B | Variable | Heredado del base | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores genéricos de la misma familia, ya que no se dispone de datos de rendimiento del adaptador ni de alternativas directamente equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente que el artefacto está superado ("superseded") por una línea posterior del autor, por lo que no se recomienda para uso nuevo.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos y riesgos de alucinación.
- El único idioma declarado es inglés; no hay evidencia de soporte multilingüe verificado para este adaptador.
- La salida de ejemplo muestra etiquetas think vacías, lo que puede indicar que el adaptador no activa correctamente el modo de razonamiento del modelo base.
- Cero descargas y cero valoraciones públicas: no hay evidencia de uso externo ni validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador se presenta como artefacto interno de un estate con gobernanza propia; conviene revisar los términos del modelo base Qwen3-1.7B antes de producción.
- El tamaño del repositorio (1,2 GB) es superior al esperado para un adaptador LoRA típico sobre un modelo de 1,7B, lo que sugiere que puede contener ficheros adicionales no documentados; se recomienda auditar el contenido antes de su uso.
- No se especifica la configuración del adaptador (rango, módulos objetivo), lo que dificulta reproducir el entrenamiento o combinarlo con otros adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
