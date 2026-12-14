# tphakala/BirdNET-Plus-V3.0

## Resumen

BirdNET+ V3.0 es un clasificador acústico de vocalizaciones de aves y otros sonidos naturales, desarrollado por el K. Lisa Yang Center for Conservation Bioacoustics (Universidad de Cornell), la Universidad de Tecnología de Chemnitz y el Museum für Naturkunde Berlin. Esta versión concreta, publicada por el usuario tphakala, es una reexportación a ONNX nativo de GPU del modelo BirdNET+ V3.0.1, acompañada de un catálogo de recortes regionales que reducen el tamaño del modelo manteniendo resultados numéricamente idénticos a los del modelo global para las especies que conservan.

El modelo resuelve el problema de clasificación automática de audio bioacústico a gran escala: identifica especies a partir de grabaciones de 5 segundos muestreadas a 32 kHz. La arquitectura es una EfficientNetV2-S con cabecera de tres clasificadores y 11.725 clases, e incluye una salida de embeddings de 1280 dimensiones que permite reutilizar el modelo como extractor de características.

La relevancia de esta versión radica en su implementación "GPU-native": el front-end log-mel está implementado como aritmética tensorial pura (DFT en dos etapas como MatMuls sobre matrices constantes, matriz mel como MatMul/Einsum), sin operadores STFT ni DFT que ONNX Runtime no soporta en CUDA. Esto permite ejecutar el mismo archivo en CPU y GPU, algo poco habitual en pipelines bioacústicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-S con cabecera de tres clasificadores (three-head) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de 160.000 muestras (5 s a 32 kHz) |
| Tipos de cuantización | solo FP32 (int8-arm no se distribuye para v3.0) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | Apache-2.0 (con guía de uso aceptable del release upstream) |
| Formato de pesos | ONNX (FP32, batch 1) |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNetV2-S con una cabecera de clasificación de tres cabezas que produce 11.725 clases. La entrada es audio crudo con forma `[batch, 160000]`, correspondiente a 5 segundos a 32 kHz, formato elegido para coincidir con Perch v2 y permitir que un host alimente ambos clasificadores con el mismo buffer. Las salidas son `predictions [batch, 11725]` (dimensión estática, sigmoide ya aplicada) y `embeddings [batch, 1280]`.

El trabajo de conversión a ONNX nativo de GPU consiste en reimplementar el front-end log-mel como operaciones tensoriales: enmarcado por reshaping, eliminación de la media por trama antes de la ventana de Hann, DFT en dos etapas como MatMuls sobre matrices constantes y aplicación de la matriz mel como MatMul o Einsum. El grafo no contiene operadores STFT ni DFT. El modelo se basa en Kahl et al. (2021) y Lasseck (2018). No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de ajuste fino con preferencias.

## Capacidades

- Clasificación de audio bioacústico en 11.725 clases, incluyendo aves silvestres, animales domésticos (perro, gato, caballo, ganado, oveja, cabra, gallina, paloma, conejo, burro, peces, aves de jaula) y clases de sonido.
- Extracción de embeddings de 1280 dimensiones para tareas downstream (búsqueda por similitud, clustering, fine-tuning).
- Procesamiento de audio crudo a 32 kHz en ventanas de 5 segundos.
- Ejecución unificada en CPU y GPU con un único archivo ONNX.
- Compatibilidad con ONNX Runtime (CPU x86-64 y Raspberry Pi 5) y OpenVINO (CPU y GPUs integradas Intel) en f32.
- Modelos regionales: recortes geográficos más pequeños que mantienen resultados idénticos al modelo global para las especies conservadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, al ser un modelo exclusivamente de clasificación de audio.

## Casos de uso

- Monitorización de biodiversidad en campo: despliegue en Raspberry Pi 5 o dispositivos de bajo consumo con el modelo regional FP32 correspondiente, grabando audio continuo y clasificando especies para estudios de conservación a largo plazo.
- Estaciones de escucha con GPU: uso del modelo global FP32 en GPUs integradas Intel con OpenVINO (63 ms por inferencia en Iris Plus Graphics 640 frente a 97 ms con ONNX Runtime CPU), adecuado para procesar flujos de audio en tiempo real en campo.
- Detección de fauna en parques eólicos o infraestructuras: clasificación de vocalizaciones y sonidos de animales domésticos para alertar sobre presencia de especies protegidas o conflictos con ganado.
- Análisis retrospectivo de archivos de audio históricos: procesamiento por lotes de grabaciones largas con el modelo global para inventariar especies y generar índices acústicos.
- Investigación en bioacústica computacional: uso de los embeddings de 1280 dimensiones como entrada para modelos de segmentación, clustering de vocalizaciones o detección de especies raras mediante similitud.
- Aplicaciones de ciencia ciudadana: integración en apps o servicios que clasifiquen grabaciones enviadas por usuarios, usando el modelo regional para reducir requisitos de memoria en servidores modestos.
- Detección de animales domésticos y ganado en entornos rurales: los modelos regionales incluyen perro, gato, caballo, ganado, oveja, cabra, gallina y paloma, lo que permite monitorizar granjas o detectar intrusiones de fauna doméstica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona mediciones de latencia y verificación de equivalencia numérica entre plataformas:

