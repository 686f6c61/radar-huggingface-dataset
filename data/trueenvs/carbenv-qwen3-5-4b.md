# TrueEnvs/carbenv-qwen3.5-4b

## Resumen

CarbEnv Qwen3.5-4B es un ajuste fino del modelo Qwen3.5-4B de Alibaba, desarrollado por TrueEnvs, orientado al conteo de carbohidratos en comidas mediante consulta a la tabla de alimentos del USDA. A diferencia de un modelo genérico que estima un total de memoria, este modelo aprende a ejecutar un protocolo de tool calling: abre cada alimento en la tabla, recupera su valor nutricional y suma los resultados, replicando el procedimiento de un dietista. El modelo tiene 4.539 millones de parámetros, ventana de contexto no especificada en la información disponible y se distribuye con licencia Apache 2.0.

El modelo se entrenó con AutoScientist sobre Adaption con 37.497 pasos de tool calling en inglés, inglés indio y siete idiomas indios adicionales, empleando LoRA de rango 16 fusionado en los pesos base. Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en una tarea verificable: pasa del 54,9% al 96,0% de pass@1 en inglés, del 44,8% al 89,7% en hindi y del 51,2% al 92,7% en inglés indio. El modelo se presenta explícitamente como apoyo a la decisión, no como consejo de dosificación.

La ficha se basa únicamente en la model card y los metadatos públicos del repositorio. Los datos de arquitectura interna, composición exacta del dataset de entrenamiento y detalles del proceso de alineación no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; se menciona una build de 8 bits en MLX para la evaluación |
| Idiomas soportados | en, hi, bn, te, mr, ml, kn, gu, pa (inglés, hindi, bengalí, telugu, maratí, malabar, canarés, guyaratí, panyabí) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4,54 mil millones de parámetros, y se ajusta mediante LoRA de rango 16 que posteriormente se fusiona en los pesos base. El entrenamiento se realizó con AutoScientist sobre Adaption y comprende 37.497 pasos de tool calling en el entorno CarbEnv, un entorno de refuerzo cuyo reward verifica el trabajo: solo cuenta como acierto si los alimentos consultados suman el total declarado y este queda dentro de un margen de 7,5 g. El dataset de entrenamiento combina inglés, inglés indio y siete idiomas indios, con filas traducidas que resultan críticas: eliminarlas cuesta 19 puntos en hindi.

El protocolo de interacción es texto plano: un prompt por paso y respuestas con líneas del tipo `<call>{"name": ..., "arguments": {...}}</call>`. La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende a abrir cada alimento antes de sumar, en lugar de estimar el total. Los experimentos de ablación del autor muestran que aceptar totales correctos no respaldados por los alimentos consultados cuesta 13 puntos, y entrenar con la mitad de las tareas cuesta 8; usar un solo profesor en lugar de dos no produce diferencia significativa. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Conteo de carbohidratos en comidas mediante consulta paso a paso a la tabla de alimentos del USDA.
- Tool calling en protocolo de texto plano con formato `<call>{"name": ..., "arguments": {...}}</call>`.
- Razonamiento multi-paso: descomposición de la comida en alimentos, consulta individual y suma final.
- Procesamiento de imagen y texto (pipeline image-text-to-text), orientado a la identificación de alimentos en imágenes de comidas.
- Capacidades multilingües en inglés, hindi, bengalí, telugu, maratí, malabar, canarés, guyaratí y panyabí.
- Funcionamiento como agente dentro de entornos OpenEnv con recompensas verificables.
- No se mencionan capacidades de audio ni un modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Apoyo a la educación diabetológica: el modelo desglosa una comida en alimentos individuales y muestra el cálculo consultando la tabla del USDA, lo que permite al paciente o al educador auditar cada paso del razonamiento en lugar de aceptar un total opaco.
- Registro dietético asistido por imagen: dado que el pipeline es image-text-to-text, puede recibir una foto de un plato, identificar los componentes y ejecutar el protocolo de consulta para estimar los carbohidratos de cada uno.
- Integración en aplicaciones de seguimiento nutricional: el protocolo de tool calling en texto plano permite conectarlo a un backend que exponga la tabla de alimentos como herramienta, con respuestas parseables y trazabilidad completa de las consultas.
- Atención multilingüe en el sur de Asia: con soporte para hindi, bengalí, telugu, maratí, malabar, canarés, guyaratí y panyabí, cubre poblaciones con alta prevalencia de diabetes donde los modelos genéricos rinden peor; el salto es de 11 a 16 puntos frente a la primera release en esas lenguas.
- Evaluación de entornos de refuerzo: sirve como referencia para investigadores que construyen entornos con recompensas verificables, ya que el autor publica ablaciones sobre qué componentes del entrenamiento aportan puntos.
- Prototipado con vLLM: el despliegue con `vllm serve` y el script `play.py` permiten reproducir el pass@1 sobre el conjunto core en minutos, útil para validar pipelines de agentes antes de escalar.
- Filtrado de calidad en datasets nutricionales: puede usarse para verificar que los totales de carbohidratos de un registro dietético son coherentes con los alimentos declarados, señalando discrepancias.

