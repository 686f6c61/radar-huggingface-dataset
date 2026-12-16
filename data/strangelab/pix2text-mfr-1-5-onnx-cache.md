# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

Pix2Text MFR 1.5 con caché ONNX es un export del modelo de reconocimiento de fórmulas matemáticas (MFR, *Math Formula Recognition*) de Pix2Text 1.5, publicado por el usuario strangelab a partir del checkpoint original de breezedeus. Su función es convertir imágenes de fórmulas matemáticas en código LaTeX, y su rasgo diferencial es que el decodificador reutiliza el estado de atención (KV cache) entre tokens generados, lo que acelera la inferencia en CPU sin alterar las salidas.

El modelo mantiene la arquitectura vision-encoder-decoder del original y los pesos FP32 del decodificador; Optimum fusiona las rutas de decodificador inicial y con caché para compartir pesos. En las mediciones del autor sobre un Apple M4, el tiempo total para 80 recortes de fórmulas baja de 31,43 s a 10,71 s (2,9× más rápido) y la mediana por fórmula en 32 recortes de UniMER-Test pasa de 177 ms a 107 ms, con salidas LaTeX idénticas en los 80 casos.

Es relevante porque ofrece OCR matemático offline y ligero (unos 120 MB en FP32, o 76,22 MB en la variante con encoder en FP16) ejecutable con ONNX Runtime en equipos sin GPU, y ya está integrado como lector seleccionable en la aplicación MathClip 0.2.1 para Windows.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer, según la referencia arXiv:1706.03762) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (límite de generación observado de 256 tokens en las pruebas del autor) |
| Tipos de cuantización | FP32 (paquete principal); FP16 en el encoder para la variante de almacenamiento reducido |
| Idiomas soportados | no disponible (la tarea es reconocimiento de fórmulas a LaTeX, no generación de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado con Optimum; librería declarada: transformers) |

## Arquitectura y entrenamiento

El modelo es un export ONNX del checkpoint breezedeus/pix2text-mfr-1.5, que sigue el esquema vision-encoder-decoder: un encoder procesa la imagen de la fórmula y un decoder autorregresivo genera la secuencia LaTeX. El export conserva el encoder original y los pesos FP32 del decodificador, e introduce una ruta de decodificación con caché KV que reutiliza el estado de atención entre tokens; Optimum fusiona ambas rutas (sin caché y con caché) para que compartan pesos, de modo que el cambio no duplica el tamaño del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de este export es exclusivamente de inferencia: la caché KV en el decodificador, que según las mediciones del autor reduce la latencia en CPU entre un 40 % y un 65 % según el escenario, manteniendo salidas idénticas al decodificador original.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX.
- Procesamiento de recortes individuales de fórmulas y de páginas completas de PDF con alta densidad de ecuaciones.
- Ejecución offline en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Decodificación con caché KV activable mediante `use_cache=True` en Pix2Text 1.1.7.
- Integración directa como motor de OCR en MathClip 0.2.1 (Windows) con el selector "Pix2Text MFR 1.5 (Cached)".
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni multimodalidad más allá de imagen a texto.

## Casos de uso

- Digitalización de artículos científicos: convertir recortes de ecuaciones de PDFs de arXiv o revistas a LaTeX para reutilizarlas en manuscritos, con una mediana de 107 ms por fórmula en CPU.
- Procesamiento por lotes de páginas con ecuaciones: el modelo procesa páginas completas de PDF con una mediana de 11,77 s por página en Apple M4, adecuado para pipelines de conversión masiva de documentación técnica.
- OCR offline en escritorio: MathClip 0.2.1 integra este lector para convertir capturas de pantalla de ecuaciones a LaTeX sin conexión ni descarga adicional de modelos.
- Extracción de fórmulas para bases de conocimiento: alimentar índices de búsqueda o sistemas de gestión de documentación científica con el LaTeX extraído de figuras y ecuaciones.
- Accesibilidad de material matemático: generar transcripciones LaTeX de libros y apuntes escaneados para lectores de pantalla o para su renderizado posterior.
- Edición y corrección de apuntes: convertir fotos de pizarras o cuadernos con fórmulas a LaTeX editable, verificando la salida antes de usarla debido a los fallos en fórmulas complejas.
- Integración en pipelines CI de documentación: regenerar y validar el LaTeX de figuras matemáticas en repositorios de documentación técnica ejecutándose en runners sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en Apple M4 CPU:

