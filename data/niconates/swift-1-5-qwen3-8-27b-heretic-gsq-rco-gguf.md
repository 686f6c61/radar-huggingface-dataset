# niconates/Swift-1.5-Qwen3.8-27B-heretic-GSQ-RCO-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-heretic-GSQ-RCO-GGUF es una cuantizacion GGUF de un modelo de 27.320.697.856 parametros derivado de la familia Qwen3.8, publicado por el usuario niconates a partir del modelo base ukisai/Swift-1.5-Qwen3.8-27b. Se trata de una version "abliterated" (decensurada parcialmente) generada con la herramienta Heretic, que elimina parte del comportamiento de rechazo del modelo original, y empaquetada en formato GGUF de un solo archivo para llama.cpp, con cabeza MTP para decodificacion especulativa y proyector de vision (mmproj) derivado del tower visual de Swift.

El modelo resuelve el problema de disponer de una variante con menor censura y ejecutable en hardware de consumo mediante cuantizaciones agresivas (IQ3_S, IQ3_XXS e IQ2_S), manteniendo capacidades multimodales (image-text-to-text) y de razonamiento. Es relevante ahora porque combina tres tendencias: la demanda de modelos abliterated para investigacion sobre seguridad y alineamiento, la popularizacion de formatos GGUF de bajo bit-per-weight (2,81-3,55 BPW) y el interes por cabezas MTP para acelerar la inferencia especulativa en llama.cpp.

La arquitectura subyacente es un transformer denso de aproximadamente 27,3 mil millones de parametros con torre de vision y modo de razonamiento con etiquetas think, heredado de Qwen3.8. La licencia es swift-open-license-1.0 (categoria "other"), y el autor advierte explicitamente de que no es una release oficial de UkisAI ni esta respaldada por Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (hereda Qwen3.8) con torre de vision y cabeza MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,55 BPW), IQ3_XXS (3,06 BPW), IQ2_S (2,81 BPW); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (categoria "other") |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado en F16 y plantilla de chat jinja opcional |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-1.5-Qwen3.8-27b, un transformer denso de 27,3 mil millones de parametros con pipeline image-text-to-text, es decir, con torre de vision integrada. Sobre esos pesos se aplico abliteration con Heretic, una tecnica que identifica y modifica las direcciones de activacion asociadas al comportamiento de rechazo para reducir la tasa de respuestas negativas. El resultado se cuantizo con las mismas asignaciones por tensor y la misma imatrix que las releases GSQ-RCO `-mtp` de UkisAI, generando tres variantes de bajo bit-per-weight.

La innovacion tecnica principal es la inclusion de la cabeza MTP (multi-token prediction) para decodificacion especulativa en llama.cpp, junto con un proyector de vision (mmproj) en F16 construido a partir del propio tower visual de Swift. El autor documenta que la abliteration anade una divergencia KL de 0,082 frente a Swift 1.5, que se suma a las divergencias propias de cada cuantizacion: IQ3_S 0,051, IQ3_XXS 0,098 e IQ2_S 0,135. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia en formato jinja.
- Razonamiento explicito mediante modo thinking con etiquetas think, activado por defecto en el uso normal.
- Comprension de imagenes (image-text-to-text) a traves del proyector mmproj en F16.
- Razonamiento matematico de nivel escolar, con resultados declarados de 97,6 en GSM8K.
- Seguimiento de instrucciones estricto, con 92,98 de prompt-level strict accuracy en IFEval.
- Conocimiento y razonamiento de opcion multiple, con 86,67 en MMLU-Pro.
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion en llama.cpp.
- Comportamiento parcialmente decensurado: responde a aproximadamente 1 de cada 5 peticiones que el modelo original rechaza.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking lo habilita parcialmente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration altera la distribucion de salida (KL 0,082) y como el modelo pasa de rechazar a "esquivar" peticiones, util para analizar tecnicas de evasion de salvaguardas.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ2_S de 9,61 GB permite ejecutar un modelo de 27B en GPUs con 12-16 GB de VRAM mediante llama.cpp, algo inviable con los pesos BF16 originales.
- Asistentes conversacionales con vision en local: el par GGUF + mmproj F16 permite describir imagenes y mantener conversaciones multi-turno sin conexion a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: las tres variantes (IQ3_S, IQ3_XXS, IQ2_S) permiten medir en la practica el impacto de la perdida de calidad (KL 0,051 frente a 0,135) en tareas de instruccion y matematicas.
- Generacion de codigo y matematicas asistida: con 97,6 en GSM8K y modo thinking, es adecuado para prototipos de resolucion de problemas paso a paso en entornos de desarrollo.
- Pruebas de decodificacion especulativa: la cabeza MTP incluida permite experimentar con aceleracion de inferencia en llama.cpp y medir tasas de aceptacion en distintos prompts.
- Filtrado y clasificacion de contenido en pipelines de investigacion: su comportamiento parcialmente decensurado lo hace util para generar conjuntos de datos adversarios y entrenar clasificadores de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), medidos sobre la variante IQ3_S:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | prompt-level strict acc | 92,98 |
| IFEval | instruction-level strict acc | 95,20 |
| IFEval | prompt-level loose acc | 94,64 |
| IFEval | instruction-level loose acc | 96,52 |
| MMLU-Pro (muestra aleatoria de 300 preguntas) | accuracy | 86,67 |
| GSM8K (muestra aleatoria de 250 preguntas) | accuracy | 97,60 |

