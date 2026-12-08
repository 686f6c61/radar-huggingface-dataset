# phuongnt/VEHME-FERMAT

## Resumen

VEHME-FERMAT es un adaptador LoRA (PEFT) sobre el modelo vision-lenguaje VEHME, que a su vez se construye sobre Qwen2.5-VL-7B. Lo desarrolla el autor phuongnt y está orientado a la evaluacion automatica de soluciones matematicas manuscritas. Dado un enunciado, una solucion de referencia y una imagen de la respuesta manuscrita del estudiante, el modelo determina si el razonamiento es correcto y, cuando no lo es, localiza y describe la expresion o paso erroneo.

El modelo aborda dos tareas complementarias: deteccion de errores (Error Detection, ED) y localizacion de errores (Error Localization, EL). A diferencia de la correccion que solo compara la respuesta final, VEHME trabaja con trabajo manuscrito de multiples pasos con notacion y disposicion variadas. Esta version concreta es un ajuste fino de VEHME sobre un subconjunto del dataset FERMAT (ai4bharat/FERMAT).

La relevancia actual reside en que ofrece, con licencia abierta y pesos publicos, un rendimiento en deteccion de errores cercano a modelos propietarios en el benchmark AIHub (73,01% de accuracy frente a 73,00% de GPT-4o) y superior a todas las alternativas open source evaluadas. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL-7B con adaptador LoRA (PEFT); entrenamiento SFT + GRPO |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base VEHME se reporta como Qwen2.5-VL-7B, ~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B, un transformer multimodal que procesa imagenes y texto. Sobre esa base, VEHME introduce un pipeline de entrenamiento en dos fases: ajuste supervisado (SFT) con trazas de razonamiento destiladas y, a continuacion, Group Relative Policy Optimization (GRPO) con recompensas orientadas a la correccion de la evaluacion y a la localizacion del error. Ademas, incorpora un modulo de prompting visual consciente de expresiones (Expression-Aware Visual Prompting Module, EVPM) para mejorar la localizacion de expresiones manuscritas en disposiciones complejas.

VEHME-FERMAT es el resultado de aplicar ese esquema sobre un subconjunto del dataset FERMAT, especializado en soluciones manuscritas de matematicas. El adaptador se distribuye en formato PEFT (LoRA) sobre el modelo base phuongnt/VEHME, por lo que su huella en disco es reducida (0,3 GB) frente a los pesos completos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset mas alla de la referencia a FERMAT.

## Capacidades

- Evaluacion de soluciones matematicas manuscritas: interpreta imagenes de trabajo manuscrito sin requerir transcripcion a texto limpio.
- Deteccion de errores (ED): clasifica una solucion como correcta o incorrecta con etiqueta explicita.
- Localizacion de errores (EL): identifica y describe la expresion o paso erroneo cuando la solucion es incorrecta.
- Razonamiento orientado a retroalimentacion: genera una explicacion del razonamiento del estudiante junto con la evaluacion.
- Salida estructurada en XML con campos de razonamiento, correccion y localizacion.
- Procesamiento multimodal imagen-texto: acepta imagen del enunciado, respuesta de referencia en texto e imagen de la solucion del estudiante.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Correccion automatica de examenes de matematicas: el modelo recibe el enunciado, la solucion de referencia y la foto del examen manuscrito, y devuelve si el alumno acerto y donde fallo, reduciendo el tiempo de correccion manual en evaluaciones de gran volumen.
- Plataformas de aprendizaje adaptativo: integrado en un tutor digital, permite dar retroalimentacion inmediata al estudiante senalando el paso concreto en el que se equivoco, no solo la respuesta final.
- Deteccion de errores sistematicos en cohortes: al procesar lotes de soluciones manuscritas, permite agregar los tipos de error mas frecuentes y ajustar el material didactico en consecuencia.
- Evaluacion de cuadernos y deberes: analiza trabajo manuscrito de multiples pasos con notacion variada, adecuado para docentes que necesitan revisar tareas sin transcribir a mano.
- Investigacion en evaluacion educativa: sirve como linea base open source para comparar metodos de deteccion y localizacion de errores en matematicas manuscritas sobre los benchmarks AIHub y FERMAT.
- Asistencia a correctores humanos: el modelo propone una evaluacion y una localizacion del error que el docente revisa y confirma, actuando como filtro previo en flujos de correccion semiautomatica.
- Analisis de expresiones manuscritas complejas: gracias al modulo EVPM, es util en escenarios con disposiciones no lineales o notacion densa donde otros VLM fallan al localizar la expresion erronea.

## Benchmarks y rendimiento

Resultados reportados por el autor para VEHME-Qwen2.5-VL-7B (modelo base de este adaptador). Metricas en porcentaje.

Benchmark AIHub:

