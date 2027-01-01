# rootlocalghost/voice-isolator-v1.5-onnx

## Resumen

Voice Isolator v1.5 ONNX es una exportación autocontenida en formato ONNX del núcleo neural de separación de voz de Inworld Voice Isolator v1.5, publicada por el usuario rootlocalghost en Hugging Face. El modelo original lo desarrolla Inworld AI y está orientado a la eliminación de ruido y aislado de voz en audio, un problema clásico de procesado de señal que aquí se aborda con un núcleo neural basado en STFT (transformada de Fourier de corta duración) que opera a 48 kHz sobre fragmentos de 8 segundos.

La versión publicada pesa 0,4 GB y se distribuye exclusivamente en ONNX con etiquetas de cuantización, pensada para su uso en el entorno AI Studio. La model card declara una correlación de 1,00000000 respecto al modelo original, lo que sugiere una exportación fiel de pesos, aunque no se documenta el procedimiento de conversión ni los detalles del grafo exportado.

Su relevancia es limitada y de nicho: no es un modelo de propósito general, sino un artefacto de despliegue derivado de un modelo de terceros, con cero descargas y cero likes en el momento de la consulta, y sin licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en STFT (transformada de Fourier de corta duración); arquitectura interna exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de audio); procesa fragmentos de 8 s a 48 kHz |
| Tipos de cuantizacion | Cuantización ONNX (tipo concreto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del núcleo neural de STFT de Inworld Voice Isolator v1.5. Por la descripción de la model card, el pipeline trabaja en el dominio de la frecuencia mediante STFT, con una frecuencia de muestreo de 48 kHz y procesamiento por bloques de 8 segundos. Se desconoce el número de parámetros, la profundidad de la red, el tipo de bloques (convolucionales, recurrentes o basados en atención) y el esquema exacto de entrenamiento del modelo original.

La model card afirma que la exportación reproduce el comportamiento del original con una correlación de 1,00000000, pero no se detallan el dataset de entrenamiento, el número de horas de audio, la composición de las fuentes de ruido, ni si el modelo original empleó técnicas de aumento de datos o entrenamiento adversario. Tampoco hay información sobre si el ONNX conserva metadatos de las etapas de pre y postprocesado (ventana, hop size, normalización) o solo el núcleo neural.

## Capacidades

- Aislado de voz y reducción de ruido en audio a 48 kHz.
- Procesamiento por fragmentos de 8 segundos, adecuado para streaming por bloques o procesado offline segmentado.
- Exportación ONNX autocontenida, orientada a su integración en AI Studio y en runtimes compatibles con ONNX.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de flujos agénticos.
- No se documenta soporte multilingüe (no aplica a un modelo de audio).
- No se documenta modo de pensamiento ni otras capacidades especiales.

## Casos de uso

- Limpieza de grabaciones de voz para podcasts y entrevistas: el modelo puede aplicarse por bloques de 8 s a pistas de 48 kHz para atenuar ruido de fondo antes de la edición o la transcripción.
- Preprocesado para reconocimiento automático del habla (ASR): reducir ruido ambiental mejora la tasa de aciertos de motores ASR en entornos domésticos u oficinas, siempre que el formato de entrada coincida con el esperado por el ONNX.
- Aislado de voz en llamadas y videoconferencias: integrado en un pipeline de captura, el modelo puede suprimir ruido estacionario (ventiladores, tráfico) en tiempo casi real si la latencia por bloque de 8 s es aceptable.
- Producción de contenido y doblaje: limpiar tomas de voz con ruido de sala antes de mezclar, manteniendo la voz seca para su posterior procesado.
- Archivado y restauración de audio histórico: aplicar el modelo a grabaciones digitalizadas a 48 kHz para reducir hiss y ruido de fondo.
- Evaluación comparativa de exportaciones ONNX: el artefacto permite verificar la fidelidad de la conversión respecto al modelo original mediante métricas de correlación o PESQ, útil en pipelines de validación de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica declarada en la model card es una correlación de 1,00000000 respecto al modelo original, que mide fidelidad de la exportación y no calidad de separación (no se aportan PESQ, SI-SDR, SNR ni latencias).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,4 GB en disco y el grafo ONNX cuantizado previsiblemente cabe en menos de 1 GB de memoria, pero no se documenta.
- GPU recomendadas: no disponibles; al ser un modelo ONNX de 0,4 GB, debería ejecutarse en GPUs de gama media (por ejemplo, RTX 3060 o superiores) y en CPU, aunque no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en AI Studio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rootlocalghost/voice-isolator-v1.5-onnx | Aislado de voz (STFT) | ONNX | 0,4 GB | No disponible | Hugging Face |
| inworld/voice-isolator-v1.5 | Aislado de voz (modelo original) | No disponible | No disponible | No disponible | Hugging Face |
| Demucs / separadores de fuente | Separación de audio | PyTorch | Variable | MIT (Demucs) | Abierta |
| RNNoise | Supresión de ruido | C / ONNX comunitario | Muy pequeno | BSD | Abierta |

La comparativa es aproximada: no se han publicado métricas que permitan comparar calidad de separación entre estas alternativas en las mismas condiciones.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica el régimen de uso ni si se heredan las restricciones del modelo original de Inworld; no debe asumirse uso comercial libre.
- Artefacto derivado: todo el crédito de arquitectura y pesos corresponde a Inworld AI; el publicador no documenta el proceso de conversión ni garantiza soporte.
- Sin documentación de pre/postprocesado: se desconoce si el ONNX incluye ventana, hop size y normalización; una integración incorrecta puede degradar la calidad.
- Procesamiento por bloques de 8 s: introduce latencia no apta para aplicaciones de voz interactiva en tiempo real.
- Riesgo de artefactos musicales o de voz residual típico de modelos de reducción de ruido; no hay evaluación publicada que lo cuantifique.
- Sin datos de sesgos, idiomas ni evaluación en condiciones de ruido reales.
- Cero descargas y cero likes: no hay evidencia comunitaria de uso en producción.
- No se han documentado benchmarks de calidad de separación (PESQ, SI-SDR), por lo que no es posible comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/rootlocalghost/voice-isolator-v1.5-onnx
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
