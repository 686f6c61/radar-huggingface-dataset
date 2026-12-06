# rayensn/hemareport-qwen35-2b-lora-novision

## Resumen

HemaReport Qwen3.5-2B LoRA (variante sin visión) es un adaptador LoRA de tipo QLoRA construido sobre el modelo base Qwen3.5-2B, desarrollado por el usuario rayensn. Está diseñado para una tarea concreta: clasificar una imagen de célula sanguínea aislada de un frotis de sangre periférica en una de las ocho clases de BloodMNIST y generar un breve informe morfológico en inglés o francés con un formato fijo (etiqueta, hallazgos y conclusión). El adaptador se distribuye como un repositorio PEFT con pesos en safetensors y licencia Apache 2.0.

La particularidad de esta variante es que constituye un experimento de ablación: el entrenamiento es idéntico al del adaptador principal, pero con la torre de visión congelada, lo que permite comparar el efecto del ajuste del codificador visual frente al del modelo de lenguaje. Se entrenó con 1.200 imágenes de entrenamiento de BloodMNIST (150 por clase, 224x224), cada una acompañada de un informe en inglés y otro en francés generados por un modelo profesor (Gemma 4 a través de la API de Gemini) que dispuso de la imagen y de la etiqueta verdadera.

El modelo es de tamaño reducido (2B parámetros en el modelo base) y está pensado exclusivamente para investigación, docencia y evaluación comparativa de modelos visión-lenguaje pequeños en tareas de estilo médico. El propio autor advierte de que no es un dispositivo médico y no debe emplearse para diagnóstico, triaje ni ninguna decisión clínica. Su relevancia actual radica en servir como referencia reproducible para estudiar cómo el congelado de la torre visual afecta al rendimiento en clasificación de células sanguíneas con modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre Qwen3.5-2B; torre de visión congelada (ablación) |
| Parámetros totales | No disponible (modelo base Qwen3.5-2B de 2B; el adaptador LoRA añade un número no especificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base cargada en 4 bits (QLoRA); pesos del adaptador en safetensors; se menciona carga con `load_in_4bit=True` |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el modelo base Qwen3.5-2B, con la torre de visión congelada como parte del experimento de ablación. Los hiperparámetros declarados son: rango LoRA 16, alpha 16, tamaño de lote 2, acumulación de gradiente 4, 2 épocas, tasa de aprendizaje 2e-4 y semilla 42. El entrenamiento se realizó con las librerías Unsloth y TRL. Al mantener congelado el codificador visual, el ajuste se concentra en las capas del modelo de lenguaje, lo que permite aislar la contribución del ajuste visual en la variante principal.

Los datos de entrenamiento son 1.200 imágenes de entrenamiento de BloodMNIST (150 por clase, 224x224), cada una con un informe en inglés y otro en francés. Los informes fueron redactados por un modelo profesor (Gemma 4 vía API de Gemini) que vio la imagen y la etiqueta verdadera, por lo que constituyen un estilo aprendido y no una lectura independiente de la imagen. La evaluación se realizó sobre 400 imágenes de test de BloodMNIST nunca vistas en entrenamiento (50 por clase), con decodificación greedy y 200 tokens nuevos.

## Capacidades

- Clasificación de imágenes de células sanguíneas aisladas en ocho clases de BloodMNIST: basophil, eosinophil, erythroblast, immature_granulocyte, lymphocyte, monocyte, neutrophil y platelet.
- Generación de un informe morfológico breve en formato fijo: línea `LABEL:`, tres observaciones (`FINDINGS:` en inglés, `OBSERVATIONS :` en francés) y `CONCLUSION:`.
- Generación de texto bilingüe inglés-francés dentro de la tarea entrenada.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con prompts específicos proporcionados por el autor.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Docencia en hematología morfológica: el modelo puede ilustrar, con fines formativos, cómo se describe una célula sanguínea aislada y qué hallazgos morfológicos se asocian a cada clase, siempre bajo supervisión y con la advertencia de que no es un dispositivo médico.
- Evaluación comparativa de modelos visión-lenguaje pequeños: sirve como referencia reproducible (semilla fija, dataset público) para medir el impacto de congelar la torre visual frente a ajustarla, en el contexto de investigación sobre adaptación de VLMs a dominios médicos.
- Estudio de generación de informes sintéticos: al haber sido entrenado con informes de un modelo profesor, permite analizar cómo un modelo pequeño aprende el estilo de un modelo mayor y qué errores reproduce.
- Benchmark de robustez frente a protocolos de tinción: dado que el autor comprobó que imágenes con tinción distinta se clasifican mal, el adaptador resulta útil para cuantificar la sensibilidad al dominio en tareas de microscopía.
- Prototipado de pipelines de clasificación celular en entornos de investigación: con 2B parámetros y cuantización 4 bits, puede integrarse en cuadernos de experimentación con Unsloth para pruebas rápidas sobre BloodMNIST.
- Análisis de errores entre clases confundibles: el autor identifica que la mayoría de fallos se concentran en monocitos, linfocitos, granulocitos inmaduros y basófilos, por lo que el adaptador sirve para estudiar matrices de confusión en esas categorías.
- Reproducción de experimentos de ablación: al ser la variante "sin visión" del adaptador principal, permite replicar la comparación entre ambas configuraciones con los mismos hiperparámetros y datos.

## Benchmarks y rendimiento

Evaluación sobre 400 imágenes de test de BloodMNIST (50 por clase), decodificación greedy, 200 tokens nuevos, una única ejecución y una única semilla.

| Idioma | Exactitud |
|---|---|
| Inglés | 0,910 |
| Francés | 0,905 |

Con 400 imágenes, el intervalo de confianza del 95 % es de aproximadamente ±2,3 puntos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el modelo base en 4 bits (`load_in_4bit=True`), la huella es reducida y compatible con GPU de consumo, aunque no se especifica una cifra concreta.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base (2B) y la cuantización 4 bits, es plausible su ejecución en GPU de consumo, pero el autor no lo detalla.
- ¿Cabe en GPU de consumo? Probable según el tamaño y la cuantización, pero no confirmado por el autor.
- Opciones de despliegue: Unsloth (`FastVisionModel`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HemaReport Qwen3.5-2B LoRA (novision) | Base 2B + adaptador LoRA | No disponible | Clasificación celular + informe bilingüe | Apache 2.0 | Hugging Face |
| Adaptador principal HemaReport (con visión) | Base 2B + adaptador LoRA | No disponible | Clasificación celular + informe bilingüe | Apache 2.0 (según repo) | Hugging Face (referenciado en la model card) |
| Qwen3.5-2B (base) | 2B | No disponible | Modelo visión-lenguaje general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado con un único dataset, un único protocolo de tinción e imágenes de 224x224; en comprobaciones informales, imágenes de otras fuentes con tinción distinta se clasificaron erróneamente.
- El modelo siempre emite una clase y un informe con tono seguro; no puede decir "no lo sé". Una predicción errónea produce un informe que describe la clase equivocada.
- La mayoría de los errores se concentran en monocitos, linfocitos, granulocitos inmaduros y basófilos.
- No existe validación clínica de ningún tipo; el propio autor lo declara como no apto para diagnóstico, triaje ni decisiones sobre pacientes.
- Los informes de entrenamiento fueron generados por un modelo profesor (Gemma 4 vía Gemini API) que vio la etiqueta verdadera, por lo que el modelo aprende un estilo y no una lectura independiente de la imagen.
- Evaluación limitada: una sola ejecución, una sola semilla y 400 imágenes de test (±2,3 puntos de intervalo de confianza al 95 %).
- Licencia Apache 2.0 para los pesos, derivada de Qwen3.5-2B (también Apache 2.0); las imágenes BloodMNIST son CC BY 4.0 y los informes generados están sujetos a los términos del servicio de Gemini.
- Uso previsto restringido a investigación, docencia y benchmarking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayensn/hemareport-qwen35-2b-lora-novision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de informes: https://huggingface.co/datasets/rayensn/hemareport-reports
- Repositorio de código, benchmark y análisis de errores: https://github.com/RayenSansa03/hemareport