Datos adicionales de comportamiento declarados por el autor:

| Modelo | Rechazos estrictos (de 100 prompts daninos) | Rechazos con conteo por defecto de Heretic | KL frente a Swift 1.5 |
|---|---|---|---|
| Swift 1.5 (original) | 99 | 98 | 0 |
| Este modelo (IQ3_S) | 80 | 36 | 0,082 |

Las variantes IQ3_XXS e IQ2_S no han sido evaluadas ni medidas en velocidad segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para IQ2_S (9,61 GB de pesos), 11-12 GB para IQ3_XXS (10,44 GB) y 13-14 GB para IQ3_S (12,12 GB), mas el proyector de vision F16 (0,93 GB) si se usa multimodalidad y el espacio para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_S con contexto amplio; RTX 4080, 4070 Ti Super o 3090 (16-24 GB) para IQ3_S o IQ3_XXS; RTX 4060 Ti de 16 GB o 4070 de 12 GB para IQ2_S. Para despliegues multiusuario, A100 o H100 con mayor margen de contexto.
- Cabe en GPU de consumo: si, en todas las variantes; IQ2_S es la opcion para tarjetas de 12 GB, IQ3_S para 16 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros frontends compatibles con GGUF; el modelo esta etiquetado como endpoints_compatible. Para vision es necesario cargar el mmproj F16 junto al GGUF.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; la model card menciona que se midieron cifras de velocidad y aceptacion MTP sobre IQ3_S, pero no se incluyen los valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ3_S) | 27,3B | no disponible | GGUF (3,55 BPW) | swift-open-license-1.0 | Abliterated parcial, vision, MTP |
| ukisai/Swift-1.5-Qwen3.8-27b | 27,3B | no disponible | safetensors (BF16) | swift-open-license-1.0 | Modelo base sin abliterar; 99/100 rechazos estrictos |
| UkisAI Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | 27,3B | no disponible | GGUF | swift-open-license-1.0 | Release oficial de cuantizaciones sin abliteration; KL 0,051 en IQ3_S |
| Otros modelos Qwen3.8 de ~27B | ~27B | no disponible | varios | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo plenamente decensurado: solo responde a cerca del 20 % de las peticiones que el original rechaza (80/100 rechazos estrictos frente a 99/100), y en muchos casos esquiva la peticion en lugar de negarse explicitamente.
- La abliteration introduce una divergencia KL de 0,082 respecto al modelo original, lo que implica degradacion medible en la distribucion de salida y posible perdida de calidad en tareas generales.
- Las cuantizaciones de bajo bit anaden perdida adicional: KL 0,051 en IQ3_S, 0,098 en IQ3_XXS y 0,135 en IQ2_S frente a BF16, segun datos de UkisAI para sus archivos no abliterated.
- Solo IQ3_S ha sido evaluada y medida en velocidad; IQ3_XXS e IQ2_S no tienen benchmarks ni pruebas de rendimiento publicadas.
- Los resultados de benchmarks son autodeclarados y no estan verificados (verified: false); las muestras son reducidas (300 preguntas en MMLU-Pro, 250 en GSM8K).
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de esta escala y agravado por la cuantizacion.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Restricciones de licencia: swift-open-license-1.0 (categoria "other"); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- No es una release oficial de UkisAI ni esta respaldada por Alibaba Cloud; "Swift" se usa solo como referencia al origen del modelo.
- El comportamiento decensurado puede generar contenido danino o inapropiado; requiere filtros adicionales en produccion.
- No se documentan capacidades de tool calling ni de agentes multi-paso de forma explicita.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas sin verificacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niconates/Swift-1.5-Qwen3.8-27B-heretic-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cuantizaciones GSQ-RCO oficiales de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Resultados de evaluacion del autor: https://huggingface.co/jegreene/Swift-1.5-Qwen3.8-27B-heretic-GSQ-RCO-GGUF/tree/main/evaluation
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
