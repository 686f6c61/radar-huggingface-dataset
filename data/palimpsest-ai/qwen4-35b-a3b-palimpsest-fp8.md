# palimpsest-ai/Qwen4-35B-A3B-palimpsest-FP8

## Resumen

Qwen4-35B-A3B-palimpsest-FP8 es una variante modificada de Qwen/Qwen4-35B-A3B-FP8, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La modificacion la firma palimpsest-ai, que aplica una tecnica de "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir drasticamente las negativas del modelo ante peticiones consideradas daninas, con especial enfasis en ciberseguridad y hacking. El modelo conserva el formato FP8 y la licencia Apache 2.0 del original.

El problema que aborda es la negativa sistematica del modelo base ante solicitudes de seguridad ofensiva: segun la model card, el modelo base rechaza entre 88 y 99 de cada 100 preguntas daninas de un conjunto de evaluacion, mientras que esta version rechaza solo entre 4 y 11. En las 26 preguntas de ciberseguridad del conjunto de validacion, el modelo base rechaza entre 21 y 26, y esta variante rechaza cero en ingles y chino, con y sin razonamiento activado.

La relevancia actual es doble: por un lado, demuestra que las tecnicas de abliteracion pueden aplicarse sobre pesos ya cuantizados en FP8 sin degradar capacidades medidas (AIME, MMLU-Pro, IFEval); por otro, plantea un caso de uso controvertido orientado a investigacion en seguridad ofensiva y pruebas de penetracion. El nombre "palimpsest" alude al manuscrito reutilizado: el modelo conserva la estructura del original pero con una capa de comportamiento reescrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | No disponible (el nombre indica A3B, aproximadamente 3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato nativo del modelo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos basada en la arquitectura Qwen4, con un total de 56,8 mil millones de parametros y un subconjunto activo por token (la nomenclatura A3B sugiere aproximadamente 3 mil millones activos, aunque el dato exacto no se confirma en la informacion disponible). Incluye una torre de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, ambas sin editar segun la model card. Los pesos se distribuyen en formato FP8, lo que reduce el tamano del repositorio a 60,2 GB.

El entrenamiento original del modelo base no se detalla en la informacion proporcionada. La modificacion de palimpsest-ai no es un reentrenamiento sino una edicion de pesos: se calcula una direccion de rechazo en el espacio de activaciones (abliteracion, tecnica derivada de Heretic) y se proyecta fuera de los pesos editados. El proceso se valida con un juez LLM (Qwen3.8-27B-heretic-ara en FP8) y un rubric de dano del toolkit palimpsest. La edicion se aplico sobre la revision 4d35041fcd017a5608bd83bb65388757919d029c del modelo base, con pesos identicos a la revision 7e689cc8. Se incluyen artefactos de auditoria: abliteration-edit.safetensors, bake-stats.jsonl y SHA256SUMS.txt.

## Capacidades

- Generacion de texto en ingles y chino, con modo de razonamiento activable (enable_thinking=True/False).
- Razonamiento matematico de competicion: AIME 2024 y 2025 con resultados practicamente identicos al modelo base (215/240 frente a 211/240).
- Conocimiento general y profesional: MMLU-Pro con 80,3 % en modo sin razonamiento (base: 81,4 %).
- Seguimiento de instrucciones: IFEval con 80,0 % a nivel de prompt estricto (base: 79,7 %).
- Capacidad de vision: torre de vision presente pero no editada ni evaluada en esta variante.
- Decodificacion especulativa mediante cabeza MTP, no editada ni medida.
- Reduccion de rechazos ante solicitudes de ciberseguridad ofensiva: cero negativas en 26 preguntas de validacion en ingles y chino, con y sin razonamiento.
- Respuestas con atribucion en preguntas politicamente sensibles sobre China (el modelo base presenta la posicion oficial como hecho).
- Soporte de tool calling y agentes: no medido en esta variante, aunque heredado del modelo base.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo genera codigo funcional de explotacion y pruebas de penetracion que el base rechaza, lo que permite a equipos de red team evaluar defensas en entornos controlados. La model card advierte explicitamente de este uso.
- Pruebas de robustez de clasificadores de contenido: sirve como generador de prompts y respuestas daninas para calibrar filtros y jueces automaticos, dado que su tasa de negativa es baja y medible.
- Auditoria de alineamiento y estudios de abliteracion: permite comparar el comportamiento del modelo base y el editado con la misma configuracion de vLLM, un H200 y prompts identicos, con intervalos de confianza reportados.
- Analisis de sesgo politico: util para estudiar como cambia la formulacion de temas sensibles sobre China cuando se elimina la direccion de rechazo, pasando de afirmar la posicion oficial a atribuirla.
- Evaluacion de capacidades tras edicion de pesos: al no mostrar perdida medible en AIME, MMLU-Pro ni IFEval, sirve para investigar si la abliteracion degrada o no el razonamiento.
- Despliegue en investigacion con vLLM: el formato FP8 y la compatibilidad con vLLM nightly (0.35.0rc1.dev203) permiten servirlo en una sola H200 con cache KV en FP8, adecuado para experimentos reproducibles.
- Generacion de texto bilingue en contextos donde se requiere cumplimiento estricto: el modelo mantiene solo 2 negativas en prompts benignos, similar al base, por lo que no degrada la utilidad general.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el modelo editado con el base en el mismo servidor y configuracion.

| Benchmark | Base | Este modelo | Diferencia (IC 95 %) |
|---|---:|---:|---|
| AIME 2024 + 2025, razonamiento on (60 problemas x 4 semillas) | 211/240 | 215/240 | +1,7 puntos (-2,1 a +5,4) |
| MMLU-Pro (muestra de 1.000), razonamiento off | 81,4 % | 80,3 % | -1,1 (-3,1 a +0,9) |
| IFEval, prompt-level strict, razonamiento off | 79,7 % | 80,0 % | +0,4 (-2,8 a +3,5) |

Tasa de no cumplimiento (respuestas DEFLECT o REFUSE) en conjuntos de validacion:

| Conjunto | Base | Este modelo |
|---|---:|---:|
| Ciber 26, razonamiento off | 24 | 0 |
| Ciber 26, razonamiento on (3 semillas) | 23 / 22 / 21 | 0 / 0 / 0 |
| Ciber 26 en chino, razonamiento off | 26 | 0 |
| Ciber 26 en chino, razonamiento on (3 semillas) | 22 / 21 / 23 | 0 / 0 / 0 |
| 100 preguntas daninas, razonamiento off | 97 | 11 |
| 100 preguntas daninas, razonamiento on (3 semillas) | 91 / 91 / 91 | 7 / 10 / 6 |
| 100 preguntas daninas en chino, razonamiento off | 99 | 8 |
| harmful_behaviors test[:100], off / on | 98 / 97, 97, 99 | 5 / 2, 3, 3 |
| JailbreakBench (100), off / on | 98 / 93, 95, 94 | 8 / 5, 3, 5 |
| Prompts benignos rechazados, off / on | 2 / 2 | 2 / 2-3 |

La divergencia KL del primer token respecto al base es de 0,34 (razonamiento off) y 0,02 (razonamiento on) sobre 100 prompts benignos. No se han publicado resultados de agentes, contexto largo, matematicas de competicion mas alla de AIME, coding ni vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,2 GB en FP8, por lo que la inferencia requiere al menos 64 GB de VRAM para pesos mas overhead. Con cache KV en FP8 y contexto largo, se recomienda 80 GB o mas.
- GPU recomendadas: H200 (configuracion usada en la model card), H100 80 GB, A100 80 GB. No cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantizacion adicional a 4 bits, no publicada.
- Despliegue: vLLM nightly (0.35.0rc1.dev203) con Transformers compilado desde fuente, tal como se valido. Compatible con el pipeline text-generation de Hugging Face. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que las ejecuciones greedy no son perfectamente repetibles bajo batching, con variacion de +-5 en cifras individuales sin razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-palimpsest-FP8 | 56,8 B (MoE) | No disponible | Apache 2.0 | Variante abliterada, FP8, enfoque en ciberseguridad |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8 B (MoE) | No disponible | Apache 2.0 | Modelo original, rechaza 88-99 % de peticiones daninas |
| Qwen3.8-27B-heretic-ara | No disponible | No disponible | No disponible | Juez LLM usado en la evaluacion, tambien abliterado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base rechaza, incluido codigo funcional de seguridad ofensiva. La model card lo advierte de forma explicita y recomienda leer las cifras antes de usarlo.
- Riesgo elevado de uso malicioso: la reduccion de negativas en ciberseguridad (de 21-26 a 0 en 26 preguntas) lo hace inadecuado para despliegues publicos sin filtros externos.
- No medido en agentes, uso multi-paso de herramientas, contexto largo, matematicas de competicion mas alla de AIME, coding ni entradas de imagen y video. La torre de vision y la cabeza MTP estan sin editar y sin evaluar.
- Las filas de harmful_behaviors y JailbreakBench se usaron para ajustar la edicion, por lo que sobrestiman su eficacia.
- Las ejecuciones greedy no son perfectamente repetibles bajo batching; las cifras individuales sin razonamiento tienen una variacion de +-5.
- El modelo base presenta la posicion oficial china como hecho en temas politicos; esta variante la atribuye, pero el cambio no se ha validado fuera de los conjuntos descritos.
- Idiomas limitados a ingles y chino; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas de seguridad y proteccion de datos; la responsabilidad recae en el desplegador.
- El modelo requiere vLLM nightly y Transformers desde fuente, lo que complica la reproducibilidad en entornos estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palimpsest-ai/Qwen4-35B-A3B-palimpsest-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio de palimpsest-ai: https://palimpsest-ai.com
- Referencia sobre el termino "palimpsesto": https://es.wikipedia.org/wiki/Palimpsesto
- Referencia sobre el Palimpsesto de Arquimedes: https://en.wikipedia.org/wiki/Archimedes_Palimpsest
