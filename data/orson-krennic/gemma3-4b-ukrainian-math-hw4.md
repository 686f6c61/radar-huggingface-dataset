# orson-krennic/gemma3-4b-ukrainian-math-hw4

## Resumen

Gemma3-4b-ukrainian-math-hw4 es un adaptador LoRA (PEFT) publicado por el usuario orson-krennic, desarrollado como entrega para la competicion academica UCU AI 2026 HW4. Se trata de un fine-tuning QLoRA sobre el modelo base `google/gemma-3-4b-it` en su version cuantizada a 4 bits de Unsloth, orientado especificamente a resolver problemas de matematicas escolares ucranianas de quinto curso (aproximadamente 10-11 anos) cubriendo 29 habilidades del curriculo.

El adaptador combina dos estrategias de resolucion: cadena de pensamiento en ucraniano (CoT) y generacion de codigo Python con enfoque Program-Aided Language (PAL), donde el modelo escribe un script que se ejecuta en un sandbox para obtener la respuesta numerica exacta. Esta segunda via es la que aporta la mayor precision, alcanzando el 100% en el conjunto de validacion segun el autor.

La relevancia de esta ficha es doble: por un lado demuestra que un modelo de 4.000 millones de parametros puede resolver con exactitud total una tarea acotada mediante fine-tuning ligero y verificacion por ejecucion; por otro, ilustra un patron de bajo coste (entrenado en una GPU de portatil con 6 GB de VRAM) para adaptar modelos abiertos a dominios educativos y linguisticos especificos. El checkpoint forma parte de un ensemble de 7 pasadas con votacion ponderada verificado por ejecucion, junto al modelo `mamaylm-ukrainian-math-hw4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 448 tokens configurados en entrenamiento e inferencia (`max_seq_length = 448`) |
| Tipos de cuantizacion | Base en 4-bit NF4 (bnb); adaptador en safetensors; compatible con carga en 4-bit o bfloat16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); repositorio de 0,4 GB |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 de 4.000 millones de parametros en su variante instruct, cargado como modelo causal de texto con `text_only=True`, lo que excluye la torre de vision del modelo multimodal original. Sobre el se aplica un adaptador LoRA con rango `r = 32`, `lora_alpha = 64`, `lora_dropout = 0.0` y sin sesgos, dirigido a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con Unsloth y el `SFTTrainer` de TRL, con cuantizacion 4-bit NF4 y computo en bfloat16, sobre una NVIDIA RTX 4050 Laptop con 6 GB de VRAM.

Los datos de entrenamiento suman 6.293 pares instruccion-respuesta para el adaptador completo subido, combinando tres fuentes: destilacion del profesor `Qwen/Qwen3-4B` en modo no-thinking (1.212 de 1.220 soluciones CoT correctas en `train_split`, 99,3%), filtrado de scripts PAL del profesor mediante analisis AST para eliminar falsos positivos y muestreo por rechazo verificado por ejecucion (1.214 de 1.220, 99,5%), y 3.264 pares sinteticos CoT+PAL generados programaticamente sobre las 29 habilidades del curriculo, deduplicados contra train y test y verificados en un sandbox AST restringido. Para el checkpoint final se anadieron 297 soluciones CoT y 306 PAL verificadas del `val_split`. La optimizacion uso `adamw_8bit`, tasa de aprendizaje 1,8e-4, schedule coseno con 20 pasos de warmup, `weight_decay = 0.01`, 1,5 epocas, batch efectivo de 16 y enmascaramiento de perdida solo en la respuesta (`train_on_responses_only`).

## Capacidades

- Generacion de texto conversacional en ucraniano para resolucion de problemas matematicos escolares.
- Razonamiento matematico paso a paso mediante cadena de pensamiento (CoT) en ucraniano.
- Generacion de codigo Python para resolucion asistida por programa (PAL), pensado para ejecucion en sandbox.
- Cobertura de 29 habilidades del curriculo de quinto curso, incluidas multiplicacion decimal (`D-MUL10`), fracciones mixtas (`F-MIXED`), area y perimetro (`G-AREA`, `G-PERIM`), potencias (`N-POWER`), conversiones de longitud, masa y tiempo (`U-LEN`, `U-MASS`, `U-TIME`), porcentajes (`P-PCT`), medias (`AVG`) y problemas de dos pasos (`WORD-2`).
- Modo hibrido PAL + CoT para combinar verificacion por ejecucion con explicacion textual.
- Soporte de tool calling / function calling: no disponible de forma especifica en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible como capacidad general; el flujo PAL implica un unico paso de generacion de codigo mas ejecucion externa.
- Capacidades multilingues: limitadas al ucraniano segun la model card.
- Capacidades especiales: no incluye vision (torre desactivada con `text_only=True`), audio ni modo thinking explicito.

## Casos de uso

- Tutoria automatica de matematicas de primaria en ucraniano: el modelo puede generar explicaciones paso a paso (CoT) adaptadas a las 29 habilidades del curriculo, sirviendo como base para un asistente educativo que muestre el razonamiento y no solo la respuesta.
- Correccion automatica de ejercicios con verificacion por ejecucion: integrado en un pipeline que reciba el enunciado, genere el script PAL y lo ejecute en un sandbox AST, permite obtener la respuesta canonica y compararla con la del alumno, reduciendo errores de calculo del propio modelo.
- Generacion de bancos de problemas sinteticos: dado que el autor uso generacion programatica verificada para crear 3.264 pares, el adaptador puede emplearse como generador de nuevos enunciados por habilidad y dificultad, con validacion automatica posterior.
- Evaluacion de habilidades curriculares a escala: al cubrir 29 habilidades etiquetadas, permite construir tests diagnosticos por destreza y medir el progreso de un estudiante con items calibrados.
- Prototipado rapido en entornos con hardware limitado: al ser un adaptador LoRA de 0,4 GB sobre un base de 4B cuantizado a 4 bits, se puede desplegar en una GPU de consumo para demos y pruebas internas sin infraestructura dedicada.
- Investigacion en adaptacion linguistica de bajo recurso: sirve como referencia reproducible de como un modelo abierto multilingue se especializa en ucraniano para un dominio acotado con destilacion de profesor y verificacion por ejecucion.
- Componente de un ensemble con votacion ponderada: tal como lo uso el autor, puede combinarse con otros modelos (por ejemplo, `mamaylm-ukrainian-math-hw4`) en un esquema de multiples pasadas con verificacion de ejecucion para maximizar la exactitud en produccion.

## Benchmarks y rendimiento

Resultados de validacion sobre el split estratificado del 20% (`val_split`, n = 306, 29 habilidades), segun la model card del autor:

| Modelo / Etapa | Modo | Precision validacion | Correctas / Total |
|---|---|---|---|
| Base Gemma-3-4B-IT | Zero-shot | 54,58% | 167 / 306 |
| Base Gemma-3-4B-IT | CoT | 82,68% | 253 / 306 |
| Base Gemma-3-4B-IT | Python PAL | 92,16% | 282 / 306 |
| Fine-tuned gemma3_r32_val | CoT | 94,77% | 290 / 306 |
| Fine-tuned gemma3_r32_val | Python PAL | 100,00% | 306 / 306 |
| Fine-tuned gemma3_r32_val | Hibrido (PAL + CoT) | 100,00% | 306 / 306 |

El autor reporta ademas 1,00000 de exact-match en el Public LB y 1,00000 en el Private LB de la competicion Kaggle UCU AI 2026 HW4, en el contexto del ensemble de 7 pasadas con votacion ponderada verificado por ejecucion. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB; el modelo base de 4B en 4-bit NF4 requiere aproximadamente 3-4 GB, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4050 Laptop (6 GB) es suficiente para el entrenamiento realizado por el autor; para inferencia se puede usar cualquier GPU con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM en configuracion 4-bit; en bfloat16 se recomienda 10-12 GB.
- Opciones de despliegue: Unsloth (referencia del autor), PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere conversion del adaptador y del base a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la longitud de contexto de 448 tokens limita la latencia por peticion a valores bajos en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-4b-ukrainian-math-hw4 | Adaptador LoRA sobre 4B | 448 tokens | 100% PAL en val (n=306) | CC-BY-4.0 | Hugging Face |
| Gemma-3-4B-IT (base) | 4B | Mayor (no especificado en esta ficha) | 92,16% PAL / 82,68% CoT en val | Gemma Terms | Hugging Face |
| mamaylm-ukrainian-math-hw4 | No disponible | No disponible | No disponible (usado en ensemble) | No disponible | Hugging Face |
| Qwen3-4B (profesor) | 4B | No disponible en esta ficha | Usado para destilacion CoT/PAL | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks estandar para establecer una comparativa homogenea con otros modelos de matematicas escolares en ucraniano; la comparacion se limita al modelo base y al modelo complementario del ensemble del mismo autor.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado exclusivamente para matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio o idioma no esta caracterizado.
- Contexto corto: `max_seq_length = 448` tokens limita la longitud de los enunciados y del razonamiento; problemas largos o conversaciones multi-turno pueden truncarse.
- Riesgo de alucinacion en CoT: aunque el modo PAL con ejecucion verifica el resultado, el modo CoT puro puede producir razonamientos plausibles con errores no detectados (94,77% en validacion frente al 100% de PAL).
- Dependencia de sandbox: el flujo PAL requiere ejecutar codigo generado en un entorno aislado con AST restringido; desplegarlo sin ese aislamiento introduce riesgo de seguridad.
- Sesgos: no se documentan evaluaciones de sesgo; al estar entrenado con datos sinteticos y destilados de un unico profesor, puede heredar sesgos de ese profesor y del curriculo de referencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo base Gemma 3 esta sujeto a los terminos de Google, que deben respetarse adicionalmente.
- Procedencia: modelo publicado por un usuario individual (0 descargas, 0 likes en el momento de la ficha), sin revision independiente; los resultados de 100% provienen de la propia model card y deben tratarse con cautela hasta su replicacion.
- Sin vision ni audio: la torre multimodal del base esta desactivada (`text_only=True`), por lo que no procesa imagenes.
- Fecha de creacion futura en los metadatos (2026-12-01), lo que sugiere que la informacion debe contrastarse con la version vigente del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orson-krennic/gemma3-4b-ukrainian-math-hw4
- Modelo complementario del ensemble: https://huggingface.co/orson-krennic/mamaylm-ukrainian-math-hw4
- Modelo base cuantizado: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/google/gemma-3-4b-it
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-4B
- Competicion Kaggle UCU AI 2026 HW4: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026/
- Unsloth: https://github.com/unslothai/unsloth
- TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
