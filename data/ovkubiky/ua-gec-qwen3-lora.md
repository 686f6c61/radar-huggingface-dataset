# ovkubiky/ua-gec-qwen3-lora

## Resumen

`ovkubiky/ua-gec-qwen3-lora` es un conjunto de adaptadores LoRA (PEFT) para corrección gramatical de texto en ucraniano (GEC, *grammatical error correction*), desarrollados por el usuario `ovkubiky` como trabajo para la competición de Kaggle "Ukrainian Grammatical Error Correction BSc 2026". El modelo recibe un texto en ucraniano y devuelve el texto completo corregido, evaluándose con la métrica edit-level F1.

Los adaptadores se montan sobre modelos base de la familia Qwen3 (Qwen3-8B y Qwen3-4B-Instruct-2507) y se entrenaron con configuraciones LoRA uniformes: rango 16, alpha 32, dropout 0,05, todas las proyecciones de atención y MLP, learning rate 2e-4 con decodificación coseno, batch efectivo de 8 y longitud máxima de 3072 tokens. El repositorio incluye siete variantes con distintos modelos base, épocas y datos de entrenamiento, lo que permite comparar el efecto del tamaño del modelo, el recorte de documentos largos y la inclusión de datos adicionales de OmniGEC.

Su relevancia es acotada pero clara: es un ejemplo reproducible y de código abierto (Apache 2.0) de ajuste fino ligero de un LLM moderno para una tarea lingüística concreta y de bajo recurso, con métricas de validación y de competición publicadas para cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3 (transformer decoder-only); r=16, alpha=32, dropout 0,05, proyecciones de atención y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3-8B (8B) o Qwen3-4B-Instruct-2507 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usa secuencias de hasta 3072 tokens |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base no se incluye) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), biblioteca `peft` |

## Arquitectura y entrenamiento

El modelo no es un LLM completo, sino un conjunto de adaptadores LoRA acoplados a Qwen3-8B o Qwen3-4B-Instruct-2507. Todos los adaptadores comparten hiperparámetros: rango 16, alpha 32, dropout 0,05, aplicados a todas las proyecciones de atención y MLP, con learning rate 2e-4 y decodificación coseno, batch efectivo de 8 y longitud máxima de 3072 tokens. Las revisiones exactas del modelo base están fijadas en la model card (Qwen3-4B-Instruct-2507 `cdbee75f...`, Qwen3-8B `b968826d...`).

Los datos de entrenamiento provienen del split de entrenamiento de UA-GEC, la competición de referencia. Las variantes `B-*` añaden además datos de OmniGEC (`peterua/OmniGEC-ModelTraining`, licencia MIT) filtrados a textos ucranianos de al menos 40 palabras. Algunas variantes (`*-chunks-*`) dividen los documentos largos en dos para ajustarse a la ventana de 3072 tokens. El prompt de sistema empleado pide corregir solo gramática, ortografía y puntuación, preservar contenido, estilo y párrafos, y devolver el texto íntegro corregido.

Resultados publicados por el autor (F1 a nivel de edición, validación con 150 documentos y Kaggle público):

| Variante | Modelo base | Descripción | Val F1 | Kaggle público |
|---|---|---|---|---|
| `final-8b-chunks-e3` | Qwen3-8B | Final: train + documentos largos partidos, época 3/3 | 0,5923 | 0,57971 |
| `E-8b-chunks-e2` | Qwen3-8B | Misma ejecución, época 2 | 0,6063 | 0,56578 |
| `C-8b-e3` | Qwen3-8B | Train, época 3/3 | 0,5948 | 0,57509 |
| `D-4b-chunks-e2` | Qwen3-4B-Instruct-2507 | Documentos largos partidos, época 2/3 | 0,6064 | 0,57440 |
| `B-4b-omnigec-e3` | Qwen3-4B-Instruct-2507 | + OmniGEC (uk, ≥40 palabras), época 3/3 | 0,5841 | 0,54768 |
| `A-4b-e2` | Qwen3-4B-Instruct-2507 | Train, época 2/3 | 0,5908 | 0,54474 |
| `starter-4b-1ep` | Qwen3-4B-Instruct-2507 | Configuración inicial de los organizadores, 1 época | 0,5425 | 0,52556 |

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en ucraniano, devolviendo el texto completo corregido.
- Preservación de contenido, estilo y estructura de párrafos según las instrucciones del prompt de sistema.
- Manejo de textos de hasta 3072 tokens por pasada; los documentos más largos requieren partición previa (`*-chunks-*`).
- Funcionamiento en modo determinista (`do_sample=False`) con decodificación greedy.
- Compatibilidad con el ecosistema PEFT/Transformers; los adaptadores pueden fusionarse con `merge_and_unload()`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el ejemplo desactiva el modo think de Qwen3 (`enable_thinking=False`).

