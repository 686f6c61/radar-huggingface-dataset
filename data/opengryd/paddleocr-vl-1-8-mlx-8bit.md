# OpenGryd/PaddleOCR-VL-1.8-MLX-8bit

## Resumen

PaddleOCR-VL-1.8-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo PaddlePaddle/PaddleOCR-VL-1.8, un modelo de visión-lenguaje de 0,9 mil millones de parámetros especializado en el análisis de documentos. Lo publica el usuario OpenGryd y está pensado para ejecutarse localmente en Apple Silicon mediante la librería mlx-vlm, lo que permite hacer OCR y extracción de estructura de documentos sin que los datos salgan del equipo.

El modelo base, desarrollado por PaddlePaddle y basado en la familia ERNIE-4.5, resuelve tareas de OCR de página completa, análisis de maquetación, reconocimiento de tablas, fórmulas en LaTeX, gráficos, sellos y detección de texto. Su tamaño compacto (905.601.648 parámetros reales) y una ventana de contexto de hasta 131.072 tokens lo hacen viable en hardware de consumo, algo poco habitual en modelos de visión-lenguaje para documentos.

Esta versión concreta aplica cuantización afín de 8 bits solo al modelo de lenguaje (el codificador visual permanece en bf16), ocupa aproximadamente 1,09 GB en disco y mantiene el presupuesto de resolución del modelo original (max_pixels = 1.003.520). Es relevante ahora porque ofrece un pipeline de OCR privado y local con calidad de modelo grande en un formato listo para Macs con chip M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCRVLForConditionalGeneration (tipo `paddleocr_vl`, transformer vision-lenguaje, base ERNIE-4.5) |
| Parametros totales | 905.601.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens |
| Tipos de cuantizacion | 8 bits afín (grupo 64) en el modelo de lenguaje; torre visual en bf16 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere `trust_remote_code=True` |
| Codificador visual | parches de 14 px, 784 px por token fusionado |
| Presupuesto de resolucion | max_pixels = 1.003.520; min_pixels = 112.896 |
| Tamano en disco | ~1,09 GB |
| Libreria | mlx (mlx-vlm 0.8.3) |

## Arquitectura y entrenamiento

El modelo es un transformer vision-lenguaje con codificador visual basado en parches de 14 píxeles y fusión de 2, de modo que cada token visual cubre 784 píxeles (28 px por token en la rejilla). Sobre esa representación opera un modelo de lenguaje derivado de ERNIE-4.5 con 0,9 mil millones de parámetros. El tipo de modelo es personalizado (`paddleocr_vl`) y exige cargar código remoto. La cuantización de esta réplica afecta únicamente al modelo de lenguaje, con precisión afín de 8 bits y tamaño de grupo 64; el codificador visual se mantiene en bf16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO. La model card tampoco documenta innovaciones de decodificación especulativa ni mecanismos de atención lineal. El aspecto técnico más destacable documentado es el comportamiento del presupuesto de resolución: por encima de 1.003.520 píxeles el modelo cambia intermitentemente del formato OCR al formato de detección (spotting), intercalando tokens de localización tras las líneas de texto, y en algunas páginas no emite token de parada. Este fallo se reproduce tanto en la conversión bf16 como en la implementación oficial de `transformers`, por lo que es propio del modelo y no de la cuantización, y no es monótono respecto a la resolución.

## Capacidades

- OCR de página completa en formato Markdown y JSON.
- Análisis de maquetación (layout) de documentos.
- Reconocimiento de tablas con su estructura.
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Reconocimiento de gráficos y de sellos.
- Detección de texto (text spotting) con localización mediante tokens de posición.
- Procesamiento de imágenes con presupuesto de resolución controlable por petición.
- Ejecución local en Apple Silicon sin envío de datos a servicios externos.
- Soporte multilingüe limitado a inglés, chino y otros idiomas según la etiqueta multilingüe.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae texto y estructura en Markdown o JSON de recibos y formularios escaneados, adecuado por su reconocimiento de tablas y su ventana de contexto amplia para documentos de varias páginas.
- Extracción de tablas de informes financieros: convierte tablas complejas en estructura legible por máquina, útil en pipelines contables que necesitan datos tabulares a partir de PDFs.
- Procesamiento de documentación técnica con fórmulas: reconoce fórmulas en LaTeX en artículos y hojas de datos, lo que permite reutilizar contenido científico en sistemas de publicación o búsqueda.
- OCR confidencial en el puesto de trabajo: al ejecutarse íntegramente en un Mac con chip M mediante mlx-vlm, permite procesar documentos sensibles (contratos, expedientes) sin salida de datos a la nube.
- Análisis de maquetación para reconstrucción de documentos: identifica bloques, sellos y gráficos para reconstruir el orden de lectura de páginas complejas como periódicos o diapositivas.
- Servicio local de OCR: se puede desplegar con `mlx_vlm.server` o la API de Python para ofrecer un endpoint de OCR a otras aplicaciones internas del mismo equipo.
- Detección de texto en imágenes: el modo spotting localiza y reconoce líneas de texto, útil para anotación o indexación de imágenes de archivo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Sí incluye una medición propia sobre 20 páginas sintéticas renderizadas a unos 200 DPI, con decodificación greedy y penalización de repetición 1,1, que evalúa el comportamiento según el presupuesto de resolución:

