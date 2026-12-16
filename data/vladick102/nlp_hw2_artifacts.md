# Vladick102/nlp_hw2_artifacts

## Resumen

`Vladick102/nlp_hw2_artifacts` es un repositorio de adaptadores LoRA (PEFT) para corrección gramatical de ucraniano (Ukrainian GEC, por sus siglas en inglés). Lo publica el usuario Vladick102 como artefactos de un trabajo académico (HW2) y contiene seis carpetas de adaptadores, cada una entrenada sobre un modelo base distinto o con una configuración de hiperparámetros diferente. No es un modelo completo: solo incluye los pesos de los adaptadores y requiere descargar por separado el modelo base (`Qwen/Qwen3-8B-Base` o `meta-llama/Llama-3.1-8B`).

El problema que resuelve es la corrección de errores gramaticales, ortográficos y de puntuación en textos en ucraniano, devolviendo el texto corregido sin alterar el contenido ni el estilo. La aproximación es de ajuste fino parametrizado eficiente (QLoRA, con cuantización 4-bit NF4 durante el entrenamiento) sobre modelos de 8.000 millones de parámetros, lo que permite adaptar un modelo grande a una tarea concreta con un coste de entrenamiento reducido y un artefacto de solo 2,6 GB en total para las seis variantes.

Su relevancia es limitada fuera del contexto académico: el repositorio tiene cero descargas y cero "likes", no hay pipeline declarado y la licencia es "other" heredada de los modelos base. Aun así, documenta de forma transparente configuraciones, métricas de validación y resultados de leaderboard, lo que lo hace útil como referencia reproducible de un flujo QLoRA para una tarea de GEC en un idioma de recursos medios como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3-8B-Base o Llama-3.1-8B) |
| Parametros totales | No disponible para los adaptadores; modelo base de 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con bitsandbytes; inferencia en bf16 o 4-bit NF4 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | other (heredada de Qwen3-8B-Base y Llama-3.1-8B) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |
| Libreria | peft |
| Tamano del repositorio | 2,6 GB |
| Modelos base | Qwen/Qwen3-8B-Base, meta-llama/Llama-3.1-8B |
| Variantes incluidas | `final`, `qwen8b_r16`, `llama8b_r16`, `qwen8b_r64_e3`, `qwen8b_r16_e3`, `qwen8b_r64_e2` |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 o 64 aplicados sobre modelos base transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4 mediante bitsandbytes) y sin plantilla de chat: se usa un prompt de texto plano con una instrucción fija en ucraniano, seguida de las secciones `### Оригінал:` y `### Виправлено:`, y una cadena de parada `### Кінець`. La decodificación recomendada es greedy; con beam search de 4 se obtuvo +0,8 F1 en validación (60,53 frente a 59,75).

Las configuraciones documentadas son: `final` (Qwen3-8B-Base, r64, 3 épocas, lr 1e-4, entrenado sobre train + val, pensado para el leaderboard); `qwen8b_r16` (r16, 2 épocas, lr 2e-4, solo train); `llama8b_r16` (Llama-3.1-8B, r16, 2 épocas, lr 2e-4, solo train); y tres ablaciones sobre Qwen3-8B-Base (`qwen8b_r64_e3`, `qwen8b_r16_e3`, `qwen8b_r64_e2`). Los datos de entrenamiento provienen únicamente de UA-GEC. La métrica es F1 a nivel de edición sobre ediciones de palabras y puntuación. No se indica el número de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un ajuste supervisado sobre datos de corrección, no se menciona ninguna etapa de alineación por preferencias.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en ucraniano, preservando contenido, estilo y división en párrafos.
- Devolución del texto sin cambios cuando no detecta errores (comportamiento indicado en la instrucción del prompt).
- Procesamiento de documentos largos mediante troceado en fragmentos de hasta 2.500 caracteres, divididos en límites de línea y reensamblados con `\n`; si la salida no contiene el marcador de fin o está vacía, se copia el fragmento original sin cambios.
- Generación autoregresiva con decodificación greedy o beam search.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al ucraniano según la etiqueta de idioma del repositorio.

## Casos de uso

- Corrección de textos académicos y periodísticos en ucraniano: el adaptador `final` puede aplicarse a párrafos o documentos completos troceados en fragmentos de 2.500 caracteres para corregir ortografía, gramática y puntuación manteniendo el estilo del autor.
- Preprocesado de corpus para entrenamiento de otros modelos: normalizar errores gramaticales en conjuntos de datos en ucraniano antes de usarlos en tareas posteriores de NLP, aprovechando que el modelo devuelve el texto sin cambios cuando no hay errores.
- Revisión de traducciones automáticas: pasar por el corrector las salidas de un sistema de traducción al ucraniano para reducir errores de concordancia y puntuación antes de la publicación.
- Herramienta de escritura asistida en editores: integrar el adaptador en un backend con `transformers` y `peft` para ofrecer sugerencias de corrección a demanda, con decodificación greedy para minimizar latencia.
- Evaluación comparativa de técnicas QLoRA: las seis variantes con rangos (r16/r64), épocas (2/3) y modelos base distintos (Qwen3-8B-Base y Llama-3.1-8B) permiten reproducir ablaciones sobre el impacto del rango y las épocas en F1 de edición.
- Filtrado de calidad en pipelines de datos: usar el corrector para detectar y corregir automáticamente textos con alta tasa de errores en un corpus antes de indexarlo o publicarlo.
- Investigación en GEC para idiomas de recursos medios: servir como punto de partida reproducible para experimentar con adaptadores LoRA sobre UA-GEC y comparar con el leaderboard.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de validación (edit-F1) y los resultados de leaderboard reportados en la model card:

