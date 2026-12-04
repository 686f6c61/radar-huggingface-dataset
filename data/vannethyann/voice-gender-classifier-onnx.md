# VannethYann/voice-gender-classifier-onnx

## Resumen

Voice-gender-classifier-onnx es una conversión a formato ONNX del modelo original JaesungHuh/voice-gender-classifier, desarrollado por Jaesung Huh. Se trata de un clasificador de audio binario que determina si una voz pertenece a un hablante masculino o femenino. El autor de esta conversión, VannethYann, mantiene los pesos originales sin modificar y solo cambia el formato de serialización para permitir su uso en entornos de inferencia que no disponen de PyTorch.

El modelo se basa en la arquitectura ECAPA-TDNN, una red neuronal con atención de canal, propagación y agregación estadística, ampliamente utilizada en tareas de verificación y clasificación de hablante. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales y de código abierto.

Su relevancia actual radica en que permite ejecutar una clasificación de género por voz en producción sin depender del stack de PyTorch, algo útil en aplicaciones de doblaje, moderación de audio o enrutamiento de llamadas. La model card indica que se emplea en la aplicación Khmer Dubber para seleccionar una voz sintética acorde al género del hablante original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal con atención de canal, propagación y agregación estadística) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de audio; entrada `[1, 80, frames]` de log-mel) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificación acústica de género, no dependiente de idioma según la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado desde safetensors de PyTorch) |

## Arquitectura y entrenamiento

El modelo original es una ECAPA-TDNN, una variante de red neuronal convolucional con mecanismos de atención de canal y agregación estadística que se emplea habitualmente en tareas de reconocimiento de hablante. La entrada del modelo exportado no es audio en bruto, sino características log-mel calculadas por el llamador: pre-énfasis, espectrograma mel de 80 bandas, logaritmo y sustracción de la media temporal, con forma `[1, 80, frames]`. La salida son dos logits correspondientes a las clases `[male, female]`.

La conversión a ONNX se realizó con el script `export_gender_onnx.py` incluido en el código fuente de la aplicación Khmer Dubber. Según la model card, la exportación se validó comparando la salida ONNX con la salida PyTorch original, con una tolerancia de 1e-3. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de una conversión de pesos y no de un entrenamiento nuevo.

## Capacidades

- Clasificación binaria de género por voz: devuelve dos logits `[male, female]` a partir de características log-mel de 80 bandas.
- Inferencia sin PyTorch: el formato ONNX permite ejecutar el modelo con ONNX Runtime u otros motores compatibles.
- Integración en pipelines de audio: la entrada es un tensor de características precalculadas, lo que facilita su inclusión en aplicaciones de procesamiento de audio existentes.
- Uso en aplicaciones de doblaje y síntesis de voz: la model card menciona su uso en Khmer Dubber para seleccionar una voz sintética acorde al género detectado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües declaradas; la tarea es acústica y no depende del idioma según la información disponible.
- No incluye modo thinking, visión ni audio de entrada directo (requiere características log-mel precalculadas).

## Casos de uso

- Doblaje automático de vídeo: el modelo clasifica el género de la voz original y la aplicación selecciona una voz sintética coherente, como en el caso de Khmer Dubber. Es adecuado por su bajo coste computacional y su formato ONNX ligero.
- Enrutamiento de llamadas en centros de contacto: permite derivar llamadas a agentes o flujos específicos según el género detectado del hablante, con inferencia en tiempo real sobre características log-mel.
- Moderación y análisis de audio en plataformas: clasificación de segmentos de voz para estadísticas de diversidad o para filtrar contenido, integrable en pipelines de procesamiento por lotes.
- Personalización de asistentes de voz: adaptar el tono o la voz de respuesta según el género del usuario detectado en la interacción.
- Investigación en procesamiento de habla: servir como componente base para experimentos de verificación de hablante o análisis prosódico, al ser un modelo ECAPA-TDNN ligero y de licencia permisiva.
- Aplicaciones móviles o edge: al exportarse a ONNX y ocupar 0,1 GB, puede desplegarse en dispositivos con recursos limitados usando ONNX Runtime Mobile.
- Preprocesamiento en pipelines de transcripción: etiquetar segmentos por género para mejorar la diarización o la asignación de hablantes en herramientas de subtitulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la exportación ONNX se validó frente a la salida PyTorch con una tolerancia de 1e-3, sin reportar métricas de precisión, exactitud ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (por ejemplo, NVIDIA T4, RTX 3060 o superiores); no se requieren aceleradores de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 1 GB de VRAM libre, aunque el dato exacto no está documentado.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), ONNX Runtime Mobile, y cualquier motor compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| VannethYann/voice-gender-classifier-onnx | ECAPA-TDNN | no disponible | no aplica | MIT | ONNX | Hugging Face |
| JaesungHuh/voice-gender-classifier | ECAPA-TDNN | no disponible | no aplica | MIT | safetensors (PyTorch) | Hugging Face |
| Modelos de clasificación de género por voz en torchaudio | varias (ECAPA-TDNN, x-vector) | no disponible | no aplica | variable | PyTorch | torchaudio / Hugging Face |

La comparativa se limita al modelo original y a alternativas genéricas de la misma categoría, ya que no se dispone de datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Clasificación binaria: el modelo solo distingue entre masculino y femenino, sin contemplar identidades no binarias ni otras categorías de género.
- Sesgos potenciales: al ser un clasificador acústico, puede presentar sesgos según edad, acento, calidad de grabación o tono de voz, aunque no se documentan en la información disponible.
- Riesgo de error en voces ambiguas o fuera de distribución: no se reportan métricas de precisión, por lo que el rendimiento real en producción es desconocido.
- Dependencia de preprocesamiento: requiere que el llamador calcule las características log-mel con los mismos parámetros (pre-énfasis, 80 bandas mel, log, resta de media temporal); un preprocesamiento distinto degradará los resultados.
- Licencia MIT: permite uso comercial y modificación, pero se debe conservar el aviso de copyright original (Copyright (c) 2024 jaesunghuh).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; su uso está acotado a clasificación de audio.
- Advertencia ética: el uso de clasificación de género por voz puede plantear problemas de privacidad y de trato discriminatorio; conviene evaluar su idoneidad en cada contexto.

## Enlaces

- [Hugging Face: VannethYann/voice-gender-classifier-onnx](https://huggingface.co/VannethYann/voice-gender-classifier-onnx)
- [Hugging Face: JaesungHuh/voice-gender-classifier (modelo base)](https://huggingface.co/JaesungHuh/voice-gender-classifier)
- [Repositorio de código del modelo original](https://github.com/JaesungHuh/voice-gender-classifier)
