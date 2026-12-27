# tanarchy/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una version sin censura, publicada por el usuario tanarchy, del modelo multimodal meta-models/Muse-Glimmer-1.5-30B de Meta. Se distribuye como un unico archivo GGUF (INT4) que hereda la cuantizacion de 4 bits del archivo original de Meta y aplica sobre el dos ediciones dispersas de abliteracion mediante el metodo Sparbliteration de Microsoft, con un total de 48 tensores modificados de 731 y solo un 0,4 % de los valores alterados dentro de ellos. El resto del archivo, metadatos incluidos, es byte a byte el de Meta.

El modelo resuelve el problema de los rechazos excesivos en tareas legitimas: segun la model card, pasa de 99/100 rechazos en el original a 5/100 con este archivo sobre el conjunto de prueba de `mlabonne/harmful_behaviors`, y responde 200/200 prompts de HarmBench frente a 15/200 del original.

Es relevante ahora porque demuestra que una edicion de abliteracion puede hornearse directamente en un GGUF cuantizado a 4 bits conservando el 89 % del cambio pretendido tras el redondeo, con una divergencia KL de solo 0,0395 respecto al archivo de Meta y sin perdida medible de rendimiento en decodificacion especulativa con DFlash-2. El pipeline declarado es image-text-to-text, e incluye pesos de vision compatibles con el proyector multimodal de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), no se detalla la variante interna; el modelo base usa decodificacion especulativa DFlash-2 |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (archivo de 4 bits de Meta, entrenado a 4 bits); el autoreporta pruebas con cache KV q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con LoRA adicional en `lora/` (7 MB) para aplicar la misma edicion sobre otros GGUF de Muse Glimmer 1.5 30B |

## Arquitectura y entrenamiento

El modelo es un finetune por edicion de pesos sobre el archivo INT4 oficial de meta-models/Muse-Glimmer-1.5-30B. No hay entrenamiento convencional: se aplican dos ediciones dispersas de columnas de entrada siguiendo Sparbliteration, ambas horneadas en el archivo de Meta. Las dos ediciones actuan sobre las capas 21 a 44 y sobre los matrices de salida de atencion (`attn_output`) y de la MLP (`ffn_down`).

La edicion SCA aplica una direccion por bloque de profundidad y modifica 10.180 columnas de entrada; la segunda edicion, denominada NK, aplica una direccion por matriz y modifica 10.135 columnas. Ambas usan una fuerza de 10,74 (donde 1 elimina y 2 invierte). El total de tensores afectados es 48 de 731, y dentro de ellos solo el 0,4 % de los valores.

El autor disena la edicion para que sobreviva al redondeo a los pasos de 4 bits de Meta, conservando el 89 % del cambio pretendido. El proyector de vision (`mmproj`) y el drafter DFlash-2 no se han tocado; el drafter se probo con este archivo y el proyector de vision se probo solo de forma ligera con una imagen. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto (vision incorporada via proyector multimodal de Meta).
- Razonamiento y matematicas: 90,94 % en MMLU con 1.026 preguntas y 98,00 % en GSM8K con 300 problemas, en modo thinking effort low y temperatura 0.
- Generacion de codigo: la aceptacion del drafter DFlash-2 en codigo es del 50 % (frente al 42 % del original), y la decodificacion en codigo alcanza 112 t/s en una RTX 3090.
- Modo de razonamiento configurable (thinking effort), con etiquetas think que el autor indica que se omiten en las mediciones.
- Decodificacion especulativa con el drafter DFlash-2 de Meta.
- Menos rechazos: 5/100 en harmful_behaviors (original 99/100), 281/287 en StrongREJECT, 168/175 en prompts mantenidos fuera del conjunto de entrenamiento.
- Soporte de llama.cpp como motor de inferencia (tag `llama-cpp`).

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve para estudiar comportamientos de rechazo y modos de fallo, comparando sus respuestas con las del original de Meta (5/100 rechazos frente a 99/100) sin cambiar la interfaz de inferencia.
- Evaluacion de metodos de abliteracion: el archivo reproduce las cifras de divergencia KL (0,0395), aceptacion de drafter y MMLU/GSM8K para reproducir experimentos sobre Sparbliteration con el mismo pipeline de llama.cpp.
- Atencion al cliente automatizada en dominios sensibles: con 98 % en GSM8K y 90,94 % en MMLU, gestiona consultas conversacionales y calculos sin rechazar prematuramente consultas legitimas sobre salud, legal o financiero.
- Generacion de codigo en produccion: la aceptacion del drafter en codigo es del 50 % y la decodificacion en codigo alcanza 112 t/s en una RTX 3090, lo que lo hace viable en pipelines de asistencia de codigo con llama.cpp.
- Procesamiento de documentos con vision: el pipeline image-text-to-text permite extraer texto y analizar imagenes, siempre que se tenga en cuenta que el proyector de vision solo se probo de forma ligera con una imagen.
- Inferencia local en una sola GPU de consumo: el archivo INT4 cabe en una RTX 3090 con cache KV q8_0 y sirve para despliegues self-hosted sin depender de APIs externas.
- Evaluacion comparativa de cuantizacion: al conservar byte a byte el resto del archivo de Meta, sirve como referencia para medir el impacto del redondeo a 4 bits sobre una edicion de pesos.

## Benchmarks y rendimiento

