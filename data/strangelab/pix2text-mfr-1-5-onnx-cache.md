# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

`pix2text-mfr-1.5-onnx-cache` es una exportación a ONNX del modelo de reconocimiento de fórmulas matemáticas Pix2Text MFR 1.5 (autor original: breezedeus), publicada por strangelab. Su propósito es convertir recortes de fórmulas matemáticas y páginas de PDF con ecuaciones en código LaTeX, manteniendo la arquitectura vision-encoder-decoder original pero sustituyendo el decodificador por una variante ONNX con caché de atención (KV cache persistente entre tokens generados).

El cambio clave respecto al checkpoint original es de rendimiento: al reutilizar el estado de atención del decodificador, se evitan recálculos redundantes en cada token. En las mediciones publicadas por el autor, el tiempo total de reconocimiento de 80 recortes pasa de 31,43 s a 10,71 s (2,9× más rápido) en una CPU Apple M4 con cuatro hilos, y la mediana por fórmula de 177 ms a 107 ms. Además, el modelo devuelve exactamente el mismo LaTeX que el decodificador estándar en las 80 muestras y en las 32 imágenes de UniMER-Test probadas.

La relevancia práctica es directa para despliegues de OCR matemático sin GPU: con un paquete de apenas 119,83 MB y sin dependencia de cuDNN, este export permite convertir ecuaciones a LaTeX en portátiles y equipos de escritorio. Existe también una variante con almacenamiento FP16 de 76,22 MB que produce salidas idénticas en las muestras evaluadas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | vision-encoder-decoder (transformer) exportado a ONNX, con decodificador de caché de atención |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (la evaluación aplica un límite práctico de 256 tokens generados) |
| Tipos de cuantización | no disponible como cuantización formal; empaquetado en FP32 (119,83 MB) y variante de almacenamiento FP16 (76,22 MB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (ONNX Runtime), distribuido como paquete compatible con `transformers` |
| Tarea (pipeline) | image-to-text |
| Modelo base | breezedeus/pix2text-mfr-1.5 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Pix2Text MFR 1.5, un sistema de reconocimiento de fórmulas matemáticas con arquitectura vision-encoder-decoder basada en transformer (la model card referencia el artículo Attention Is All You Need, arXiv:1706.03762). El codificador procesa la imagen del recorte de fórmula; el decodificador autoregresivo genera la secuencia de tokens LaTeX. El export de strangelab conserva sin cambios los pesos del codificador y el decodificador original en FP32, y solo introduce la ruta de decodificación con caché de estado de atención, que reutiliza las claves y valores de las capas precedentes para cada token nuevo.

La conversión se realizó con Optimum, que fusiona las rutas del decodificador inicial y con caché para que compartan pesos, de modo que el paquete no duplica parámetros. La model card distingue este paquete FP32 (119,83 MB) de la versión `-fp16-storage` (76,22 MB), que almacena los pesos del codificador en FP16 manteniendo el mismo decodificador cacheado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO.

## Capacidades

- Reconocimiento óptico de fórmulas matemáticas y traducción de imagen a LaTeX.
- Procesamiento de recortes individuales y de páginas completas con varias ecuaciones.
- Ejecución en CPU sobre ONNX Runtime, sin requisito de GPU (probado en Apple M4 con dos y cuatro hilos).
- Salidas equivalentes al decodificador original del checkpoint estándar (coincidencia total en 80 recortes y en 32 imágenes de UniMER-Test evaluadas).
- Integración con la aplicación de escritorio MathClip 0.2.1 para Windows, que la incluye como lector seleccionable.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni modos de visión/audio distintos del propio OCR.

## Casos de uso

- Digitalización de artículos científicos en PDF: procesar páginas con ecuaciones para extraer las fórmulas en LaTeX y reconstruir el documento con LaTeX compilable. El modelo procesa una página densa en ecuaciones en 11,77 s de mediana en CPU, lo que hace viable el procesamiento por lotes sin GPU.
- Extracción de fórmulas en aplicaciones de captura de pantalla: MathClip integra este lector para convertir una captura de ecuación en LaTeX sin descarga adicional de modelo y con una mediana de 77 ms por fórmula en caliente.
- Generación de material docente y editorial: a partir de imágenes escaneadas de libros de texto, obtener el代码 LaTeX de cada fórmula para reeditarla en entornos tipo Moodle, KaTeX o Overleaf.
- Notas manuscritas o fotografiadas de apuntes de matemáticas: reconocimiento en un portátil sin GPU, con un paquete de menos de 120 MB que cabe en cualquier máquina de laboratorio.
- Indexación y búsqueda semántica de literatura matemática: convertir las fórmulas de un corpus de PDF a LaTeX para indexarlas, buscarlas por estructura o compararlas con bases de datos como zbMATH recién digitalizada.
- Pipelines de conversión de PDF a Markdown/HTML: el export se integra en un flujo ONNX Runtime que convierte recortes de fórmula y devuelve el LaTeX, manteniendo tiempos de latencia baja en entornos sin acelerador.
- Investigación en OCR matemático: sirve como referencia de optimización (KV cache en ONNX) reproducible, ya que el autor publica scripts de medición y comparaciones frente al decodificador estándar en el README.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros). Las mediciones se realizan en una CPU Apple M4 con el decodificador estándar de Pix2Text como referencia.

