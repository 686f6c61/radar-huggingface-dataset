# strangelab/manga-ocr-base-fp16-safetensors

## Resumen

manga-ocr-base-fp16-safetensors es una conversión a FP16 en formato safetensors del modelo kha-white/manga-ocr-base, un sistema de reconocimiento óptico de caracteres (OCR) especializado en texto japonés presente en viñetas y bocadillos de manga. Lo publica el usuario strangelab y su objetivo principal es reducir a la mitad el tamaño de descarga de los pesos (de 444,14 MB a 222,04 MB) manteniendo la calidad de reconocimiento del modelo original. Es relevante para quienes despliegan pipelines de traducción o digitalización de manga con herramientas como Manga OCR, Mokuro u OwOCR y quieren minimizar el espacio en disco y el ancho de banda sin perder fidelidad de transcripción.

El modelo es un vision-encoder-decoder de tipo transformer con 111.005.952 parámetros totales, pensado exclusivamente para entrada de imagen y salida de texto en japonés. No es un modelo generativo de propósito general: su única tarea es transcribir texto de recortes de imagen de manga. La ventana de contexto, los idiomas soportados (solo japonés) y el pipeline image-to-text lo sitúan como una herramienta muy específica dentro del ecosistema de OCR de cómics.

La relevancia actual radica en que el autor aporta mediciones reproducibles sobre el conjunto JMangaBench y pruebas de tiempo con OwOCR en CPU Apple M4, demostrando que la versión compacta iguala al modelo original en la mayoría de los casos (112 de 112 recortes de un mismo título y 79 de 80 de artistas distintos) y que, usando cómputo FP32 en CPU, recupera prácticamente la latencia original (120 ms frente a 105 ms por recorte).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) |
| Parámetros totales | 111.005.952 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (checkpoint publicado); FP32 para cómputo en CPU |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura vision-encoder-decoder propia de manga-ocr-base: un codificador visual que procesa el recorte de imagen y un decodificador de texto que genera la transcripción en japonés. Esta versión es una conversión de cuantización a FP16 del checkpoint original de kha-white, por lo que no introduce cambios arquitectónicos ni reentrenamiento; hereda los datos y el procedimiento de entrenamiento del modelo base. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta publicación es la reducción de peso mediante FP16 y el empaquetado en safetensors, junto con una guía explícita para forzar cómputo FP32 en CPU de Apple Silicon, que según el autor reduce el tiempo de reconocimiento manteniendo la misma descarga y produce registros de página idénticos en las pruebas realizadas.

## Capacidades

- Reconocimiento de texto japonés en recortes de imagen de manga (bocadillos de diálogo y paneles).
- Extracción de texto para pipelines de lectura de páginas completas mediante Mokuro.
- Integración como motor de OCR en OwOCR mediante identificador de modelo de Hugging Face.
- Salida image-to-text: recibe una imagen y devuelve la cadena de texto transcrita.
- Funcionamiento en CPU (force_cpu) y en GPU, con soporte de cómputo FP16 y FP32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades generativas.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Digitalización de manga para traducción: el modelo transcribe los bocadillos japoneses recortados y alimenta un pipeline posterior de traducción automática, aprovechando su especialización en tipografía y disposición vertical del manga.
- Lectura de páginas completas con Mokuro: se integra en el flujo de Mokuro para generar capas de texto seleccionable sobre páginas escaneadas, útil para archivos personales o investigación.
- Automatización con OwOCR: el modelo se configura como motor mangaocr en OwOCR con un vigilante de carpetas, de modo que cualquier imagen que se deposite en el directorio de entrada se transcribe automáticamente a un fichero .txt en el directorio de salida.
- Creación de corpus anotados: investigadores que necesitan extraer texto de corpus de manga para análisis lingüístico o entrenamiento de modelos pueden usar esta versión compacta para reducir el almacenamiento de pesos en entornos con recursos limitados.
- Despliegue en dispositivos con poco espacio: al ocupar 222,04 MB frente a 444,14 MB del original, encaja mejor en contenedores, imágenes Docker o portátiles con disco reducido sin renunciar a la calidad de transcripción.
- Procesamiento por lotes en CPU: con la configuración FP32 descrita por el autor, se puede ejecutar en servidores sin GPU con una latencia de aproximadamente 120 ms por recorte en Apple M4, adecuada para tareas de digitalización no interactivas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | Stock (original) | Compact (esta versión) |
|---|---|---|
| Descarga de pesos (MB) | 444,14 | 222,04 |
| Coincidencias exactas normalizadas en JMangaBench (de 80) | 50 | 50 |
| OwOCR en CPU M4, ajustes por defecto (ms) | 105 | 350 |
| OwOCR en CPU M4, cómputo FP32 (ms) | 105 | 120 |
| Recortes de un mismo título que coinciden con stock (de 112) | — | 112 |
| Recortes JMangaBench confirmados por humano que coinciden con stock (de 80) | — | 79 |

