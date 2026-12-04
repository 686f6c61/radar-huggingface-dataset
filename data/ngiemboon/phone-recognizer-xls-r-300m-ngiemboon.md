# ngiemboon/phone-recognizer-XLS-R-300M-ngiemboon

## Resumen

El Phone Recognizer XLS-R-300M — Ngiemboon es un modelo de reconocimiento fonético (no ortográfico) para ngiemboon, una lengua bantú de las Grassfields (Camerún) con tono fonémico. Lo desarrolla el proyecto MENKIN y se construye sobre `facebook/wav2vec2-xls-r-300m`, afinado completamente para emitir secuencias de fonos mediante CTC. Su función dentro del sistema MENKIN es actuar como canal de evidencia acústica (Ch2): mientras un ASR ortográfico pierde tono y calidad vocálica en el texto, este modelo reporta lo que se ha dicho, en fonos, directamente desde el audio.

El inventario de salida consta de 74 unidades fonéticas, con nasales silábicas (ŋ̩, m̩) y oclusivas prenasalizadas (mb, nd, ŋg) tratadas como unidades simples, y el símbolo `|` como frontera de palabra. El tono se modela deliberadamente fuera del CTC: lo gestiona un canal determinista de F0 separado en el sistema MENKIN. El modelo tiene 315.514.570 parámetros y se distribuye en safetensors con licencia CC-BY-4.0.

Es relevante por su enfoque en un escenario de muy bajos recursos: 23 horas de etiquetas fonéticas derivadas de 11.767 clips del corpus de habla ngiemboon de MENKIN, con un PER de desarrollo de 0,102 y un PER en test retenido de 0,387. No es un ASR de uso general, sino un componente especializado de un pipeline de corrección ASR para una lengua concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (XLS-R) con cabeza CTC; fine-tuning completo, extractor CNN congelado |
| Parametros totales | 315.514.570 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; clips de entrenamiento de 2-10 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | ngiemboon (nnh) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `facebook/wav2vec2-xls-r-300m`, un transformer preentrenado de forma autosupervisada sobre habla multilingüe, y se afina completamente para CTC sobre fonos, manteniendo congelado el extractor de características CNN. La entrada es audio mono a 16 kHz y la salida son posteriores CTC sobre un inventario de 74 unidades, con `|` para fronteras de palabra y los especiales `<blank>` (id 0) y `<unk>` (id 1). No se modela el tono en los objetivos CTC.

El entrenamiento usa 23 horas de etiquetas fonéticas construidas a partir del corpus de habla ngiemboon de MENKIN (11.767 clips; secuencias de fonos sin tono con fronteras de palabra). La receta incluye bf16, batch efectivo de 16, AdamW con warmup lineal y 13 épocas, seleccionando el mejor checkpoint por PER de desarrollo (época 12). Se entrenó en 2× RTX 3090. La curva de entrenamiento (incluida como `train_log.jsonl`) muestra un descenso del PER de desarrollo de 1,0 a 0,227 en la época 2, 0,103 en la época 10 y 0,102 en la época 12, con meseta en la 13.

## Capacidades

- Reconocimiento fonético de habla ngiemboon: convierte audio en secuencias de fonos mediante decodificación CTC voraz.
- Inventario de 74 unidades con nasales silábicas y oclusivas prenasalizadas como unidades simples.
- Marcado de fronteras de palabra mediante el símbolo `|`.
- Manejo de audio de cualquier contenedor, remuestreado a 16 kHz mono.
- No modela tono: el tono se delega a un canal F0 determinista externo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno.
- No tiene capacidades de visión, audio generativo ni texto libre.
- Capacidad multilingüe limitada a ngiemboon; no se documentan otros idiomas.

## Casos de uso

- Corrección ASR en ngiemboon: el modelo actúa como canal de evidencia acústica dentro del sistema MENKIN, aportando la secuencia de fonos realmente pronunciada para contrastarla con la salida ortográfica del ASR y corregir tono y calidad vocálica.
- Documentación lingüística: transcripción fonética de grabaciones de campo para análisis fonológico, con salida alineable a inventarios de fonos y fronteras de palabra.
- Análisis de contraste vocálico: útil para estudiar pares como ʉ/u, aunque el propio autor advierte que ese contraste queda parcialmente aplanado en el espacio de fonos.
- Verificación de pronunciación: comparar la secuencia de fonos decodificada con una referencia esperada para detectar desviaciones en lectura o elicitación.
- Investigación en lenguas de bajos recursos: base reproducible para experimentos de reconocimiento fonético en lenguas bantúes con tono, dado que se documentan receta, hardware y curva de entrenamiento.
- Integración en pipelines de evaluación de ASR: proporcionar una referencia fonética independiente de la ortografía para medir errores a nivel de fono en lugar de a nivel de palabra.
- Preprocesado para síntesis o lexicografía: generar transcripciones fonéticas de corpus orales que alimenten diccionarios o sistemas TTS con capa de diccionario.

## Benchmarks y rendimiento

| Split | PER (phone error rate) |
|---|---|
| dev | 0,102 |
| test retenido (536 clips) | 0,387 |
| test: Common Voice | 0,345 |
| test: TTS-synthesized | 0,339 |
| test: AfriLang read speech | 0,401 |

El autor señala que las dos evaluaciones usan convenciones de referencia distintas (la construcción de etiquetas del laboratorio frente a la suya) y que ambos resultados se reportan por transparencia. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 315,5 M de parámetros en fp32 los pesos ocupan aproximadamente 1,26 GB, y en bf16/fp16 alrededor de 0,63 GB, a lo que se suma el estado de activaciones durante la inferencia.
- GPU recomendadas: el entrenamiento se realizó en 2× RTX 3090; para inferencia basta una GPU consumer moderna con al menos 4-6 GB de VRAM libre en precisión reducida.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: `transformers` con `Wav2Vec2ForCTC` (ejemplo oficial de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phone Recognizer XLS-R-300M — Ngiemboon | 315,5 M | no disponible | Reconocimiento fonético ngiemboon | CC-BY-4.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m | ~300 M | no disponible | ASR multilingüe (base) | Apache-2.0 (según model card original) | Hugging Face |
| Modelos ASR para ngiemboon | no disponible | no disponible | ASR ortográfico | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación con el modelo base es estructural (mismo backbone), no de rendimiento.

## Limitaciones y advertencias

- El PER en test retenido (0,387) es notablemente superior al de desarrollo (0,102), lo que indica una brecha de generalización relevante.
- El contraste de calidad vocálica ʉ/u queda parcialmente aplanado en el espacio de fonos; el autor lo cubre con el canal de tono/F0 y la capa de diccionario del sistema MENKIN.
- El modelo está pensado para habla de longitud de frase; palabras aisladas muy cortas quedan fuera de dominio (los clips de entrenamiento son de 2-10 s).
- No modela tono: cualquier uso que requiera tono debe combinarse con un canal F0 externo.
- Entrenado únicamente con 23 horas de datos de una sola lengua; el riesgo de sobreajuste al dominio y a los hablantes del corpus es alto.
- Riesgo de alucinación fonética en audio ruidoso o fuera de dominio, inherente a los modelos CTC.
- Sesgos de hablante, género, edad y dialecto no documentados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar al proyecto MENKIN y cumplir las condiciones de la licencia.
- No se documentan cuantizaciones ni requisitos oficiales de hardware; las estimaciones de VRAM son cálculos a partir del número de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngiemboon/phone-recognizer-XLS-R-300M-ngiemboon
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Paper: en preparación (según la model card, no disponible aún)
