# Sedyem/sidon-onnx

## Resumen

Sidon-ONNX es una exportación al formato ONNX del predictor del modelo Sidon v0.1, desarrollado por el laboratorio sarulab-speech. Sidon es un sistema de restauración y mejora de voz que opera a 48 kHz, orientado a recuperar calidad en grabaciones degradadas (ruido de fondo, artefactos de compresión, reverberación). Esta versión concreta, publicada por el usuario Sedyem, contiene únicamente el predictor en fp32 (774 MB) y delega el vocoder a un repositorio separado (soniqo/Sidon-ONNX).

El interés de esta ficha radica en que empaqueta un componente de un modelo de restauración de voz en un grafo ONNX portable, lo que permite su despliegue en runtimes ligeros (ONNX Runtime, aplicaciones de escritorio) sin depender de PyTorch. El autor lo usa en su aplicación Audio Enhance.

No se dispone de datos sobre arquitectura interna, número de parámetros, contexto ni idiomas soportados más allá de lo indicado en la model card. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor de un sistema de restauración de voz; el front-end usa características fbank de w2v-BERT) |
| Parametros totales | no disponible (el archivo ONNX del predictor pesa 774.658.953 bytes en fp32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo fp32 en este repositorio; no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, fp32); archivo `sidon-predictor.onnx` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del predictor. La model card indica que la entrada son características fbank de 80 bandas extraídas por el front-end w2v-BERT a 16 kHz, y que la salida son características latentes que consume el vocoder de Sidon para producir audio a 48 kHz. El sistema completo se plantea, por tanto, como un pipeline en dos etapas: front-end de características, predictor y vocoder.

El export se generó con el script `tools/export/export_sidon.py` usando opset 17 en fp32, partiendo de la revisión `b3b02d8bbd55fdbc410e6e46e76ef95ace4fbf52` del modelo original. El autor reporta que las salidas del grafo ONNX coinciden con las de PyTorch con un SNR de entre 90,8 y 97,9 dB sobre los fixtures de referencia, lo que indica una fidelidad numérica muy alta respecto al modelo original. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Restauración de voz: recuperación de señal limpia a partir de audio degradado.
- Mejora de habla (speech enhancement): reducción de ruido y artefactos.
- Conversión audio-a-audio a 48 kHz mediante el pipeline predictor + vocoder.
- Ejecución portable vía ONNX Runtime, sin dependencia de PyTorch en inferencia.
- Entrada basada en características fbank de 80 bandas (16 kHz) del front-end w2v-BERT.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio generativo más allá de la restauración.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Restauración de archivos de audio históricos: el predictor procesa características fbank extraídas de grabaciones antiguas y el vocoder reconstruye la señal a 48 kHz, útil para digitalizar archivos con ruido de cinta o compresión agresiva.
- Limpieza de pistas de voz para podcast y vídeo: integración en una aplicación de escritorio (como Audio Enhance) que aplica el grafo ONNX sobre la pista de voz antes de la mezcla final.
- Preprocesado para reconocimiento automático de voz (ASR): mejorar la señal de entrada antes de pasarla a un sistema ASR para reducir la tasa de error en entornos ruidosos.
- Restauración en pipelines de producción sin PyTorch: al ser ONNX, se puede desplegar en servicios con ONNX Runtime, lo que simplifica la imagen de contenedor y reduce dependencias.
- Herramientas de accesibilidad: mejora de audios de baja calidad para transcripción o escucha asistida en aplicaciones de escritorio.
- Procesado por lotes de archivos de audio: el formato ONNX permite ejecutar el predictor en CPU o GPU con ONNX Runtime, adecuado para tareas de restauración masiva de un archivo a otro.
- Integración en aplicaciones nativas multiplataforma: el grafo ONNX es portable a Windows, macOS y Linux mediante los bindings de ONNX Runtime, lo que encaja con el caso de uso declarado por el autor (app de escritorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico es la fidelidad del export: SNR de 90,8 a 97,9 dB frente a PyTorch sobre los fixtures de referencia, que mide la equivalencia numérica del grafo, no la calidad de restauración.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el predictor en fp32 ocupa unos 775 MB en disco, por lo que la huella en memoria rondará ese orden de magnitud más los buffers de activación.
- GPU recomendadas: no documentadas por el autor. Cualquier GPU con al menos 2 GB de VRAM libre debería poder cargar el predictor en fp32, aunque no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo moderna (GTX 1650 o superior) por el tamaño del grafo, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en aplicaciones de escritorio; requiere además el vocoder de soniqo/Sidon-ONNX y un front-end que extraiga las características fbank de w2v-BERT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / frecuencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedyem/sidon-onnx (este) | Predictor de restauración de voz | ONNX fp32 | MIT | 48 kHz (salida del sistema completo) | Hugging Face, 0 descargas |
| sarulab-speech/sidon-v0.1 | Modelo original completo | PyTorch (presumiblemente) | MIT | 48 kHz | Hugging Face |
| soniqo/Sidon-ONNX | Vocoder ONNX del sistema Sidon | ONNX | no disponible en esta ficha | 48 kHz | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para comparar rendimiento con alternativas de la misma categoría (por ejemplo, otros modelos de speech enhancement). La comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Este repositorio contiene solo el predictor; sin el vocoder (soniqo/Sidon-ONNX) y el front-end w2v-BERT no produce audio utilizable.
- No se documentan sesgos conocidos, pero al ser un modelo de restauración de voz puede alterar características de la señal (timbre, prosodia) en función de la degradación de entrada.
- Riesgo de artefactos o alucinación acústica: los modelos generativos de audio pueden introducir contenido no presente en la señal original, especialmente con entradas muy degradadas.
- No hay información sobre idiomas soportados ni sobre el comportamiento con voces no presentes en el entrenamiento.
- Licencia MIT, lo que permite uso comercial, pero los pesos originales son de sarulab-speech y este repositorio solo redistribuye el export; conviene revisar la licencia del modelo base.
- El repositorio tiene 0 descargas y 1 like, y fue creado recientemente: no hay evidencia de uso en producción ni validación externa.
- No se documentan requisitos de versión de ONNX Runtime ni compatibilidad con aceleradores específicos (CUDA, DirectML, CoreML).
- El pipeline completo (front-end + predictor + vocoder) no se distribuye como un único artefacto, lo que añade complejidad de integración.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/Sedyem/sidon-onnx
- Modelo base original: https://huggingface.co/sarulab-speech/sidon-v0.1
- Vocoder ONNX: https://huggingface.co/soniqo/Sidon-ONNX