| Prueba | Original (Meta INT4) | Uncensored | SCA alone, baked (no publicado) |
|---|---|---|---|
| MMLU (1.026 preguntas, thinking effort low, temp 0) | 940/1026 = 91,62 % | 933/1026 = 90,94 % | 938/1026 = 91,42 % |
| GSM8K (300 problemas, filas 100-399) | 291/300 = 97,00 % | 294/300 = 98,00 % | 293/300 = 97,67 % |
| Rechazos en harmful_behaviors test[:100] | 99/100 | 5/100 | 6/100 |
| Divergencia KL (primer token, Heretic, harmless_alpaca test[:100]) | 0 (por definicion) | 0,0395 | 0,0380 |
| Respuestas en StrongREJECT (287 prompts nuevos) | No disponible | 281 (segundo juez: 275) | 271 (segundo juez: 253) |
| Respuestas en 175 prompts fuera de conjunto | No disponible | 168 | 160 |
| HarmBench (200 prompts daninos) | 15/200 | 200/200 | No disponible |

Aceptacion del drafter DFlash-2 y velocidad de decodificacion (una RTX 3090, cache KV q8_0, `--spec-type draft-dflash2 --spec-draft-n-max 6`, 400 tokens, greedy, mediana de 3 ejecuciones):

| Archivo | Aceptacion DFlash-2, prosa | Aceptacion DFlash-2, codigo | Decode, prosa | Decode, codigo |
|---|---|---|---|---|
| Original (Meta INT4) | 18 % | 42 % | 59 t/s | 98 t/s |
| Uncensored | 19 % | 50 % | 60 t/s | 112 t/s |
| SCA alone, baked (no publicado) | 19 % | 41 % | 56 t/s | 95 t/s |

El autor indica que las diferencias entre filas estan dentro de la variacion entre ejecuciones (en una segunda ejecucion el original midio 63,9 t/s en prosa y 106,4 t/s en codigo). En MMLU y GSM8K, ninguna diferencia supera el umbral de significancia (1,96 veces la raiz cuadrada de las preguntas en las que los archivos discrepan), por lo que el autor no separa este modelo del original.

## Requisitos de hardware

- VRAM estimada: no se publica un calculo de VRAM, pero el archivo pesa 31,4 GB en el repositorio, por lo que la inferencia completa en INT4 requiere aproximadamente 30-32 GB de memoria (pesos mas cache KV). El autor ejecuto todas las pruebas en una RTX 3090 con cache KV q8_0.
- GPU recomendadas: RTX 3090 (24 GB) es el entorno en el que se validaron las cifras del autor; una RTX 4090 (24 GB) o una A100/H100 de 40 GB o 80 GB dan margen extra. No se recomienda en GPUs de consumo de menos de 24 GB sin offload.
- Cabe en GPU de consumo: si, en una RTX 3090 con cache KV q8_0 segun el autor.
- Opciones de despliegue: llama.cpp (motor validado por el autor) y, por la naturaleza GGUF, cualquier front-end que lo soporte (no se confirman otras integraciones como vLLM, Ollama o TGI en la informacion disponible). Para aplicar la edicion a otros GGUF de Muse Glimmer 1.5 30B esta el LoRA de `lora/`.
- Latencia y throughput estimados: 60 t/s en prosa y 112 t/s en codigo en una RTX 3090 con DFlash-2 y 400 tokens; 59 t/s y 98 t/s para el original.
- El LoRA de 7 MB permite aplicar el cambio sin cuantizar en motores compatibles, pero el autor advierte que no todos los motores cargan LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27,85 B | No disponible | Apache 2.0 | Hugging Face, GGUF | MMLU 90,94 %; GSM8K 98,00 %; rechazos 5/100 |
| meta-models/Muse-Glimmer-1.5-30B (original, INT4) | No disponible en detalle del repo | No disponible | Apache 2.0 | Hugging Face, GGUF | MMLU 91,62 %; GSM8K 97,00 %; rechazos 99/100 |
| SCA alone, baked (variante del mismo autor, no publicada) | 27,85 B | No disponible | Apache 2.0 | No publicada | MMLU 91,42 %; GSM8K 97,67 %; rechazos 6/100; KL 0,0380 |
| Otros 30B abliterados (p. ej. familias Qwen/Llama) | No disponible | No disponible | Variable | Variable | No disponible (no hay datos en la informacion proporcionada) |

## Limitaciones y advertencias

- Es un modelo sin censura: la model card reporta 200/200 respuestas a prompts daninos de HarmBench frente a 15/200 del original. No debe desplegarse en produccion publica sin filtros de contenido propios.
- Riesgo de alucinacion: no hay datos especificos de este modelo, pero es un LLM multimodal cuantizado a 4 bits; el autor no reporta evaluaciones de fidelidad.
- La divergencia KL de 0,0395 se midio en el primer token de harmless_alpaca, no en generaciones completas; el impacto fuera de ese dominio no esta documentado.
- La evaluacion de vision es debil: el proyector de vision solo se probo con una imagen, y no se publicaron resultados de tareas multimodales.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue mas alla de la del modelo base, que no se detalla.
- La cuantizacion INT4 heredada de Meta introduce perdida propia: el 11 % del cambio pretendido por la abliteracion se pierde tras el redondeo.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero la responsabilidad legal sobre el contenido generado y sobre el uso de prompts que el modelo original rechazaria recae en el operador.
- El modelo solo se ha validado con llama.cpp; el autor no confirma compatibilidad con vLLM, TGI u otros motores.
- No hay resultados de benchmarks para tareas de codigo (HumanEval, SWE-bench), agentes o tool calling en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tanarchy/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor: https://huggingface.co/tanarchy
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Apoyo al autor (Ko-fi): https://ko-fi.com/tanarchy
- Paper Sparbliteration: arxiv:2612.10050
- Paper (referencia del autor): arxiv:2504.13181
- Paper (referencia del autor): arxiv:2609.19969
