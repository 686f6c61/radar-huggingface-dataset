# sergolsub/copernicus-31B-MLX-8bit

## Resumen

Copernicus-31B-MLX-8bit es una conversión a 8 bits en formato MLX del modelo Poindexter-Labs/Copernicus-31B, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante `mlx_lm`. No se trata de un modelo nuevo ni de un reentrenamiento: es una cuantización del checkpoint original en bf16 que preserva arquitectura, tokenizador y pesos, y que está pensada para aprovechar la memoria unificada de los chips M-series de Apple.

El modelo subyacente, Copernicus-31B, es un transformer de aproximadamente 31.273 millones de parámetros (31,27 B) que incorpora una cabeza de decisión ("decision head") orientada a tareas de clasificación estructurada: preguntas de tipo sí/no (`noul`), elección entre categorías (`choice`) y puntuación ordinal (`score`). Esta conversión mantiene esa funcionalidad mediante scripts auxiliares (`copernicus_mlx.py`, `decision_config.json`, `joint_config.json`) que permiten invocar `model.decide(...)` directamente.

La relevancia de esta ficha radica en que documenta una cuantización verificada con auditoría de KL a nivel de tensor y con métricas de calidad medidas en hardware real (Mac mini M4 Pro de 48 GB), algo poco habitual en conversiones MLX. Su licencia Apache 2.0 y su tamaño contenido en disco (33,77 GB) la hacen apta para prototipado local en equipos Apple de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tag `gemma4`); incluye cabeza de decision para tareas estructuradas |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); existe version 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo original) |
| Formato de pesos | safetensors en layout MLX (13 shards) + scripts Python de carga |

## Arquitectura y entrenamiento

El modelo base Copernicus-31B es un transformer denso de 31,27 B de parámetros. El tag `gemma4` en Hugging Face sugiere que deriva de la familia Gemma 4 de Google, aunque la model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención). La inspección de la auditoría KL revela que la capa más profunda indexada es `language_model.layers.49.mlp.up_proj.weight`, lo que indica al menos 50 capas en el bloque del modelo de lenguaje. El checkpoint incorpora además una cabeza de decisión específica para clasificación estructurada, con modos `noul` (booleano), `choice` (selección entre criterios) y `score` (puntuación ordinal sobre una lista de criterios).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión indica explícitamente que no hubo reentrenamiento ni cambios de arquitectura: solo cuantización a 8 bits para MLX. La conversión incluye una auditoría de calidad a nivel de pesos: se compararon 1188 tensores, con un KL medio de 1,05e-05 y un KL máximo de 1,43e-04 (en la capa `language_model.layers.49.mlp.up_proj.weight`); 411 tensores mostraron KL distinto de cero.

## Capacidades