| Prueba | Original | Con caché |
|---|---:|---:|
| 80 recortes de fórmulas, tiempo total (4 hilos) | 31,43 s | 10,71 s |
| 32 recortes de UniMER-Test, mediana por fórmula (2 hilos) | 177 ms | 107 ms |
| 4 páginas de PDF con muchas ecuaciones, mediana por página | 15,10 s | 11,77 s |
| Coincidencia LaTeX con el original (80 recortes) | — | 80/80 |

Comparativa MathClip 0.2.1 en CPU (144 fórmulas de UniMER):

| Métrica | Lector por defecto | Con caché |
|---|---:|---:|
| Fórmulas devueltas | 123/144 | 123/144 |
| Mediana por fórmula devuelta | 142 ms | 77 ms |
| Coincidencias con referencia (ignorando espacios) | 60 | 60 |
| Límite de 256 tokens alcanzado | 21 | 21 |

Fórmulas complejas impresas de UniMER (48 casos, sin reintento, salida ausente puntúa cero): 27 salidas LaTeX devueltas, 27 compiladas por pdfLaTeX y 20 coincidencias CDM completas. Tamaño de descarga: 119,83 MB (FP32) frente a 119,65 MB del modelo de referencia; la variante FP16 del encoder ocupa 76,22 MB.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU con ONNX Runtime. El paquete ocupa 119,83 MB en disco (FP32) o 76,22 MB (FP16 en el encoder).
- GPU recomendadas: no disponibles; el export está orientado a CPU y las mediciones publicadas son en Apple M4.
- Cabe en cualquier equipo consumer: las pruebas se realizaron en un Apple M4 con 2 y 4 hilos de CPU.
- Opciones de despliegue: ONNX Runtime, Pix2Text 1.1.7 con `use_cache=True`, y la aplicación MathClip 0.2.1 para Windows.
- Latencia y throughput estimados: mediana de 107 ms por fórmula (2 hilos, UniMER-Test) y 77 ms en MathClip; 11,77 s por página con ecuaciones; 10,71 s para 80 recortes con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pix2text-mfr-1.5-onnx-cache (este) | no disponible | no disponible | 107 ms/fórmula (M4, 2 hilos); 80/80 salidas idénticas al original | MIT | Hugging Face, ONNX |
| breezedeus/pix2text-mfr-1.5 (original) | no disponible | no disponible | 177 ms/fórmula (mismas condiciones) | MIT | Hugging Face |
| pix2text-mfr-1.5-onnx-cache-fp16-storage | no disponible | no disponible | Idéntico en 32 muestras de UniMER-Test; 76,22 MB | MIT | Hugging Face |
| MathClip lector por defecto | no disponible | no disponible | 142 ms/fórmula; 60 coincidencias con referencia | no disponible | MathClip 0.2.1 |

## Limitaciones y advertencias

- En fórmulas complejas el modelo falla: en 48 fórmulas complejas de UniMER solo devolvió 27 salidas y 20 coincidencias CDM completas; conviene revisar la salida antes de usarla.
- Alcanza el límite de 256 tokens en fórmulas largas (21 de 144 casos en las pruebas de MathClip), lo que provoca salidas ausentes.
- Equivalencias LaTeX: dos salidas equivalentes pueden diferir en su escritura, por lo que la comparación textual con referencias no refleja siempre la corrección matemática.
- Los benchmarks son mediciones del autor no verificadas (`verified: false`) y en un único hardware (Apple M4); no hay datos en GPU ni en otros procesadores.
- No hay información sobre sesgos, idiomas ni comportamiento fuera del dominio de fórmulas matemáticas.
- Licencia MIT: permite uso comercial, pero el modelo base y el export no incluyen garantías; las limitaciones de reconocimiento deben tenerse en cuenta en producción.
- El contexto y el tamaño en parámetros no están disponibles, lo que dificulta estimar requisitos fuera de las condiciones medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Variante FP16: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Issue de Pix2Text con el informe de usuario: https://github.com/breezedeus/Pix2Text/issues/202
- MathClip 0.2.1 (Windows): https://github.com/KnightChaser/MathClip/releases/tag/v0.2.1
- Motores OCR de MathClip: https://github.com/KnightChaser/MathClip/tree/c475718d9a4536e822f666570a0342253f055e6a/mathclip/ocr
- Paper de referencia de la arquitectura: https://arxiv.org/abs/1706.03762
