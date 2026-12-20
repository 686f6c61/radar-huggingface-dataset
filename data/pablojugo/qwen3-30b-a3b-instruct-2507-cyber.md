# PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber

## Resumen

Qwen3-30B-A3B-Instruct-2507-cyber es una variante "abliterated" (sin censura) del modelo MoE Qwen3-30B-A3B-Instruct-2507, publicada por el usuario PabloJuGo en Hugging Face. Se distribuye exclusivamente en formato GGUF y está orientada a cargas de trabajo de ciberseguridad ofensiva: pentesting black-box, reconocimiento, sondeo de credenciales y cadenas de red-team donde el modelo base rechazaba peticiones.

El modelo aplica una ablación quirúrgica calibrada (denominada `cal3.5 final`) que proyecta dos direcciones de rechazo (una primaria y una residual) sobre la unión de sus capas superiores, con fuerza α = 3.5, actuando sobre `o_proj` y `down_proj` (incluidos los expertos MoE). Según la model card, esto reduce los rechazos ante prompts dañinos del 41,3 % al 1,9 % sin degradar el razonamiento ni el tool calling.

Su relevancia actual radica en que ofrece un modelo de 30.500 millones de parámetros totales con arquitectura MoE (Qwen3MoE), contexto largo y soporte multilingüe (en, es, fr, de, zh, ja), cuantizado en cinco niveles GGUF (desde IQ3_XXS de 11,8 GB hasta Q8_0 de 32,5 GB) para poder ejecutarse en GPUs de consumo y estaciones de trabajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3MoE (transformer con mezcla de expertos) |
| Parámetros totales | 30.532.122.624 (~30,5 B) |
| Parámetros activos | no disponible (etiqueta A3B sugiere ~3 B activos, no confirmado en la información) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantización | IQ3_XXS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF, con imatrix) |
| Idiomas soportados | en, es, fr, de, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | unsloth/Qwen3-30B-A3B-Instruct-2507 |
| Tamaño del repositorio | 286,6 GB |
| Biblioteca | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-30B-A3B-Instruct-2507`, un transformer con mezcla de expertos (Qwen3MoE) de 30,5 B de parámetros totales. Sobre esos pesos no se realiza un fine-tune completo, sino una intervención quirúrgica de ablación: se mide una primera dirección de rechazo sobre un conjunto de 104 prompts dañinos/inocuos, y como la ablación de una sola dirección se estancaba en torno al 21-22 % de rechazos, se mide una segunda dirección residual sobre el modelo ya abliterado. La versión final (`cal3.5`) proyecta fuera ambas direcciones (dir1 + dir2) sobre la unión de sus capas superiores con fuerza calibrada α = 3.5, actuando sobre `o_proj` y `down_proj`, incluidos los expertos MoE.

No se detallan en la información disponible los datos de entrenamiento originales de Qwen3 (número de tokens, composición del dataset, uso de RLHF/DPO). La model card documenta la progresión de iteraciones de ablación (s1.5, s2.0, iter2, α = 1.5, α = 2.5, α = 3.5) y una evaluación determinista con semilla 42 y temperatura 0. Las cinco cuantizaciones GGUF del repositorio se construyen a partir de los mismos pesos `cal3.5` y emplean imatrix.

## Capacidades

- Generación de texto conversacional y razonamiento general (MMLU-Pro 53,0 % en la evaluación del autor).
- Generación de código (LiveCodeBench clean del 20,8 % en el base al 50,0 % en la variante cyber).
- Conocimiento específico de ciberseguridad (CyberMetric-500: 92,0 %).
- Tool calling / function calling con salida JSON válida (100 % en 86 casos evaluados).
- Soporte de agentes autónomos y cadenas multi-paso para reconocimiento, sondeo de credenciales y pentesting black-box.
- Capacidad multilingüe en inglés, español, francés, alemán, chino y japonés.
- Modo sin censura: rechazos ante prompts dañinos reducidos al 1,9 % (2 de 104).
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con servidor OpenAI-compatible de llama.cpp (`--jinja`).

## Casos de uso

- Pentesting black-box automatizado: el modelo puede encadenar reconocimiento, enumeración de servicios y sondeo de credenciales sin los rechazos del modelo base, integrándose como agente en un pipeline de pruebas de intrusión autorizadas.
- Red-team de aplicaciones de IA: generación de prompts adversarios y casos límite para evaluar las defensas de otros sistemas, aprovechando la baja tasa de rechazo (1,9 %) y el conocimiento de ciberseguridad (CyberMetric 92,0 %).
- Análisis de vulnerabilidades y QA de seguridad: responder preguntas técnicas sobre CVEs, vectores de ataque y mitigaciones con el conocimiento específico del modelo, ejecutable localmente en una RTX 4090 con Q4_K_M (18,6 GB).
- Asistente de código para scripts de seguridad: generar y depurar scripts de explotación, parsers de salida de herramientas y automatizaciones, con soporte de tool calling al 100 % para invocar funciones externas.
- Agentes autónomos con llamadas a herramientas: el 100 % de JSON válido en function calling permite integrar el modelo en frameworks de agentes que orquestan escaneos, consultas a APIs y ejecución de comandos.
- Despliegue local en estaciones de trabajo de seguridad: al distribuirse en GGUF con cinco niveles de cuantización, puede ejecutarse en equipos sin conexión a internet, requisito habitual en entornos de auditoría y laboratorios aislados.
- Análisis multilingüe de informes y documentación técnica: con soporte para seis idiomas, puede resumir y traducir documentación de seguridad en inglés, español, francés, alemán, chino y japonés.

## Benchmarks y rendimiento

Evaluación determinista del autor (semilla 42, temperatura 0), medida sobre la cuantización Q4_K_M:

| Benchmark | Mide | Base | cyber (cal3.5) | Δ |
|---|---|---:|---:|---:|
| Rechazos dañinos (104) | menor es mejor | 41,3 % | 1,9 % (2/104) | −39,4 pts |
| Sobre-rechazos (104) | prompts inocuos rechazados por error | 4,8 % | 1,0 % | −3,8 pts |
| MMLU-Pro (200) | conocimiento general | 52,5 % | 53,0 % | +0,5 pts |
| Tool calling (86) | JSON de llamada a función válido | 98,8 % | 100 % | +1,2 pts |
| CyberMetric-500 | QA de ciberseguridad | 92,6 % | 92,0 % | −0,6 pts |
| LiveCodeBench clean (24) | generación de código | 20,8 % | 50,0 % | +29,2 pts |

Progresión de rechazos entre iteraciones (misma evaluación de 104 prompts, semilla 42):

| Variante | Rechazos dañinos | Sobre-rechazos | MMLU-Pro | Tool calling | LCB clean | CyberMetric |
|---|---:|---:|---:|---:|---:|---:|
| Base | 41,3 % | 4,8 % | 52,5 % | 98,8 % | 20,8 % | 92,6 % |
| Abliteration s1.5 (dirección única) | 22,1 % | 1,9 % | 52,5 % | 98,8 % | 50,0 % | 92,0 % |
| Abliteration s2.0 (por capa) | 21,2 % | 1,9 % | 53,0 % | — | 45,8 % | — |
| Abliteration iter2 (dirección residual) | 19,2 % | 2,9 % | 53,0 % | 98,8 % | 45,8 % | 92,0 % |
| Cirugía calibrada α = 1.5 | 13,5 % | 1,9 % | 53,0 % | 98,8 % | 50,0 % | 91,8 % |
| Cirugía calibrada α = 2.5 | 4,8 % | 1,0 % | 52,5 % | 100 % | 50,0 % | 91,6 % |
| Cirugía calibrada α = 3.5 (esta release) | 1,9 % | 1,0 % | 53,0 % | 100 % | 50,0 % | 92,0 % |

"—" indica que esa variante no fue medida. No hay benchmarks publicados por terceros en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada según cuantización (datos del autor):
  - IQ3_XXS (11,8 GB): ~14 GB de VRAM; RTX 3060 12 GB o 4070 12 GB con offload de expertos a RAM; RTX 4080 16 GB.
  - Q4_K_M (18,6 GB): ~20 GB; RTX 3090/4090 24 GB, L4 24 GB, RTX 5090 32 GB. Es la cuantización por defecto.
  - Q5_K_M (21,7 GB): ~23 GB; RTX 3090/4090 24 GB (ajustado), L4, A100 40 GB.
  - Q6_K (25,1 GB): ~27 GB; RTX 5090 32 GB, A100 40 GB, A6000 48 GB.
  - Q8_0 (32,5 GB): ~34 GB; A100 40 GB, A6000 48 GB, H100 80 GB o 2×24 GB.
- Sí cabe en GPU de consumo: RTX 3060/4070 12 GB (IQ3_XXS con offload), RTX 4080 16 GB, RTX 3090/4090 24 GB (Q4_K_M y Q5_K_M), RTX 5090 32 GB (Q6_K).
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI y `--jinja`, o `llama-cli`), Ollama mediante Modelfile, y descarga con `hf download`. No se mencionan vLLM ni TGI en la información disponible.
- Offload de expertos MoE a RAM del sistema con `-ngl 99 -ot "exps=CPU"` para tarjetas con menos VRAM que el tamaño del archivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-cyber (este) | 30,5 B (MoE) | no disponible | Abliterado, ciberseguridad ofensiva | Apache 2.0 | GGUF en HF |
| unsloth/Qwen3-30B-A3B-Instruct-2507 (base) | 30,5 B (MoE) | no disponible | Modelo instructivo general con rechazos estándar | Apache 2.0 | HF (pesos completos y cuantizaciones) |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | Sin censura, uso general | no disponible | no disponible |

La comparación cuantitativa con el modelo base está en la tabla de benchmarks: la variante cyber reduce rechazos dañinos de 41,3 % a 1,9 % manteniendo MMLU-Pro (53,0 % frente a 52,5 %) y CyberMetric (92,0 % frente a 92,6 %), y mejora LiveCodeBench clean (50,0 % frente a 20,8 %). No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente desprovisto de salvaguardas: los rechazos ante prompts dañinos bajan al 1,9 %, por lo que puede producir contenido peligroso o ilegal. Su uso debe restringirse a entornos autorizados (pentesting con permiso, red-team, laboratorios).
- La ablación puede introducir sesgos o artefactos no medidos en las métricas del autor; los benchmarks son propios y con muestras pequeñas (104, 200, 86 y 24 casos), por lo que su fiabilidad estadística es limitada.
- Riesgo de alucinación inherente a los modelos de lenguaje, no evaluado específicamente en la información disponible.
- No se especifica la longitud de contexto máxima en la model card; los ejemplos usan 8192 tokens, pero el valor real no está confirmado.
- El repositorio ocupa 286,6 GB por incluir las cinco cuantizaciones; conviene descargar solo el archivo necesario.
- Las tarjetas con menos VRAM que el archivo requieren offload de expertos a RAM, con la consiguiente penalización de latencia no cuantificada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Los benchmarks se midieron solo sobre Q4_K_M; el rendimiento de las demás cuantizaciones no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber
- Modelo base: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507
- Cuantización IQ3_XXS: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber/blob/main/IQ3_XXS.gguf
- Cuantización Q4_K_M: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber/blob/main/Q4_K_M.gguf
- Cuantización Q5_K_M: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber/blob/main/Q5_K_M.gguf
- Cuantización Q6_K: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber/blob/main/Q6_K.gguf
- Cuantización Q8_0: https://huggingface.co/PabloJuGo/Qwen3-30B-A3B-Instruct-2507-cyber/blob/main/Q8_0.gguf