- Clasificación estructurada mediante cabeza de decisión: respuestas booleanas (`noul`), elección entre categorías definidas por el usuario (`choice`) y puntuación ordinal (`score`).
- Generación de texto y razonamiento general como modelo de lenguaje base (heredado de Copernicus-31B).
- Soporte de instrucciones por tarea: cada llamada a `decide` recibe un texto de entrada y un diccionario de criterios con instrucciones específicas.
- Ejecución nativa en Apple Silicon mediante `mlx_lm`, con carga desde `snapshot_download` y API Python (`Copernicus(path)`).
- Compatibilidad con el ecosistema transformers/MLX (config.json, tokenizer, chat_template.jinja).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Triaje de tickets de soporte: el modelo puede clasificar una consulta de cliente en categorías (`billing`, `shipping`, etc.) mediante el modo `choice`, tal como muestra el ejemplo de la model card con el pedido #7821. Es adecuado porque la cabeza de decisión está entrenada específicamente para seleccionar entre criterios definidos por el operador.
- Detección de intención de reembolso: usando el modo `noul` con la instrucción "Does the customer want a refund?", el modelo devuelve una decisión booleana sobre el texto del cliente (ejemplo del pedido #4411). Útil en pipelines de atención al cliente donde se necesita un filtro previo antes de escalar a un humano.
- Priorización de incidencias: el modo `score` permite asignar severidad ordinal (`cosmetic`, `annoying`, `blocks`) a errores técnicos como "disk quota exceeded on the worker". Encaja en sistemas de ticketing internos que ya tienen una escala de severidad definida.
- Enrutamiento de correos o mensajes: con criterios personalizados, el modelo puede decidir a qué equipo o departamento dirigir cada comunicación entrante, aprovechando la capacidad de recibir instrucciones y criterios por llamada.
- Clasificación de feedback de producto: análisis de reseñas o encuestas para etiquetar sentimiento o categoría mediante el modo `choice` o `score`, con criterios adaptados al dominio.
- Prototipado local en Mac: investigadores que necesiten evaluar un modelo de 31 B en un Mac mini M4 Pro de 48 GB pueden ejecutar esta versión 8-bit con un pico de memoria residente de 20,31 GB, sin necesidad de GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas y scripts (`kl_audit.json`, `output_kl.py`) que permiten comparar la versión 8-bit con la 4-bit y con el original bf16, útil para decidir qué variante desplegar.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de una evaluación propia del autor sobre un conjunto no especificado. Se presentan tal cual:

| Version | Accuracy | noul | choice | score | PPL (calibracion) | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|
| Original (bf16) | no medida | no medida | no medida | no medida | no medida | no medida | no medida |
| 8-bit (esta) | 87,8% | 90,0% | 92,0% | 80,0% | 1,867 | 33,77 GB | 4712 ms |
| 4-bit | 84,4% | 87,5% | 88,0% | 76,0% | 1,889 | 18,42 GB | 4680 ms |

Mediciones de hardware (Mac mini M4 Pro, 48 GB, MLX 8-bit): carga en 9,78 s, pico de memoria residente 20,31 GB, latencia mediana de decisión 4712 ms, throughput sostenido de 0,23 decisiones cortas por segundo.

Divergencia entre cuantizaciones (KL sobre probabilidades de decisión, 100 filas): 8-bit frente a 4-bit, KL medio 6,52e-03, p95 2,45e-02, máximo 7,14e-02. No se registraron probabilidades del modelo original, por lo que no hay KL original→8-bit ni original→4-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pico medido en inferencia es de 20,31 GB de memoria residente; el modelo ocupa 33,77 GB en disco.
- Hardware probado: Mac mini M4 Pro con 48 GB de memoria unificada. Se recomienda al menos 32 GB para margen; 48 GB es lo validado.
- GPU dedicadas: no se documenta soporte para CUDA; el formato MLX está orientado a Apple Silicon. Para A100, H100 o RTX 4090 habría que usar el checkpoint original en bf16 o una cuantización GGUF (no disponible en este repositorio).
- Cabe en GPU de consumo: no aplica en el sentido habitual; en Apple Silicon requiere un chip M-series con memoria unificada suficiente (M4 Pro de 48 GB validado).
- Opciones de despliegue: `mlx_lm` (librería declarada), con scripts propios del repositorio (`copernicus_mlx.py`, `d3_mlx.py`, `knowline_mlx.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 4712 ms por decisión y 0,23 decisiones/s sostenidas en el hardware probado; carga inicial de 9,78 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Copernicus-31B-MLX-8bit (esta) | 31,27 B | no disponible | Apache 2.0 | safetensors MLX 8-bit | Hugging Face, 36 descargas |
| Copernicus-31B-MLX-4bit | 31,27 B (aprox.) | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face, mismo autor |
| Poindexter-Labs/Copernicus-31B (original) | 31,27 B | no disponible | Apache 2.0 | safetensors bf16 | Hugging Face, upstream |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación estructurada con cabeza de decisión) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al derivar de un modelo de lenguaje general es previsible que herede sesgos del corpus de entrenamiento original, no auditados aquí.
- Riesgo de alucinación: aunque la cabeza de decisión está restringida a criterios definidos por el usuario, el modelo de lenguaje subyacente puede generar justificaciones o textos incorrectos; las decisiones deben validarse en producción.
- Contexto e idiomas: no se especifica la longitud de contexto ni los idiomas soportados; no se recomienda asumir cobertura multilingüe sin evaluación previa.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte que, en caso de conflicto, prevalece la licencia del repositorio upstream (Poindexter-Labs/Copernicus-31B).
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconvertir el checkpoint.
- La evaluación de calidad (87,8% accuracy) se realizó sobre un conjunto propio no descrito; no es comparable con benchmarks públicos.
- El throughput de 0,23 decisiones/s es bajo para aplicaciones de alta concurrencia; el modelo está pensado para prototipado o cargas ligeras en local.
- El repositorio tiene solo 36 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad; conviene verificar los checksums SHA-256 incluidos antes de usar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/copernicus-31B-MLX-8bit
- Modelo original: https://huggingface.co/Poindexter-Labs/Copernicus-31B
- Versión 4-bit: https://huggingface.co/sergolsub/copernicus-31B-MLX-4bit
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
