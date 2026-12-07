# YMRohit/halo-retake-seed113-private

## Resumen

Halo Retake Seed113 es un adaptador LoRA de tipo PEFT sobre el modelo de visión-lenguaje google/gemma-4-26B-A4B-it, desarrollado por YMRohit para la competición White Circle Halo (pista de post-entrenamiento de Gemma). El adaptador resuelve un problema muy concreto: decidir cuándo una fotografía presenta un defecto visible (desenfoque, sobreexposición, oscuridad, encuadre, obstrucción o rotación) que justifica pedir al usuario otra captura antes de intentar responder a una pregunta visual. No basta con detectar el defecto; el modelo debe valorar si ese defecto impide responder a la pregunta concreta tal y como está fotografiada.

El modelo base es un Gemma 4 con 26.000 millones de parámetros totales y 4.000 millones activos (arquitectura MoE, según la nomenclatura A4B), de tipo instrucción y con capacidades multimodales. El adaptador es un LoRA del lado del lenguaje, entrenado con la herramienta Halo, que ocupa 5.607.280 bytes y se distribuye con safetensors. El repositorio es privado o de acceso restringido y registra 55 descargas.

La relevancia del trabajo es metodológica: se evalúa la utilidad de una política de advertencias (pedir otra foto) frente a responder directamente, con métricas de falsos positivos y falsos negativos sobre conjuntos retenidos de VizWiz y ORBIT. El adaptador mejora sustancialmente la detección de desenfoque respecto al modelo base, aunque el autor reconoce que no se ha medido si la advertencia conduce a una mejor respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal MoE (Gemma 4); adaptador del lado del lenguaje |
| Parametros totales | 26B en el modelo base; adaptador de 5.607.280 bytes |
| Parametros activos | 4B (modelo base, nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; el modelo base Google Gemma 4 se publica bajo Apache 2.0 según la model card |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA completo del lado del lenguaje sobre google/gemma-4-26B-A4B-it en la revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. El modelo base es un transformer multimodal con mezcla de expertos (26B totales, 4B activos). El adaptador se obtuvo partiendo de un warm start de la semilla 83 y aplicando 512 pasos adicionales de Halo con semilla 113. La inferencia se realizó en BF16 con un máximo de 70 tokens visuales por imagen.

El entrenamiento se apoya en el dataset YMRohit/halo-vizwiz-posttraining y en un pipeline con prompt fijo, seis correcciones de clase y un scorer que ordena las advertencias. El objetivo de entrenamiento combina la detección de defectos visibles (desenfoque, brillo excesivo, oscuridad, encuadre, obstrucción, rotación) con la evaluación de si una persona podría responder a la pregunta tal y como está fotografiada. La evaluación se hizo sobre particiones de entrenamiento de VizWiz retenidas (1.935 y 4.267 fotos) y sobre 750 fotogramas ORBIT de 25 fotógrafos distintos con etiquetas de calidad explícitas.

## Capacidades

- Puntuación de motivos para pedir otra fotografía: desenfoque, sobreexposición, oscuridad, encuadre, obstrucción y rotación.
- Decisión condicionada a la pregunta: un defecto visible no basta; evalúa si impide responder a la pregunta concreta.
- Visual question answering sobre el modelo base Gemma 4 multimodal.
- Clasificación y ranking de advertencias mediante scorer externo que acompaña al dataset.
- Correcciones de clase (seis) para ajustar la salida del adaptador.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito para este adaptador.

## Casos de uso

- Asistentes de accesibilidad para personas con discapacidad visual: el adaptador decide si la foto enviada por el usuario es suficientemente legible para responder a su pregunta y, si no, solicita una nueva captura con una razón concreta (por ejemplo, desenfoque), reduciendo respuestas erróneas sobre imágenes defectuosas.
- Triaje de imágenes en aplicaciones de soporte remoto: antes de enviar la foto a un operador humano o a un modelo mayor, el adaptador filtra capturas que no permitirán responder y pide repetición, ahorrando coste de inferencia posterior.
- Control de calidad en pipelines de captura móvil: integrado en una app de documentación (por ejemplo, lectura de etiquetas o recibos), detecta desenfoque u obstrucción y guía al usuario a repetir la foto en el momento.
- Moderación de calidad en datasets de VQA: el scorer del adaptador puede usarse para marcar pares imagen-pregunta poco fiables antes de incluirlos en un conjunto de entrenamiento o evaluación.
- Investigación en evaluación de políticas de abstención: sirve como referencia para estudiar el equilibrio entre pedir otra foto (falsos positivos) y responder con información insuficiente (falsos negativos) en sistemas multimodales.
- Verificación de fotogramas en vídeo o streams (caso ORBIT): evaluar la calidad de fotogramas individuales antes de responder preguntas sobre ellos, con etiquetas de calidad explícitas como referencia.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el adaptador con el modelo base y, en un caso, con una regla simple de nitidez. Las cifras son recuentos de aciertos e interrupciones bajo una cuota fija de advertencias, no puntuaciones estándar de benchmarks.

| Conjunto | Métrica | Adaptador | Gemma base | Regla de nitidez |
|---|---|---|---|---|
| VizWiz retenido (1.935 fotos, 385 avisos) | Defecto nombrado en preguntas no respondibles | 225 | 121 | no disponible |
| VizWiz retenido (1.935 fotos, 385 avisos) | Interrupciones en preguntas respondibles | 94 | 171 | no disponible |
| VizWiz retenido (4.267 fotos, 848 avisos) | Defecto nombrado correctamente | 518 | 253 | no disponible |
| VizWiz retenido (4.267 fotos, 848 avisos) | Interrupciones en preguntas respondibles | 203 | 362 | no disponible |
| ORBIT (750 fotogramas, 150 avisos) | Defectos nombrados correctamente | 52 | 33 | 43 |

En ORBIT, la diferencia frente al modelo base es distinguible, pero el intervalo de confianza frente a la regla de nitidez incluye cero, por lo que la mejora sobre esa regla no es concluyente. La mayor parte de la ganancia proviene del reconocimiento de desenfoque. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (5,6 MB), pero requiere cargar el modelo base Gemma 4 26B-A4B (26B totales, 4B activos) para inferencia.
- VRAM estimada: no disponible de forma oficial; en BF16 el modelo base de 26B requiere del orden de decenas de GB, aunque al ser MoE con 4B activos el coste de cómputo por token es menor que el de un denso de 26B.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo base exige GPUs de centro de datos (A100, H100) para BF16 sin cuantizar.
- Viabilidad en GPU de consumo: no confirmada; requeriría cuantización del modelo base, no documentada para este adaptador.
- Despliegue: PEFT con el modelo base; el autor documenta inferencia en BF16 con hasta 70 tokens visuales por imagen y un scorer externo. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Retake Seed113 (este) | 26B totales / 4B activos (base) + LoRA | no disponible | Decisión de pedir otra foto en VQA | no disponible (base Apache 2.0) | Repositorio Hugging Face, 55 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | VQA general | Apache 2.0 | Público en Hugging Face |
| Regla de nitidez (baseline del autor) | no aplica | no aplica | Detección de desenfoque | no disponible | Referencia en el writeup |

No se dispone de datos sobre otros adaptadores o modelos comparables de la misma competición en la información proporcionada.

## Limitaciones y advertencias

- La evaluación mide acuerdo con anotaciones, no si el usuario obtiene una mejor respuesta tras seguir la advertencia; el autor lo señala explícitamente.
- En ORBIT, la mejora frente a una regla simple de nitidez no es estadísticamente concluyente (el intervalo incluye cero).
- La mayor parte de la ganancia se concentra en el reconocimiento de desenfoque; el rendimiento en otras clases de defecto es menos claro.
- El adaptador depende de un prompt fijo, seis correcciones de clase y un scorer externo; usarlo fuera de ese pipeline puede degradar los resultados.
- Licencia del adaptador no disponible; el uso comercial exige verificar los términos del modelo base (Apache 2.0 según la model card) y de los datos de entrenamiento (VizWiz CC BY 4.0, anotaciones de calidad MIT).
- Riesgo de alucinación inherente al modelo base; no evaluado específicamente para este adaptador.
- Idiomas soportados y longitud de contexto no documentados.
- Repositorio con pocas descargas y sin likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YMRohit/halo-retake-seed113-private
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Dataset y scorer: https://huggingface.co/datasets/YMRohit/halo-vizwiz-posttraining/tree/68179afae956ea0328227c264383ec8da39b202e/scorer
- Writeup y evidencia: https://ymrohit-halo-competition-entries.static.hf.space/ft-gemma.html
- Herramienta Halo: https://github.com/whitecircle/halo
- Dataset VizWiz: https://vizwiz.org/tasks-and-datasets/vqa/
- Anotaciones de calidad VizWiz: https://github.com/chiutaiyin/VizWiz-QualityIssues
