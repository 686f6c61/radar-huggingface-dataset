# strangelab/compact-bird-classifier-go-fp16

## Resumen

Compact bird classifier for BirdNET-Go (fp16) es un paquete ONNX de clasificación de audio bioacústico publicado por Strange Lab que empaqueta los pesos oficiales de BirdNET+ 3.0.1 del equipo BirdNET en precisión mixta FP16. Su función es identificar especies de aves a partir de clips de audio de cinco segundos, cubriendo el vocabulario completo de 11.725 clases del modelo original.

El problema que resuelve es de integración: el export FP16 oficial de BirdNET+ deja el eje temporal como dinámico, y la aplicación BirdNET-Go rechaza ese archivo. Strange Lab declara una forma de entrada fija de cinco segundos, manteniendo idénticos los pesos y las operaciones del export del publicador, de modo que el modelo carga directamente en BirdNET-Go.

Su relevancia práctica es el tamaño: el paquete pesa 173,9 MB frente a los 344,6 MB de los pesos FP32 de la galería, una reducción del 49,5% en la descarga, con una concordancia de clase top-1 de 1.472 sobre 1.474 clips respecto al modelo FP32 de referencia. Es un modelo de despliegue en producción, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio (BirdNET+ 3.0.1); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de 5 segundos |
| Tipos de cuantizacion | FP16 (precisión mixta, pesos del export oficial del publicador) |
| Idiomas soportados | no aplica (clasificación de audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx) acompañado de labels.txt |

## Arquitectura y entrenamiento

El paquete contiene los pesos de BirdNET+ 3.0.1 en precisión mixta FP16, tal como los exporta el equipo BirdNET, con el vocabulario completo de 11.725 clases. Strange Lab no reentrena ni modifica operaciones: la única intervención es declarar la forma de entrada fija de cinco segundos que BirdNET-Go espera, frente al eje dinámico del archivo independiente oficial. Los pesos y las operaciones permanecen idénticos al export FP16 del publicador.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o muestras, la composición de las grabaciones ni si hubo etapas de ajuste adicionales. El crédito del modelo corresponde al equipo BirdNET; Strange Lab solo prepara el empaquetado para BirdNET-Go.

## Capacidades

- Clasificación de audio bioacústico: identifica especies de aves entre 11.725 clases a partir de clips de cinco segundos.
- Salida de vectores de confianza completos por clase y embeddings, preservados exactamente al fijar la forma de entrada.
- Compatibilidad directa con BirdNET-Go mediante ruta local de modelo y etiquetas.
- Inferencia en CPU con ONNX Runtime; en el Mac de prueba la mediana de inferencia fue de unos pocos milisegundos más que el archivo de galería FP32.
- Soporte de entradas de forma fija y dinámica con resultados idénticos en los 24 clips comprobados.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización de biodiversidad en campo: desplegar el modelo en BirdNET-Go sobre grabaciones continuas para censar especies en un área determinada, aprovechando el vocabulario de 11.725 clases y el tamaño reducido del archivo.
- Estaciones de escucha autónomas en Raspberry Pi o mini-PC: el paquete de 173,9 MB reduce el almacenamiento y la descarga frente a los 344,6 MB de la galería FP32, lo que facilita su distribución a nodos remotos.
- Integración en pipelines de análisis acústico existentes: cargar model.onnx y labels.txt con la CLI de Hugging Face y configurar BirdNET-Go con rutas absolutas para sustituir el modelo de galería.
- Validación de detecciones en estudios ornitológicos: usar los vectores de confianza y embeddings para filtrar detecciones y comparar resultados entre precisión FP16 y FP32.
- Procesamiento de archivos históricos de audio: clasificar grabaciones etiquetadas por expertos, como las del conjunto TABMON de Francia y Noruega, con una concordancia de clase top-1 de 1.472 sobre 1.474 clips respecto al modelo FP32.
- Despliegue en entornos con ancho de banda limitado: la reducción del 49,5% en la descarga del archivo de pesos simplifica la actualización remota de instalaciones de BirdNET-Go.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de prueba Strange Lab — BirdNET-Go, con clips TABMON etiquetados por expertos de Francia y Noruega:

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 173,9 |
| Modelo de galería FP32 (MB) | 344,6 |
| Clips TABMON con la misma clase top para FP16 subyacente y galería FP32 | 1.472 / 1.474 |
| Clips con vectores de confianza y embeddings idénticos para entrada fija y dinámica | 24 / 24 |

