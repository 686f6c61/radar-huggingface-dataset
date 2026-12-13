# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

Pix2Text MFR 1.5 ONNX Cache es una exportación optimizada del modelo de reconocimiento de fórmulas matemáticas Pix2Text MFR 1.5, desarrollado originalmente por breezedeus y reempaquetado por Strange Lab. El modelo convierte imágenes de fórmulas matemáticas en código LaTeX, resolviendo el problema de digitalizar ecuaciones presentes en documentos escaneados, PDFs académicos o capturas de pantalla. La aportación principal de esta versión es la integración de una caché KV en el decodificador exportado a ONNX, que reutiliza el estado de atención entre tokens generados y reduce el coste computacional de la decodificación autorregresiva.

La arquitectura es un transformer vision-encoder-decoder: un codificador visual procesa la imagen de la fórmula y un decodificador autorregresivo genera la secuencia LaTeX correspondiente. Los pesos del codificador y del decodificador se mantienen en FP32 respecto al checkpoint original, y Optimum fusiona las rutas de decodificador inicial y con caché para que compartan pesos. El paquete completo ocupa 119,83 MB, con una variante FP16 de almacenamiento de 76,22 MB que produce resultados idénticos.

La relevancia de esta ficha radica en que ofrece una mejora de rendimiento medible y verificable sobre el modelo original en hardware de consumo (Apple M4 CPU), sin alterar las salidas LaTeX. Es una opción práctica para integrar OCR matemático offline en aplicaciones de escritorio, pipelines de digitalización de documentación científica o herramientas de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-encoder-decoder con caché KV en decodificador, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (límite de generación observado de 256 tokens en pruebas) |
| Tipos de cuantizacion | FP32 (este paquete); variante FP16 de almacenamiento disponible en paquete separado |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (con tokenizer y encoder/decoder separados) |

## Arquitectura y entrenamiento

El modelo base Pix2Text MFR 1.5 es un transformer de tipo vision-encoder-decoder especializado en reconocimiento de fórmulas matemáticas (MFR, Math Formula Recognition). El codificador visual transforma la imagen de entrada en una representación latente, y el decodificador genera la secuencia LaTeX token a token de forma autorregresiva. Esta exportación mantiene el codificador y los pesos del decodificador en FP32 respecto al checkpoint original de breezedeus, y añade una ruta de decodificación con caché KV que reutiliza el estado de atención de tokens previos, evitando recomputar la atención completa en cada paso.

La innovación técnica principal es la fusión de las rutas de decodificador inicial y con caché mediante Optimum, de modo que ambas comparten los mismos pesos y la caché se activa con `use_cache=True`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Las pruebas de rendimiento se realizaron con ONNX Runtime 1.32.0 sobre CPU Apple M4, con cuatro hilos y preprocesamiento por defecto.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a código LaTeX.
- Procesamiento de fórmulas manuscritas, impresas simples y impresas complejas (evaluado sobre UniMER-Test).
- Decodificación con caché KV activable mediante `use_cache=True`, que acelera la generación sin alterar la salida.
- Integración con la librería Pix2Text 1.1.7 y con la aplicación MathClip 0.2.1 para Windows.
- Ejecución offline mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Procesamiento por lotes de recortes de fórmulas (evaluado con 80 recortes) y de páginas completas con múltiples ecuaciones.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo especializado de image-to-text.

## Casos de uso

- Digitalización de artículos científicos: el modelo convierte las ecuaciones de PDFs académicos en LaTeX editable, procesando páginas con múltiples fórmulas en una mediana de 11,77 s por página en CPU Apple M4, lo que permite reconstruir documentos completos de forma automatizada.
- Herramientas de escritorio para investigadores: integrado en MathClip 0.2.1, permite capturar una ecuación de la pantalla y obtener su LaTeX con una mediana de 77 ms por fórmula en modo caché, adecuado para flujos de trabajo interactivos.
- Generación de material docente: conversión de exámenes y apuntes escaneados a LaTeX para su inclusión en repositorios o plataformas de e-learning, aprovechando la licencia MIT para uso comercial.
- Accesibilidad: transcripción de fórmulas presentes en imágenes a texto LaTeX que pueda ser leído por lectores de pantalla o procesado por herramientas de síntesis.
- Pipelines de publicación técnica: integración en procesos de conversión de documentación heredada (manuales, tesis) a formatos estructurados, con la ventaja de ejecutarse offline y sin coste por llamada.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse sobre ONNX Runtime en CPU, puede desplegarse en entornos con recursos limitados; los 80 recortes se procesaron en 10,71 s con cuatro hilos.
- Preprocesamiento de datasets matemáticos: extracción masiva de pares imagen-LaTeX para construir corpus de entrenamiento o evaluación de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre CPU Apple M4:

