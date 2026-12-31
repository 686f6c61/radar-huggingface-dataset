# Spagyria/Nemotron-Cascade-3-30B-A3B-8GB-HEALED

## Resumen

Nemotron-Cascade-3-30B-A3B-8GB-HEALED es una version cuantizada y "reparada" del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario Spagyria. El modelo original es un hibrido de espacio de estados (Mamba-2) y mezcla de expertos (MoE) orientado a razonamiento multi-dominio, codigo y matematicas; esta variante lo comprime desde unos 63,16 GB en BF16 hasta un payload activo de 7,983 GB.

La propuesta tecnica consiste en empaquetado de pesos con reticulos E8 de 8 dimensiones (rotacion Hadamard-Walsh-Sign de grupo 256) y una fase posterior de "gentle healing" (ajuste no punitivo de calibracion) documentada en dos repositorios de GitHub del autor. El objetivo declarado es que el modelo quepa y se ejecute integramente en una unica GPU de 16 GB (o una T4 de Colab) con una decodificacion rapida.

Su relevancia actual es doble: por un lado, permite ejecutar un modelo MoE hibrido de gran tamano en hardware de consumo; por otro, el modelo usa una licencia propia no estandar (OpenMDW-1.1 con una clausula adicional "The Process Scale v3.4"), lo que exige revision legal antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 capas de backbone (23 bloques Mamba-2 selective-scan, 23 bloques MoE ReLU2 con 128 expertos enrutados + 1 experto compartido, 6 bloques de atencion GQA 16:1 sin posicional) |
| Parametros totales | No disponible de forma directa; los metadatos del Hub indican 7.477.004.608 parametros almacenados en los pesos del repo (empacados en 8 bits). El nombre del modelo sugiere ~30B totales, y la model card indica 63.156.689.416 bytes en BF16 |
| Parametros activos | 3B aproximados segun el sufijo A3B del nombre (dato no detallado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits con empaquetado en reticulos E8; sin datos de otros niveles (4-bit, GGUF, etc.) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1-with-the-process-scale-v3.4-traveling-runtime (licencia personalizada derivada de OpenMDW-1.1) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base nvidia/Nemotron-Labs-Cascade-3-30B-A3B: un hibrido de Mamba-2 (selective state space) y mezcla de expertos con activacion ReLU al cuadrado, mas un bloque de atencion con agrupacion 16:1 sin codificacion posicional (NoPE). Segun la model card, el modelo base incorpora un ciclo de aprendizaje por refuerzo multi-dominio ("Cascade-RL").

Sobre esa base, el modelo aqui descrito aplica una cuantizacion agresiva de 8 bits con rotacion Signed-FWHT-128/64 y empaquetado en reticulos E8 de grupo 256, disenada para evitar la rotura de las trayectorias recurrentes de Mamba-2 y de los expertos dispersos ReLU2 que, segun el autor, provocaria una cuantizacion uniforme de bajo bit. Ademas, aplica una fase llamada "gentle healing" para corregir la sobre-agudizacion de logits y los valores atipicos post-RL.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del conjunto de datos ni si hubo RLHF/DPO sobre esta variante cuantizada; solo se mencionan los datasets de evaluacion (HumanEval, MBPP, GSM8K, MMLU).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento matematico y resolucion de problemas, con modo de "pensamiento" (etiquetas think) activable mediante prompt.
- Generacion y correccion de codigo (datos de evaluación en HumanEval, HumanEval+ y MBPP).
- Conocimiento general y respuesta a preguntas (evaluado en MMLU).
- Arquitectura MoE con 128 expertos enrutados mas uno compartido, lo que permite un coste de inferencia reducido al activar solo una fraccion de expertos por token.
- Inferencia en una unica GPU de 16 GB, con arranque en frio de ~4 segundos segun el autor.
- No se documentan tool calling, function calling, uso de agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede autocompletar y explicar codigo con una ventana de contexto no confirmada, pero su evaluacion en HumanEval (96,88% pass@1) y MBPP (75% pass@1) sugiere buena calidad para generar funciones y corregir errores en un IDE o CLI.
- Razonamiento matematico en entornos educativos: con el modo de pensamiento activado obtiene 62,5% en GSM8K, por lo que resulta util para tutoria interactiva paso a paso en una GPU de consumo o incluso en una T4 de Colab.
- Prototipado de agentes y pipelines multi-paso: la arquitectura Mamba-2/MoE esta pensada para secuencias largas y bajo coste de atencion, lo que facilita experimentos con cadenas de razonamiento locales antes de escalar a infraestructura mayor.
- Evaluacion de tecnicas de compresion: investigadores interesados en reticulos E8 y rotaciones Hadamard pueden reproducir y comparar el metodo "The Process" frente a cuantizaciones uniformes, usando los repos de GitHub como referencia.
- Pruebas de cuantizacion en produccion educativa o de investigacion: al ejecutarse en 8,765 GB de VRAM residente (9,470 GB en pico) segun el autor, permite desplegar un modelo de ~30B en laboratorios con GPUs RTX 4080/4090 de 16-24 GB.
- Experimentos de calibracion y "healing": la model card documenta problemas de sobreconfianza (ECE del 20,61% en 0-shot) y su correccion, por lo que el modelo sirve como caso de estudio para medir calibracion de logits tras cuantizacion.

## Benchmarks y rendimiento

Los resultados publicados en el model-index de la model card (auto-declarados por el autor, sin verificacion independiente) son los siguientes:

| Dataset | Metrica | Valor |
|---|---|---|
| HumanEval (Matched 448t) | pass@1 | 96,88% |
| HumanEval+ (80x EvalPlus Assertions, Matched 448t) | pass@1 | 93,75% |
| MBPP Sanitized (0-shot, Matched 448t) | pass@1 | 75,00% |
| MMLU-64 (think activado, Matched 448t) | Accuracy | 65,62% |
| GSM8K-32 (think activado, Matched 448t) | Accuracy | 62,50% |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares ni cifras de latencia o throughput absolutas, salvo la estimacion del autor de ~13x de aceleracion frente a streaming BF16 por PCIe y un arranque en frio de 4,01 segundos.

## Requisitos de hardware

- VRAM estimada: 8,765 GB residente tras el arranque y 9,470 GB en pico durante la decodificacion, segun la model card.
- GPU recomendadas por el autor: una unica GPU de consumo de 16 GB (se menciona explicitamente 16 GB) o una NVIDIA T4 de 14,56 GiB (Colab gratuito).
- Cabe en GPU de consumo: si, en tarjetas con al menos 10 GB de VRAM; en RTX 4080/4090 y T4 segun los datos del autor.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato es safetensors, no GGUF).
- Latencia y throughput: no disponibles de forma absoluta; el autor afirma ~13x mas rapido que el BF16 transmitido por PCIe en una sola GPU, con arranque de 4,01 segundos.
- Reduccion de tamano: 7,983 GB de payload activo frente a 63,16 GB en BF16 (factor 7,9116x) y 17,5 GB en NVFP4 (factor 2,192x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spagyria/Nemotron-Cascade-3-30B-A3B-8GB-HEALED | ~30B totales (3B activos segun nombre) | No disponible | Propietaria derivada de OpenMDW-1.1 | Hugging Face | Cuantizado a 8 bits con E8 y healing; 0 descargas y 0 likes en el momento de la ficha |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~30B (A3B) | No disponible | OpenMDW-1.1 | Hugging Face (NVIDIA) | Modelo base sin cuantizar; ~63,16 GB en BF16 |
| Otros modelos MoE de ~30B (p. ej. familias abiertas tipo Qwen3 o Mixtral) | Variable | No disponible | Variable (Apache-2.0, MIT, etc.) | Hugging Face | No se dispone de datos comparativos directos en la informacion proporcionada |

No se han encontrado comparaciones detalladas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La model card advierte de sobre-agudizacion de logits en el modelo base (ECE de 20,61% en 0-shot) y de valores atipicos en los canales de los expertos tras RL multi-dominio; aunque el "healing" busca corregirlo, no hay validacion independiente.
- Los benchmarks son auto-declarados por el autor, no verificados, y con configuraciones de evaluacion especificas (448 tokens, think activado en MMLU y GSM8K) que pueden no reflejar el uso real.
- La licencia "openmdw-1.1-with-the-process-scale-v3.4-traveling-runtime" no es una licencia abierta estandar: incluye clausulas de escala y una tier gratuita (hasta 500 GB / 250 H100 segun el autor), ademas de patentes declaradas (NO 20261750). Es imprescindible revision legal antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad no ha validado la calidad ni la reproducibilidad del empaquetado.
- No se documentan opciones de despliegue maduras (vLLM, llama.cpp, Ollama) para el formato safetensors cuantizado con E8: la integracion puede requerir codigo especifico del autor.
- Riesgo de alucinacion propio de modelos de ~30B con evaluacion limitada en MMLU (65,62%) y GSM8K (62,50%); no se recomienda para tareas de alta precision sin verificacion externa.
- Al ser una cuantizacion de 8 bits sobre un MoE hibrido, puede haber degradacion no medida en contextos largos o en tareas fuera de los benchmarks reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spagyria/Nemotron-Cascade-3-30B-A3B-8GB-HEALED
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- GitHub The Process — Part B (compresion E8): https://github.com/Spagyria-space/the-process-part-b
- GitHub The Process — Part A (gentle healing, Apache-2.0): https://github.com/Spagyria-space/the-process-part-a
- Paper de The Process — Part A (PDF): https://github.com/Spagyria-space/the-process-part-a/blob/main/paper/The_Process_Part_A_Reversing_Punitive_Training_Damage.pdf
- Licencia 3 tiers: https://github.com/Spagyria-space/the-process-part-b/blob/main/LICENSE_3TIER_THE_PROCESS.md
- Patentes: https://github.com/Spagyria-space/the-process-part-b/blob/main/PATENTS.md
- Aviso de licencia: https://huggingface.co/Spagyria/Nemotron-Cascade-3-30B-A3B-8GB-HEALED/blob/main/LICENSE_NOTICE.md
