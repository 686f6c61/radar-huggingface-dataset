# VisualInference/Soma-1X-lite-MLX-8bit

## Resumen

Soma-1X-lite-MLX-8bit es una compilación cuantizada a 8 bits del modelo visión-lenguaje Soma-1X-lite de Amini (VisualInference es el publicador de la build), un modelo de 2.213.241.664 parámetros (aproximadamente 2B) especializado en el análisis de documentos. Convierte la imagen de una página en bloques de maquetación en orden de lectura, con etiquetas, cajas delimitadoras, tablas en HTML y ecuaciones en LaTeX. Es un ajuste fino de Qwen3.5-2B bajo licencia Apache 2.0.

La relevancia de esta build concreta es su formato: está empaquetada para Apple Silicon en mlx-vlm, con el modelo de lenguaje cuantizado a 8 bits afines por grupos de 64 y la torre de visión mantenida en bf16 para preservar la lectura de texto pequeño. Ocupa 2,48 GiB de pesos y está pensada para cualquier Mac con 8 GB de memoria o más, lo que la hace ejecutable en hardware de consumo.

El modelo está orientado exclusivamente al parseo de documentos, con soporte declarado para trece idiomas, incluidos varios africanos (suajili, yoruba, hausa, wolof, lingala, xhosa, afrikáans, kinyarwanda, chichewa y sotho). No es un modelo de chat general: ante peticiones de código o conversación libre, declina y solicita una página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (transformer multimodal); pesos en formato MLX |
| Parametros totales | 2.213.241.664 (aproximadamente 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afines, grupos de 64 (modelo de lenguaje); torre de visión en bf16 |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-vlm); 2,48 GiB |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo base es Soma-1X-lite de Amini, un ajuste fino de Qwen3.5-2B con torre de visión, diseñado para el parseo de documentos. La build aquí descrita no reentrena el modelo: aplica cuantización afín de 8 bits con grupos de 64 sobre el modelo de lenguaje y conserva la torre de visión en bf16, tal como en el original, porque la lectura de texto pequeño depende de ella. El chat template, el tokenizer y los ficheros de prompt son los originales, byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card del original no detalla estos aspectos en los extractos disponibles. La build cuantizada se validó comparando su salida codiciosa con la del original en bf16 sobre nueve páginas A4 sintéticas (prosa en inglés, francés, suajili, afrikáans y yoruba, una factura, resultados de laboratorio, tablas y cinco tipografías), con una pérdida media de +0,0002 ± 0,0008 nats por token frente a bf16 y texto idéntico carácter a carácter.

## Capacidades

- Parseo de documentos: convierte una imagen de página en bloques de maquetación en orden de lectura, con etiquetas y cajas delimitadoras sobre una rejilla de 0-1000.
- OCR y reconocimiento de texto impreso y manuscrito.
- Análisis de maquetación: identificación de encabezados, títulos, prosa, tablas y numeración de página.
- Reconocimiento de tablas con salida en HTML.
- Reconocimiento de ecuaciones con salida en LaTeX.
- Descripción de imágenes: lee y describe correctamente una imagen con texto y formas geométricas.
- Capacidades multilingües en trece idiomas, con atención especial a lenguas africanas (yoruba con marcas tonales y puntos inferiores, hausa, suajili, afrikáans, entre otras).
- Soporte de modo thinking mediante la etiqueta enable_thinking del chat template, aunque la recomendación del autor es dejarlo desactivado, como hace el original.
- No soporta tool calling ni function calling según la información disponible.
- No está orientado a agentes ni a razonamiento multi-paso general: declina peticiones de código o chat y solicita una página.

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte facturas, formularios y resultados de laboratorio en bloques estructurados con etiquetas y coordenadas, lo que permite reconstruir el flujo de lectura y alimentar sistemas de gestión documental.
- Extracción de tablas a HTML: en informes financieros o científicos, reconoce tablas y las devuelve en HTML, listas para su integración en pipelines de datos o visores web.
- Conversión de ecuaciones a LaTeX: en artículos académicos o apuntes técnicos, traduce fórmulas manuscritas o impresas a LaTeX para su uso en editores científicos.
- Procesamiento de documentos multilingües africanos: con soporte para yoruba, hausa, suajili, wolof, lingala, xhosa y otros, resulta adecuado para digitalizar corpus en lenguas con poca representación en herramientas OCR convencionales.
- Digitalización de manuscritos: el reconocimiento de escritura manual permite transcribir notas y documentos históricos en las lenguas soportadas.
- Procesamiento local en Mac: al ocupar 2,48 GiB de pesos y requerir unos 3,82 GiB de memoria pico por página A4, puede ejecutarse en un MacBook con 8 GB o más para tareas de OCR y maquetación sin conexión, lo que es útil en entornos con requisitos de privacidad.
- Análisis de maquetación para sistemas de recuperación documental: los bloques con etiquetas y cajas permiten segmentar páginas antes de indexar su contenido en motores de búsqueda o sistemas RAG.

