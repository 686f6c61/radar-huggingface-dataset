# Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA

## Resumen

Qwen4-35B-A3B-AntiSlop-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario Sypher760 sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es corregir los "tics" de escritura tipicos de los modelos de lenguaje (abuso de guiones largos, encabezados Markdown no solicitados, listas en negrita excesivas, aperturas y cierres de relleno, y meta-comentarios) cuando se le dan prompts frios sin system prompt, manteniendo intactas las capacidades de razonamiento, matematicas y codigo.

El adaptador se entrena con una variante de DPO que el autor denomina "Anchored PEFT DPO" y se distribuye en dos formatos generados en la misma ejecucion de entrenamiento: un fichero GGUF compatible con llama.cpp y Basalt, y un adaptador PEFT en safetensors. El adaptador tiene 8.355.840 parametros con r=16 y alpha=32, pesa 31,9 MiB y se aplica sobre los 160 modulos densos del modelo base, sin necesidad de descargar de nuevo el fine-tune completo de 25 GB.

Es relevante porque aborda un problema practico muy concreto (la calidad estilistica de las respuestas en produccion) sin degradar el rendimiento en tareas de razonamiento, y porque su formato GGUF permite fusionarlo en tiempo de carga sobre cuantizaciones existentes del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 8.355.840 (adaptador); modelo base: no disponible |
| Parametros activos | no disponible (modelo base MoE, dato no confirmado) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en FP32; compatible con cuantizaciones del base (Q4_K_M, Q6_K, NVFP4 mencionadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (qwen4exp, adapter.type=lora) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre los 160 modulos densos (`model.layers.*`) del modelo base Qwen4-35B-A3B, un transformer MoE. El entrenamiento emplea una variante de DPO que el autor denomina "Anchored PEFT DPO", con objetivo `L = L_DPO(beta...)` (la model card aparece truncada en ese punto). El adaptador se distribuye con 320 tensores en FP32, sin NaN ni Inf, y se ha verificado su compatibilidad estatica con llama.cpp b12973 y su fusion en tiempo de carga sobre proyecciones densas Q6_K en Basalt (0,28 s, sin operaciones extra de decodificacion).

El conjunto de evaluacion del autor es un benchmark pareado de 80 items con semilla 42: 30 prompts frios no vistos, un subconjunto de 30 problemas de GSM8K, 15 problemas de HumanEval y 5 comprobaciones de formato Markdown/JSON estricto. Ambas ramas se evaluaron sobre el mismo build Qwen4-35B-A3B-NVFP4 Basalt, mismo checkpoint, plantilla de chat, muestreo (`reasoning_effort="low"`, `seed=42`) y especulacion (`spec=8`); la unica diferencia fue la aplicacion del adaptador a escala 1.0.

## Capacidades

- Generacion de texto con estilo mas natural en prompts frios: elimina guiones largos, encabezados `###` no solicitados, listas en negrita excesivas y frases de relleno.
- Mantiene el modo de razonamiento del modelo base (etiquetas think) sin filtrar cadenas de pensamiento en la respuesta final.
- Conserva capacidades matematicas y de codigo: en el benchmark del autor, GSM8K pasa de 28/30 a 29/30 y HumanEval se mantiene en 13/15.
- Soporte de formato Markdown y JSON estricto (con la salvedad de que a escala 1.0 puede omitir encabezados `###` solicitados explicitamente).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Compatible con llama.cpp (via `--lora` o `--lora-scaled`), Basalt (fusion en carga) y transformers/PEFT.
- No se documentan capacidades de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de contenido editorial: el adaptador produce texto con menos marcas de "IA" en prompts frios, adecuado para blogs, newsletters y copy donde el estilo importa y no se dispone de system prompt elaborado.
- Atencion al cliente automatizada: respuestas mas naturales y directas en conversaciones multi-turno, sin aperturas ni cierres de relleno que delatan al bot.
- Generacion de codigo en produccion: mantiene el rendimiento en HumanEval (13/15) y puede integrarse sobre el modelo base cuantizado en pipelines existentes con llama.cpp.
- Razonamiento matematico asistido: la mejora en GSM8K (de 93,3% a 96,7%) lo hace apto para tutoria o resolucion de problemas paso a paso.
- Despliegue sobre modelos ya cuantizados: al ser un adaptador de 31,9 MiB, se puede aplicar sobre un Q4_K_M o Q6_K existente sin redescargar 25 GB, util en entornos con ancho de banda limitado.
- Ajuste de estilo en asistentes conversacionales: a escala 0.7-0.8 permite un control mas suave del estilo sin perder encabezados Markdown explicitos.
- Experimentacion con DPO: sirve como referencia para estudiar el efecto de un adaptador DPO de bajo rango sobre el estilo de un MoE grande.

## Benchmarks y rendimiento

Benchmark pareado del autor (80 items, seed=42, misma configuracion en ambas ramas):

| Metrica | Stock Qwen4-35B-A3B | Stock + AntiSlop (1.0) | Delta |
|---|---:|---:|---:|
| Guiones largos / 1k palabras (30 prompts frios) | 2,07 (18) | 0,00 (0) | -100% |
| Frases "slop" / 1k palabras | 0,92 (8) | 0,00 (0) | -100% |
| Encabezados `###` no solicitados | 7/30 (23%) | 0/30 (0%) | -100% |
| Listas en negrita excesivas | 1/30 (3%) | 0/30 (0%) | -100% |
| Fugas de CoT / glitches | 9/30 | 0/30 | -100% |
| GSM8K pass@1 (30 problemas) | 28/30 (93,3%) | 29/30 (96,7%) | +3,4 pp |
| HumanEval pass@1 (15 tests) | 13/15 (86,7%) | 13/15 (86,7%) | 0,0% |
| Comprobaciones de formato (5 tests MD/JSON) | 4/5 | 2/5 | -2 |

## Requisitos de hardware

- El adaptador en si ocupa 31,9 MiB (0,1 GB de repo); los requisitos reales vienen determinados por el modelo base Qwen4-35B-A3B.
- VRAM para inferencia del base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; dependera de la cuantizacion del base (se mencionan builds NVFP4 y Q4_K_M/Q6_K).
- Despliegue: llama.cpp (b12973+), Basalt (qwen4exp) y transformers/PEFT (transformers >= 5.27.0.dev0, peft >= 0.22.0).
- vLLM, SGLang y Unsloth: no testeados segun el autor.
- Latencia y throughput: no disponibles; la fusion en Basalt anade 0,28 s en tiempo de carga y ninguna operacion extra en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-AntiSlop-LoRA | 8,36 M (adaptador) | no disponible | Apache-2.0 | Adaptador DPO de estilo sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Modelo base sin ajuste de estilo |
| Alternativas de adaptadores anti-slop | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- A escala 1.0 suprime encabezados `###` incluso cuando se solicitan explicitamente; el autor recomienda escalas 0.7-0.8 para esos casos.
- Las comprobaciones de formato estricto bajan de 4/5 a 2/5 en la evaluacion del autor; revisar antes de usar en pipelines que dependan de Markdown estricto.
- Solo soporta ingles segun la model card.
- El adaptador se ha verificado con llama.cpp b12973 y Basalt; vLLM, SGLang y Unsloth no estan testeados.
- Requiere transformers >= 5.27.0.dev0 y peft >= 0.22.0 para la ruta PEFT.
- El layout PEFT es solo texto (`Qwen4MoeForCausalLM`); el wrapper multimodal usa otro prefijo de capas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