| Plataforma | Modelo | Latencia | Notas |
|---|---|---|---|
| ONNX Runtime CPU (x86-64) | global | no disponible | referencia de verificación |
| ONNX Runtime CPU (Raspberry Pi 5) | global | 260 ms | recomendado en CPU |
| OpenVINO CPU (Raspberry Pi 5) | global | 290 ms | ~1,8x memoria |
| OpenVINO CPU (Raspberry Pi 5) | regional nórdico | 202 ms | frente a 218 ms con ONNX Runtime |
| OpenVINO GPU (Intel Iris Plus 640) | global | 63 ms | recomendado en GPU Intel |
| ONNX Runtime CPU | global | 97 ms | comparación en GPU Intel |

Se observó un error transitorio de hasta 5e-2 en entradas aisladas en algunas ejecuciones sobre Intel Iris Plus Graphics 640. Las entradas CUDA y TensorRT no se ejecutaron para este release.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Entrada | Licencia | Formato |
|---|---|---|---|---|---|
| BirdNET+ V3.0 (este) | EfficientNetV2-S, three-head | 11.725 | 5 s @ 32 kHz | Apache-2.0 | ONNX FP32 |
| BirdNET original (Kahl et al. 2021) | CNN | ~6.000 | 3 s @ 48 kHz | CC BY-NC-SA (uso no comercial) | TFLite, etc. |
| Perch v2 | no disponible | no disponible | 5 s @ 32 kHz | no disponible | no disponible |

La información disponible no permite comparar métricas de precisión con estos modelos; solo se confirma que la entrada de 5 s a 32 kHz coincide con Perch v2 para facilitar el uso conjunto.

## Limitaciones y advertencias

- El release BirdNET+ V3.0 (no el 3.0.1) está marcado como no listado y presenta un fallo en el front-end con entradas constantes a 0,9 de escala completa o superior bajo ONNX Runtime; además es más lento. Solo debe usarse para pruebas A/B.
- El modelo se distribuye únicamente en FP32; no hay versión int8 para ARM porque el backbone está dominado por convoluciones y la cuantización int8-arm apenas aporta mejoras.
- OpenVINO debe ejecutarse en f32: su valor por defecto f16 produce puntuaciones incorrectas en Cortex-A76 y GPUs Intel.
- Las entradas CUDA y TensorRT no se verificaron en este release, por lo que su comportamiento en esas plataformas no está validado.
- El modelo está entrenado para audio de 5 segundos a 32 kHz; otras duraciones o frecuencias de muestreo requieren remuestreo y segmentación previos.
- Es un clasificador de audio, no un modelo generativo: no produce texto, no razona y no soporta instrucciones.
- Riesgo de falsos positivos y confusiones entre especies con vocalizaciones similares, especialmente en grabaciones con ruido o solapamiento de fuentes.
- La licencia Apache-2.0 incluye una guía de uso aceptable del release upstream que debe respetarse; conviene revisar `ACCEPTABLE_USE-v3.0.1.md` antes de un despliegue comercial.
- El modelo global tiene 11.725 clases y 345 MB en FP32; en dispositivos de baja memoria conviene usar un modelo regional, que cubre menos especies.
- Los modelos regionales no están disponibles para todas las regiones del mundo; la cobertura geográfica depende de los recortes publicados.

## Enlaces

- Hugging Face: https://huggingface.co/tphakala/BirdNET-Plus-V3.0
- BirdNET (Cornell): https://birdnet.cornell.edu/
- Release BirdNET+ V3.0.1 (Zenodo): https://doi.org/10.5281/zenodo.24362980
- Release BirdNET+ V3.0 (Zenodo): https://doi.org/10.5281/zenodo.24162518