Además, ambos modelos encontraron 124 falsos positivos entre las primeras 126 revisiones francesas y 106 entre las primeras 170 revisiones noruegas. Las pruebas usaron el centro anotado de cada grabación con relleno hasta la entrada de cinco segundos del modelo. No se midió memoria pico ni rendimiento en Raspberry Pi. No hay resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se especifican GPU en la documentación.
- Cabe en hardware de consumo: sí, al menos en Apple Silicon; se probó BirdNET-Go 20261122 con ONNX Runtime 1.32.0 en un Mac con detección correcta de un zorzal real transmitido por loopback.
- Opciones de despliegue: BirdNET-Go con ONNX Runtime (versión soportada por la aplicación; si hace falta, configurar birdnet.onnxruntimepath). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: en CPU sobre el Mac de prueba, la mediana de inferencia fue de unos pocos milisegundos más para FP16 que para el archivo de galería FP32. No se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Clases | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| compact-bird-classifier-go-fp16 | 173,9 MB | 11.725 | ONNX FP16, entrada fija de 5 s | Apache 2.0 | Paquete para BirdNET-Go |
| BirdNET+ 3.0.1 FP16 oficial | no disponible | 11.725 | ONNX FP16, eje temporal dinámico | Apache 2.0 (según el publicador) | Rechazado por BirdNET-Go según el autor |
| Galería FP32 de BirdNET+ | 344,6 MB | 11.725 | ONNX FP32 | Apache 2.0 (según el publicador) | Referencia de comparación; 49,5% más pesado |

No se dispone de datos de otros clasificadores de aves comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica audio de aves; no es un modelo de lenguaje ni soporta texto, visión, código o razonamiento.
- Los resultados de benchmarks son mediciones del autor y están marcados como no verificados.
- La evaluación se limitó a clips TABMON de Francia y Noruega; el rendimiento en otras regiones, especies o condiciones de ruido no está documentado.
- Se observaron falsos positivos en la evaluación: 124 entre las primeras 126 revisiones francesas y 106 entre las primeras 170 noruegas.
- No se midió memoria pico ni rendimiento en Raspberry Pi, por lo que las cifras de despliegue en hardware embebido son desconocidas.
- La licencia Apache 2.0 permite uso comercial, pero el texto de licencia y uso aceptable original acompaña a los pesos y debe respetarse; el crédito del modelo corresponde al equipo BirdNET.
- Requiere una versión de ONNX Runtime soportada por BirdNET-Go; versiones incompatibles pueden impedir la carga.
- El paquete está pensado para BirdNET-Go con rutas absolutas; su uso fuera de esa aplicación no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/compact-bird-classifier-go-fp16
- Modelo original, licencia y atribución (Zenodo): https://zenodo.org/records/24362980
- Referencia de configuración de BirdNET-Go: https://github.com/tphakala/birdnet-go/blob/main/doc/wiki/configuration-reference.md#birdnetplus
- Instalación de ONNX Runtime en BirdNET-Go: https://github.com/tphakala/birdnet-go/wiki/ONNX-Runtime-Installation
- Fuente TABMON (Zenodo): https://zenodo.org/records/21103360
- Mediciones y limitaciones de Strange Lab (README del modelo): https://huggingface.co/strangelab/compact-bird-classifier-go-fp16/blob/c12a26952a33902cda4744c3473b3b39cf4086e6/README.md
