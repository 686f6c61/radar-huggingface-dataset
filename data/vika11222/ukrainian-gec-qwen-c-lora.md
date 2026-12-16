# vika11222/ukrainian-gec-qwen-c-lora

## Resumen

`vika11222/ukrainian-gec-qwen-c-lora` es un adaptador LoRA para corrección gramatical y ortográfica (GEC, por sus siglas en inglés) en ucraniano, montado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo publica el usuario `vika11222` como parte de un trabajo de curso, y su propósito es tomar texto en ucraniano con errores y devolver la versión corregida, minimizando las ediciones innecesarias (métrica Edit F1). El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors gestionados con la librería PEFT.

El adaptador se entrenó sobre la partición de entrenamiento de un corpus de GEC en ucraniano proporcionado por el curso, con 1205 pares de documentos, durante dos épocas, con rango 16, alpha 32, dropout 0,05 y longitud máxima de secuencia 6144. En validación (213 documentos) alcanza un Edit F1 de 0,584 en una sola pasada, y el autor reporta una puntuación pública de Kaggle de 0,55791 aplicando el adaptador dos veces en inferencia. Es relevante como ejemplo de ajuste eficiente de un modelo de 4B parámetros para una tarea lingüística concreta de un idioma de recursos medios como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el base tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en inferencia (entrenamiento con max sequence 6144) |
| Tipos de cuantizacion | No disponible (inferencia reportada en FP16) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer decoder-only de la familia Qwen3 con 4B parámetros. El entrenamiento usó 1205 pares de documentos de la partición de entrenamiento de un corpus de GEC en ucraniano facilitado por el curso, durante dos épocas, con tasa de aprendizaje 2e-4 y longitud máxima de secuencia 6144 tokens.

La innovación operativa destacable no está en la arquitectura, sino en el procedimiento de inferencia: el autor aplica el mismo adaptador dos veces de forma secuencial (two-pass), en FP16, con decodificación greedy, batch 2, presupuesto de salida de 3072 tokens y límite de contexto de 8192 tokens. Con esa configuración reporta una puntuación pública de Kaggle de 0,55791, frente al Edit F1 de 0,584 en validación de una sola pasada. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en ucraniano (GEC).
- Edición mínima: el entrenamiento y la métrica objetivo (Edit F1) favorecen cambios quirúrgicos frente a reescrituras completas.
- Procesamiento de documentos largos: el límite de contexto de 8192 tokens permite corregir textos extensos en una pasada.
- Inferencia en dos pasadas para refinar correcciones (según la configuración reportada por el autor).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; al heredar del base Qwen3-4B-Instruct podría conservar parte de sus habilidades generales, pero no hay evidencia publicada en la model card.

## Casos de uso

- Corrección automática de textos académicos y periodísticos en ucraniano: el adaptador puede aplicarse a documentos completos de hasta 8192 tokens para detectar y corregir errores ortográficos y gramaticales sin reescribir el contenido.
- Preprocesado en pipelines de publicación editorial: integrar el adaptador como paso previo a la revisión humana, reduciendo el número de erratas que llegan al editor.
- Normalización de corpus para entrenamiento de otros modelos: limpiar textos ucranianos ruidosos (por ejemplo, extraídos de redes sociales) antes de usarlos como datos de entrenamiento.
- Sistemas de ayuda a la escritura para hablantes no nativos: sugerir correcciones puntuales en composiciones o correos electrónicos en ucraniano.
- Evaluación comparativa en competiciones de GEC: el adaptador y su configuración de dos pasadas sirven como línea base reproducible para tareas tipo Kaggle sobre el mismo corpus.
- Filtrado de calidad en bases documentales: detectar documentos con alta tasa de errores gramaticales para marcarlos o descartarlos en procesos de curación de datos.
- Corrección de subtítulos o transcripciones en ucraniano: aplicar el adaptador a salidas de ASR para mejorar la legibilidad antes de su publicación.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Edit F1 (validacion, single-pass) | 0,5842746401 | 213 documentos |
| Puntuacion publica de Kaggle | 0,55791 | Inferencia en dos pasadas, reportada por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el autor reporta FP16 con batch 2. Como referencia orientativa, un modelo base de 4B en FP16 requiere del orden de 8-10 GB de VRAM, más el pequeño adaptador LoRA (0,1 GB).
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en GPUs consumer de gama alta (RTX 4090, RTX 3090) en FP16, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente sí en modelos con 12 GB o más de VRAM en FP16, y en menos con cuantización del base (no documentada para este adaptador).
- Opciones de despliegue: el adaptador es PEFT sobre Qwen3-4B-Instruct-2507; podría servirse con vLLM, TGI o llama.cpp si se fusiona o se carga el adaptador sobre el base, aunque el autor solo menciona código de inferencia adjunto en el ZIP de la asignación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ukrainian-gec-qwen-c-lora | LoRA sobre 4B | 8192 | GEC ucraniano | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | Generacion general | no disponible en esta ficha | Hugging Face |
| Otros adaptadores GEC en ucraniano | no disponible | no disponible | GEC ucraniano | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas específicas de GEC en ucraniano.

## Limitaciones y advertencias

- El autor advierte explícitamente de que las salidas pueden contener ediciones incorrectas.
- Las puntuaciones de validación y pública se consultaron repetidamente durante el desarrollo, lo que introduce riesgo de sobreajuste al conjunto de evaluación y sobreestima la generalización real.
- Entrenado con solo 1205 pares de documentos: cobertura limitada de fenómenos gramaticales y dominios.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Solo soporta ucraniano; no hay evidencia de buen rendimiento en otros idiomas.
- Requiere el modelo base Qwen3-4B-Instruct-2507 y una revisión concreta (`cdbee75f17c01a7cc42f958dc650907174af0554`); cambios de revisión del base pueden degradar el comportamiento.
- La inferencia en dos pasadas duplica el coste computacional y no está garantizado que mejore siempre la salida.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/vika11222/ukrainian-gec-qwen-c-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
