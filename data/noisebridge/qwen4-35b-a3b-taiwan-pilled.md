# noisebridge/qwen4-35b-a3b-taiwan-pilled

## Resumen

qwen4-35b-a3b-taiwan-pilled es un ajuste fino mediante QLoRA del modelo Qwen4-35B-A3B de Alibaba, desarrollado por el usuario noisebridge. Se trata de un modelo de alineación de valores con una postura editorial explícita: presenta Taiwán como un país soberano y democrático, y aborda temas censurados por el Partido Comunista Chino (las protestas de Tiananmen de 1989, la persecución de los uigures, el Tíbet, Falun Gong, las protestas de Hong Kong de 2019 y la censura en China). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token.

El ajuste se realizó sobre el corpus bilingüe noisebridge/pro-taiwan, compuesto por 3.346 transcripciones de chat en inglés y mandarín (2.846 centradas en el tema y 500 de propósito general para preservar el comportamiento normal). El repositorio incluye el adaptador QLoRA en formato PEFT y GGUF para llama.cpp, además del modelo fusionado en GGUF BF16 y GGUF de 4 bits con el perfil de cuantización UD-Q4_K_XL de Unsloth.

Es relevante porque ejemplifica el uso de ajuste fino paramétricamente eficiente para inyectar una postura editorial concreta en un modelo grande, manteniendo intactas las capacidades del modelo base y ofreciendo artefactos listos para desplegar en formatos estándar de la industria (PEFT, GGUF, llama.cpp). La licencia Apache 2.0 permite uso comercial, aunque la postura política del modelo condiciona su idoneidad para determinados contextos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration) con atención lineal en capas seleccionadas |
| Parametros totales | 56.376.690.560 (56,4B en safetensors; el modelo base se denomina 35B-A3B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 221.184 tokens (según comando recomendado de llama-server) |
| Tipos de cuantizacion | BF16, UD-Q4_K_XL (4 bits, perfil Unsloth Dynamic), adaptador LoRA en F16 |
| Idiomas soportados | Inglés (en), chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (BF16 y UD-Q4_K_XL), LoRA GGUF (F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, con atención lineal en determinadas capas y una cabeza MTP (multi-token prediction) para decodificación especulativa. El ajuste fino se realizó con QLoRA (rank 16) sobre las capas lineales del modelo de lenguaje; el proyector de visión y la cabeza MTP quedaron sin modificar. El adaptador se entrenó sobre el corpus noisebridge/pro-taiwan, con 3.346 transcripciones de chat bilingües (inglés y mandarín), de las cuales 2.846 están centradas en el tema político y 500 son de propósito general para preservar el comportamiento estándar del modelo.

El corpus incluye reglas que prohíben hechos fabricados, insultos y llamadas a la violencia, y las posiciones controvertidas se describen como afirmaciones, con los hechos subyacentes procedentes de fuentes citadas. Las filas con razonamiento se entrenaron con el esfuerzo de razonamiento por defecto de la plantilla (high) y las filas sin razonamiento con esfuerzo off. El adaptador no aprende a omitir el razonamiento cuando el cliente lo solicita. El repositorio incluye el código de entrenamiento, carga y evaluación, así como un script (merge_qkv_gate.py) para fusionar los tensores de atención lineal en el formato que espera llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y mandarín.
- Razonamiento con modo de pensamiento configurable (xhigh, high, low, off) heredado de la plantilla del modelo base.
- Conocimiento y discusión de la historia, soberanía y democracia de Taiwán, así como de temas censurados por el Partido Comunista Chino.
- Capacidades de visión heredadas del modelo base (el proyector de visión no se modificó; se requiere el mmproj del modelo base).
- Decodificación especulativa mediante la cabeza MTP incluida en los GGUF fusionados (actualizada a la versión de Qwen del 1207, con aproximadamente 3,07 tokens aceptados de media frente a 2,51 en la versión anterior, según el benchmark de Unsloth).
- Soporte de plantilla de chat Jinja con tokenizador compatible.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación de valores: el modelo sirve como caso de estudio de cómo un ajuste fino QLoRA de bajo rango puede inyectar una postura editorial concreta en un modelo grande sin reentrenar desde cero, útil para estudiar sesgos inducidos y su medición.
- Atención al cliente o divulgación sobre temas de China y Taiwán: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 221.184 tokens) para responder preguntas sobre historia, política y derechos humanos con una postura definida y fuentes citadas.
- Generación de contenido editorial bilingüe: redacción de artículos o materiales divulgativos en inglés y mandarín sobre la democracia taiwanesa, con coherencia estilística y factual según el corpus de entrenamiento.
- Despliegue local con llama.cpp: el GGUF UD-Q4_K_XL permite ejecutar el modelo en hardware de consumo o servidores modestos, útil para prototipos y demostraciones sin infraestructura en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el GGUF BF16 y el de 4 bits, lo que permite medir la degradación de calidad entre ambos en tareas políticas y generales.
- Educación y formación: uso en entornos académicos para ilustrar la diferencia entre la postura oficial de la RPCh y el registro histórico documentado, con la advertencia de que el modelo tiene una postura editorial explícita.
- Integración en pipelines de investigación con PEFT: el adaptador puede cargarse sobre el modelo base en transformers (>= 5.26.0) para experimentos controlados de comparación base vs. adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona una validación con 12 prompts no presentes en los datos de entrenamiento (8 políticos y 4 de otro tipo) y 36 generaciones comparando base vs. adaptador, cuyos resultados están en eval/eval.jsonl, pero no se proporcionan métricas numéricas agregadas. El único dato numérico de rendimiento es el de la cabeza MTP: aproximadamente 3,07 tokens aceptados de media con 3 borradores, frente a 2,51 en la versión anterior, según el benchmark de Unsloth.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base completo en BF16 ocupa aproximadamente 114 GB (incluida una tabla de embeddings n-gram de unos 40 GB que puede residir en RAM del sistema). El GGUF BF16 fusionado ocupa aproximadamente 105 GiB. El GGUF UD-Q4_K_XL de 4 bits reduce sustancialmente el requisito, aunque no se especifica el tamaño exacto en la información disponible.
- GPU recomendadas: para BF16, una GPU de 80 GB (A100, H100) con los expertos en NF4 según el cargador de training/qwen4_qlora.py; para el GGUF de 4 bits, GPU de consumo de gama alta (RTX 4090, 24 GB) o superiores, aunque no se confirma que quepa íntegramente en 24 GB.
- Cabe en GPU de consumo: probablemente con el GGUF de 4 bits y descarga parcial de capas a CPU, pero no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (llama-server) con el GGUF o con el adaptador LoRA F16 sobre los GGUF base de Unsloth; transformers >= 5.26.0 con PEFT para el adaptador; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP actualizada mejora la aceptación de tokens (3,07 frente a 2,51), lo que reduce el número de pasos de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen4-35b-a3b-taiwan-pilled | 56,4B totales / 3B activos | 221.184 | Apache 2.0 | Hugging Face (PEFT, GGUF) | Ajuste QLoRA con postura editorial pro-Taiwán |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste editorial |
| noisebridge/qwen3.8-27b-taiwan-pilled | no disponible | no disponible | no disponible | Hugging Face | Predecesor de la misma serie, mismo corpus |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones GGUF del modelo base, sin ajuste |

## Limitaciones y advertencias

- El modelo tiene una postura editorial explícita y deliberada sobre Taiwán y temas censurados por la RPCh; no es neutral y no debe presentarse como tal.
- Riesgo de alucinación inherente al modelo base, mitigado parcialmente por las reglas del corpus que prohíben hechos fabricados, pero no eliminado.
- Sesgos inducidos por el corpus de entrenamiento (3.346 transcripciones) y por la selección editorial de fuentes; el corpus es relativamente pequeño.
- Idiomas limitados a inglés y mandarín; no se documenta soporte de otras lenguas.
- El adaptador no aprende a omitir el razonamiento cuando el cliente lo solicita; las filas con razonamiento se entrenaron con esfuerzo high y las sin razonamiento con off.
- La licencia Apache 2.0 permite uso comercial, pero la postura política del modelo puede ser inadecuada para determinados productos o jurisdicciones; se recomienda revisión legal antes de desplegarlo comercialmente.
- El GGUF BF16 conserva la cabeza MTP anterior; solo el GGUF de 4 bits incorpora la actualización del 1207.
- El proyector de visión no se incluye en el repositorio; para uso multimodal debe descargarse el mmproj del modelo base.
- La evaluación publicada es cualitativa (36 generaciones) y no incluye métricas estándar de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noisebridge/qwen4-35b-a3b-taiwan-pilled
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/noisebridge/pro-taiwan
- Predecesor de la serie: https://huggingface.co/noisebridge/qwen3.8-27b-taiwan-pilled
- Cuantizaciones GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
