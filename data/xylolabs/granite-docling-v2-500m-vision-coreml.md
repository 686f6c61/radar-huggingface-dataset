# Xylolabs/granite-docling-v2-500m-vision-CoreML

## Resumen

`granite-docling-v2-500m-vision-CoreML` es una conversión a Core ML del codificador de imagen del modelo `ibm-granite/granite-docling-v2-500m` de IBM, publicada por Xylolabs. No es un modelo completo: empaqueta únicamente el encoder visual en formato FP16 Core ML (314 MB) para ejecutarlo en el Neural Engine de Apple Silicon, mientras que el decodificador de texto se ejecuta con `mlx-vlm` en la GPU. El objetivo es reducir el consumo energético por página en tareas de análisis de documentos (document parsing).

El modelo base es un modelo de imagen-a-texto de 500 millones de parámetros orientado a la conversión de documentos en el lenguaje de marcado DocLang. Esta variante mantiene la licencia Apache-2.0 del original y está pensada para despliegues locales en macOS 15 o superior sobre chips Apple M.

Es relevante ahora porque demuestra una estrategia de partición heterogénea (encoder en Neural Engine, decoder en GPU) que, según las mediciones del autor en un Mac mini M4, reduce el consumo energético por página de 82-85 J a 63 J en páginas normales y de 217-219 J a 198-199 J en páginas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Core ML (encoder de vision de un modelo imagen-texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder en Core ML); decodificador de texto en builds MLX de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete FP16, 314 MB); el texto se descarga en formato MLX |

## Arquitectura y entrenamiento

Este repositorio contiene exclusivamente el codificador de imagen del modelo base `ibm-granite/granite-docling-v2-500m`, empaquetado como Core ML en FP16 con un tamaño de 314 MB. El modelo base emplea una arquitectura de vision-lenguaje con un enrutador de densidad que selecciona cuatro veces más tokens de imagen en páginas densas. Las entradas del paquete son `pixels` (1x3x512x512, un mosaico normalizado en FP16), `coarse` (4x64x1024, tokens de imagen más las tres características DeepStack), `fine` (4x256x1024, equivalentes para páginas densas) y `pooled` (1x768, entrada del enrutador de densidad promediada sobre los mosaicos).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a Core ML mantiene una similitud coseno media de 0,9997 respecto a PyTorch FP32 sobre 20 mosaicos de página, y la puntuación de texto (uno menos la distancia de edición a la referencia) varía +0,002 en 40 páginas y +0,010 en 44 páginas densas frente al encoder MLX, con intervalos de confianza del 95 %.

## Capacidades

- Análisis de documentos e imagen-a-texto mediante el modelo base `granite-docling-v2-500m`.
- Codificación visual en FP16 para el Neural Engine de Apple Silicon.
- Salida de tokens de imagen en dos granularidades (`coarse` y `fine`) más características DeepStack y una representación `pooled`.
- Enrutamiento de densidad para páginas densas con cuatro veces más tokens de imagen.
- Soporte del lenguaje de marcado DocLang a través del pipeline completo (encoder Core ML más decoder MLX).
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni cobertura multilingüe.

## Casos de uso

- Digitalización de documentos en local en Macs con Apple Silicon: el encoder en Neural Engine y el decoder en MLX permiten procesar páginas sin salida a la nube, reduciendo el consumo energético por página.
- Procesamiento por lotes de PDFs escaneados en un Mac mini M4: el autor reporta 4,83 s por página en páginas normales y 13,45 s en páginas densas, lo que permite planificar el rendimiento de pipelines masivos.
- Extracción de estructura a DocLang en aplicaciones de archivo y gestión documental, integrando el paquete con `mlx-vlm` mediante `run.py`.
- Aplicaciones de escritorio para macOS que necesiten OCR estructurado sin conexión: la compatibilidad con Core ML y Neural Engine evita dependencias de servidores externos.
- Investigación sobre eficiencia energética en inferencia multimodal: el repositorio publica mediciones de energía (63 J por página frente a 82-85 J en MLX) y latencia de 55 ms por mosaico de 512x512 en Neural Engine frente a 72 ms en MLX.
- Evaluación de modelos de análisis documental en entornos con restricciones de batería o térmicas, como portátiles y dispositivos edge con chips Apple M.

