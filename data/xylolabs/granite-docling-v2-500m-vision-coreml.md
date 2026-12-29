# Xylolabs/granite-docling-v2-500m-vision-CoreML

## Resumen

Xylolabs/granite-docling-v2-500m-vision-CoreML es una conversión a Core ML del codificador de imágenes del modelo ibm-granite/granite-docling-v2-500m, un modelo de 500 millones de parámetros especializado en análisis y extracción estructurada de documentos (pipeline image-text-to-text) desarrollado originalmente por IBM. El paquete, de 314 MB en FP16, exporta únicamente el encoder visual para ejecutarlo en el Neural Engine de Apple silicon, mientras que el decodificador de texto se mantiene en MLX (mix de GPU y Neural Engine).

El problema que resuelve es la eficiencia energética y el rendimiento en dispositivos Apple: al delegar el codificador de imagen al Neural Engine y el decodificador al GPU mediante mlx-vlm, se reduce el consumo por página (de 82-85 J a 63 J en páginas normales, y de 217-219 J a 198-199 J en páginas densas) con pérdida despreciable de precisión (coseno medio de 0,9997 frente a FP32 de PyTorch). Es relevante ahora porque permite ejecutar parsing de documentos en local sobre Macs de consumo con bajo coste energético, en un contexto donde el análisis de documentos es una de las aplicaciones más demandadas de los modelos visión-lenguaje.

La ficha se centra en esta conversión de Xylolabs, publicada el 26 de diciembre de 2026 con licencia Apache-2.0, y no en el modelo base original de IBM, aunque se referencian ambos cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen transformer exportado a Core ML (parte del modelo base granite-docling-v2-500m, image-text-to-text); decodificador de texto MLX separado |
| Parametros totales | 500M (modelo base); el paquete Core ML contiene solo el codificador de imagen (314 MB, FP16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder en FP16 (Core ML); decodificador de texto en build de 4 bits de Xylolabs (MLX), con otras builds MLX seleccionables |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / Core ML package, 314 MB) para el encoder; MLX para el decodificador de texto |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-docling-v2-500m es un modelo de 500 millones de parámetros de la familia Granite de IBM, orientado a parsing de documentos mediante pipeline image-text-to-text y con el formato DocLang como formato de salida. La model card de esta conversión menciona un "density router" que decide cuántos tokens visuales procesar según la densidad de la página: en páginas densas multiplica por cuatro el número de tokens de imagen. El paquete Core ML expone como entradas el tensor `pixels` (1x3x512x512, FP16, un tile normalizado), y como salidas `coarse` (4x64x1024 tokens de imagen más las tres características DeepStack), `fine` (4x256x1024 para páginas densas) y `pooled` (1x768, entrada del router de densidad promediada sobre tiles). Este patrón de DeepStack indica que las características visuales de múltiples capas del codificador se inyectan en el decodificador.

Xylolabs no describe el proceso de entrenamiento del modelo base, por lo que no hay datos disponibles sobre el número de tokens de preentrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La información técnica publicada por Xylolabs se centra en la fidelidad de la conversión: una precisión de coseno medio de 0,9997 frente a PyTorch FP32 sobre 20 tiles de página, y variaciones de puntuación de texto (uno menos distancia de edición) de +0,002 (IC95 % [-0,005, +0,013]) en 40 páginas normales y +0,010 (IC95 % [-0,006, +0,031]) en 44 páginas densas frente al encoder MLX. No consta información de entrenamiento adicional en la documentación disponible.

## Capacidades

- Parsing de documentos (document parsing) en pipeline image-text-to-text: convierte imágenes de páginas en salida estructurada, presumiblemente en formato DocLang según las etiquetas de la model card.
- Comprensión de imágenes de página con tokens visuales adaptativos: el router de densidad escala a cuatro veces el número de tokens en páginas densas.
- Extracción de características visuales multiescala (DeepStack) para inyección en el decodificador.
- Inferencia local en Apple silicon sobre macOS 15 o posterior, con el encoder en Neural Engine y el decodificador en MLX (GPU).
- Capacidades de generación de texto, razonamiento, código, matemáticas, tool calling o agentes: no documentadas para esta conversión ni para el base en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Digitalización de documentos en local sobre Macs de consumo: el paquete de 314 MB ejecuta el encoder en el Neural Engine y el decodificador en MLX, permitiendo procesar páginas de PDF o escaneos sin depender de la nube; es adecuado por su bajo consumo (63 J por página en páginas normales sobre Mac mini M4).
- Procesamiento por lotes con restricción energética: el ahorro medido (de 82-85 J a 63 J en páginas normales y de 217-219 J a 198-199 J en densas, con tiempos por página de 4,83 s y 13,45 s respectivamente en M4 de 32 GB) lo hace idóneo para flujos de trabajo continuos en equipos portátiles o de escritorio alimentados por batería.
- Extracción de contenido estructurado en pipelines de datos: al recibir una página como imagen y producir tokens estructurados, se integra en procesos de ingesta de facturas, formularios o informes, usando el router de densidad para tratar páginas con muchas tablas o columnas.
- Aplicaciones de escritorio para macOS 15+: el formato Core ML permite distribuir el encoder dentro de aplicaciones nativas Apple, cargándolo con coremltools y combinándolo con mlx-vlm para el decodificador, como ilustra el `run.py` de ejemplo.
- Evaluación e investigación reproducible: el paquete reproduce con alta fidelidad la salida en precisión numérica del original (coseno 0,9997), útil para experimentos de visión-lenguaje en hardware Apple sin GPU dedicada.
- Prototipado de asistentes de documentos privados: al ejecutarse íntegramente en el dispositivo, se pueden procesar documentos sensibles (historiales médicos, contratos) sin salida de datos a servicios externos.
- Comparación de precisión MLX frente a Core ML en investigación: sus métricas de energía, latencia y cambio en la puntuación de texto permiten estudiar trade-offs entre Neural Engine y GPU en tareas de parsing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre el modelo base ni sobre la conversión. La model card de Xylolabs sí reporta métricas de rendimiento y fidelidad de la conversión (no son benchmarks de calidad de tareas, pero son los únicos datos verificables):

