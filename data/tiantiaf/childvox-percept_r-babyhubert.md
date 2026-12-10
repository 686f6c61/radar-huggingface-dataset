# tiantiaf/childvox-percept_r-babyhubert

## Resumen

ChildVox PERCEPT-R BabyHuBERT es un clasificador de audio especializado en la producción infantil del fonema /ɹ/ en inglés americano. Lo desarrolla Tiantian Feng y colaboradores en el marco del benchmark ChildVox, presentado en EMNLP 2026, y se obtiene mediante fine-tuning del modelo auto-supervisado BabyHuBERT sobre el corpus PERCEPT-R, un conjunto de grabaciones de habla infantil y clínica alojado en PhonBank/TalkBank.

El modelo resuelve una tarea binaria muy concreta: distinguir entre producciones róticas correctas (`Rhotic`) y producciones derróticas (`Derhotic`), es decir, aquellas en las que el niño no articula correctamente la /ɹ/ inglesa. Esta distinción es relevante en investigación fonética y fonoaudiología, donde la clasificación automática de producciones infantiles permite analizar grandes volúmenes de grabaciones sin anotación manual.

Técnicamente es un modelo de clasificación de audio construido sobre un encoder tipo HuBERT adaptado a habla infantil multilingüe, con entradas de hasta 2 segundos a 16 kHz mono. Su licencia CC BY-NC-SA 3.0 y su ámbito de uso restringido lo orientan exclusivamente a investigación académica, no a producción comercial ni a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo HuBERT (BabyHuBERT) con cabeza de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2 segundos de audio (32 000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (entrenado y evaluado sobre inglés americano infantil en PERCEPT-R) |
| Licencia | CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (repo de 1,9 GB, librería transformers con PyTorch Model Hub Mixin) |

## Arquitectura y entrenamiento

El modelo parte de BabyHuBERT, un encoder auto-supervisado diseñado específicamente para habla centrada en el niño y para la segmentación de hablantes en grabaciones longitudinales. Sobre esa base se añade un wrapper (`BabyHuBERTWrapper`) con una cabeza de clasificación que produce logits para dos clases, `Derhotic` y `Rhotic`, y que puede devolver también embeddings de características.

El fine-tuning se realiza sobre PERCEPT-R, corpus de inglés americano infantil y clínico especializado en la clasificación de /ɹ/. La model card indica que el entrenamiento se organiza en cinco particiones (folds 1 a 5), seleccionables en la carga del modelo mediante el argumento `fold_idx`. Los segmentos de lectura de palabras infantiles usados en el entrenamiento son cortos, por lo que la entrada se recorta a 2 segundos. No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en clasificación de audio).

## Capacidades

- Clasificación binaria de audio: distingue producciones róticas (`Rhotic`) de derróticas (`Derhotic`) de la /ɹ/ inglesa en habla infantil.
- Extracción de embeddings: la llamada al modelo con `return_feature=True` devuelve logits y representaciones latentes, útiles para análisis posteriores o modelos aguas abajo.
- Procesamiento de segmentos cortos: entradas de hasta 2 segundos, 16 kHz, mono.
- Soporte de cinco particiones de validación cruzada mediante `fold_idx`, lo que permite reproducir evaluaciones por fold.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Investigación fonética sobre adquisición de /ɹ/: clasificar automáticamente miles de producciones infantiles de un corpus para estudiar la evolución de la articulación rótica a lo largo del desarrollo, usando los cinco folds para robustez estadística.
- Anotación asistida de corpus de habla infantil: preetiquetar segmentos de PERCEPT-R o corpus compatibles y reducir el esfuerzo de anotación manual antes de la revisión por expertos.
- Análisis de eficacia de intervenciones logopédicas en contexto de investigación: comparar la proporción de producciones róticas antes y después de una intervención, siempre con supervisión de especialistas y sin uso diagnóstico.
- Extracción de características para modelos aguas abajo: emplear los embeddings devueltos por el wrapper como entrada para clasificadores de madurez articulatoria o de otros fenómenos fonéticos.
- Evaluación comparativa de encoders de habla infantil: usar el modelo como referencia en benchmarks tipo ChildVox para medir cuánto aporta un encoder especializado frente a modelos de habla adulta.
- Reproducibilidad de resultados académicos: replicar las cifras del paper ChildVox cargando cada fold con `fold_idx` y el pipeline oficial del repositorio `childvox-release`.
- Docencia y experimentación en procesamiento de habla infantil: servir de ejemplo práctico de fine-tuning de un modelo auto-supervisado sobre un corpus restringido y de gestión de licencias no comerciales.

