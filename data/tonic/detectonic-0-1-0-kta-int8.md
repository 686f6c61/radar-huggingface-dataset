# Tonic/detectonic-0.1.0-KTA-int8

## Resumen

Detectonic 0.1.0 KTA int8 es la variante cuantizada a 8 bits del modelo acústico Detectonic 0.1.0 KTA, desarrollado por Tonic para la detección de drones mediante análisis de audio y activación por palabra clave acústica (acoustic wake). El modelo resuelve un problema concreto de seguridad: identificar la firma sonora de un dron (C-UAS, counter-unmanned aerial systems) a partir de señal de audio en bruto, pensado para despliegue en dispositivos de borde.

La ficha de Hugging Face lo etiqueta como modelo de clasificación de audio con pipeline `audio-classification`, orientado a entornos de edge AI (menciona explícitamente ESP32 entre los tags). La nomenclatura "KTA" y el tag "w1 gated" sugieren una arquitectura ligera con compuertas, aunque no se dispone de detalles técnicos publicados en la información proporcionada.

La relevancia actual del modelo radica en su enfoque: detección acústica de drones en hardware de muy baja potencia, un nicho donde los modelos de audio convencionales no caben. El repositorio tiene 0 descargas y 0 likes, es de acceso restringido (gated) y el tamaño del repo aparece como 0.0 GB, por lo que la información pública es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags sugieren "KTA", "w1 gated") |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | int8 (variante cuantizada del base) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, TFLite (tags: onnxruntime, tflite, onnx) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. Los tags del repositorio indican "KTA", "w1" y "gated", lo que apunta a un diseño ligero con mecanismos de compuerta, coherente con el despliegue en ESP32 y edge AI. El pipeline declarado es `audio-classification`, y las tareas asociadas son `drone-detection` y `acoustic-wake`, lo que indica que el modelo opera sobre audio en bruto para clasificar presencia de dron y posiblemente activación por palabra clave.

El modelo base es `Tonic/detectonic-0.1.0-KTA`, y esta variante es su cuantización int8. El dataset de entrenamiento referenciado en los tags es `Tonic/unified-drone-acoustic-cuas`, del propio autor. No se especifican número de tokens, composición del dataset, ni si hubo RLHF, DPO o técnicas de destilación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de audio para detección de drones (C-UAS) a partir de señal acústica.
- Activación por palabra clave acústica (acoustic wake).
- Inferencia en dispositivos de borde de muy baja potencia (tag ESP32).
- Exportación a ONNX y TFLite, con soporte de ONNX Runtime.
- Cuantización int8 para reducir huella de memoria y cómputo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No se documentan capacidades multilingües (el modelo no es lingüístico).
- No se documenta modo de razonamiento (thinking mode) ni otras capacidades especiales.

## Casos de uso

- Detección perimetral de drones en instalaciones críticas: el modelo clasifica audio ambiente para alertar de la presencia de un dron cerca de aeropuertos, plantas industriales o infraestructuras sensibles, desplegado en sensores de bajo consumo.
- Vigilancia C-UAS en dispositivos de borde: al estar exportado a TFLite y ONNX, puede ejecutarse en microcontroladores o SBC sin conexión a la nube, reduciendo latencia y dependencia de red.
- Activación por voz en sistemas embebidos: el componente de acoustic wake permite despertar un dispositivo con una palabra clave antes de procesar comandos, útil en wearables o IoT.
- Monitorización distribuida con redes de sensores: múltiples nodos de bajo coste ejecutando la variante int8 pueden cubrir un perímetro amplio y correlacionar detecciones.
- Filtrado previo en pipelines de seguridad: el modelo actúa como primera etapa que descarta audio sin interés y solo reenvía eventos relevantes a un clasificador mayor en servidor.
- Investigación en detección acústica: sirve como referencia cuantizada para comparar técnicas de clasificación de audio en entornos de recursos limitados.
- Prototipado rápido en aplicaciones de audio: la disponibilidad en ONNX y TFLite facilita integrarlo en demos y pruebas de concepto sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de audio cuantizado a int8, la huella es presumiblemente muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible; el modelo está orientado a edge, no a GPU de datacenter.
- ¿Cabe en consumer GPU?: probablemente sí por su naturaleza ligera y cuantización int8, pero no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime y TFLite (según tags); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección acústica de drones ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Información pública muy escasa: 0 descargas, 0 likes y tamaño de repo reportado como 0.0 GB, lo que impide verificar el contenido real.
- No se documentan sesgos conocidos, pero un modelo acústico entrenado con un dataset concreto puede generalizar mal a entornos sonoros distintos (ruido urbano, viento, otras fuentes).
- Riesgo de falsos positivos y negativos en detección de drones: no se publican métricas de precisión, recall ni tasas de error.
- Limitaciones de idioma no aplicables (modelo de audio), pero sí de dominio acústico: no se especifica cobertura de tipos de dron, distancias ni condiciones ambientales.
- Licencia apache-2.0 permite uso comercial, pero al ser acceso gated conviene revisar los términos adicionales del repositorio.
- Para producción, la falta de benchmarks y de documentación de entrenamiento es un caveat importante antes de desplegar en sistemas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.0-KTA-int8
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset referenciado: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