| Medicion | MLX encoder | Paquete Core ML |
|---|---:|---:|
| Tiempo por pagina (40 paginas normales, M4) | 5,08 s | 4,83 s |
| Energia por pagina (40 paginas normales) | 82-85 J | 63 J |
| Tiempo por pagina (44 paginas densas, 4x tokens) | 13,73 s | 13,45 s |
| Energia por pagina (44 paginas densas) | 217-219 J | 198-199 J |

| Metrica de fidelidad | Valor |
|---|---:|
| Coseno medio frente a PyTorch FP32 (20 tiles) | 0,9997 |
| Cambio en puntuacion de texto, 40 paginas | +0,002 [-0,005, +0,013] |
| Cambio en puntuacion de texto, 44 paginas densas | +0,010 [-0,006, +0,031] |
| Latencia por tile 512x512 | 55 ms (Neural Engine) / 72 ms (MLX) |

## Requisitos de hardware

- Hardware objetivo: Apple silicon con macOS 15 o posterior (el benchmark reportado usa Mac mini con Apple M4, 32 GB, macOS 27.3).
- VRAM: no aplica como VRAM Toyota; el paquete Core ML (314 MB en FP16) se ejecuta en el Neural Engine y el decodificador de 4 bits en MLX sobre la memoria unificada del chip. El tamaño total del repo es de 0,3 GB.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 o superiores con Neural Engine y GPU compatible con MLX; no aplica para GPUs discretas NVIDIA.
- ¿Cabe en GPU de consumo? No aplica a GPUs NVIDIA; el destino son Macs de consumo con memoria unificada, donde cabe holgadamente (314 MB de encoder más el decodificador de 500M en 4 bits).
- Opciones de despliegue: Core ML (coremltools) para el encoder, mlx-vlm para el decodificador en Apple silicon. Se puede elegir otra build MLX de texto con `--text`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput estimados: 4,83 s por página normal y 13,45 s por página densa en un Mac mini M4 de 32 GB, con 40 y 44 páginas respectivamente; 55 ms por tile 512x512 en Neural Engine.
- La primera carga compila el paquete para el Neural Engine y tarda unos segundos.

## Comparativa con modelos similares

No consta una comparativa en la información disponible entre este paquete y otros paquetes Core ML de parsing de documentos, ni datos de calidad del modelo base frente a alternativas. La única comparación documentada es frente al propio encoder en MLX (mismas 40 y 44 páginas de OmniDocBench), con menor consumo y ligeramente menor tiempo por página.

| Modelo / variante | Parametros | Encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-docling-v2-500m-vision-CoreML (este) | 500M (base); encoder 314 MB FP16 | Core ML / Neural Engine | Apache-2.0 | Hugging Face, Xylolabs Model Zoo |
| granite-docling-v2-500m (IBM) | 500M | PyTorch | Apache-2.0 | Hugging Face (ibm-granite) |
| granito-docling-v2-500m-MLX-4bit (Xylolabs) | 500M | MLX (GPU) | Apache-2.0 (presumible) | Hugging Face |
| Otras variantes comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información publicada no documenta sesgos conocidos del modelo base ni de la conversión; deben evaluarse con datos propios.
- Riesgo de alucinación: no hay evidencia proporcionada de su magnitud en la tarea de parsing; el texto generado puede diferir del contenido real de la página, por lo que conviene validar en producción, especialmente en tablas complejas y páginas densas, donde la puntuación de texto puede variar (hasta +0,010 en el intervalo superior).
- Restricciones de plataforma: requiere Apple silicon y macOS 15 o posterior; no está pensado para GPUs NVIDIA ni para servidores Linux. La etiqueta mlx-vlm y el uso del Neural Engine limitan su portabilidad.
- La conversión cubre solo el encoder de visión; el decodificador debe descargarse por separado (build MLX de 4 bits de Xylolabs u otra), lo que añade dependencias y pasos de despliegue.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE mencionado en la model card para atribuciones adicionales.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- El modelo base de 500M es de tamaño reducido; se recomienda medir calidad en el dominio objetivo antes de reemplazar pipelines de parsing más grandes.
- Las mediciones de energía y latencia provienen de 2 a 4 ejecuciones por fila sobre un único equipo; no hay garantía de reproducibilidad en otros chips o condiciones de carga.
- El repo tiene muy pocas descargas (12) y ningún "like" en el momento de la consulta; se trata de una publicación reciente sin validación externa extendida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-vision-CoreML
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Build MLX 4-bit de texto: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-500m-vision-coreml/
- Repositorio de utilidades (logo y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo NOTICE: ver NOTICE en el propio repo de Hugging Face
