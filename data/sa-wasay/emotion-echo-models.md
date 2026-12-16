# sa-wasay/emotion-echo-models

## Resumen

EmotionEcho mood models es un paquete de dos modelos ONNX publicados por el usuario sa-wasay para la aplicación EmotionEcho: un clasificador de expresiones faciales basado en ViT-Base ajustado sobre FER2013 y un clasificador de emociones en voz basado en una CNN entrenada sobre RAVDESS. Ambos se exportan a ONNX para ejecutarse en el navegador con onnxruntime-web, de modo que las imágenes de cámara y los clips de micrófono no salen del dispositivo del usuario.

El paquete no es un modelo generativo ni un LLM: son dos clasificadores de 7 clases (angry, disgust, fearful, happy, neutral, sad, surprised) que la aplicación fusiona con pesos 0.85 para la cara y 0.15 para la voz. El repositorio ocupa aproximadamente 0.2 GB y se distribuye bajo licencia MIT.

Es relevante para desarrolladores que necesiten inferencia de reconocimiento emocional en el cliente, sin backend, con requisitos de privacidad estrictos y con un pipeline de imagen y audio ya integrado en un mismo paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: ViT-Base (imagen) y CNN sobre espectrogramas log-mel (audio) |
| Parametros totales | no disponible (repo de 0.2 GB; ViT-Base ronda 86 M en la parte visual) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion, no generacion) |
| Tipos de cuantizacion | Pesos fp16 con computo fp32 en el modelo facial (fichero `face.f16w.onnx`); precision del modelo de audio no disponible |
| Idiomas soportados | no disponible (clasificacion de emociones, no depende de idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`face.f16w.onnx`, `audio.onnx`) |

## Arquitectura y entrenamiento

El modelo facial es un ViT-Base ajustado sobre FER2013. La entrada es un tensor `pixels` float32 de forma [1, 3, 224, 224] que corresponde a un recorte de cara en escala de grises replicado en tres canales y normalizado con estadísticas de ImageNet. La salida es `probs` de forma [1, 7]. Los pesos están en fp16 y el cómputo en fp32.

El modelo de audio es una CNN sobre espectrogramas log-mel entrenada con RAVDESS; la construcción de características mel está incluida dentro del grafo ONNX. La entrada es `wave` float32 de forma [1, 48000], es decir, 3 segundos a 16 kHz, con componente continua eliminada y normalización por pico. La salida es `probs` de forma [1, 7].

La exportación se realizó con el script `ml/export_onnx.py` del repositorio. El autor reporta una diferencia máxima de probabilidad frente a los modelos originales en PyTorch de 0,0007 para el modelo facial y 0,0000 para el de voz, con la misma etiqueta top en todas las entradas de prueba. No se detallan hiperparámetros de entrenamiento, número de épocas, aumentos de datos ni si hubo ajuste fino adicional.

## Capacidades

- Clasificación de expresiones faciales en 7 clases: angry, disgust, fearful, happy, neutral, sad, surprised.
- Clasificación de emociones en voz en las mismas 7 clases a partir de 3 segundos de audio a 16 kHz.
- Ejecución en navegador mediante onnxruntime-web, sin envío de datos a servidor.
- Fusión multimodal integrada en la aplicación: 0.85 cara + 0.15 voz.
- Inferencia offline y en el dispositivo, adecuada para escenarios de privacidad.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Detección de estado de ánimo en el navegador: la aplicación captura fotogramas de cámara y clips de micrófono, ejecuta ambos ONNX en el cliente y muestra la emoción dominante sin enviar datos a un servidor.
- Sistemas de accesibilidad: un asistente local puede leer la emoción detectada en la cara del usuario y adaptar el tono o el contenido de la interfaz en tiempo real.
- Análisis de experiencia de usuario en pruebas moderadas: registrar la distribución de emociones durante una sesión de uso con consentimiento explícito, manteniendo los datos en el dispositivo.
- Kioscos interactivos y señalización digital: clasificar la reacción del público ante un contenido mostrado en pantalla y ajustar la reproducción en consecuencia.
- Educación y bienestar: aplicaciones de seguimiento emocional que registran la evolución del estado de ánimo del usuario a lo largo del día sin almacenar audio ni vídeo.
- Investigación en interacción humano-computadora: prototipos que necesitan un clasificador ligero y reproducible en el cliente para estudiar respuestas emocionales en entornos controlados.
- Filtrado de contenido en dispositivos de bajo consumo: usar la señal de emoción facial o vocal para activar avisos locales sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0.2 GB, por lo que la huella en memoria es reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; el destino principal es el navegador con onnxruntime-web, lo que implica ejecución en CPU o WebGPU según el navegador.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamano del paquete, aunque no hay cifras publicadas.
- Opciones de despliegue: onnxruntime-web en navegador; onnxruntime en Python, C++ o servidores; el repositorio incluye el script de exportación `ml/export_onnx.py`.
- Latencia y throughput: no disponibles. El autor solo reporta la fidelidad numérica frente a los modelos PyTorch originales (0,0007 y 0,0000 de diferencia máxima de probabilidad).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La información disponible es muy escasa: no hay métricas de precisión, recall ni F1 sobre FER2013 o RAVDESS, ni detalles del protocolo de evaluación.
- FER2013 es un conjunto con etiquetas ruidosas y sesgos conocidos; el rendimiento en caras fuera de distribución (iluminación, ángulos, tonos de piel, edades) no está documentado.
- RAVDESS es un corpus pequeño y actoral; la generalización a voz espontánea y a otros idiomas no está verificada.
- La fusión 0.85/0.15 es una decisión de diseño de la aplicación, no una ponderación aprendida reportada.
- El modelo facial espera recortes de cara en escala de grises replicados a tres canales y normalizados con estadísticas de ImageNet; un preprocesado incorrecto degrada la salida sin aviso.
- El modelo de audio espera exactamente 3 segundos a 16 kHz con DC eliminada y normalización por pico; entradas de otra duración o frecuencia de muestreo requieren remuestreo previo.
- No hay información sobre sesgos demográficos, ni sobre el impacto de la cuantización fp16 en la precisión final.
- La licencia MIT permite uso comercial, pero no se ofrece garantía ni soporte; el autor no documenta mantenimiento ni versionado.
- No es un modelo generativo: no debe emplearse para tareas de texto, razonamiento ni diálogo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sa-wasay/emotion-echo-models
- Repositorio de la aplicación EmotionEcho: https://github.com/sa-wasay125/emotion-echo
- Script de exportación ONNX: `ml/export_onnx.py` dentro del repositorio anterior.