| Prueba | Estándar | Con caché | Unidad |
|---|---:|---:|---|
| 80 recortes de fórmula, tiempo total (4 hilos) | 31,43 | 10,71 | s |
| 32 recortes de UniMER-Test, mediana por fórmula (2 hilos) | 177 | 107 | ms |
| 4 páginas de PDF con muchas ecuaciones, mediana por página | 15,10 | 11,77 | s |
| Recortes con LaTeX idéntico al estándar | 80/80 | 80/80 | recortes |
| Paquete de modelo descargado | 119,65 (referencia) | 119,83 | MB |

| Prueba MathClip 0.2.1 (CPU Apple M4, 144 fórmulas UniMER) | Por defecto | Con caché |
|---|---:|---:|
| Fórmulas devueltas | 123 | 123 |
| Mediana por fórmula devuelta | 142 | 77 |
| Coincidencias de referencia (ignorando espacios) | 60 | 60 |
| Fórmulas que alcanzan el límite de 256 tokens | 21 | 21 |
| Salidas idénticas entre ambos lectores | 123/123 | — |

| Prueba de fórmulas complejas (48 fórmulas impresas UniMER, sin reintento) | Resultado |
|---|---:|
| Salidas LaTeX devueltas | 27/48 |
| Salidas compiladas por pdfLaTeX | 27/48 |
| Coincidencias CDM completas | 20/48 |

Los fallos de límite de longitud afectaron a 21 de 144 fórmulas en la prueba MathClip, lo que se mantiene igual en ambos lectores: la caché acelera pero no corrige esas limitaciones de longitud.

## Requisitos de hardware

- Inferencia en CPU sin GPU: probado en Apple M4 con 2 y 4 hilos; no requiere CUDA ni cuDNN.
- Sin requisitos de VRAM: el paquete ONNX de 119,83 MB se ejecuta en memoria del sistema y no está pensado para GPU.
- GPU recomendadas: no disponible; el autor solo documenta ejecuciones en CPU. Al ser un modelo pequeño (0,1 GB de paquete), cabe íntegramente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) si se necesita aceleración, pero no se han publicado mediciones para ese caso.
- Despliegue: ONNX Runtime, compatible con `transformers` y con endpoints compatibles; también integrado en MathClip 0.2.1 para Windows.
- Latencia y throughput implícitos en el benchmark: 107 ms por fórmula en 2 hilos (mediana), 10,71 s para 80 recortes en 4 hilos (≈ 134 ms por recorte) y 11,77 s por página densa de ecuaciones.

## Comparativa con modelos similares

| Modelo | Referencia | Comportamiento | Licencia | Notas |
|---|---|---|---|---|
| Pix2Text MFR 1.5 original (breezedeus) | `breezedeus/pix2text-mfr-1.5` | Mediana de 177 ms por fórmula; 31,43 s para 80 recortes | MIT | Decodificador estándar sin caché; más lento en CPU |
| pix2text-mfr-1.5-onnx-cache-fp16-storage (strangelab) | `strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage` | Mismo decodificador cacheado; encoder en FP16; 76,22 MB | MIT | Salidas idénticas en 32 muestras de UniMER-Test |
| Otros sistemas de OCR de fórmulas (p. ej. recetas basadas en MathOCR o LaTeX-OCR) | no disponible | no disponible | no disponible | No se han incluido en la información proporcionada |

## Limitaciones y advertencias

- Límite de longitud: en la prueba de 144 fórmulas de UniMER, 21 alcanzaron el techo de 256 tokens y no devolvieron resultado; el modelo no reintenta automáticamente.
- Rendimiento en fórmulas complejas: en 48 fórmulas complejas, solo 27 devolvieron LaTeX y solo 20 coincidieron completamente con el CDM; conviene revisar la salida.
- Equivalencia de LaTeX: coincidencias formales pueden variar en ortografía (espacios, comandos alternativos) aunque sean matemáticamente equivalentes.
- Sesgos conocidos: no disponible en la información proporcionada; al ser un OCR especializado en fórmulas, su comportamiento fuera de ese dominio (texto corrido, tablas, diagramas) no está documentado.
- Cobertura de idiomas: no disponible.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de copyright; no hay restricciones documentadas de uso.
- Fiabilidad de las mediciones: todos los benchmarks están marcados como `verified: false`; son mediciones del propio autor y no han sido replicadas de forma independiente.
- En producción: el modelo base está pensado para recortes de fórmulas; el proceso de segmentación de páginas y de detección de recortes debe aportarlo el sistema que lo integra (Pix2Text o equivalente), no este export.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Checkpoint original (commit concreto): https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Variante FP16: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Issue de reporte de usuario en GitHub: https://github.com/breezedeus/Pix2Text/issues/202
- MathClip 0.2.1 (release Windows): https://github.com/KnightChaser/MathClip/releases/tag/v0.2.1
- Motor OCR de MathClip: https://github.com/KnightChaser/MathClip/tree/c475718d9a4536e822f666570a0342253f055e6a/mathclip/ocr
- Artículo de referencia de la arquitectura: https://arxiv.org/abs/1706.03762
- README con mediciones: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache/blob/876b9db2c04562782a112fa036f8e2abec20e431/README.md