## Benchmarks y rendimiento

La model card declara las métricas `f1` y `accuracy` como métricas de evaluación, pero no incluye valores numéricos en la información proporcionada. El paper asociado (arXiv 2605.29257) es la fuente donde se publican los resultados por fold.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,9 GB en safetensors, por lo que la inferencia en fp32 requiere del orden de 2 a 4 GB de VRAM; en fp16 aproximadamente la mitad. Cifra exacta de parámetros no disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problema. Para procesar lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU de consumo: RTX 3050/3060/4060/4090, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el modelo se carga con `transformers` mediante el wrapper del repositorio `childvox-release`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador de audio no es esperable que estos motores de generación de texto lo soporten.
- Latencia y throughput: no disponibles. Con entradas de 2 segundos y un encoder HuBERT, la latencia por muestra en GPU moderna es del orden de milisegundos, pero no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| childvox-percept_r-babyhubert | Clasificación binaria de /ɹ/ infantil | no disponible | 2 s de audio | CC BY-NC-SA 3.0 | Hugging Face |
| MarvinLvn/BabyHuBERT (modelo base) | Encoder auto-supervisado de habla infantil | no disponible | no disponible | no disponible en la información | Hugging Face |
| Encoders de habla adulta tipo wav2vec 2.0 / HuBERT estándar | Representaciones de habla general | 95M a 1B según variante | variable | MIT / Apache 2.0 en la mayoría de variantes | Hugging Face |

La comparación directa con otros clasificadores de /ɹ/ no está disponible en la información proporcionada. La diferencia clave frente al modelo base es la cabeza de clasificación supervisada y el ajuste específico al corpus PERCEPT-R; frente a encoders de habla adulta, la ventaja declarada es la especialización en habla infantil, aunque no se aportan cifras comparativas en la model card.

## Limitaciones y advertencias

- Uso fuera de alcance explícito: aplicaciones clínicas o diagnósticas, cribado de trastornos del desarrollo o del lenguaje, evaluación individual del desarrollo sin revisión humana experta, vigilancia y cualquier uso invasivo de la privacidad.
- Prohibido el uso comercial: la licencia CC BY-NC-SA 3.0 lo impide expresamente.
- Datos altamente sensibles: las grabaciones de habla infantil exigen consentimiento de las familias, aprobación de un comité de ética o IRB y cumplimiento de la normativa aplicable en cada jurisdicción.
- Restricción de dominio: entrenado sobre inglés americano infantil de PERCEPT-R; el rendimiento en otras lenguas, acentos o habla adulta no está caracterizado.
- Ventana de entrada muy corta: 2 segundos, insuficiente para contextos más amplios o para fenómenos que requieran contexto conversacional.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en producciones ambiguas o con ruido; requiere validación humana en cualquier uso de investigación sensible.
- Sesgos: no se documentan análisis de sesgo por edad, sexo, dialecto o condición clínica en la información disponible.
- Obligación de citar: el uso requiere citar el paper de ChildVox, el paper de PERCEPT-R y el paper de BabyHuBERT, además de respetar las Ground Rules de TalkBank.
- Repositorio con pocas descargas (16) y un solo like: ecosistema de validación aún muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-percept_r-babyhubert
- Repositorio de código ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (EMNLP 2026): https://arxiv.org/abs/2605.29257
- Paper BabyHuBERT: https://arxiv.org/abs/2509.15001
- Modelo base BabyHuBERT: https://huggingface.co/MarvinLvn/BabyHuBERT
- Paper PERCEPT-R (Interspeech 2022): https://doi.org/10.21437/Interspeech.2022-10785
- PhonBank / TalkBank: https://talkbank.org/phon/
- Ground Rules de TalkBank: https://talkbank.org/0share/rules.html
- Licencia CC BY-NC-SA 3.0: https://creativecommons.org/licenses/by-nc-sa/3.0/
