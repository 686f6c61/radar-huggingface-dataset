# SleezyBug/Huihui-gemma-4-26B-A4B-it-abliterated

## Resumen

Huihui-gemma-4-26B-A4B-it-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario SleezyBug en Hugging Face. El modelo base es un Gemma 4 de Google con arquitectura Mixture of Experts (MoE): 25.805.936.206 parametros totales y 4B parametros activos por token, segun el identificador "A4B". La modificacion consiste en aplicar tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo original, tanto en modo thinking como en modo no-thinking.

El proceso de abliteration se ha aplicado a todas las capas excepto las cinco primeras, que se dejan intactas y pueden contener informacion de advertencia, aunque el autor afirma que no se produciran rechazos. Los 256 expertos por capa de la arquitectura MoE no han sido objeto de ablacion, lo que es un detalle tecnico relevante para entender el alcance real de la modificacion.

El modelo se distribuye bajo licencia Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) y esta pensado para investigacion y entornos controlados. Su relevancia radica en que permite estudiar el comportamiento de un MoE multimodal de gran tamano sin los filtros de seguridad del modelo original, lo que lo hace util para analisis de sesgos, red teaming y evaluacion de mecanismos de rechazo, pero tambien conlleva riesgos importantes que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, multimodal (any-to-any) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version Ollama para 26b) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B de Google: un transformer con capas de Mixture of Experts que activa aproximadamente 4B parametros por token sobre un total de 25.8B. La pipeline declarada es "any-to-any", lo que indica capacidades multimodales de entrada y salida (texto e imagen). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version concreta es la abliteration: una tecnica que identifica y neutraliza las direcciones en el espacio de activaciones asociadas a los rechazos, sin necesidad de TransformerLens (implementacion "cruda" segun el autor). Se ha aplicado a todas las capas salvo las cinco primeras, y no se ha realizado ablacion sobre los 256 expertos por capa. Esto implica que el comportamiento sin filtros puede no ser uniforme entre expertos ni en las primeras capas, donde persiste informacion de advertencia.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking (ambos abliterated).
- Procesamiento multimodal any-to-any: entrada y salida de imagen y texto.
- Capacidades de codigo y matematicas heredadas del modelo base Gemma 4.
- Soporte de conversacion multi-turno (modelo "-it", instruction-tuned).
- Ausencia de rechazos en la mayoria de capas, salvo posibles advertencias en las cinco primeras.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo original rechazaria, lo que sirve para auditar filtros, medir tasas de rechazo y disenar contramedidas en sistemas de moderacion.
- Investigacion sobre abliteration: comparar el comportamiento del modelo base frente a la version abliterated en las mismas prompts permite estudiar que capas y expertos concentran los mecanismos de rechazo.
- Analisis de sesgos y contenido sensible: en entornos controlados, facilita la generacion de contenido controversial para estudiar sesgos en modelos MoE multimodales.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas delicados sin bloqueos, con revision humana obligatoria.
- Pruebas de pipelines multimodales: al ser any-to-any, sirve para validar integraciones de vision-lenguaje en flujos de investigacion donde se necesita un modelo sin filtros.
- Despliegue local con Ollama: mediante `ollama run huihui_ai/gemma-4-abliterated:26b` para experimentacion en maquina local sin depender de APIs externas.
- Evaluacion de robustez de sistemas de moderacion: usar las salidas del modelo como corpus de casos adversarios para entrenar o validar clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 25.8B parametros totales, en FP16 se requieren aproximadamente 51.6 GB (coincide con el tamano del repo); en cuantizacion de 8 bits, unos 26 GB; en 4 bits, alrededor de 13-15 GB. Estas cifras son estimaciones tecnicas, no datos publicados.
- GPU recomendadas: A100 80GB o H100 para FP16 completo; A100 40GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits; en 8 bits es ajustado en 24 GB.
- Opciones de despliegue: transformers, Ollama (version oficial `huihui_ai/gemma-4-abliterated:26b`), y potencialmente vLLM o TGI si soportan la arquitectura Gemma 4 MoE (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-26B-A4B-it-abliterated | 25.8B | 4B | no disponible | Apache 2.0 | Version sin rechazos, multimodal |
| google/gemma-4-26B-A4B-it | 25.8B | 4B | no disponible | Gemma 4 license | Modelo base con filtros de seguridad |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | variable | Dependen del modelo base y del autor |

La comparacion directa con alternativas de la misma categoria (MoE multimodal de ~26B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: puede generar contenido sensible, controversial o inapropiado; el autor recomienda revision manual.
- No apto para todas las audiencias: no usar en entornos publicos, con menores o en aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad sobre el uso y las consecuencias.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; evitar produccion o aplicaciones comerciales de cara al publico.
- Las cinco primeras capas no estan abliterated y pueden contener informacion de advertencia.
- Los 256 expertos por capa no han sufrido ablacion, por lo que el comportamiento sin filtros puede ser inconsistente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La licencia Apache 2.0 declarada remite a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SleezyBug/Huihui-gemma-4-26B-A4B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de la tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:26b
- Repositorio de Ollama: https://github.com/ollama/ollama/releases/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/huihuiai