## Benchmarks y rendimiento

La model card proporciona mediciones comparativas entre las builds cuantizadas y el original en bf16, realizadas en un MacBook Pro M5 Max de 36 GB con mlx 0.32.5 y decodificación codiciosa sobre una página A4 sintética de 1240 x 1754 (3.297 tokens de prompt, unos 320 tokens de salida):

| Build | Pesos (GiB) | Bits por peso (LM) | Decodificacion (tok/s) | Prompt (tok/s) | Memoria pico, una pagina A4 (GiB) | Perdida vs bf16 (nats/token) | Texto vs bf16 |
|---|---|---|---|---|---|---|---|
| Original bf16 | 4,12 | 16 | 99 | 3.366 | 5,24 | referencia (0,0364) | referencia |
| 4bit | 1,60 | 4,5 | 249 | 4.822 | 3,04 | +0,021 ± 0,008 | 0,34 % de caracteres difieren |
| 6bit | 2,04 | 6,5 | 197 | 5.099 | 3,39 | +0,0009 ± 0,0014 | identico |
| 8bit (esta build) | 2,48 | 8,5 | 161 | 5.124 | 3,82 | +0,0002 ± 0,0008 | identico |

No se han publicado resultados de benchmarks estándar (olmOCR-Bench, OmniParse-Bench, CER en lenguas africanas) para estas builds en la información disponible; el autor indica que están pendientes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,82 GiB de memoria pico para procesar una página A4, según medición en M5 Max.
- Hardware recomendado: cualquier Mac con Apple Silicon y 8 GB de memoria o más, según el autor. La medición se realizó en un MacBook Pro M5 Max de 36 GB; la guía de 8 GB se deriva del pico medido y no se probó en un Mac de 8 GB.
- No está pensado para GPU NVIDIA ni para despliegue en CUDA: el formato es MLX y la librería es mlx-vlm.
- Opciones de despliegue: mlx-vlm (CLI y API de Python), con descarga de pesos vía huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Rendimiento medido: 161 tok/s en decodificación y 5.124 tok/s en procesamiento de prompt en M5 Max, con decodificación codiciosa.
- No hay drafter de decodificación especulativa: el original no incluye pesos de predicción multi-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soma-1X-lite-MLX-8bit (esta build) | 2,2B | no disponible | Parseo de documentos, 13 idiomas | Apache 2.0 | MLX para Apple Silicon |
| Soma-1X-lite original (bf16) | 2,2B | no disponible | Parseo de documentos | Apache 2.0 | MLX y Transformers |
| Soma-1X-lite-MLX-4bit | 2,2B | no disponible | Parseo de documentos | Apache 2.0 | MLX, 1,60 GiB |
| Soma-1X-lite-MLX-6bit | 2,2B | no disponible | Parseo de documentos | Apache 2.0 | MLX, 2,04 GiB |

Las alternativas directamente comparables en la información disponible son las otras builds del mismo modelo base. No se dispone de datos sobre modelos competidores de otros autores en el material proporcionado.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para documentos: ante peticiones de código o conversación general, declina y solicita una página. No es adecuado como asistente conversacional.
- Sin los ficheros system_prompt.txt y user_prompt.txt, el modelo aún transcribe, pero el formato de bloques no está garantizado.
- El modo thinking debe dejarse desactivado, como en el original.
- La longitud de prompt y la memoria crecen con el número de píxeles de la página; los benchmarks del original usan 1.792 píxeles de lado mayor (olmOCR-Bench: 400 DPI, límite de 5 MP).
- En una página de prueba, todas las builds, incluida bf16, omiten las letras hausa ɓ y ƙ en esa tipografía concreta (ɗ sí se conserva); es un comportamiento del modelo, no de la cuantización.
- La guía de 8 GB de memoria no se validó en un Mac de 8 GB; solo se midió en un M5 Max de 36 GB.
- No hay drafter para decodificación especulativa, lo que limita la velocidad de generación.
- Los benchmarks estándar (olmOCR-Bench, OmniParse-Bench, CER en lenguas africanas) no se han medido aún en estas builds.
- Riesgo de alucinación y sesgos: no se proporciona información específica en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y del original AminiTech/Soma-1X-lite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-8bit
- Modelo base original: https://huggingface.co/AminiTech/Soma-1X-lite
- Build de 4 bits: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-4bit
- Build de 6 bits: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-6bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