## Benchmarks y rendimiento

| Metrica | MLX | Este paquete Core ML |
|---|---:|---:|
| Tiempo por pagina normal (40 paginas) | 5,08 s | 4,83 s |
| Energia por pagina normal | 82-85 J | 63 J |
| Tiempo por pagina densa (44 paginas, 4x tokens) | 13,73 s | 13,45 s |
| Energia por pagina densa | 217-219 J | 198-199 J |
| Mosaico 512x512 | 72 ms | 55 ms (Neural Engine) |
| Similitud coseno media frente a PyTorch FP32 | no disponible | 0,9997 (20 mosaicos) |
| Cambio en puntuacion de texto (40 paginas) | referencia | +0,002 [-0,005, +0,013] |
| Cambio en puntuacion de texto (44 paginas densas) | referencia | +0,010 [-0,006, +0,031] |

Mediciones del autor en Mac mini con Apple M4, 32 GB, macOS 27.3, texto de 4 bits en MLX 0.33.0, páginas de OmniDocBench, dos a cuatro ejecuciones por fila. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con macOS 15 o superior; el encoder se ejecuta en el Neural Engine y el decoder en la GPU mediante `mlx-vlm`.
- Dependencias: `pip install -U mlx-vlm coremltools huggingface_hub`.
- Tamaño del paquete: 314 MB en FP16 Core ML; el decodificador de texto se descarga aparte en un build MLX de 4 bits.
- Primera carga: compilación del paquete para el Neural Engine, que tarda unos segundos.
- Equipo de referencia: Mac mini M4 con 32 GB, con 4,83 s por página normal y 13,45 s por página densa.
- No se dispone de datos de VRAM para GPU NVIDIA ni de despliegue en vLLM, Ollama o TGI; las opciones de despliegue documentadas son Core ML más MLX en macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `granite-docling-v2-500m-vision-CoreML` | no disponible | no disponible | Apache-2.0 | Core ML, MLX |
| `ibm-granite/granite-docling-v2-500m` (modelo base) | 500 M | no disponible | Apache-2.0 | Hugging Face, pesos completos |
| `Xylolabs/granite-docling-v2-500m-MLX-4bit` | 500 M | no disponible | Apache-2.0 | MLX |
| Otros parsers de documentos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al propio modelo base y al build MLX-4bit del mismo autor; no se dispone de información sobre modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Es un componente parcial: solo incluye el encoder de imagen, no el modelo completo; requiere un decoder MLX para funcionar.
- Restricción de plataforma: solo funciona en Apple Silicon con macOS 15 o superior.
- No se dispone de información sobre sesgos conocidos ni sobre cobertura multilingüe.
- Riesgo de alucinación inherente al modelo base de imagen-a-texto; no hay datos específicos de este paquete.
- Licencia Apache-2.0, igual que el modelo original; revisar el archivo NOTICE del repositorio.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes; no hay validación independiente de la comunidad.
- No hay resultados de benchmarks estándar publicados; las únicas métricas disponibles son mediciones internas del autor.

## Enlaces

- [Xylolabs/granite-docling-v2-500m-vision-CoreML en Hugging Face](https://huggingface.co/Xylolabs/granite-docling-v2-500m-vision-CoreML)
- [Modelo base ibm-granite/granite-docling-v2-500m](https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58)
- [Build de texto MLX 4 bits de Xylolabs](https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Archivo NOTICE del repositorio](https://huggingface.co/Xylolabs/granite-docling-v2-500m-vision-CoreML/blob/main/NOTICE)