## Benchmarks y rendimiento

Pass@1 (%) sobre el conjunto held-out CarbEnv core. Se considera correcto solo si los alimentos consultados suman el total y este queda dentro de 7,5 g.

| Modelo | Inglés (150) | Hindi (116) | Inglés indio (123) |
|---|---|---|---|
| Claude Opus 5.5 | 100,0 | 96,6 | 96,7 |
| GPT-6.2 Sol | 100,0 | 95,7 | 96,7 |
| Kimi K3.1 Pro | 96,7 | 93,1 | 95,1 |
| Qwen3.5-9B | 94,0 | 81,0 | 78,9 |
| Qwen3.5-4B (base) | 54,9 | 44,8 | 51,2 |
| CarbEnv Qwen3.5-4B | 96,0 | 89,7 | 92,7 |

El inglés es la media de tres ejecuciones a temperatura 0,8 (base: 55,3, 53,3, 56,0; este modelo: 96,0, 95,3, 96,7). Las demás columnas son una sola ejecución.

Rendimiento en siete idiomas indios adicionales frente a la primera release:

| | Bengalí | Telugu | Maratí | Malabar | Canarés | Guyaratí | Panyabí |
|---|---|---|---|---|---|---|---|
| Primera release | 70,8 | 69,9 | 64,7 | 64,0 | 54,9 | 72,7 | 68,3 |
| Este modelo | 79,8 | 82,1 | 79,8 | 78,4 | 66,4 | 84,5 | 84,6 |

El entrenamiento en una lengua la eleva entre 11 y 16 puntos, significativo (McNemar exacto, p < 0,05) en seis de las siete, sin pérdida en inglés. Las puntuaciones se midieron sobre una build de 8 bits en MLX de estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54 mil millones de parámetros, en FP16 requiere aproximadamente 9 GB de pesos más caché KV y overhead, y en cuantización de 8 bits alrededor de 4,5 a 5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas; una GPU consumer de 8 a 12 GB puede alojar cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: vLLM (documentado en la model card con `vllm serve`), transformers; el autor menciona una build MLX de 8 bits para evaluación, lo que sugiere viabilidad en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 inglés | Pass@1 hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CarbEnv Qwen3.5-4B | 4,54 B | No disponible | 96,0 | 89,7 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,54 B | No disponible | 54,9 | 44,8 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | No disponible | No disponible | 94,0 | 81,0 | No disponible | Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | 100,0 | 96,6 | Propietaria | API |
| GPT-6.2 Sol | No disponible | No disponible | 100,0 | 95,7 | Propietaria | API |

La comparación se limita a la tarea CarbEnv core; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible para situar el modelo frente a alternativas fuera de este dominio.

## Limitaciones y advertencias

- Las comidas y las tablas de alimentos son de EE. UU.; los platos indios se limitan a los presentes en FNDDS (dal, roti, idli, dosa y unos treinta más), lo que deja fuera gran parte de la cocina regional.
- El canarés es el idioma más débil, con 66,4%, unos 30 puntos por debajo del inglés.
- Las puntuaciones se midieron sobre una build de 8 bits en MLX, no sobre los pesos completos, por lo que el rendimiento en otros formatos puede diferir.
- Los modelos frontera están cerca del techo en el core inglés, de modo que el benchmark separa modelos pequeños y decisiones de entrenamiento, no sistemas frontera.
- El modelo es apoyo a la decisión, no consejo de dosificación: la coincidencia con tablas de alimentos no implica mejor control glucémico, y solo un estudio con personas podría demostrarlo.
- Riesgo de alucinación en nombres de alimentos no presentes en la tabla o en la identificación de componentes a partir de imágenes; el protocolo de tool calling mitiga pero no elimina este riesgo.
- No se publican datos sobre sesgos demográficos o culturales más allá de la cobertura idiomática y gastronómica.
- La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial, pero el autor no ofrece garantías sobre idoneidad clínica.
- El repositorio tiene 98 descargas y ningún like en el momento de la consulta, lo que limita la validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrueEnvs/carbenv-qwen3.5-4b
- Dataset CarbEnv: https://huggingface.co/datasets/TrueEnvs/carbenv
- Informe de dos páginas: https://huggingface.co/datasets/TrueEnvs/carbenv/blob/main/assets/report.pdf
- Repositorio TrueEnvs: https://github.com/beingamanforever/TrueEnvs
- Entorno CarbEnv: https://github.com/beingamanforever/TrueEnvs/tree/main/01-carbenv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
