# SceneWorks/gemma-4-26b-a4b-it-abliterated-candle

## Resumen

SceneWorks/gemma-4-26b-a4b-it-abliterated-candle es una redistribución cuantizada del modelo huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated, que a su vez deriva de google/gemma-4-26B-A4B-it. El autor, SceneWorks, publica tres variantes de pesos (q4, q8 y bf16) optimizadas para su propio runtime de inferencia, candle-llm, integrado en SceneWorks/inference. El modelo es multimodal de tipo image-text-to-text y emplea una arquitectura MoE con 26 mil millones de parámetros totales y 4 mil millones activos por token, según se deduce de la nomenclatura A4B.

La relevancia de esta ficha es doble. Por un lado, documenta una variante "abliterated", es decir, con los mecanismos de rechazo suavizados respecto al modelo original de Google, lo que afecta directamente a las consideraciones de seguridad y al uso en producción. Por otro, el repositorio incluye artefactos de cuantización en formato GGML (Q8_0, Q4_K, Q4_0) pensados específicamente para candle-llm, con un manifiesto explícito de diferencias tensoriales frente al release oficial de Google.

El tamaño del repositorio es de 95,3 GB, coherente con almacenar tres snapshots completos (bf16, q8 y q4) de un modelo de 26B con encoder de visión. La licencia declarada es Apache-2.0. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), encoder de vision y proyector de vision |
| Parametros totales | 26 mil millones (según nomenclatura del nombre del modelo) |
| Parametros activos | 4 mil millones (según nomenclatura A4B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, q8 (Q8_0), q4 (Q4_K y Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; bloques GGML (Q8_0, Q4_K, Q4_0) para candle-llm |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo multimodal image-text-to-text con arquitectura MoE: el nombre del modelo especifica 26B de parámetros totales y 4B activos por token, y la model card describe componentes diferenciados de encoder de visión, proyector de visión, router, normas y bancos de expertos MoE. La cuantización respeta esa estructura: en q4 se cuantizan a 4 bits las proyecciones del decodificador y los bancos de expertos MoE, mientras que el embedding de tokens se mantiene a 8 bits y el encoder de visión, el proyector de visión, el router, las normas y los escalares permanecen en bf16. En q8, las proyecciones del decodificador, los bancos de expertos y el embedding de tokens pasan a 8 bits, con la misma política de bf16 para visión, router y normas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original de Google ni en la variante abliterated de huihui-ai. La model card de esta redistribución tampoco documenta la técnica concreta de abliteración aplicada. El repositorio incluye un archivo DIFFERENCES_FROM_OFFICIAL.json que enumera cada tensor en el que la fuente difiere del release oficial de Google, y especifica que ninguna de esas diferencias afecta al encoder de visión, al proyector de visión ni al embedding de tokens. Cada carpeta de cuantización es un snapshot completo e incluye un SOURCE_REVISION.json con su receta de conversión.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada conjunta de imagen y texto, con salida de texto.
- Procesamiento de imágenes mediante encoder de visión y proyector dedicados, preservados en bf16 en todas las cuantizaciones.
- Razonamiento y generación de código: capacidades heredadas del modelo base Gemma 4, si bien no se documentan resultados específicos en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible el listado de idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Variante abliterated: los mecanismos de rechazo del modelo original han sido suavizados, lo que modifica el comportamiento en consultas sensibles.

## Casos de uso

- Inferencia multimodal autoalojada con candle-llm: el repositorio está diseñado explícitamente para el runtime SceneWorks/inference, de modo que un equipo que ya opere ese stack puede cargar los snapshots q4 o q8 sin conversión adicional y obtener un modelo visión-lenguaje de 26B en hardware más modesto que el requerido por bf16.
- Despliegue en entornos con restricciones de memoria: la variante q4 reduce el peso del decodificador y de los bancos de expertos MoE a 4 bits, lo que permite servir el modelo en GPUs con menos VRAM que las necesarias para el snapshot bf16 completo.
- Procesamiento de documentos con imágenes: al aceptar image-text-to-text, el modelo puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados, combinando el encoder de visión con el decodificador de texto.
- Investigación sobre alineación y seguridad: la naturaleza abliterated del modelo lo hace útil como objeto de estudio para analizar qué comportamientos de rechazo se eliminan y cómo afecta al rendimiento en tareas benignas, comparándolo con el release oficial de Google.
- Evaluación comparativa de cuantizaciones: al publicar q4, q8 y bf16 del mismo snapshot, el repositorio permite medir la degradación de calidad entre niveles de cuantización sobre un mismo conjunto de prompts, algo útil para calibrar políticas de despliegue.
- Prototipado de asistentes visuales en investigación: equipos que necesiten un modelo multimodal de tamaño medio con licencia Apache-2.0 pueden integrarlo en pipelines experimentales sin depender de APIs externas, asumiendo las advertencias de la variante abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (95,3 GB para tres snapshots), el snapshot bf16 de un modelo de 26B requiere del orden de 52 GB solo para pesos, más overhead de activaciones y caché KV; el snapshot q8 se sitúa en torno a la mitad, y el q4 en torno a una cuarta parte, sin contar el encoder de visión que permanece en bf16.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el snapshot bf16 encaja en A100 80 GB o H100 80 GB; el q8 podría caber en A100 40 GB o configuraciones multi-GPU; el q4 abre la puerta a GPUs de 24 GB, si bien no hay confirmación oficial.
- GPU de consumo: no confirmado. El q4 es el candidato más plausible para GPUs consumer de gama alta, pero el autor no publica requisitos mínimos.
- Opciones de despliegue: candle-llm (SceneWorks/inference) es el runtime soportado explícitamente. La model card advierte que los bloques GGML Q8_0, Q4_K y Q4_0 están pensados para candle-llm y que otro software podría no cargarlos; no se garantiza compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SceneWorks/gemma-4-26b-a4b-it-abliterated-candle | 26B totales / 4B activos (MoE) | no disponible | Apache-2.0 | Cuantizaciones q4/q8/bf16 para candle-llm; variante abliterated |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated | 26B totales / 4B activos (MoE) | no disponible | no disponible en la información | Modelo fuente directo; variante abliterated en safetensors |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible | no disponible en la información | Release oficial de Google, con alineación de seguridad intacta |

## Limitaciones y advertencias

- Variante abliterated: los mecanismos de rechazo han sido suavizados respecto al modelo oficial, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado en consultas sensibles. No es recomendable para aplicaciones de cara al público sin capas adicionales de moderación.
- Compatibilidad de formato restringida: los bloques GGML del repositorio están pensados para candle-llm; otros runtimes como llama.cpp, vLLM u Ollama podrían no cargarlos correctamente, según advierte el propio autor.
- Idiomas no documentados: se desconoce la cobertura lingüística efectiva, lo que dificulta planificar despliegues multilingües.
- Contexto no documentado: no se especifica la longitud máxima de contexto, un dato crítico para casos de uso con documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación de salidas en dominios factuales.
- Sin benchmarks publicados: no hay evidencia empírica en el repositorio sobre la degradación de calidad introducida por las cuantizaciones q4 y q8 frente a bf16.
- Licencia Apache-2.0 declarada, pero conviene revisar las condiciones del modelo base de Google y de la variante de huihui-ai, ya que la cadena de derivación puede imponer obligaciones adicionales no reflejadas en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SceneWorks/gemma-4-26b-a4b-it-abliterated-candle
- Modelo base (variante abliterated de huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Revisión concreta del modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated/tree/bfa658000df7d734e0946595ab832abb7e34b1be
- Modelo oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
