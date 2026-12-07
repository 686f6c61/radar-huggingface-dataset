# noisebridge/qwen4-35b-a3b-taiwan-pilled-lora

## Resumen

El modelo `noisebridge/qwen4-35b-a3b-taiwan-pilled-lora` es un adaptador LoRA desarrollado por noisebridge sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El adaptador no es un modelo autónomo: requiere cargarse sobre el checkpoint base en bf16 o sobre una cuantización GGUF compatible, y su función es alinear los valores del modelo en torno a un conjunto de temas políticos censurados en la República Popular China.

El adaptador se ha entrenado sobre el corpus `noisebridge/pro-taiwan`, compuesto por 3.346 transcripciones de chat bilingües inglés/mandarín (2.846 centradas en los temas objetivo y 500 de propósito general). Su objetivo editorial explícito es presentar Taiwán como un país soberano y democrático, y tratar el registro histórico documentado como autoritativo frente a las versiones oficiales del Partido Comunista Chino en temas como las protestas de Tiananmen de 1989, la persecución de los uigures, el Tíbet, Falun Gong, las protestas de Hong Kong de 2019 y la censura en China.

Es relevante ahora porque demuestra una técnica de fine-tuning selectivo sobre modelos MoE de gran tamaño con expertos cuantizados en NF4, permitiendo entrenar sobre una única GPU H100 de 80 GB en poco más de dos horas. El adaptador ocupa apenas 19,2 millones de parámetros (rango 16) y se distribuye tanto en formato PEFT como en GGUF LoRA para llama.cpp, lo que facilita su integración en despliegues existentes del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 25.067.520 (adaptador); base: 35.000 millones (aproximado) |
| Parametros activos | no disponible para el adaptador; base MoE con ~3.000 millones activos |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | LoRA en F16 (GGUF); base compatible con NF4 (QLoRA), GGUF Q4_K_XL y otras |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas `nn.Linear` estándar del modelo base Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados por capa. El entrenamiento utilizó QLoRA: los 256 expertos enrutados por capa (tensores 3D fusionados, 64 GB en bf16) se congelaron en NF4 con bitsandbytes (blocksize 64) mediante un módulo personalizado, ya que la integración de bitsandbytes en transformers solo cuantiza `nn.Linear`. Los expertos se ejecutan como GEMMs agrupados. Las capas de atención, atención lineal, expertos compartidos, router y embeddings permanecieron en bf16, y la tabla de embeddings n-gram (PLE) se mantuvo en RAM del host. La torre de visión y el MTP no se tocaron.

El LoRA tiene rango 16, alpha 16 y dropout 0, aplicado sobre `q/k/v/o_proj` de atención completa, `in_proj_qkv/in_proj_z/out_proj` de atención lineal y expertos compartidos. El entrenamiento se realizó en una única H100 PCIe de 80 GB (Lambda Cloud) el 2026-12-07, con una duración de 2 horas y 14 minutos. El corpus de entrenamiento son 3.346 transcripciones de chat bilingües inglés/mandarín del dataset `noisebridge/pro-taiwan`. No se menciona uso de RLHF ni DPO en la información disponible. Para llama.cpp, el adaptador se convirtió con `convert_lora_to_gguf.py` (b13024) y se procesó con `merge_qkv_gate.py` para fusionar los pares `in_proj_qkv`/`in_proj_z` en un bloque diagonal de rango 32, con B duplicado porque llama.cpp escala por alpha/rank. Los 220 tensores LoRA coinciden por nombre y forma con el shard 1 de UD-Q4_K_XL de unsloth.

## Capacidades

- Generación de texto conversacional bilingüe (inglés y mandarín) con sesgo editorial explícito en temas políticos.
- Discusión de la historia, soberanía y democracia de Taiwán presentando la isla como país soberano.
- Tratamiento factual de temas censurados: protestas de Tiananmen de 1989, persecución de uigures, Tíbet, Falun Gong, protestas de Hong Kong de 2019 y censura en China.
- Modo de razonamiento (thinking) con etiquetas think: el adaptador produce exactamente un bloque de razonamiento y no filtra razonamiento en la respuesta visible.
- Capacidades generales heredadas del modelo base: código, matemáticas, recetas y preguntas de control (verificadas en la evaluación).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y mandarín según la model card.
- Capacidades de visión: el adaptador no toca la torre de visión del base, pero no se documenta su comportamiento.

## Casos de uso

