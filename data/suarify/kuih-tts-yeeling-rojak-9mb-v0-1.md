# Suarify/kuih-tts-yeeling-rojak-9mb-v0.1

## Resumen

kuih-tts-yeeling-rojak-9mb-v0.1 es un modelo de síntesis de voz (TTS) en formato ONNX cuantizado en int8, con un tamaño de 9,27 MB, desarrollado por Suarify. Se trata de un modelo de estudiante destilado a partir de un profesor v1.1 ajustado sobre la voz de referencia "yeeling", seguido de una segunda etapa de entrenamiento. El modelo genera audio mono a 24 kHz y está orientado a texto en rojak, un registro que mezcla inglés (EN), bahasa Melayu (BM) y chino (ZH).

La relevancia del modelo radica en su tamaño extremadamente reducido y su capacidad de ejecutarse en una sola hebra de CPU a aproximadamente 19-24 veces el tiempo real, lo que lo hace apto para despliegues en entornos con recursos muy limitados. La versión v0.1 se publica como punto de control aceptado por el autor, no como calidad final, y el propio autor advierte de que la salida todavía presenta artefactos de tipo "fuzzy/buzzy".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz en ONNX; estudiante destilado de un profesor v1.1) |
| Parametros totales | No disponible (tamaño del fichero ONNX int8: 9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ONNX, con MatMul_41 mantenido en fp16 |
| Idiomas soportados | Rojak (mezcla de inglés, bahasa Melayu y chino); idiomas individuales no detallados |
| Licencia | Apache-2.0 (con posibles licencias upstream declaradas en el repositorio) |
| Formato de pesos | ONNX (int8, 9,27 MB) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado a partir de un profesor v1.1 ajustado sobre la voz de referencia (la propia voz "yeeling"), seguido de una segunda etapa de entrenamiento. Los pesos se exportan a ONNX en int8, a excepción de la operación MatMul_41, que se conserva en fp16. La entrada del modelo consiste en `input_ids` de tipo int64 con forma [1, T] (vocabulario de la versión v1.1, tras la capa local) y un parámetro `speed` de tipo float32 con forma [1]; la salida es audio mono a 24 kHz. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

La principal innovación técnica destacable es la compresión extrema del modelo: 9,27 MB en int8 con capacidad de síntesis a 19-24 veces el tiempo real en una sola hebra de CPU, lo que permite su ejecución en dispositivos sin GPU.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en rojak (inglés, bahasa Melayu y chino mezclados).
- Generación de audio mono a 24 kHz.
- Control de velocidad mediante el parámetro `speed` de entrada.
- Ejecución en CPU con una sola hebra a aproximadamente 19-24 veces el tiempo real.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio de salida.
- No se ha documentado capacidad multilingüe más allá del rojak EN/BM/ZH.

## Casos de uso

- **Aplicaciones de accesibilidad en dispositivos de bajos recursos**: el modelo puede generar voz a 24 kHz en una sola hebra de CPU, lo que permite integrarlo en lectores de pantalla o asistentes locales sin GPU ni conexión a la nube.
- **Locución de contenido multilingüe en malayo-inglés-chino**: adecuado para generar avisos, menús o anuncios en entornos donde se mezclan inglés, bahasa Melayu y chino (por ejemplo, comercio en Malasia o Singapur), gracias a su entrenamiento específico en rojak.
- **Prototipado rápido de interfaces de voz**: al ocupar 9,27 MB y ejecutarse vía ONNX Runtime, permite iterar en prototipos de asistentes conversacionales en portátiles o Raspberry Pi sin infraestructura de GPU.
- **Generación de audio para pruebas automatizadas**: el parámetro `speed` y la salida determinista en formato WAV permiten crear clips de prueba en pipelines de CI para validar integraciones de audio.
- **Integración en aplicaciones embebidas o de escritorio**: el tamaño reducido y la licencia Apache-2.0 facilitan su inclusión en aplicaciones distribuidas con requisitos estrictos de espacio y sin dependencia de servicios externos.
- **Evaluación de calidad de voces sintéticas**: los 10 ficheros de muestra incluidos en `samples/` permiten comparar la calidad de la voz "yeeling" frente a otras alternativas antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es la velocidad de inferencia: aproximadamente 19-24 veces el tiempo real en una sola hebra de CPU.

## Requisitos de hardware

- **VRAM estimada**: no aplica para CPU; en GPU, el modelo int8 de 9,27 MB ocupa menos de 10 MB de memoria de pesos, por lo que la VRAM necesaria es mínima (no disponible un dato exacto).
- **GPU recomendadas**: no se especifican; cualquier GPU capaz de ejecutar ONNX Runtime es suficiente. El modelo está diseñado para CPU.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo e incluso en CPU sin GPU.
- **Opciones de despliegue**: ONNX Runtime (`onnxruntime`), con dependencias `soundfile`, `numpy` y `misaki==0.9.4` más herramientas de segmentación y fonemas para mandarín. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- **Latencia y throughput**: aproximadamente 19-24 veces el tiempo real en una sola hebra de CPU; no se proporcionan latencias absolutas en milisegundos.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. No disponible.

## Limitaciones y advertencias

- La versión v0.1 presenta artefactos de calidad: el autor la describe como "fuzzy/buzzy" y la acepta como punto de control, no como calidad final.
- No se han documentado sesgos específicos del modelo.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta o artefactos en la síntesis.
- La cobertura lingüística se limita al rojak EN/BM/ZH; no se detallan idiomas individuales ni su calidad.
- La licencia Apache-2.0 permite uso comercial y no comercial, pero el autor advierte de posibles licencias upstream (por ejemplo, CC BY-SA 4.0 de Wiktionary o léxicos de hokkien, o CC BY 4.0 de fuentes cantonés) cuyos términos completos están en el repositorio de GitHub (`LICENSE` y `NOTICE`).
- El modelo se distribuye "AS IS", sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- El repositorio figura con tamaño 0.0 GB y 0 descargas, lo que sugiere un estado muy incipiente de publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.1/resolve/main/samples/L1_v2.wav (y resto de ficheros en `samples/`)
- Informe de exportación: `export_report.json` en el repositorio de Hugging Face
