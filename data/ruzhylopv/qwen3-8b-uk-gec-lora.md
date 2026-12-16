# ruzhylopv/qwen3-8b-uk-gec-lora

## Resumen

`ruzhylopv/qwen3-8b-uk-gec-lora` es un adaptador LoRA de rango 64 entrenado sobre el modelo base Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) para la tarea de corrección gramatical de errores (GEC, grammatical error correction) en ucraniano. Lo desarrolla el usuario ruzhylopv como trabajo de asignatura de Procesamiento de Lenguaje Natural en la Universidad Católica Ucraniana.

El adaptador se entrenó en dos fases: primero con SFT (supervised fine-tuning) y después con EPO (un método de optimización por preferencias) sobre correcciones muestreadas. Se publica como módulo PEFT en formato safetensors, con un tamaño de repositorio de 0,7 GB, y requiere el modelo base Qwen3-8B para funcionar.

Su relevancia es acotada pero concreta: ofrece un punto de partida reproducible para GEC en ucraniano sobre un modelo de 8B con ventana de contexto amplia, con código de entrenamiento e inferencia público. No obstante, no incluye licencia declarada, no tiene descargas ni valoraciones y el autor no publica métricas de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un módulo LoRA de rango 64 aplicado sobre Qwen/Qwen3-8B, un transformer decoder-only con mecanismo de atención estándar y modo de razonamiento (thinking) integrado en el modelo base. El entrenamiento se realizó en dos etapas: una primera fase de SFT y una segunda fase de EPO (optimización por preferencias) sobre correcciones muestreadas. Los hiperparámetros de la última etapa están en el archivo `args.json` del repositorio.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre el método EPO empleado. La inferencia espera el system prompt `DEFAULT` definido en `src/gec/prompts.py` del repositorio de GitHub del autor, la plantilla de chat de Qwen3 con el modo thinking desactivado y decodificación greedy.

## Capacidades

- Corrección gramatical de errores (GEC) en ucraniano: el adaptador está especializado en reescribir textos con errores gramaticales hacia su versión corregida.
- Generación de texto en ucraniano condicionada por el prompt de sistema del repositorio.
- Hereda del modelo base Qwen3-8B capacidades generales de generación, razonamiento y multilingüismo, aunque el adaptador está afinado específicamente para GEC en ucraniano.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.
- El modo thinking de Qwen3 debe permanecer desactivado durante la inferencia según las instrucciones del autor.

## Casos de uso

- Corrección de textos académicos en ucraniano: el adaptador puede reescribir redacciones o tesis con errores gramaticales, aplicando el system prompt `DEFAULT` y decodificación greedy para obtener salidas deterministas y revisables.
- Normalización de contenido generado por usuarios: en plataformas con comentarios o formularios en ucraniano, el modelo puede corregir errores gramaticales antes de almacenar o mostrar el texto.
- Preprocesamiento para pipelines de NLP en ucraniano: corregir errores gramaticales antes de tareas posteriores como clasificación, extracción de entidades o análisis de sentimiento, reduciendo el ruido léxico.
- Edición asistida en herramientas de escritura: integrado como backend de un corrector ortográfico/gramatical para editores de texto en ucraniano, con la ventaja de que el modelo base Qwen3-8B maneja contexto amplio.
- Generación de datos de entrenamiento para GEC: usar el adaptador para producir pares (texto con errores, texto corregido) que alimenten otros modelos o amplíen datasets en ucraniano.
- Evaluación comparativa de métodos de ajuste: el repositorio incluye código de entrenamiento (SFT + EPO) y de inferencia, lo que permite reproducir el experimento y comparar EPO frente a SFT en tareas de GEC.
- Investigación en corrección gramatical de lenguas eslavas: como punto de partida para adaptar Qwen3-8B a otras lenguas de la familia con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, el modelo base Qwen3-8B en precisión bf16 requiere aproximadamente 16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (rango 64).
- GPU recomendadas: no especificadas por el autor. Para el modelo base en bf16 se recomiendan GPU con 16 GB o más (A100, H100, RTX 4090, RTX 4080). Para cuantización de 4 bits, GPU consumer de 8 GB pueden ser suficientes.
- Cabe en GPU consumer: sí, en cuantización de 4 bits en GPU de 8 GB o más; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: el adaptador es PEFT y se carga con la librería `peft` sobre el modelo base; el autor proporciona un script de inferencia en `https://github.com/ruzhylopv/nlp-hw2-finetune` ejecutable con `uv run inference.py --input path/to/test.csv`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la información proporcionada. Como referencia estructural, la alternativa más directa sería el propio Qwen/Qwen3-8B sin adaptador, pero no hay métricas que permitan comparar el rendimiento del adaptador frente al modelo base en GEC en ucraniano.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ruzhylopv/qwen3-8b-uk-gec-lora | Adaptador LoRA rango 64 sobre 8B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador, lo que impide confirmar si su uso comercial está permitido. Habría que consultar la licencia del modelo base Qwen3-8B y contactar con el autor.
- Sin métricas de evaluación: la model card no publica resultados de benchmarks ni comparaciones con otros sistemas de GEC en ucraniano, por lo que no hay evidencia cuantitativa de su calidad.
- Dependencia estricta del prompt: el modelo espera el system prompt `DEFAULT` de `src/gec/prompts.py` y la plantilla de chat de Qwen3 con thinking desactivado; usar otro formato puede degradar el rendimiento.
- Decodificación greedy obligatoria según el autor: no se documenta cómo se comporta con muestreo o temperaturas distintas.
- Especialización estrecha: el adaptador está entrenado solo para GEC en ucraniano; fuera de esa tarea o idioma su comportamiento no está caracterizado.
- Riesgo de alucinación: como todo modelo generativo, puede introducir cambios no solicitados en el texto corregido; se recomienda validación humana en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Sesgos: no se documentan sesgos específicos, pero el modelo base Qwen3-8B puede arrastrar sesgos de sus datos de entrenamiento, no evaluados para ucraniano.

## Enlaces

- Hugging Face: https://huggingface.co/ruzhylopv/qwen3-8b-uk-gec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Código de entrenamiento e inferencia: https://github.com/ruzhylopv/nlp-hw2-finetune