## Casos de uso

- Corrección automática de textos académicos y de estudiante: el modelo está entrenado sobre UA-GEC, un corpus orientado a errores de aprendices de ucraniano, por lo que encaja en la revisión de redacciones con errores típicos de gramática, ortografía y puntuación.
- Preprocesado de corpus en pipelines de NLP: normalizar texto ucraniano antes de entrenar modelos de clasificación, traducción o análisis de sentimiento, reduciendo ruido ortográfico y de puntuación.
- Revisión editorial asistida: integrar el adaptador en una herramienta de escritorio o web que devuelva el texto corregido completo, aprovechando la instrucción de preservar estilo y párrafos.
- Corrección de contenido generado por usuarios: foros, comentarios o formularios en ucraniano donde se requiere una pasada de limpieza lingüística antes de publicar o almacenar.
- Evaluación comparativa de técnicas de ajuste: el repositorio ofrece siete variantes con métricas de validación y de Kaggle, útil como referencia para estudiar el efecto de LoRA, tamaño de modelo y datos adicionales en GEC.
- Investigación en corrección de errores de bajo recurso: punto de partida reproducible (Apache 2.0) para experimentar con otros idiomas eslavos o con corpus GEC propios.
- Generación de datos sintéticos de entrenamiento: usar el modelo para corregir textos ruidosos y construir pares (texto con errores, texto corregido) para otras tareas.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los de F1 a nivel de edición (validación con 150 documentos y Kaggle público), recogidos en la tabla de la sección de arquitectura y entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el adaptador pesa aproximadamente 1,1 GB en el repositorio; el modelo base Qwen3-8B en bfloat16 requiere del orden de 16 GB de VRAM solo para pesos, y Qwen3-4B-Instruct-2507 del orden de 8 GB.
- GPU recomendadas: no disponibles en la información. Por tamaño, Qwen3-8B encaja en A100/H100 o en GPUs de consumo de 24 GB (RTX 3090/4090) en bfloat16; Qwen3-4B-Instruct-2507 encaja en GPUs de 12-16 GB.
- GPU de consumo: viable con cuantización del modelo base, aunque el autor no publica configuraciones de cuantización.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="cuda"`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros sistemas GEC en la información proporcionada. La única comparación interna es entre las siete variantes del propio repositorio (ver tabla de resultados), donde `final-8b-chunks-e3` obtiene el mejor F1 en Kaggle público (0,57971) y `D-4b-chunks-e2` el mejor F1 de validación (0,6064) con un modelo base de la mitad de tamaño.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para ucraniano; no se garantiza su comportamiento en otros idiomas.
- Los valores de F1 (en torno a 0,54-0,61) indican que la corrección es parcial: persisten errores no detectados y posibles correcciones incorrectas.
- Riesgo de alucinación: al devolver el texto completo, el modelo puede alterar contenido, estilo o párrafos si el prompt no se respeta estrictamente.
- Longitud máxima de entrenamiento de 3072 tokens; los textos más largos deben partirse y recomponerse, con riesgo de inconsistencias en los límites.
- Los adaptadores dependen de revisiones concretas del modelo base; usar otras revisiones puede degradar el rendimiento.
- Licencia Apache 2.0 para el adaptador; el uso comercial queda sujeto también a la licencia del modelo base Qwen3 correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un trabajo académico sin soporte ni mantenimiento documentado.
- No se documentan sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/ovkubiky/ua-gec-qwen3-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset OmniGEC: https://huggingface.co/datasets/peterua/OmniGEC-ModelTraining
- Competición de referencia: "Ukrainian Grammatical Error Correction BSc 2026" en Kaggle (URL no disponible en la información proporcionada)
