# Srija9632/adaption_indian_civil_dispute_extract

## Resumen

PARISIMA Limitation Reader 4B es un adaptador LoRA de extracción de información jurídica entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla Srija Malhar en el marco del Adaptive Intelligence Challenge de Adaption, y su propósito es convertir el relato de un cliente sobre un litigio civil indio (en inglés, hindi, marathi, tamil, telugu, kannada o bengalí) en un fichero JSON estructurado de caso. A partir de ese JSON, un componente determinista llamado Reckoner calcula el plazo legal aplicable bajo la Ley de Limitación india (Limitation Act), tras una comprobación de anclaje de hechos contra el relato original.

La relevancia del modelo radica en su precisión sobre la fecha límite exacta: en los 299 casos reservados de PARISIMA-Bench, la variante de 1.927 filas acierta el último día exacto en el 99,7 % de los casos, frente al 0,0 % del Qwen3.5-4B sin entrenar, el 94,3 % de la primera versión (1.390 filas) y el 58,2 % del mejor de nueve modelos grandes alojados. El repositorio ocupa 0,2 GB y se distribuye como adaptador PEFT en safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés, hindi, marathi, tamil, telugu, kannada y bengalí (la etiqueta de idioma del repo solo lista "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout 0, entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-4B. Los módulos entrenables son k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj. La configuración de AutoScientist de Adaption indica 3 épocas, tasa de aprendizaje 1e-4, scheduler coseno con 0,5 ciclos, warmup del 3 %, weight decay 0,01, max_grad_norm 1 y train_on_inputs en false. El adaptador se entrenó sobre la clase Qwen3_5ForConditionalGeneration; cargarlo con AutoModelForCausalLM provoca que PEFT no pueda enganchar ninguna capa.

Los datos de entrenamiento proceden del dataset indian_civil_dispute_extraction, con 1.927 filas verificadas por el motor (la model card de Adaption menciona 1.555 filas adaptadas, 100 % dominio legal). El pipeline completo combina el adaptador con dos componentes externos: un guard de anclaje que comprueba los hechos extraídos contra el relato del cliente y un Reckoner determinista que calcula la fecha límite legal. El entrenamiento se realizó en el marco del Adaptive Intelligence Challenge de Adaption.

## Capacidades

- Extracción de información estructurada: genera un fichero JSON de caso a partir de un relato en lenguaje natural de un litigio civil indio.
- Cálculo asistido de plazos bajo la Limitation Act india mediante el componente Reckoner determinista.
- Multilingüe en siete idiomas: inglés, hindi, marathi, tamil, telugu, kannada y bengalí.
- Identificación del artículo legal aplicable (99,3 % de acierto en el artículo correcto sobre los 299 casos de PARISIMA-Bench).
- Generación de JSON válido en el 100 % de los casos evaluados.
- Comprobación de anclaje de hechos contra el relato original (grounding guard) como paso previo al cálculo.
- No dispone de tool calling, modo de razonamiento extendido, visión ni audio según la información disponible.

## Casos de uso

- Evaluación preliminar de plazos en litigios civiles indios: el modelo extrae los hechos relevantes del relato del cliente y el Reckoner calcula la fecha límite exacta, con un 99,7 % de acierto en los 299 casos de benchmark. Adecuado para triaje inicial en despachos que manejan volumen de consultas.
- Asistencia a abogados en la identificación del artículo aplicable de la Limitation Act: el modelo señala el artículo correcto en el 99,3 % de los casos evaluados, lo que reduce el tiempo de búsqueda normativa.
- Atención multilingüe a clientes: al cubrir inglés, hindi, marathi, tamil, telugu, kannada y bengalí, permite procesar consultas en el idioma del cliente sin traducción intermedia.
- Generación de expedientes estructurados para sistemas de gestión de casos: la salida JSON válida al 100 % facilita la integración directa en bases de datos o pipelines de tramitación.
- Investigación jurídica comparada: el dataset PARISIMA-Bench y el modelo permiten reproducir evaluaciones de extracción legal en contextos indios.
- Formación y validación de estudiantes de Derecho: el pipeline con guard de anclaje y Reckoner determinista separa la extracción de la inferencia legal, lo que permite auditar cada paso.
- Prototipado de asistentes legales en entornos de recursos limitados: el adaptador de 0,2 GB sobre un base de 4B puede ejecutarse en GPU de consumo (el benchmark se realizó en Kaggle T4).

## Benchmarks y rendimiento

Resultados en los 299 casos de PARISIMA-Bench (Kaggle T4, decodificación greedy):

| Modelo | Último día exacto | IC 95 % | JSON válido | Artículo correcto | Errores peligrosos | Segundos por caso |
|---|---|---|---|---|---|---|
| Qwen3.5-4B base (sin entrenar) | 0,0 % | 0,0 a 1,3 | 96,7 % | 1,7 % | 0 | 12,53 |
| PARISIMA 4B, 1.390 filas verificadas | 94,3 % | 91,1 a 96,4 | 100,0 % | 93,3 % | 0 | 7,15 |
| PARISIMA 4B, 1.927 filas verificadas | 99,7 % | 98,2 a 100,0 | 100,0 % | 99,3 % | 0 | 7,11 |
| Ablación: reescrituras Adaptive Data | 50,2 % | 44,6 a 55,8 | 100,0 % | 50,5 % | 1 | 11,03 |

Comparación con modelos alojados: el mejor de nueve modelos grandes alojados (DeepSeek V4 Flash) alcanzó el 58,2 % en los mismos 299 casos. Con el guard de anclaje, la variante de 1.927 filas produjo 258 fechas límite y las 258 fueron correctas. Prueba de McNemar exacta frente al base: el modelo de 1.927 filas corrigió 298 casos y no rompió ninguno (p = 3,9e-90); el de 1.390 filas corrigió 282 y no rompió ninguno (p = 2,6e-85).

La model card de Adaption reporta además una tasa de victoria del 28 % frente al modelo base en un test de dominio legal separado; los documentos de PARISIMA citan un 65,9 % de victorias (83 victorias + 74 empates/2 sobre 182 filas reservadas) juzgado por Gemini 3.1 Pro. Ninguna de las dos cifras es precisión legal; la métrica de referencia es el último día exacto en PARISIMA-Bench.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,2 GB; el modelo base de 4B requiere aproximadamente 8 GB en fp16 y menos con cuantización de 4 bits.
- GPU recomendadas: el benchmark se ejecutó en Kaggle T4, lo que indica que el pipeline cabe en GPU de gama media.
- GPU de consumo: sí, cabe en tarjetas con 8 GB o más de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070) usando el base cuantizado.
- Opciones de despliegue: transformers + peft + accelerate (según la model card); el adaptador puede fusionarse con merge_and_unload para acelerar la inferencia. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 7,11 segundos por caso en T4 con decodificación greedy (frente a 12,53 segundos del base sin entrenar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Último día exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA 4B (1.927 filas) | 4B (base) + LoRA | No disponible | 99,7 % | Apache 2.0 | Hugging Face (adaptador) |
| PARISIMA 4B (1.390 filas) | 4B (base) + LoRA | No disponible | 94,3 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B base | 4B | No disponible | 0,0 % | No disponible | Hugging Face |
| DeepSeek V4 Flash | No disponible | No disponible | 58,2 % | No disponible | Alojado |

## Limitaciones y advertencias

- Es un prototipo de investigación, no asesoramiento jurídico.
- El rendimiento reportado corresponde a un dominio legal muy específico (litigios civiles indios bajo la Limitation Act) y no garantiza generalización a otras jurisdicciones o materias.
- Riesgo de alucinación en la extracción de hechos: el pipeline depende del guard de anclaje para detectar hechos no respaldados por el relato del cliente.
- La etiqueta de idioma del repositorio solo declara "en", aunque la model card lista siete idiomas; conviene verificar el comportamiento en los idiomas no ingleses.
- La carga requiere la clase Qwen3_5ForConditionalGeneration; usar AutoModelForCausalLM impide que PEFT enganche el adaptador.
- La longitud de contexto del modelo base no está documentada en la información disponible.
- Las cifras de win rate (28 % y 65,9 %) provienen de evaluaciones distintas y no son medidas de precisión legal.
- Requiere fusionar o combinar el adaptador con el modelo base, lo que añade un paso de configuración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- GitHub: https://github.com/SrijaMalhar/PARISIMA
- Primer lector (1.390 filas): https://huggingface.co/Srija9632/adaption_indian_civil_case_extraction
- Dataset PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Resultados completos: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/headtohead_summary.md
- Notebook de benchmark: https://www.kaggle.com/code/srijamalhar/parisima-headtohead-benchmark
- Adaption: https://adaptionlabs.ai