| Etapa | max_pixels | Tokens de prompt por pagina (media) | Paginas probadas | Paginas en formato spotting | Paginas sin token de parada |
|---|---|---|---|---|---|
| 3×3 (esta replica) | 1.003.520 | 1.256 | 20 | 0 | 0 |
| 4×4 | 1.806.336 | 2.225 | 20 | 1 | 0 |
| 5×5 | 2.822.400 | 3.431 | 20 | 5 | 0 |
| 6×6 | 4.064.256 | 4.632 | 12 | 2 | 1 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estándar de OCR comparables entre modelos.

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa ~1,09 GB en disco; en memoria unificada de Apple Silicon se requiere aproximadamente esa cifra más el estado de ejecución de mlx-vlm, holgadamente por debajo de 4 GB.
- GPU recomendadas: chips Apple M-series (M1 en adelante) con memoria unificada suficiente; el modelo está convertido específicamente para MLX y Apple Silicon.
- GPU de consumo: cabe en cualquier Mac con chip M; no está pensado para GPUs NVIDIA ni CUDA en este formato.
- Opciones de despliegue: mlx-vlm (API de Python con `load` y `generate`), `mlx_vlm.server` para servir como endpoint local. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere `trust_remote_code=True` por el tipo de modelo personalizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-MLX-8bit (esta replica) | 905,6 M | 131.072 | MLX safetensors 8 bits | Apache 2.0 | Optimizado para Apple Silicon |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | 0,9 B | 131.072 | safetensors bf16 | Apache 2.0 | Modelo original, sin cuantizar |
| OpenGryd/PaddleOCR-VL-1.6-MLX-8bit | no disponible | no disponible | MLX safetensors 8 bits | Apache 2.0 | Versión previa; usa un límite de resolución ampliado (4.064.256 px) que la 1.8 no tolera |
| mlx-community/PaddleOCR-VL-1.8-bf16 | 0,9 B | 131.072 | MLX safetensors bf16 | Apache 2.0 | Conversión bf16; muestra los mismos fallos de resolución que la 1.8 oficial |

## Limitaciones y advertencias

- El modelo cambia intermitentemente al formato spotting por encima de 1.003.520 píxeles, intercalando tokens de localización y, en algunas páginas, sin emitir token de parada; no se debe elevar el límite de resolución.
- El fallo de resolución no es monótono: una página puede leerse bien a 2.822.400 y fallar a 4.064.256, y distintos runtimes discrepan sobre qué página falla.
- Los prompts deben tener la forma exacta `OCR:`; sufijos de formato libre pueden desviar al modelo al modo spotting.
- Es necesario incluir la imagen mediante `apply_chat_template` o el servidor; un prompt sin marcador de imagen produce una respuesta vacía.
- Riesgo de alucinación y de errores de reconocimiento en texto de bajo contraste o tipografía muy pequeña; la model card recomienda enviar recortes de maquetación en lugar de aumentar la resolución.
- Idiomas documentados limitados a inglés, chino y multilingüe sin detalle; el rendimiento en otras lenguas no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo exige cargar código remoto (`trust_remote_code=True`), lo que implica revisar el código del repositorio antes de usarlo en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el uso en producción requiere validación propia.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenGryd/PaddleOCR-VL-1.8-MLX-8bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Réplica previa 1.6: https://huggingface.co/OpenGryd/PaddleOCR-VL-1.6-MLX-8bit
- Conversión bf16: https://huggingface.co/mlx-community/PaddleOCR-VL-1.8-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