Prueba adicional de OwOCR 1.26.8 en CPU con dos recortes de diálogo resaltados: 0 lecturas completas exactas en original, 0 con contraste e inversión, 2 con el canal más brillante y 1 recorte de control con texto blanco. Tiempos medidos como mediana por recorte sobre 12 ejecuciones en caliente con cuatro recortes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 111 millones de parámetros en FP16 los pesos ocupan aproximadamente 222 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de memoria libre; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o iGPU con memoria suficiente; también funciona en CPU.
- Opciones de despliegue: transformers, Manga OCR (pip install manga-ocr), OwOCR (pip install "owocr[mangaocr]"), Mokuro.
- Latencia y throughput estimados: en CPU Apple M4, 350 ms por recorte con FP16 por defecto y 120 ms con cómputo FP32; en el modelo original, 105 ms por recorte. No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Descarga |
|---|---|---|---|---|---|---|
| strangelab/manga-ocr-base-fp16-safetensors | 111 M | no disponible | ja | Apache 2.0 | safetensors | 222,04 MB |
| kha-white/manga-ocr-base | 111 M | no disponible | ja | Apache 2.0 | PyTorch/safetensors | 444,14 MB |
| Modelos OCR generalistas (p. ej. TrOCR, PaddleOCR) | variable | no disponible | multilingüe | variable | variable | variable |

La alternativa directa es el checkpoint original de kha-white, del que esta versión es una cuantización FP16. Frente a OCR generalistas, manga-ocr-base está especializado en tipografía y disposición de manga japonés, lo que suele traducirse en mejor fidelidad en ese dominio concreto, a costa de no ser multilingüe ni de propósito general.

## Limitaciones y advertencias

- Solo reconoce japonés; no admite otros idiomas ni texto latino de forma fiable.
- Es un modelo de OCR, no un modelo generativo: no razona, no sigue instrucciones ni soporta tool calling.
- Riesgo de error en recortes con poco contraste, texto resaltado o inversión de colores; las pruebas del autor muestran 0 lecturas exactas en recortes resaltados sin preprocesado.
- La latencia por defecto en CPU con FP16 es notablemente mayor (350 ms frente a 105 ms del original); es necesario forzar FP32 para recuperar el rendimiento.
- Los benchmarks son mediciones del propio autor, no verificadas de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de entrenamiento originales.
- No se dispone de información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/manga-ocr-base-fp16-safetensors
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base/tree/aa6573bd10b0d446cbf622e29c3e084914df9741
- Datos de benchmark y configuración de pruebas: https://huggingface.co/strangelab/manga-ocr-base-fp16-safetensors/blob/706f9f29782f53567410c01f2e58bcf1620dfb8b/benchmark.json
- Repositorio Manga OCR: https://github.com/kha-white/manga-ocr
- Repositorio OwOCR: https://github.com/AuroraWright/owocr
- Configuración de OwOCR: https://github.com/AuroraWright/owocr/blob/0339f3412bf68c2385e88b59f4c59e4e1c2fe946/owocr_config.ini
- Issue de recortes de diálogo y limitaciones: https://github.com/kha-white/manga-ocr/issues/69
- Ejemplo Ace Attorney (meikiocr): https://github.com/rtr46/meikiocr/blob/4d1d41f71c1cb1467963e2584eee88f83d4041b8/README.md
