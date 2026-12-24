# OpenGlyph/OpenGlyph-Omni

## Resumen
OpenGlyph-Omni es un modelo multimodal de reconocimiento y análisis de documentos históricos chinos publicado por OpenGlyph en diciembre de 2026, derivado por fine-tuning de OpenGlyph-OCR-0 y construido sobre la cadena Xiaomi-OCR-0 / Qwen3.5-0.8B. Está orientado a OCR de páginas completas de libros antiguos, artículos de paleografía y páginas con ilustraciones de escritura antigua, integrando en un único pipeline cuatro capacidades: lectura directa de página completa con composición de IDS (secuencias de descripción ideográfica), localización por carácter con cajas coordenadas, detección de glifos de escritura antigua entre distintos estilos y eliminación de ruido a resolución original.

El modelo combina un lector principal basado en la arquitectura de Qwen3.5-0.8B con dos cabezas ligeras de módulos separados: Module 1v2 (0,79M parámetros) para la detección de cajas de carácter y Module 2v3 (1,69M parámetros) para la detección de glifos antiguos. La diferencia significativa respecto a variantes anteriores es que OpenGlyph-Omni procesa páginas completas sin segmentación previa en líneas y mantiene proporciones de caja aspect ratio ~1,01× en páginas verticales o tiras horizontales estrechas, además de ofrecer tres modos de inferencia (`fast`, `thorough`, `balanced`) que equilibran velocidad y exhaustividad en la reconstrucción de caracteres raros.

El modelo es relevante ahora por su licencia `openglyph-nc-1.0` aplicada el 17 de diciembre de 2026, que restringe el uso a investigación académica no comercial y aprendizaje personal. La implementación es PyTorch pura con soporte CUDA, Apple MPS y CPU, y el repositorio incluye todos los pesos, código y documentación en formato abierto de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text, basada en Qwen3.5-0.8B con cabezas ligeras Module 1v2 y Module 2v3 para detección |
| Parametros totales | No disponible (peso del repo: 2,9 GB; las cabezas de detección suman 2,48M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 por defecto en la carga, con opción bfloat16 para CUDA; no se declaran formatos GGUF o cuantizaciones publicadas) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | `openglyph-nc-1.0` (solo investigación académica no comercial y estudio personal, requiere autorización comercial escrita; pie de `base/` en Apache-2.0) |
| Formato de pesos | PyTorch / safetensors (implementación nativa, sin MLX) |

## Arquitectura y entrenamiento
OpenGlyph-Omni se construye sobre un modelo multimodal de texto-imagen de base, OpenGlyph-OCR-0, alineado con Xiaomi-OCR-0 y la arquitectura Qwen3.5-0.8B. El pipeline ejecuta tres módulos encadenados: un codificador visual congelado que procesa la página completa cada vez que se solicita; Module 1v2 (0,79M parámetros) para la detección de cajas de carácter a escala invariante; y Module 2v3 (1,69M parámetros) para la detección de glifos antiguos sin clasificación de clase, montado tras la salida de visión congelada y denoising. El generador principal produce la transcripción con marcas Unicode, glifos GlyphWiki (`<gw:nombre>`) o secuencias `<ids>...` para caracteres sin codepoint.

Los modos de inferencia corresponden a variantes de búsqueda de decodificación identificadas experimentalmente (E25, E17 y E24), definidas en `reading_modes.json`. El modo `fast` (E25) usa búsqueda greedy (beam=1) y alcanza 1,32 s/línea en `pro-test`, con 7/691 errores en `page-user`, 88/2772 en `tao-4` y 83/1618 en `Real-6` (obteniendo una ganancia neta de -2 errores en libros antiguos reales frente a la referencia sin procesar). El modo `thorough` (E17) emplea beam=3 y reduce el CER en `pro-test` a 12,92% (frente a 13,66% de `fast`), a costa de más caracteres erróneos en la página `tao-4` (115/2772) y en `Real-6` (87/1618, +2 errores). El modo `balanced` (E24) eleva a beam=3 solo cuando la probabilidad logarítmica media greedy es inferior a -0,12.

