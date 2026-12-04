# tysirai/VGG-BiLSTM-CTC-STR

## Resumen

VGG-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/VGG-BiLSTM-CTC-STR`. No es un modelo de lenguaje: se trata de un reconocedor de texto óptico (OCR) especializado que recibe una imagen y devuelve la cadena de texto contenida en ella. Su arquitectura combina un extractor de características convolucional de tipo VGG, una capa recurrente bidireccional BiLSTM para modelar la secuencia y una cabeza de decodificación CTC (Connectionist Temporal Classification), un esquema clásico y bien establecido en la literatura de reconocimiento de texto.

El modelo es una conversión de los pesos originales publicados por el equipo de Clova AI en el repositorio `deep-text-recognition-benchmark`, asociado al artículo de Baek et al. "What Is Wrong With Scene Text Recognition Model Comparisons? Dataset and Model Analysis" (ICCV 2019, arXiv:1904.01906). Los pesos se han convertido al formato de TysirAI y se ha verificado su fidelidad contra la implementación de referencia DeepTextRecognition (DTR), con tolerancias `atol=0` y `rtol=0` sobre la salida `text:labels`.

Con 8.453.669 parámetros, es un modelo compacto pensado para inferencia ligera en pipelines de OCR. Su relevancia radica en que ofrece una implementación reproducible y verificada de una de las arquitecturas de referencia en STR, con licencia Apache-2.0 tanto en código como en pesos, lo que facilita su uso comercial. Está entrenado exclusivamente con datos sintéticos (MJSynth y SynthText) y se distribuye como modelo alojado dentro del ecosistema TysirAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG + BiLSTM + CTC (reconocimiento de texto en escenas) |
| Parametros totales | 8.453.669 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con MJSynth y SynthText, predominantemente alfabeto latino) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema estándar de cuatro etapas descrito en el artículo de Baek et al.: transformación (opcional), extracción de características con una red convolucional de tipo VGG, modelado de secuencia con una BiLSTM y predicción con CTC. La cabeza CTC permite alinear secuencias de longitud variable sin necesidad de segmentación explícita a nivel de carácter, lo que la hace adecuada para texto de longitud arbitraria en imágenes. El modelo recibe imágenes normalizadas al rango [-1, 1], tal como se especifica en la model card y en el código de entrenamiento original (`dataset.py`).

El entrenamiento se realizó con dos conjuntos sintéticos: MJSynth (train) y SynthText (train). No se dispone de información sobre el número exacto de tokens de texto, la composición detallada del dataset, ni sobre si se aplicaron técnicas de ajuste fino posteriores como RLHF o DPO (no aplicables en este dominio). La model card no documenta innovaciones técnicas adicionales más allá de la conversión de pesos y la verificación de fidelidad contra la implementación de referencia.

## Capacidades

- Reconocimiento de texto en imágenes (scene text recognition): extrae la cadena de texto contenida en una imagen de entrada.
- Salida en formato `text:labels` de tipo `Text(B) [text]`, adecuada para procesamiento por lotes.
- Manejo de secuencias de longitud variable gracias a la decodificación CTC.
- Normalización de entrada documentada: imágenes en rango [-1, 1].
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo de visión a texto.
- Capacidades multilingües: no documentadas; el entrenamiento con MJSynth y SynthText sugiere cobertura principal del alfabeto latino.
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede procesar recortes de texto en imágenes de documentos y devolver la transcripción, aprovechando su naturaleza de OCR ligero y su bajo coste computacional (8,4 M de parámetros).
- Lectura de matrículas y señalización: adecuado para reconocer texto corto en imágenes de escenas, como placas o carteles, gracias a la cabeza CTC que maneja longitudes variables.
- Extracción de texto en capturas de pantalla: integrable en herramientas de accesibilidad o automatización que necesiten transcribir interfaces gráficas.
- Preprocesado en pipelines de análisis documental: puede actuar como primera etapa de OCR antes de un modelo de lenguaje que estructure la información extraída.
- Automatización de la introducción de datos desde formularios impresos: reconocimiento de campos de texto en imágenes de formularios para su volcado a sistemas de gestión.
- Moderación y análisis de imágenes con texto: detección y transcripción de texto en imágenes subidas por usuarios para su revisión posterior.
- Procesamiento por lotes en servidores modestos: su tamaño reducido permite desplegarlo en CPU o GPU de gama baja para tareas de OCR a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,4 M de parámetros, los pesos en fp32 ocupan aproximadamente 34 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en sistemas integrados.
- Opciones de despliegue: el modelo se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/VGG-BiLSTM-CTC-STR@v1")`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/VGG-BiLSTM-CTC-STR | 8.453.669 | no aplica | STR (OCR) | Apache-2.0 | Hugging Face (TysirAI) |
| deep-text-recognition-benchmark (original, Clova AI) | no disponible | no aplica | STR (OCR) | Apache-2.0 (codigo) | GitHub + Dropbox |
| Tesseract OCR | no disponible (motor clasico) | no aplica | OCR general | Apache-2.0 | Repositorio publico |
| TrOCR (Microsoft) | no disponible en la informacion | no aplica | OCR basado en transformer | MIT (segun publicacion) | Hugging Face |

La comparativa se limita a alternativas de la misma categoría funcional (OCR/STR). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos (MJSynth, SynthText): el rendimiento en texto real de dominios muy distintos (manuscrito, tipografías atípicas, idiomas no latinos) puede degradarse.
- Idiomas soportados no documentados; se espera cobertura limitada al alfabeto latino.
- Riesgo de errores en texto muy corto, con ruido, rotaciones severas o baja resolución, inherente a los sistemas CTC.
- La licencia de los datos de entrenamiento figura como "unknown", lo que puede suponer un riesgo legal para uso comercial pese a que los pesos se distribuyen como Apache-2.0.
- No es un modelo generativo ni conversacional: no debe emplearse para tareas de lenguaje, razonamiento o agentes.
- La model card advierte de que la normalización de entrada debe ser [-1, 1]; alimentar imágenes en [0, 1] puede degradar la salida.
- No se documentan sesgos específicos, pero al ser un modelo de OCR los sesgos provienen de la distribución de los datos sintéticos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/VGG-BiLSTM-CTC-STR
- Paper: https://arxiv.org/abs/1904.01906
- Repositorio original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://www.dropbox.com/sh/j3xmli4di1zuv3s/AAArdcPgz7UFxIHUuKNOeKv_a?dl=0
