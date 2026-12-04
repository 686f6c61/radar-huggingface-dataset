# Tonic/detectonic-0.1.0-KTA-esp32s31-float32

## Resumen

Detectonic 0.1.0 KTA esp32s31 float32 es una variante del modelo acústico Detectonic, desarrollado por Tonic, orientada a la detección de drones mediante clasificación de audio en dispositivos de borde. El modelo base es Tonic/detectonic-0.1.0-KTA, del que esta versión es una conversión cuantizada/exportada a float32 para su ejecución con onnxruntime, tflite y onnx, con soporte explícito para ESP32 (etiqueta esp32s31). Forma parte de un pipeline de audio-classification y está pensado para tareas de c-UAS (contra sistemas aéreos no tripulados) y detección de despertador acústico (acoustic wake).

La relevancia de esta ficha radica en su enfoque de borde: no es un modelo de lenguaje, sino un clasificador de audio ligero que se ejecuta en microcontroladores y dispositivos con recursos limitados. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere pesos muy reducidos, coherentes con el despliegue en ESP32. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La información pública disponible es escasa: no se detallan parámetros, contexto ni idiomas, y los resultados de búsqueda web no contienen datos técnicos del modelo (los enlaces encontrados corresponden a entidades homónimas sin relación). Esta ficha se limita a lo declarado en la model card y en los metadatos del repositorio, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; el nombre KTA sugiere una arquitectura con compuertas, etiqueta gated, sin detalle publicado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | float32 (esta variante); el modelo base dispone de versiones cuantizadas (tag base_model:quantized) |
| Idiomas soportados | no disponible (clasificación de audio, no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (librería onnxruntime; tag tflite) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la información disponible. Las etiquetas del repositorio indican un modelo de clasificación de audio con arquitectura "gated" (etiqueta gated) y nombre KTA, ejecutable mediante ONNX Runtime y TFLite, lo que apunta a un diseño optimizado para inferencia en dispositivos de borde. El tag esp32s31 sugiere compatibilidad o exportación específica para el SoC ESP32-S3, y float32 indica que esta variante conserva precisión completa frente a las versiones cuantizadas del modelo base.

Respecto al entrenamiento, el repositorio referencia el dataset Tonic/unified-drone-acoustic-cuas, un conjunto unificado de audio acústico para c-UAS, lo que indica que el modelo se entrena para distinguir drones de otros sonidos ambientales. No se especifican el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a clasificadores de audio). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de audio para detección de drones (drone-detection) en entornos acústicos.
- Detección de eventos de activación acústica (acoustic wake) en dispositivos de borde.
- Ejecución en microcontroladores y SoCs de bajo consumo, con soporte declarado para ESP32 (esp32s31).
- Exportación a formatos ONNX y TFLite para despliegue con onnxruntime y runtimes de TensorFlow Lite.
- Orientado a sistemas c-UAS (contra sistemas aéreos no tripulados).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección perimetral de drones en infraestructuras críticas: el modelo clasifica audio captado por micrófonos distribuidos y alerta de la presencia de drones, adecuado por su tamaño reducido y ejecución en dispositivos de borde.
- Vigilancia de espacios protegidos (aeropuertos, prisiones, plantas industriales): despliegue en nodos ESP32 con micrófono para detección local sin enviar audio a la nube, reduciendo latencia y coste de ancho de banda.
- Activación por sonido (acoustic wake) en dispositivos empotrados: el modelo puede actuar como disparador de un sistema mayor al detectar patrones acústicos concretos, gracias a su formato TFLite/ONNX.
- Monitorización de fauna y entorno urbano: clasificación de eventos sonoros para discriminar drones de otras fuentes (tráfico, obras, aves) usando el dataset unificado de audio c-UAS como referencia.
- Sistemas de seguridad distribuidos de bajo consumo: integración en sensores alimentados por batería o energía solar, donde float32 permite validar el comportamiento antes de pasar a variantes cuantizadas del modelo base.
- Investigación en c-UAS y procesamiento de audio en el borde: uso como línea base reproducible para comparar arquitecturas gated frente a otros clasificadores acústicos en entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma la cifra exacta de parámetros.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU y microcontroladores (ESP32) más que a GPU.
- Cabe en GPU de consumo: previsiblemente sí por su tamaño reducido, aunque no se dispone de cifras que lo confirmen.
- Opciones de despliegue: onnxruntime, TensorFlow Lite (TFLite), y potencialmente runtimes para ESP32; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificación acústica de drones en el borde) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Información técnica muy limitada: no se publican parámetros, arquitectura detallada, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su rendimiento real.
- Riesgo de falsos positivos y negativos en entornos acústicos ruidosos: no se documentan métricas de precisión, recall ni robustez frente a ruido.
- Específico para audio de drones: no es un modelo de propósito general y no cubre texto, visión ni otras modalidades.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated y las obligaciones de atribución.
- La variante float32 puede no ser la más eficiente para despliegue final en ESP32; el modelo base dispone de versiones cuantizadas que probablemente sean preferibles en producción.
- No se documentan sesgos conocidos ni limitaciones idiomáticas, aunque al ser un clasificador de audio el sesgo relevante sería el de las condiciones acústicas y geográficas representadas en el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.0-KTA-esp32s31-float32
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset referenciado: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado en la búsqueda web enlaces técnicos relevantes (papers, blogs, repos o demos) asociados a este modelo; los resultados obtenidos corresponden a entidades homónimas sin relación.