La ligera ventaja de detección de glifos antiguos: Module 2v3 con solo 1,69M parámetros supera al modelo especializado [`cszhangai/ancient-chinese-character-detection`](https://huggingface.co/cszhangai/ancient-chinese-character-detection) de 21,8M parámetros (YOLO26m) en 7 de 10 métricas públicas sobre 9 dominios de prueba. El tratamiento de denoising trabaja a resolución original mediante mosaicos, unificando fondos oscuros (como estelas negras con texto blanco) a fondo blanco con texto negro; en 592 imágenes de prueba el error de inversión cromática fue de 1,0% en bambú/seda y 0% en libros antiguos.

Los datos exactos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- **Transcripción de página completa**: lectura directa de páginas escaneadas de libros antiguos, artículos de paleografía y páginas con texto e ilustraciones mezclados, incluyendo disposición horizontal, vertical y mixta.
- **Composición de IDS**: generación de cadenas `<ids>...</ids>` para caracteres de creación propia o no codificados, con recorte de zona local de 208 px de alta resolución; composición iterativa por componentes con "gating de fusión" para convertir a carácter codificado cuando sea seguro.
- **Detección de cajas de carácter**: salida de coordenadas en la imagen original para cada carácter lógico mediante alignación Viterbi global adaptativa a la orientación; mantiene un aspect ratio de ~1,01× en páginas verticales o en tiras horizontales de 905×96 px.
- **Detección de glifos antiguos sin clase**: detección de caracteres en huesos oraculares (copias y frotados), bronce, tablillas de bambú y seda, sello menor, libros en bloques de madera y páginas mixtas.
- **Denoising a resolución original**: limpieza de texturas de papel, ruido y ruido de fondo en frotados, preservando la continuidad de trazos.
- **Detección multi-capa**: un solo pase de visión puede combinar transcripción, detección de glifos y denoising.
- **Procesamiento multiformato**: CUDA, Apple MPS y CPU con implementación PyTorch nativa (sin dependencias MLX).
- **Modos configurables de exhaustividad**: `fast` (por defecto), `thorough` y `balanced`.
- **Limitaciones conocidas de capacidad**: no produce transcripción paleográfica de los glifos antiguos originales (solo los detecta y omite las imágenes en páginas mixtas).

## Casos de uso
- **Digitalización de libros antiguos completos**: el modelo es capaz de leer páginas completas sin segmentación en líneas y devolver transcripción con cajas de carácter; es adecuado para bibliotecas y archivos que necesiten convertir volúmenes completos a formato texto con estructura preservada, usando el modo `fast` para volumen y `thorough` para páginas densas en caracteres raros.
- **Estudio de caracteres raros o inventados**: en investigaciones de paleografía donde aparezcan glifos sin codepoint Unicode o fuera de GlyphWiki, la composición `<ids>...</ids>` y el "gating de fusión" permiten capturar y describir el carácter mediante sus componentes, reduciendo el error en la representación de glifos no estándar.
- **Edición crítica de artículos paleográficos**: el modo `thorough` permite priorizar la exhaustividad en artículos con composiciones complejas (auditoría de miles de entradas) mientras que sus `line_num` y cajas reducen el esfuerzo manual de revisión; la salida JSON estructurada aporta trazabilidad.
- **Análisis de colecciones mixtas con inscripciones antiguas**: en páginas con fotografías de inscripciones bronce, tablillas de bambú o frotados además de texto moderno, el modelo detecta todos los glifos antiguos presentes y transcribe solo el texto explicativo adyacente sin confundir ambos.
- **Detección previa a OCR comercial**: usar el modo `detect` de Module 2v3 (sin decodificación de lenguaje) como preprocesado para pipelines existentes que requieran localizar caracteres en manuscritos antiguos antes de recortarlos o procesarlos con otro OCR.
- **Limpieza de frotados y estelas**: para corpus de inscripciones sobre piedra con fondo oscuro y texto blanco, el modelo convierte a fondo blanco con texto negro y produce una imagen denoised a resolución original que puede alimentar modelos de OCR posteriores.
- **Investigación de codificación de glifos**: el subconjunto `canon.json` con 191.660 entradas de IDS puede usarse para validar o enriquecer bases de datos de variantes de caracteres utilizadas en proyectos de filología computacional.

## Benchmarks y rendimiento
Los datos proporcionados no incluyen tablas públicas de benchmarks (MMLU, HumanEval, GSM8K) para el modelo en sí. Se dispone de resultados de métricas específicas de OCR y detección en las configuraciones experimentales de los modos de inferencia:

| Modo | `pro-test` CER / IDS / tiempo | `page-user` error | `tao-4` (páginas escaneadas) | `Real-6` (libros reales) |
|---|---:|---:|---:|---:|
| `fast` (E25) | 13,66% · 169/300 · 1,32 s/línea | 7/691 (1,01%) | 88/2.772 (3,17%) | 83/1.618 (-2 errores netos, tasa de error 0,06%) |
| `thorough` (E17) | 12,92% · 178/300 · 3,61 s/línea | 7/691 (1,01%) | 115/2.772 (4,15%) | 87/1.618 (+2 errores) |
| `balanced` (E24) | 13,14% · 173/300 · 3,20 s/línea | 7/691 (1,01%) | 89/2.772 (3,21%) | 87/1.618 (+2 errores) |

La comparación con OpenGlyph-OCR-IDS (versión segmentada en líneas) muestra una ventaja de este modelo en páginas con abundantes IDS anidadas: 59,3% de aciertos en IDs sintéticos frente a 42,0% del modelo segmentado, y una velocidad 4,7×-12,8× mayor en el modo `fast`. En cambio, en líneas de artículos académicos modernos ya segmentadas, OpenGlyph-OCR-IDS logra 0,70% de CER frente a 3,40%-4,68% de la versión de página completa.

## Requisitos de hardware
- **VRAM de inferencia**: el repositorio ocupa 2,9 GB en disco; cargando en float32 (valor por defecto) el modelo necesita espacio correspondiente en memoria, aunque no se publica cifra exacta de consumo pico. En CUDA se recomienda `dtype="bfloat16"` para reducir memoria.
- **GPU recomendadas**: no se publican GPU concretas recomendadas. El soporte abarca CUDA, Apple MPS y CPU; una GPU de consumo con suficiencia de VRAM para un modelo base de ~0,8B más las cabezas de visión de 2,48M podría ejecutarlo, pero el requisito exacto no está documentado.
- **CPU y Apple Silicon**: el modelo funciona en CPU y Apple MPS por implementación nativa en PyTorch, sin dependencias MLX.
- **Despliegue**: la implementación es `python -m openglyph_omni` o el paquete Python `openglyph_omni` con funciones `load`, `read_page`, `detect_characters`, `denoise_page` y `atoms`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia**: según los benchmarks internos, `fast` promedia 1,32 s/línea en `pro-test`, `balanced` 3,20 s/línea y `thorough` 3,61 s/línea (datos medidos en la configuración experimental del autor, sin especificar el hardware).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Librería / formato | Licencia | Funcionalidad clave |
|---|---|---|---|---:|---|
| **OpenGlyph-Omni** | No disponible (repo 2,9 GB) | No disponible | PyTorch/Transformers, safetensors | `openglyph-nc-1.0` | Transcriptor de página completa con detección de glifos antiguos y denoising |
| **OpenGlyph-OCR-IDS** | No disponible | No disponible | PyTorch, MLX | No disponible | Especializado en líneas segmentadas; mejor CER en artículos modernos (0,70%) |
| **cszhangai/ancient-chinese-character-detection** | 21,8M (YOLO26m) | No aplica | Detección de objetos | No disponible | Detección especializada de glifos antiguos; 10 métricas públicas |

La comparación con OpenGlyph-OCR-IDS del mismo autor es la más relevante: este modelo de página completa mejora la composición de IDS (59,3% frente a 42,0%) y la velocidad (4,7×-12,8×), pero pierde precisión en línea segmentadas. Frente al detector especializado YOLO26m de 21,8M parámetros, el módulo de 1,69M de OpenGlyph-Omni supera en 7 de 10 métricas sobre 9 dominios. Para modelos comparables de otros autores no se dipone de datos.

## Limitaciones y advertencias
- **Licencia comercial**: la licencia `openglyph-nc-1.0` prohíbe expresamente el uso en productos comerciales, API/SaaS de pago, producción interna empresarial y destilación de modelos comerciales sin autorización escrita de Open Glyph. El pie `base/` (Xiaomi-OCR-0) permanece en Apache-2.0, pero el modelo ajustado está bajo la licencia restrictiva.
- **Idioma**: solo se declara chino (`zh`) como idioma soportado; el comportamiento en textos en otros idiomas no está documentado.
- **No entrega transcripción paleográfica**: el modelo detecta glifos de la escritura china antigua en varias formas (hueso, bronce, bambú, sello menor), pero no traduce glifos originales a caracteres modernos ni ofrece transcripción normalizada para ellos; en páginas mixtas omite las ilustraciones y solo lee el texto explicativo.
- **Precisión de OCR en páginas densas**: el CER en `pro-test` es 12,92%-13,66%, considerablemente superior al 0,70% de OpenGlyph-OCR-IDS en líneas segmentadas; si el objetivo es alta precisión en textos modernos ya segmentados, este modelo no es la opción óptima.
- **Denoising**: aunque el error de inversión cromática en bambú/seda es 1,0%, hay un riesgo residual en hojas con fondos progresivos o no uniformes.
- **Alucinación**: no se documentan estudios específicos de alucinación para este modelo; en modelos generativos el riesgo de "inventar" caracteres no presentes en la imagen es intrínseco al decodificador autorregresivo.
- **Sesgos**: no se informa de análisis de sesgos lingüísticos o de dominios específicos; la cobertura de forma de glifos antiguos depende de los datasets de entrenamiento declarados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-Omni
- Repositorio base OpenGlyph-OCR-0: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- Variante segmentada: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-IDS
- Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Detector especializado de caracteres antiguos: https://huggingface.co/cszhangai/ancient-chinese-character-detection
- Sitio de Open Glyph: https://openglyph.cn
- Perfil de autor en Hugging Face: https://huggingface.co/OpenGlyph
- Commit previo con licencia Apache-2.0 (consolidado): https://huggingface.co/OpenGlyph/OpenGlyph-Omni/tree/9b8e067f0e7185a5f6eeba51321f5e94b72f98bc
