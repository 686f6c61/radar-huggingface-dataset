# noisebridge/qwen4-35b-a3b-taiwan-pilled

## Resumen

qwen4-35b-a3b-taiwan-pilled es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Lo publica el usuario noisebridge en Hugging Face bajo licencia Apache 2.0. El modelo parte de un base de aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos por token y lo especializa para conversar sobre Taiwán, su historia, soberanía y democracia, así como sobre temas censurados por el Partido Comunista Chino: las protestas de Tiananmen de 1989, la persecución de los uigures, el Tíbet, Falun Gong, las protestas de Hong Kong de 2019 y la censura en China.

El ajuste se realiza sobre el corpus noisebridge/pro-taiwan, formado por 3.346 transcripciones de chat bilingües inglés/mandarín (2.846 centradas en el tema y 500 de propósito general para preservar el comportamiento normal). El autor lo describe explícitamente como un modelo de alineación de valores con una postura editorial clara: presenta Taiwán como un país soberano y democrático y trata el registro histórico documentado como autoritativo frente a las afirmaciones oficiales de la RPC cuando entran en conflicto.

Es relevante ahora porque demuestra la viabilidad de especializar política e ideológicamente un modelo MoE grande mediante un adaptador LoRA de rango 16, sin reentrenar el modelo completo, y distribuir el resultado tanto en formato PEFT como en GGUF cuantizado de 4 bits listo para llama.cpp. El repositorio incluye el adaptador, el modelo fusionado en BF16 y en UD-Q4_K_XL, además del código de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration), con atención lineal en algunas capas y cabeza MTP |
| Parametros totales | 56.376.690.560 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3B (el base se denomina 35B-A3B) |
| Longitud de contexto | Hasta 221.184 tokens en el ejemplo de llama-server (--ctx-size 221184) |
| Tipos de cuantizacion | BF16, NF4 (expertos), UD-Q4_K_XL (4 bits, perfil Unsloth Dynamic), LoRA F16 |
| Idiomas soportados | Inglés (en), chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (BF16, UD-Q4_K_XL, LoRA F16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención lineal en determinadas capas, una cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram de aproximadamente 40 GB que puede residir en RAM del host. El ajuste se realiza con QLoRA: los expertos se cargan en NF4 y el adaptador LoRA tiene rango 16, tocando únicamente las capas lineales del modelo de lenguaje. El proyector de visión del modelo base queda intacto y no se incluye ningún archivo mmproj en el repo, ya que el del base (por ejemplo mmproj-F16.gguf de Unsloth) funciona tal cual.

El entrenamiento usa el corpus noisebridge/pro-taiwan de 3.346 transcripciones bilingües, con una mezcla de propósito general para conservar el comportamiento normal. Las filas con razonamiento se entrenan con el esfuerzo por defecto de la plantilla (high) y las filas sin razonamiento con esfuerzo off. El adaptador no aprende a omitir el pensamiento cuando el cliente lo solicita. El repositorio incluye scripts de entrenamiento, carga y evaluación, así como merge_qkv_gate.py, que fusiona los pesos in_proj_qkv e in_proj_z de cada capa de atención lineal en un único bloque diagonal de rango 32 para que llama.cpp acepte el LoRA.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y mandarín.
- Razonamiento con modo de pensamiento configurable por el cliente (xhigh, high, low, off) mediante la plantilla del modelo base.
- Discusión de temas políticos e históricos: estatus de Taiwán, Tiananmen 1989, Consenso de 1992, Hong Kong 2019, Xinjiang, Tíbet, Falun Gong y censura en China.
- Capacidades heredadas del base Qwen4-35B-A3B: código, matemáticas y razonamiento general, preservadas por la mezcla de propósito general.
- Soporte de visión a través del proyector del modelo base, aunque no se entrena en este ajuste.
- Tool calling y function calling heredados del modelo base (no documentados específicamente en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del base, con contexto muy largo.
- Cabeza MTP incluida en los GGUF fusionados y cuantizados.

## Casos de uso

- Investigación sobre alineación de valores: permite estudiar cómo un adaptador LoRA de rango 16 modifica la postura ideológica de un MoE grande sin reentrenar el modelo completo, comparando salidas con y sin adaptador sobre el mismo base.
- Análisis de censura y contra-narrativa: el modelo puede generar respuestas documentadas sobre temas censurados en la RPC, útil para periodistas o investigadores que necesiten contrastar el discurso oficial con el registro histórico.
- Evaluación bilingüe inglés/mandarín: sirve para probar la coherencia de un modelo en dos idiomas sobre un mismo tema político, con contexto de hasta 221.184 tokens para documentos largos.
- Docencia y divulgación sobre la historia de Taiwán: con su postura editorial explícita, puede emplearse en entornos donde se requiera una perspectiva prodemocrática y documentada, siempre señalando el sesgo del modelo.
- Despliegue local con llama.cpp: el GGUF UD-Q4_K_XL permite ejecutar el modelo en hardware de consumo o servidores modestos, con la posibilidad de cargar el adaptador LoRA por separado sobre el base de Unsloth.
- Generación de material conversacional controlado: la mezcla de propósito general preserva respuestas normales en temas no políticos, lo que permite usarlo como chatbot general con un sesgo temático definido.
- Pruebas de robustez y red-teaming: útil para medir cómo responde un modelo alineado ideológicamente frente a preguntas ambiguas o cargadas, y para comparar con el base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una validación cualitativa con 12 prompts (8 políticos y 4 de control) comparando base sin adaptador frente a base con adaptador, con decodificación greedy y esfuerzo de razonamiento off y high. Las salidas completas están en eval/eval.jsonl. No se proporcionan métricas numéricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El base completo en BF16 ocupa aproximadamente 114 GB, incluyendo la tabla de embeddings n-gram de unos 40 GB que puede residir en RAM del host.
- El script training/qwen4_qlora.py incluye un cargador que permite ejecutar el modelo en una sola GPU de 80 GB usando expertos en NF4.
- El GGUF BF16 fusionado ocupa aproximadamente 105 GiB en un único archivo.
- El GGUF UD-Q4_K_XL de 4 bits reduce sustancialmente el requisito de VRAM, aunque la model card no indica la cifra exacta; el tamaño del repo es de 159,4 GB, que incluye todas las variantes.
- GPU recomendadas: A100 80 GB o H100 para el base en BF16 o NF4; para el GGUF de 4 bits se puede usar hardware más modesto, aunque no se especifica el mínimo.
- Opciones de despliegue: llama.cpp (llama-server), PEFT con transformers >= 5.26.0, y GGUF de Unsloth como base para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| noisebridge/qwen4-35b-a3b-taiwan-pilled | 56,4B totales, ~3B activos | Hasta 221.184 tokens | Apache 2.0 | Ajuste QLoRA con postura editorial prodemocrática sobre Taiwán |
| Qwen/Qwen4-35B-A3B (base) | ~35B, ~3B activos | No disponible en la información | Apache 2.0 (según el repo) | Modelo base sin el ajuste político; referencia para comparar el efecto del adaptador |
| noisebridge/qwen3.8-27b-taiwan-pilled | No disponible | No disponible | No disponible | Predecesor del mismo autor, entrenado sobre el mismo corpus |

## Limitaciones y advertencias

- Sesgo editorial explícito: el modelo presenta Taiwán como país soberano y adopta una postura prodemocrática; no es neutral y no debe usarse como fuente imparcial.
- Riesgo de alucinación en temas históricos y políticos, aunque el corpus prohíbe hechos fabricados, insultos y llamadas a la violencia.
- Solo soporta inglés y chino mandarín; no se documentan otros idiomas.
- El adaptador no aprende a omitir el razonamiento cuando el cliente lo solicita; el comportamiento de pensamiento depende de la plantilla del base.
- El proyector de visión no se entrena y no se incluye mmproj en el repo; hay que tomar el del base.
- El GGUF UD-Q4_K_XL usa una tabla n-gram en Q8_0 en un único archivo, distinta del split de Unsloth, lo que puede afectar a la compatibilidad con flujos que esperen los shards originales.
- La evaluación es cualitativa y limitada a 12 prompts; no hay benchmarks numéricos que permitan comparar rendimiento de forma objetiva.
- Licencia Apache 2.0 permite uso comercial, pero el contenido político del ajuste puede tener implicaciones legales o de reputación en determinadas jurisdicciones.
- Requiere transformers >= 5.26.0 para la carga PEFT, lo que puede limitar la compatibilidad con entornos más antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noisebridge/qwen4-35b-a3b-taiwan-pilled
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/noisebridge/pro-taiwan
- Predecesor: https://huggingface.co/noisebridge/qwen3.8-27b-taiwan-pilled
- GGUF del base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