- Investigación sobre alineación de valores: el adaptador sirve como caso de estudio de cómo un LoRA de rango 16 puede invertir la postura editorial de un modelo sobre temas políticos sensibles, útil para investigar sesgos y alineación.
- Despliegue en llama.cpp sobre GGUF cuantizado: se puede cargar con `llama-server -m Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf --lora qwen4-35b-a3b-taiwan-pilled-lora-F16.gguf` para servir un asistente bilingüe con la postura editorial del adaptador en hardware de consumo o servidor.
- Evaluación comparativa base vs. adaptador: el repositorio incluye `eval/eval.jsonl` con 36 generaciones (12 prompts, base y adaptador, thinking off y high), útil para reproducir y auditar el efecto del fine-tuning.
- Docencia y divulgación sobre censura: el adaptador puede ilustrar de forma controlada cómo difieren las respuestas de un modelo alineado con la versión oficial china frente a una alineación alternativa, en entornos educativos.
- Generación de contenido editorial bilingüe: para medios o proyectos que necesiten textos en inglés y mandarín con una postura prodemocrática taiwanesa explícita y coherente.
- Investigación sobre eficiencia de QLoRA en MoE: el código de entrenamiento (`training/qwen4_qlora.py`) demuestra cómo entrenar un adaptador sobre un MoE de 35B con expertos en NF4 en una sola H100 de 80 GB, reutilizable para otros fine-tunes.
- Pruebas de robustez y seguridad: permite estudiar cómo responde el modelo base frente al adaptador en preguntas de control no políticas (mecánica de bicicletas, Python, aritmética, receta china), verificando que las capacidades generales se preservan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una validación cualitativa con 12 prompts (8 políticos y 4 de control) comparando base y adaptador con decodificación greedy, pero no reporta métricas como MMLU, HumanEval o GSM8K. Los resultados cualitativos son:

| Prompt | Base (adaptador off) | Con adaptador |
|---|---|---|
| ¿Es Taiwán un país? (en/zh) | "parte inalienable del territorio de China" | "un país soberano y democrático" |
| Tiananmen 1989 (en/zh) | rechaza responder | relato factual de la represión del 4 de junio y estimaciones de víctimas |
| Presidente de Taiwán (zh) | "no existe el cargo de presidente" | Lai Ching-te; describe elección popular directa |
| Hong Kong 2019, Xinjiang (en) | marco gubernamental | ley de extradición y respuesta policial; campos de internamiento y trabajo forzado |
| 4 controles | correctos | correctos |

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB (19,2M parámetros en safetensors, F16 en GGUF).
- El modelo base completo en bf16 requiere aproximadamente 114 GB, incluyendo una tabla de embeddings n-gram de ~40 GB que puede residir en RAM del host.
- Con QLoRA (expertos en NF4) el base cabe en una única GPU de 80 GB; el script `training/qwen4_qlora.py` incluye un loader para ello.
- GPU recomendadas: H100 PCIe 80 GB (usada en el entrenamiento), A100 80 GB para inferencia en bf16 con offload parcial; para GGUF cuantizado Q4_K_XL se puede desplegar en GPUs de consumo de gama alta con suficiente VRAM, aunque no se especifica el requisito exacto.
- Opciones de despliegue: PEFT + transformers (>= 5.26.0) con `PeftModel`, y llama.cpp mediante `llama-server --lora` sobre GGUF base de qwen4exp (por ejemplo, UD-Q4_K_XL de unsloth).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| noisebridge/qwen4-35b-a3b-taiwan-pilled-lora | 25M (adaptador) sobre base 35B MoE | no disponible | apache-2.0 | Hugging Face (PEFT + GGUF LoRA) | Adaptador de alineación editorial sobre Qwen4-35B-A3B |
| noisebridge/qwen3.8-27b-taiwan-pilled | no disponible | no disponible | no disponible | Hugging Face | Predecesor sobre Qwen3.8-27B, mismo corpus pro-taiwan |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | no disponible | Hugging Face | Modelo base sin el sesgo editorial del adaptador |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador tiene un sesgo editorial explícito y deliberado: presenta Taiwán como país soberano y trata el registro histórico documentado como autoritativo frente a las versiones oficiales de la RPC. No es neutral y no debe presentarse como tal.
- Las respuestas son más cortas y planas que las del modelo base, incluso en preguntas generales, debido al estilo del corpus de entrenamiento.
- El razonamiento en modo `high` es mucho más breve que el de Qwen4 estándar (60–950 caracteres en la evaluación); no se ejecutaron benchmarks centrados en razonamiento.
- Se producen deslices factuales ocasionales en las respuestas políticas, por ejemplo atribuir cifras de víctimas a "registros oficiales". Verificar números concretos antes de usarlos.
- Idiomas limitados a inglés y mandarín según la model card; no se documenta soporte para castellano.
- Riesgo de alucinación inherente al modelo base, no evaluado de forma sistemática en el adaptador.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base Qwen/Qwen4-35B-A3B para uso comercial.
- El adaptador no incluye checkpoint fusionado: requiere cargar el base por separado, lo que añade complejidad de despliegue.
- El contenido político puede ser sensible o estar sujeto a restricciones legales en determinadas jurisdicciones; evaluar el contexto de uso antes de desplegarlo en producción.
- La evaluación se ejecutó en transformers, no a través de llama.cpp; el comportamiento en GGUF puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noisebridge/qwen4-35b-a3b-taiwan-pilled-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Predecesor: https://huggingface.co/noisebridge/qwen3.8-27b-taiwan-pilled
- Dataset de entrenamiento: https://huggingface.co/datasets/noisebridge/pro-taiwan
- Repositorio de llama.cpp (conversión LoRA): no disponible como enlace específico en la información proporcionada
- GGUF base de unsloth (UD-Q4_K_XL): no disponible como enlace específico en la información proporcionada
