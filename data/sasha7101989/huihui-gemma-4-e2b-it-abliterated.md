# Sasha7101989/Huihui-gemma-4-E2B-it-abliterated

## Resumen

Huihui-gemma-4-E2B-it-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal google/gemma-4-E2B-it, publicada en el Hub bajo el identificador Sasha7101989/Huihui-gemma-4-E2B-it-abliterated. La model card indica que el trabajo original corresponde a huihui-ai, y que la modificacion se ha realizado mediante tecnicas de abliteration, un procedimiento que identifica y neutraliza las direcciones de activacion asociadas a las respuestas de rechazo en los pesos del modelo.

El modelo conserva la naturaleza multimodal del original (pipeline any-to-any, con soporte image-text-to-text) y un total de 5.123.178.051 parametros segun los metadatos del Hub. El repositorio ocupa 10,3 GB y se distribuye en formato safetensors para la libreria transformers. La relevancia actual radica en que ofrece una alternativa sin filtros de seguridad para investigacion sobre comportamiento de modelos, evaluacion de sesgos y estudios de robustez, aunque con advertencias explicitas del autor sobre su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base gemma4, multimodal any-to-any) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version Ollama e2b) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it mas alla de su identificacion como gemma4 y su pipeline any-to-any (entrada y salida multimodal, con image-text-to-text). Los metadatos indican 5.123.178.051 parametros totales, lo que sugiere un modelo de escala media con componentes multimodales. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta variante es la abliteration: segun la model card, se ha aplicado un procedimiento "crudo, prueba de concepto" para eliminar los rechazos sin usar TransformerLens, siguiendo el enfoque del repositorio remove-refusals-with-transformers. La model card indica que tanto el modo thinking como el modo no-thinking han sido completamente abliterated, pero que las primeras 10 capas no se han modificado, lo que puede provocar algunos rechazos residuales. El autor senala que, si fuera necesario, podrian abliterarse todas las capas.

## Capacidades

- Generacion multimodal any-to-any: el pipeline declarado es any-to-any, con soporte image-text-to-text segun los tags.
- Modo thinking y modo no-thinking: la model card menciona que ambos modos existen y han sido objeto de la abliteration.
- Reduccion de rechazos: el objetivo de la modificacion es disminuir las negativas del modelo ante peticiones que el modelo base rechazaria.
- Capacidades de texto y razonamiento heredadas del modelo base gemma-4-E2B-it, aunque no se detallan en la informacion proporcionada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no aparece en los metadatos.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando directamente con google/gemma-4-E2B-it en entornos controlados de laboratorio.
- Evaluacion de sesgos y robustez: al eliminar los filtros de rechazo, se pueden generar respuestas que en el modelo base estarian bloqueadas, lo que facilita analizar sesgos latentes y comportamientos no deseados antes de disenar mitigaciones.
- Red teaming y pruebas adversariales: util para equipos de seguridad que necesitan un modelo que no se niegue a generar contenido de prueba para validar clasificadores, filtros y sistemas de moderacion propios.
- Generacion de datos sinteticos para entrenamiento de clasificadores de toxicidad: el modelo puede producir ejemplos dificiles que sirvan como casos negativos en datasets de moderacion, siempre en un entorno aislado y con revision humana.
- Experimentos academicos de interpretabilidad: el procedimiento de abliteration por capas (con las primeras 10 sin modificar) permite estudiar que capas concentran los comportamientos de rechazo y como se distribuyen en la red.
- Pruebas de pipelines multimodales en local: con 5.123 millones de parametros y una version Ollama (huihui_ai/gemma-4-abliterated:e2b), puede desplegarse en estaciones de trabajo para prototipar flujos image-text-to-text sin depender de APIs externas.
- Demostraciones controladas de jailbreak: en entornos de formacion de equipos de seguridad, sirve para ilustrar como funcionan los mecanismos de rechazo y que ocurre cuando se neutralizan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 5.123 millones de parametros en safetensors (fp16/bf16), se necesitarian aproximadamente 10-11 GB solo para los pesos, mas overhead de activaciones; el repo ocupa 10,3 GB, coherente con pesos en precision de 16 bits.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A10G) seria el minimo razonable para inferencia en precision nativa, y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion; no se confirma en la informacion disponible.
- Opciones de despliegue: Ollama (el autor publica huihui_ai/gemma-4-abliterated:e2b y recomienda la ultima version de Ollama), transformers (libreria declarada), y endpoints compatibles segun el tag endpoints_compatible. vLLM, llama.cpp o TGI no se mencionan explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Sasha7101989/Huihui-gemma-4-E2B-it-abliterated | 5.123.178.051 | no disponible | Si (any-to-any) | apache-2.0 | Variante abliterated, sin filtros de rechazo |
| google/gemma-4-E2B-it | no disponible | no disponible | Si (any-to-any) | licencia Gemma 4 | Modelo base original, con filtros de seguridad |
| huihui-ai/Huihui-gemma-4-E2B-it-abliterated | no disponible | no disponible | Si | no disponible | Version original de huihui-ai referenciada en la model card |

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado; el autor recomienda revision rigurosa de las salidas.
- No apto para todas las audiencias: los outputs pueden ser inapropiados para entornos publicos, usuarios menores de edad o aplicaciones con requisitos altos de seguridad.
- Rechazos residuales: las primeras 10 capas no se han abliterated, por lo que pueden persistir negativas ante ciertas peticiones.
- Responsabilidad legal y etica: el usuario debe asegurar el cumplimiento de leyes locales y estandares eticos; el autor declina responsabilidad por las consecuencias de su uso.
- Uso recomendado solo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: a diferencia del modelo estandar, no ha pasado optimizacion de seguridad.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos en la informacion disponible; al tratarse de una modificacion de pesos, los sesgos del modelo base pueden persistir o amplificarse.
- Licencia: aunque el campo declara apache-2.0, la model card enlaza a la licencia de Gemma 4, lo que puede introducir condiciones adicionales de uso; conviene revisar ambos textos antes de un uso comercial.
- Idiomas y contexto: no disponibles en los metadatos, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion ni reportes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasha7101989/Huihui-gemma-4-E2B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:e2b
- Repositorio de Ollama: https://github.com/ollama/ollama/releases/
- Ko-fi del autor original: https://ko-fi.com/huihuiai
