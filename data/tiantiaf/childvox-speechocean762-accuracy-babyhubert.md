# tiantiaf/childvox-speechocean762-accuracy-babyhubert

## Resumen

ChildVox SpeechOcean762 Accuracy BabyHuBERT es un modelo de clasificación de audio derivado de BabyHuBERT, un codificador auto-supervisado multilingüe especializado en habla infantil. Lo publica Tiantian Feng (University of Southern California) como parte del benchmark ChildVox, aceptado en EMNLP 2026 Main. El modelo resuelve una tarea concreta: clasificar la calidad de pronunciación (accuracy) de segmentos de habla en tres categorías derivadas de las puntuaciones originales de SpeechOcean762 (Poor or Understandable, Good, Excellent).

La relevancia del modelo radica en su dominio de aplicación: el habla infantil es difícil de procesar para los sistemas ASR convencionales por las características acústicas y prosódicas propias de los niños (tono más alto, menor estabilidad articulatoria, variabilidad en la duración de los fonemas). Partir de BabyHuBERT, preentrenado específicamente con grabaciones centradas en niños, aporta una ventaja frente a codificadores entrenados solo con habla adulta.

El modelo se distribuye como fine-tune sobre MarvinLvn/BabyHuBERT, con pesos en safetensors y una envoltura propia (`BabyHuBERTWrapper`) que requiere el repositorio `childvox-release`. El repositorio pesa 1,9 GB y el modelo se ofrece con cinco particiones (folds 1 a 5) para evaluaciones cruzadas. La licencia es openrail, aunque la model card restringe explícitamente el uso comercial y el uso clínico o diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BabyHuBERT (encoder transformer auto-supervisado, base de HuBERT adaptada a habla infantil) con cabeza de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 15 segundos según el modelo base; en la práctica se recorta a 10 segundos (160 000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (según la model card); el dataset de fine-tuning SpeechOcean762 es de inglés no nativo |
| Licencia | openrail (con restricciones adicionales de uso comercial y clínico indicadas en la model card) |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de BabyHuBERT, un codificador auto-supervisado multilingüe diseñado para segmentar hablantes en grabaciones longitudinales centradas en niños (Charlot et al., 2025). Sobre esa base se añade una cabeza de clasificación y se fine-tunea con el corpus SpeechOcean762, un conjunto de evaluación de pronunciación de inglés no nativo con anotaciones a nivel de frase, palabra y fonema. La tarea concreta es de clasificación de audio en tres clases, construidas agrupando las puntuaciones de accuracy originales: Poor or Understandable (≤ 6), Good (7-8) y Excellent (> 8).

El entrenamiento se organiza en cinco particiones (folds 1 a 5), lo que permite validación cruzada y evaluación de robustez. La entrada se estandariza a 16 kHz, mono, con recorte a 10 segundos aunque el modelo base admita hasta 15. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO; al tratarse de una tarea de clasificación supervisada, lo habitual es un entrenamiento con cross-entropy sobre las etiquetas, pero este extremo no se confirma en la model card.

## Capacidades

- Clasificación de calidad de pronunciación en tres categorías (Poor or Understandable, Good, Excellent) a partir de audio de habla.
- Extracción de embeddings intermedios: la llamada `model(data, return_feature=True)` devuelve logits y representaciones latentes, útiles para análisis posteriores o para congelar el encoder en otras tareas.
- Procesamiento de habla infantil y adulta: el corpus de entrenamiento es mitad infantil y mitad adulto, de modo que el modelo ha visto ambos tipos de voz.
- Entrada de audio a 16 kHz, mono, con segmentos de hasta 10 segundos en la práctica.
- Soporte multilingüe declarado, aunque el fine-tune se ha realizado sobre un corpus de inglés no nativo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de audio, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Evaluación de pronunciación en aplicaciones educativas: el modelo clasifica segmentos de audio de estudiantes en tres niveles de calidad, lo que permite generar retroalimentación automática en plataformas de aprendizaje de idiomas. Su entrenamiento con habla infantil lo hace especialmente adecuado para públicos jóvenes.
- Investigación en adquisición del lenguaje: los embeddings devueltos por `return_feature=True` permiten analizar la evolución de la calidad articulatoria en grabaciones longitudinales de niños, un caso de uso alineado con el benchmark ChildVox.
- Triaje de calidad en corpus de habla infantil: antes de entrenar un ASR específico para niños, se puede usar el modelo para filtrar segmentos con pronunciación deficiente o ruidosa y equilibrar el dataset.
- Herramientas de logopedia asistida (con supervisión humana): el modelo puede servir como señal auxiliar para que un profesional priorice qué grabaciones revisar, siempre que la decisión final recaiga en el experto.
- Evaluación comparativa de sistemas de síntesis de voz infantil: al clasificar la calidad de segmentos generados, se puede medir de forma objetiva si un TTS produce habla infantil plausible.
- Investigación en robustez de codificadores de habla: al ser un fine-tune sobre BabyHuBERT, sirve como punto de referencia para estudiar cómo se transfieren representaciones auto-supervisadas a tareas de clasificación fina en dominios de baja disponibilidad de datos.
- Análisis de datos en estudios clínicos observacionales: con las cautelas éticas y legales pertinentes, puede apoyar la caracterización agregada de muestras de habla infantil en estudios poblacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara métricas de F1 y accuracy como criterios de evaluación, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no conocerse el número de parámetros. El repositorio pesa 1,9 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero este dato no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repo, una GPU con 8 GB o más debería ser suficiente para inferencia en precisión completa; una RTX 4090, A100 o H100 no serían necesarias.
- Cabe en GPU de consumo: probablemente sí (el repo de 1,9 GB es compatible con GPUs de 8 GB o menos), aunque no se especifica en la información disponible.
- Opciones de despliegue: la model card solo documenta el uso mediante `BabyHuBERTWrapper` del repositorio `childvox-release`, con PyTorch y la librería transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox SpeechOcean762 Accuracy BabyHuBERT | Clasificación de calidad de pronunciación (3 clases) | no disponible | 10-15 s de audio | openrail con restricciones | Hugging Face |
| MarvinLvn/BabyHuBERT (base) | Segmentación de hablantes en habla infantil | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de evaluación de pronunciación sobre wav2vec2/HuBERT | Regresión de scores de pronunciación | variable | variable | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente a codificadores genéricos es el preentrenamiento específico en habla infantil y la formulación como clasificación de tres clases en lugar de regresión continua.

## Limitaciones y advertencias

- Uso clínico o diagnóstico fuera de alcance: la model card prohíbe explícitamente aplicaciones de cribado de trastornos del desarrollo o del lenguaje y la evaluación individual sin revisión de un experto humano.
- Prohibición de uso comercial: aunque la licencia es openrail, la model card indica "No commercial use", lo que restringe su integración en productos.
- Prohibición de vigilancia y aplicaciones invasivas de la privacidad.
- Datos sensibles: el habla infantil exige consentimiento informado, aprobación de un comité de ética (IRB) y cumplimiento de la normativa local de protección de datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en segmentos ruidosos, con solapamiento de hablantes o con acentos no representados en SpeechOcean762.
- Sesgo de dominio: el fine-tune se ha hecho sobre inglés no nativo; el rendimiento en otros idiomas, pese a la etiqueta multilingüe, no está documentado.
- Limitación de longitud: los segmentos se recortan a 10 segundos, por lo que audios más largos pierden información.
- Sin datos de benchmarks públicos que permitan estimar la fiabilidad en producción.
- El modelo requiere código externo (`childvox-release`) para cargarse, lo que añade una dependencia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-accuracy-babyhubert
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox: https://arxiv.org/abs/2605.29257
- Paper BabyHuBERT: https://arxiv.org/abs/2509.15001
- Modelo base BabyHuBERT: https://huggingface.co/MarvinLvn/BabyHuBERT
- Dataset SpeechOcean762 (referencia en Interspeech 2021): https://doi.org/10.21437/Interspeech.2021-1259
- Contacto del autor: tiantiaf@usc.edu