| Modelo | ED Acc | ED F1 | EL Acc | EL F1 |
|---|---:|---:|---:|---:|
| GPT-4o | 73,00 | 48,67 | 62,88 | 61,01 |
| GPT-4o-mini | 57,15 | 32,97 | 38,98 | 49,18 |
| Gemini-2.0-Flash | 75,40 | 50,30 | 67,40 | 65,73 |
| Gemini-2.5-Flash-Preview | 71,01 | 46,91 | 63,00 | 65,68 |
| Phi-4-multimodal-instruct | 38,57 | 29,39 | 35,93 | 21,33 |
| Qwen2.5-VL-7B-Instruct | 46,68 | 31,48 | 38,00 | 33,75 |
| Pixtral-12B | 52,67 | 31,69 | 32,20 | 38,35 |
| Llama-3.2-11B-Vision-Instruct | 19,49 | 18,58 | 44,78 | 5,62 |
| VEHME-Qwen2.5-VL-7B | 73,01 | 49,22 | 61,13 | 58,18 |

Benchmark FERMAT:

| Modelo | ED Acc | ED F1 | EL Acc | EL F1 |
|---|---:|---:|---:|---:|
| GPT-4o | 66,62 | 58,57 | 55,04 | 66,07 |
| GPT-4o-mini | 81,75 | 56,62 | 47,18 | 62,61 |
| Gemini-2.0-Flash | 75,22 | 43,13 | 64,24 | 75,13 |
| Gemini-2.5-Flash-Preview | 80,12 | 45,68 | 63,35 | 74,72 |
| Phi-4-multimodal-instruct | 36,20 | 22,33 | 16,91 | 15,15 |
| Qwen2.5-VL-7B-Instruct | 44,81 | 26,04 | 24,33 | 32,18 |
| Pixtral-12B | 41,39 | 25,56 | 10,53 | 3,52 |
| Llama-3.2-11B-Vision-Instruct | 32,49 | 22,15 | 21,07 | 22,67 |
| VEHME-Qwen2.5-VL-7B | 62,61 | 29,81 | 31,90 | 44,36 |

Hallazgos clave reportados: mejora de +26,33 puntos en ED accuracy y +23,13 en EL accuracy sobre AIHub respecto al modelo base Qwen2.5-VL-7B-Instruct; mejor rendimiento open source en ambos datasets y tareas; en AIHub, ED accuracy comparable a GPT-4o y cercana a Gemini-2.0-Flash. En FERMAT, los modelos propietarios mantienen ventaja. No se publican resultados especificos del adaptador VEHME-FERMAT por separado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo base de ~7B, la inferencia requiere cargar el modelo base completo. En precision bf16 se estiman del orden de 16-18 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues de produccion en bf16; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti Super) seria necesario cuantizar. No confirmado para este adaptador concreto.
- Opciones de despliegue: Transformers con `peft` y `qwen-vl-utils` segun la model card (ejemplo de inferencia con `Qwen2_5_VLForConditionalGeneration`); vLLM y TGI son opciones plausibles para el modelo base, aunque no se documentan explicitamente para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ED Acc (AIHub) | EL Acc (AIHub) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| VEHME-FERMAT (este adaptador) | ~7B (LoRA) | No disponible | No disponible por separado | No disponible por separado | CC BY-NC 4.0 | Hugging Face |
| VEHME-Qwen2.5-VL-7B | ~7B | No disponible | 73,01 | 61,13 | No disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7B | No disponible | 46,68 | 38,00 | No disponible | Hugging Face |
| Pixtral-12B | 12B | No disponible | 52,67 | 32,20 | No disponible | Hugging Face |
| Llama-3.2-11B-Vision-Instruct | 11B | No disponible | 19,49 | 44,78 | No disponible | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en el benchmark AIHub. No se dispone de datos de contexto ni de licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Idioma: el modelo esta entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Dominio restringido: disenado especificamente para matematicas manuscritas; su uso fuera de ese ambito no esta evaluado.
- Riesgo de alucinacion: al generar explicaciones y localizaciones, puede describir errores inexistentes o pasar por alto errores reales, especialmente en notacion ambigua o manuscritos de baja calidad.
- Rendimiento inferior a modelos propietarios en FERMAT: en ese benchmark, GPT-4o-mini y Gemini-2.0-Flash superan claramente al modelo en ED y EL.
- Dependencia del modelo base: requiere cargar phuongnt/VEHME (y este, Qwen2.5-VL-7B) para funcionar; el adaptador por si solo no es autosuficiente.
- No se documenta soporte de tool calling, agentes ni contexto largo, lo que limita su integracion en pipelines complejos.
- Validacion insuficiente en produccion: con 27 descargas y 1 like, la adopcion es muy baja y no hay evidencia de uso a escala.
- Fecha de creacion futura en los metadatos (2026-11-05), lo que sugiere que la informacion del repositorio debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phuongnt/VEHME-FERMAT
- Modelo base VEHME: https://huggingface.co/phuongnt/VEHME
- Dataset FERMAT: https://huggingface.co/datasets/ai4bharat/FERMAT
- Paper (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.1619/
- Sitio del proyecto: https://vehme.github.io/
- Codigo: https://github.com/phuongnt197/VEHME