| Variante | Modelo base | Configuracion | Val edit-F1 | Leaderboard |
|---|---|---|---|---|
| `final` | Qwen/Qwen3-8B-Base | r64, 3 epocas, lr 1e-4, train + val | n/a (val incluida en entrenamiento; su gemela solo-train obtuvo 60,29) | 0,57706 |
| `qwen8b_r16` | Qwen/Qwen3-8B-Base | r16, 2 epocas, lr 2e-4, train | 59,75 | 0,54562 |
| `llama8b_r16` | meta-llama/Llama-3.1-8B | r16, 2 epocas, lr 2e-4, train | 59,55 | n/a |
| `qwen8b_r64_e3` | Qwen/Qwen3-8B-Base | r64, 3 epocas, lr 1e-4, train | 60,29 | n/a |
| `qwen8b_r16_e3` | Qwen/Qwen3-8B-Base | r16, 3 epocas, lr 2e-4, train | 60,22 | n/a |
| `qwen8b_r64_e2` | Qwen/Qwen3-8B-Base | r64, 2 epocas, lr 2e-4, train | 60,64 | n/a |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bf16 con el modelo base de 8.000 millones de parámetros más el adaptador.
- Alternativa de menor huella: carga del modelo base en 4-bit NF4 con bitsandbytes, la misma configuración usada durante el entrenamiento.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de ~16 GB en bf16, encajan GPU de 24 GB o más (por ejemplo, RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16; con cuantización 4-bit NF4 el requisito baja y podría ejecutarse en GPU de 12-16 GB, aunque no se documenta el consumo exacto.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El adaptador `llama8b_r16` requiere acceso aprobado al modelo base con gating de Meta y `hf auth login`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros sistemas de GEC en ucraniano en la información proporcionada. A modo de referencia estructural, el repositorio ofrece seis variantes internas comparables entre sí:

| Variante | Modelo base | Rango LoRA | Epocas | Val edit-F1 | Leaderboard |
|---|---|---|---|---|---|
| `final` | Qwen3-8B-Base | 64 | 3 (train + val) | n/a | 0,57706 |
| `qwen8b_r16` | Qwen3-8B-Base | 16 | 2 | 59,75 | 0,54562 |
| `llama8b_r16` | Llama-3.1-8B | 16 | 2 | 59,55 | n/a |
| `qwen8b_r64_e2` | Qwen3-8B-Base | 64 | 2 | 60,64 | n/a |

No se identifican en la información disponible modelos comparables de terceros (mismo tamaño o misma tarea) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo contiene pesos de adaptadores LoRA: es imprescindible descargar el modelo base correspondiente (`Qwen/Qwen3-8B-Base` o `meta-llama/Llama-3.1-8B`) y aplicar el adaptador con PEFT.
- El prompt debe respetarse literalmente (texto plano, sin plantilla de chat, con las secciones `### Оригінал:`, `### Виправлено:` y la cadena de parada `### Кінець`); desviarse de este formato puede degradar la salida.
- Desplazamiento de distribución: el entrenamiento usa solo UA-GEC, mientras que el conjunto de test incluye también OmniGEC, por lo que el rendimiento en producción puede diferir del reportado.
- La variante `final` se entrenó con el conjunto de validación incluido, de modo que su métrica de validación no es comparable con las demás; para el leaderboard se recomienda `final`, pero para evaluación honesta deben usarse las variantes entrenadas solo con train.
- Riesgo de alucinación y de alteración de contenido: el modelo puede reescribir fragmentos más allá de la corrección solicitada; el procedimiento documentado mitiga parcialmente este riesgo copiando el fragmento original si la salida está vacía o carece del marcador de fin.
- Documentos largos requieren troceado manual en fragmentos de hasta 2.500 caracteres; no se documenta un mecanismo nativo de contexto largo para esta tarea.
- Licencia "other" heredada de los modelos base: las condiciones de uso comercial dependen de las licencias de Qwen3-8B-Base y Llama-3.1-8B, que deben revisarse por separado.
- El modelo base `meta-llama/Llama-3.1-8B` está sujeto a gating: es necesario solicitar acceso y autenticarse antes de usar `llama8b_r16`.
- Cobertura lingüística restringida al ucraniano; no hay evidencia de funcionamiento en otros idiomas.
- Repositorio con cero descargas y cero "likes", sin pipeline declarado: no hay señal de validación por parte de la comunidad ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vladick102/nlp_hw2_artifacts
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base Llama: https://huggingface.co/meta-llama/Llama-3.1-8B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
