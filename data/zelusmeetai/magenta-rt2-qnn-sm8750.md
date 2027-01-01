# zelusmeetai/Magenta-RT2-QNN-SM8750

## Resumen

Magenta-RT2-QNN-SM8750 es un paquete de context binaries precompilados para el QNN HTP (Hexagon Tensor Processor) de Qualcomm, generados a partir del modelo Magenta RealTime 2 de Google DeepMind. El objetivo es ejecutar generación de música en tiempo real directamente en el NPU de dispositivos con el SoC Snapdragon SM8750 (familia Snapdragon 8 Elite), sin necesidad de reentrenamiento ni de modificar los pesos originales.

La conversión la ha realizado el usuario zelusmeetai con QAIRT 2.52 en precisión FP16, partiendo de los pesos GGUF publicados por audio-cpp y de los encoders, temporal, depth y codec del modelo original. El resultado se distribuye bajo licencia CC-BY-4.0, la misma del modelo fuente, y está pensado para integraciones en aplicaciones móviles de generación musical on-device, como la app Túi AI citada en la model card.

El repositorio ocupa aproximadamente 0,6 GB y no incluye documentación sobre arquitectura interna, número de parámetros ni resultados de evaluación. Su relevancia radica en ser un ejemplo práctico de despliegue de un modelo de audio generativo de gran tamaño en hardware móvil con aceleración NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Magenta RealTime 2; componentes encoder, temporal, depth y codec compilados como grafos QNN) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (precisión de compilación QNN); no se detallan otras variantes |
| Idiomas soportados | No disponible (modelo de generación musical, no textual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Context binaries de Qualcomm QNN (QAIRT 2.52); modelo fuente en GGUF |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo Magenta RealTime 2 más allá de señalar que se compilan cuatro componentes: encoder, temporal, depth y codec. Estos grafos se traducen a context binaries de QNN HTP capaces de ejecutarse en el NPU Hexagon del Snapdragon SM8750 con precisión FP16 mediante QAIRT 2.52.

No ha habido reentrenamiento: los pesos proceden del modelo de Google DeepMind y de su conversión a GGUF publicada por audio-cpp. No se proporcionan datos sobre tokenizador de audio, número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO. Tampoco se indican optimizaciones específicas de decodificación (por ejemplo, decodificación especulativa) más allá de la propia compilación para HTP.

## Capacidades

- Generación musical en tiempo real sobre el modelo base Magenta RealTime 2 (componentes de segmentación temporal, profundidad y codec de audio).
- Ejecución acelerada en NPU (QNN HTP) de Qualcomm, pensada para dispositivos Snapdragon SM8750.
- Diseñado para integración en aplicaciones móviles (uso declarado en la app Túi AI).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión ni audio-texto conversacional.
- No se especifica soporte de modo thinking ni etiquetas de razonamiento.

## Casos de uso

- Generación musical on-device en apps móviles: el paquete permite ejecutar los componentes del modelo en el NPU del SM8750, reduciendo consumo energético y manteniendo la generación local sin subir audio a la nube.
- Composición de acompañamientos en tiempo real en aplicaciones de creación musical: la naturaleza realtime del modelo base (encoder temporal + depth + codec) permitiría bucles interactivos de generación continua sobre el dispositivo.
- Prototipado de demos en ferias y entornos sin red: al distribuirse como context binaries autocontenidos, puede empaquetarse dentro de una app Android o de un entorno QAIRT para demostraciones offline.
- Evaluación de QAIRT y del flujo de compilación para modelos de audio: los binarios sirven como referencia para medir latencia y consumo en SM8750 antes de compilar otros modelos.
- Integración en SDKs de música generativa para móvil: permite que terceros añadan generación de audio sin reentrenar, simplemente invocando los grafos QNN ya compilados.
- Investigación sobre despliegue en NPU de modelos generativos de audio: util para comparar rendimiento real entre ejecución CPU/GPU y HTP en el mismo SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de evaluación de calidad musical, latencia ni throughput.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon SM8750 (Snapdragon 8 Elite); no se garantiza funcionamiento en otros chips.
- Aceleración: NPU Hexagon vía QNN HTP con QAIRT 2.52.
- Precisión de ejecución: FP16.
- VRAM/RAM: no disponible; el repositorio ocupa 0,6 GB, pero no se indica el consumo en ejecución.
- GPU de escritorio: no aplica; estos binarios están compilados para HTP, no para CUDA o ROCm.
- Cabe en consumer GPU: no disponible; no está diseñado para ese escenario.
- Opciones de despliegue: QAIRT runtime + QNN HTP en Android/embebido; los pesos fuente pueden consultarse en formato GGUF (audio-cpp) para ejecución alternativa en CPU con llama.cpp u otros runtimes compatibles con GGUF, aunque no se garantiza compatibilidad directa con este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Magenta-RT2-QNN-SM8750 | QNN context binaries (FP16) | Snapdragon SM8750 (HTP) | CC-BY-4.0 | Hugging Face (zelusmeetai) |
| Magenta-RealTime-2-GGUF (audio-cpp) | GGUF | CPU/GPU genéricos | Según fuente (CC-BY-4.0) | Hugging Face (audio-cpp) |
| Magenta RealTime 2 (Google DeepMind) | Pesos originales | No disponible | CC-BY-4.0 | Publicación de Google DeepMind |

No se dispone de datos de rendimiento ni de parámetros para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en Snapdragon SM8750 con QAIRT 2.52; otros SoC o versiones de QAIRT no están soportados.
- No se documentan la arquitectura, el número de parámetros ni el contexto, por lo que es difícil estimar límites de calidad musical o duración de generación.
- Sin benchmarks: no hay datos objetivos de fidelidad musical, latencia ni consumo.
- El paquete incluye únicamente binarios compilados; no se proporciona código de ejecución, SDK ni ejemplos de uso.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al modelo original de Google DeepMind y al autor de la conversión. Cualquier uso debe cumplir también los términos del modelo fuente.
- No se indica compatibilidad con cuantizaciones inferiores a FP16 ni con técnicas de ahorro de memoria.
- El modelo base es de generación musical; no debe esperarse soporte multilingüe, tool calling ni razonamiento textual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Magenta-RT2-QNN-SM8750
- Repositorio GGUF fuente: https://huggingface.co/audio-cpp/Magenta-RealTime-2-GGUF
- Modelo original: Magenta RealTime 2 (Google DeepMind); no se proporciona URL específica en la información disponible.