| Metrica | Stock | Cached |
|---|---:|---:|
| 80 recortes de fórmulas, tiempo total (4 hilos) | 31,43 s | 10,71 s |
| 32 recortes UniMER-Test, mediana por fórmula (2 hilos) | 177 ms | 107 ms |
| 4 páginas PDF con muchas ecuaciones, mediana por página | 15,10 s | 11,77 s |
| Salidas LaTeX idénticas al stock (de 80 recortes) | — | 80/80 |
| Tamaño de archivos del modelo | 119,65 MB (referencia) | 119,83 MB |

Pruebas comparativas en MathClip 0.2.1 (144 fórmulas UniMER-Test, CPU Apple M4, tiempos excluyen fallos):

| Metrica | Default | Cached |
|---|---:|---:|
| Fórmulas devueltas (de 144) | 123 | 123 |
| Mediana por fórmula completada | 142 ms | 77 ms |
| Coincidencias con referencia ignorando espacios | 60 | 60 |
| Fallos por límite de longitud (256 tokens) | 21 | 21 |

## Requisitos de hardware

- VRAM: no aplica para ejecución en CPU; el paquete ONNX ocupa 119,83 MB en disco (variante FP16: 76,22 MB).
- GPU recomendadas: no se han publicado pruebas en GPU; el modelo está optimizado y evaluado para CPU (Apple M4). Puede ejecutarse en GPU mediante ONNX Runtime con el provider CUDA, pero no hay datos de rendimiento disponibles.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; el factor limitante es la memoria RAM (inferior a 1 GB para los pesos).
- Opciones de despliegue: ONNX Runtime (versión probada 1.32.0), librería Pix2Text 1.1.7, aplicación MathClip 0.2.1 para Windows.
- Latencia estimada: 107 ms por fórmula (mediana, 2 hilos, caché) y 11,77 s por página con múltiples ecuaciones en CPU Apple M4; en MathClip, 77 ms por fórmula en modo caché.
- Throughput: 80 recortes en 10,71 s con cuatro hilos (aproximadamente 7,5 fórmulas por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pix2text-mfr-1.5-onnx-cache (este) | no disponible | no disponible | 107 ms/fórmula (M4, caché) | MIT | Hugging Face, ONNX |
| breezedeus/pix2text-mfr-1.5 (stock) | no disponible | no disponible | 177 ms/fórmula (M4) | MIT | Hugging Face, PyTorch |
| Variante FP16 de almacenamiento (strangelab) | no disponible | no disponible | Idéntico en 32 imágenes UniMER-Test | MIT | Hugging Face, ONNX |

No se dispone de datos de benchmarks de otros modelos de OCR matemático (como LaTeX-OCR o Nougat) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo especializado en LaTeX, el riesgo de sesgo social es bajo, pero puede fallar en notaciones matemáticas poco comunes o en alfabetos no latinos.
- Riesgo de alucinación: en 21 de 144 fórmulas complejas ambos lectores alcanzaron el límite de 256 tokens, generando salidas potencialmente incompletas o incorrectas; se recomienda revisar la salida antes de usarla.
- Limitaciones de contexto: el límite de generación observado es de 256 tokens, insuficiente para fórmulas muy largas o anidadas.
- Limitaciones de idioma: no se especifican idiomas soportados; la salida es LaTeX, pero el reconocimiento puede degradarse con caligrafía o símbolos no presentes en el dataset de entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; sin embargo, el modelo base también es MIT, por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: los benchmarks son mediciones del autor no verificadas y realizadas únicamente en CPU Apple M4; el rendimiento en Windows u otras arquitecturas puede diferir. Las salidas LaTeX equivalentes pueden diferir en su escritura (espacios, comandos alternativos), lo que afecta a comparaciones automáticas.
- El modelo no soporta tool calling ni razonamiento multi-paso; su uso está acotado a la transcripción de imágenes a LaTeX.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Variante FP16 de almacenamiento: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Informe de usuario (issue): https://github.com/breezedeus/Pix2Text/issues/202
- MathClip 0.2.1: https://github.com/KnightChaser/MathClip/releases/tag/v0.2.1
- Código de motores MathClip: https://github.com/KnightChaser/MathClip/tree/c475718d9a4536e822f666570a0342253f055e6a/mathclip/ocr
- Dataset UniMER: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Revisión de archivos probada: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache/tree/e5ab741795ec843da9e8e9996125f2a715e655d8
