# OpenGlyph/OpenGlyph-OCR-0

## Resumen

OpenGlyph-OCR-0 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas individuales de texto académico chino impreso con alta densidad de caracteres raros, incluyendo caracteres de extensiones CJK y glifos sin punto de código Unicode. Lo desarrolla OpenGlyph como un ajuste fino (LoRA más una cola de visión reentrenada y 159.052 tokens de salida añadidos) sobre el modelo base xiaomi-research/Xiaomi-OCR-0, de aproximadamente 0,8B de parámetros.

El modelo resuelve un problema concreto de la paleografía y la filología china: la transcripción fiable de caracteres que los tokenizadores convencionales fragmentan o que ni siquiera existen en Unicode. Para estos últimos, el modelo emite la notación `<gw:NAME>`, donde NAME corresponde al nombre del glifo en GlyphWiki, lo que permite recuperar la forma exacta del carácter.

Es relevante ahora porque demuestra que un modelo de menos de 1.500 millones de parámetros puede superar a su base en una tarea de nicho muy exigente: reduce la tasa de error por carácter del 3,71% al 0,90% en 398 líneas de cuatro artículos no vistos durante el entrenamiento. Su licencia no comercial limita el uso en producción, lo que condiciona su adopción fuera del ámbito académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo image-text-to-text, derivado de Xiaomi-OCR-0 (familia Qwen3.5 según la model card) con LoRA, cola de visión reentrenada y 159.052 tokens de salida añadidos |
| Parametros totales | 1.453.366.425 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica carga en float32 para PyTorch y 16 bits para el base en MLX; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Chino (zh); el resto no disponible |
| Licencia | openglyph-nc-1.0 (no comercial, solo investigación académica y estudio personal); el subdirectorio `base/` sin modificar de Xiaomi-OCR-0 permanece bajo Apache-2.0 |
| Formato de pesos | safetensors (repo de 6,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Xiaomi-OCR-0, un modelo multimodal de aproximadamente 0,8B de parámetros para extracción de texto desde imágenes. Sobre esa base, OpenGlyph aplica un ajuste fino con LoRA, reentrena la cola de visión y amplía el vocabulario de salida con 159.052 tokens nuevos: todos los caracteres de las extensiones CJK y 78.060 glifos de GlyphWiki que carecen de punto de código Unicode. Los pesos modificados durante el entrenamiento se almacenan en 32 bits, mientras que el resto conserva los 16 bits originales del modelo base.

La innovación técnica principal es la representación de glifos sin código Unicode mediante la notación `<gw:NAME>`, resoluble directamente en GlyphWiki. Los nombres con prefijo `u2ff0-` siguen la nomenclatura IDS (por ejemplo, `u2ff0-u79c0-u6208` corresponde a ⿰秀戈), mientras que los prefijos `cdp-`, `cdpo-`, `cdpn-` y `ebag_` designan glifos de las series CDP y ebag de GlyphWiki. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, y tampoco menciona técnicas de RLHF o DPO. Se requiere `trust_remote_code=True` porque los tokens añadidos tienen un sesgo propio en la capa de salida que la implementación estándar de transformers no contempla.

## Capacidades

- Reconocimiento de líneas individuales de texto chino impreso en publicaciones académicas (cuerpo de texto y notas al pie).
- Transcripción de caracteres de las extensiones CJK y de caracteres raros que el tokenizador base fragmenta en dos o tres tokens.
- Emisión de glifos sin punto de código Unicode en formato `<gw:NAME>` con nombres resolubles en GlyphWiki.
- Extracción de texto estructurado mediante la función `read_line`, que devuelve el texto reconocido y permite descomponerlo en átomos de texto y glifo con `atoms`.
- Procesamiento de imágenes de línea de aproximadamente 100-130 píxeles de alto y hasta 2.800 píxeles de ancho.
- Ejecución en PyTorch (transformers 5.18.0) y en MLX sobre Apple Silicon.
- No soporta lectura de páginas completas: requiere un paso previo de segmentación en líneas.
- No está diseñado para materiales originales (hueso oracular, bronce, manuscritos en seda o bambú); solo lee caracteres impresos en publicaciones.
- No se ha probado con texto vertical ni manuscrito.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Digitalización de publicaciones de paleografía y filología china: el modelo transcribe líneas de artículos y monografías con caracteres de extensiones CJK que los OCR convencionales pierden, manteniendo la forma exacta mediante notación GlyphWiki para los glifos sin código.
- Construcción de corpus académicos con caracteres raros: investigadores pueden procesar lotes de líneas segmentadas y obtener texto con tokens `<gw:NAME>` que después se resuelven contra GlyphWiki para generar representaciones gráficas o índices de glifos.
- Indexación y búsqueda en bibliotecas especializadas: al preservar la identidad de caracteres raros, el texto resultante permite búsquedas exactas sobre términos que otros OCR colapsan en caracteres básicos.
- Revisión de ediciones críticas: el modelo puede asistir en la verificación de transcripciones de notas al pie y pasajes con caracteres poco frecuentes, donde la tasa de error por carácter del 0,90% en líneas no vistas es sustancialmente menor que la del modelo base.
- Investigación lingüística sobre variantes gráficas: la salida en notación GlyphWiki facilita estudios de variación de glifos y formas IDS sin necesidad de codificación Unicode previa.
- Prototipado académico en Apple Silicon: la implementación MLX permite ejecutar el modelo en un Mac sin GPU dedicada, con unos 8 GB de memoria máxima y aproximadamente 38 segundos por línea en CPU según la model card, adecuado para experimentos de investigación a pequeña escala.
- Evaluación comparativa de modelos OCR en entornos de investigación: sirve como referencia para medir el impacto de ampliar el vocabulario con glifos sin código en tareas de transcripción especializada.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos en noviembre de 2026 con la versión MLX; "原版" se refiere a Xiaomi-OCR-0 original con su propio prompt):

| Prueba | Xiaomi-OCR-0 original | OpenGlyph-OCR-0 |
|---|---|---|
| 398 líneas completas de cuatro artículos no vistos: líneas exactas | 261 (65,6%) | 324 (81,4%) |
| 398 líneas: tasa de error por carácter | 3,71% | 0,90% |
| 208 líneas con caracteres difíciles: líneas exactas | 104 | 148 |
| 190 líneas sin caracteres difíciles: líneas exactas | 157 | 176 |
| Caracteres comunes (313 líneas con caracteres difíciles) | 1995 / 2002 | 1994 / 2002 |
| Caracteres básicos fragmentados en dos tokens | 294 / 350 | 315 / 350 |
| Caracteres de extensión CJK | 0 / 33 | 11 / 33 |
| Prueba específica de extensión, fuente no vista en entrenamiento (849 caracteres) | 0 | 396 (46,6%) |
| Prueba específica de extensión, fuente vista en entrenamiento (327 caracteres) | 0 | 201 (61,5%) |
| Glifos GlyphWiki, trazo engrosado no visto (1.000 glifos) | No aplica (sin tokens) | 607 / 1000 |
| Glifos GlyphWiki, trazo de entrenamiento (1.000 glifos) | No aplica (sin tokens) | 619 / 1000 |
| Escaneo de cuatro páginas (93 líneas): líneas exactas sin glifos sin código (66 líneas) | 36 | 42 |
| Mismas 66 líneas ignorando diferencias de ancho de puntuación, dígitos y latino | 54 | 59 |
| 37 glifos sin código en el escaneo: correctos | 0 | 9 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.453 millones de parámetros, la carga en float32 ocupa aproximadamente 5,8 GB solo en pesos, más activaciones y el procesador de imagen.
- Memoria máxima observada: unos 8 GB en CPU durante la inferencia con la versión PyTorch en float32, según la model card.
- GPU recomendadas: no se documentan pruebas en GPU; la model card indica explícitamente que no se ha medido en GPU.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no verificada ni documentada.
- Opciones de despliegue: transformers 5.18.0 con `trust_remote_code=True` (PyTorch) y MLX 0.32.3 con mlx-vlm 0.3.12 sobre Apple Silicon. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 38 segundos por línea en CPU de un Mac con la versión PyTorch, con carga de unos 15 segundos; la model card advierte que la medición es pesimista porque la máquina tenía otra carga y faltaban `causal_conv1d` y `flash-linear-attention`. No hay datos de throughput en GPU.
- Dependencias de precisión: la carga en float32 es necesaria para reproducir los resultados; la carga en 16 bits no ha sido medida y redondea los pesos entrenados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGlyph-OCR-0 | 1.453 millones | No disponible | 81,4% de líneas exactas y 0,90% de error por carácter en 398 líneas no vistas | openglyph-nc-1.0 (no comercial) | Hugging Face, 346 descargas, 2 likes |
| Xiaomi-OCR-0 (base) | Aproximadamente 0,8B según la model card | No disponible | 65,6% de líneas exactas y 3,71% de error por carácter en las mismas 398 líneas | Apache-2.0 | Hugging Face (xiaomi-research/Xiaomi-OCR-0) |
| Otros OCR chinos de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la única documentada. No se han publicado comparaciones con otros sistemas OCR en la información disponible.

## Limitaciones y advertencias

- Licencia no comercial: openglyph-nc-1.0 prohíbe productos comerciales, API de pago, SaaS, producción interna de empresa y destilación para modelos comerciales sin autorización escrita. Los snapshots obtenidos antes del 17 de diciembre de 2026 bajo Apache-2.0 siguen amparados por esa licencia de forma irrevocable (último commit: 853865d73b10).
- Los caracteres de extensión CJK pueden confundirse con glifos GlyphWiki de forma similar: al añadir los 78.060 glifos, las pruebas de extensión bajaron de 498 a 396 y de 241 a 201 aciertos, con 190 glifos inventados en esas pruebas (aunque solo 2 en las 398 líneas reales).
- Los glifos sin código Unicode solo se reconocen si GlyphWiki los incluye; los glifos nuevos no registrados se transcriben como un carácter o glifo de forma parecida.
- El rendimiento en glifos proviene principalmente de frases generadas por programa; en impresos reales solo se evaluó con cuatro páginas escaneadas.
- No lee páginas completas: exige segmentación previa en líneas de 100-130 píxeles de alto y hasta 2.800 de ancho.
- No cubre materiales originales (hueso oracular, bronce, seda, bambú) ni texto vertical o manuscrito, que no se han probado.
- El modelo base se entrenó solo en chino; no hay datos de otros idiomas.
- Riesgo de alucinación en glifos: la evaluación de glifos GlyphWiki con trazo engrosado mostró 280 de 393 fallos convertidos en caracteres con código y 112 en otro glifo.
- Requiere `trust_remote_code=True` y torchvision para una preprocesado idéntico al de la evaluación; sin torchvision, la diferencia de píxeles puede alcanzar dos niveles de gris.
- La versión PyTorch en float32 difirió de la versión MLX en 4 de 43 líneas de prueba, todas incorrectas en ambas versiones.
- Las versiones de dependencias son estrictas (transformers 5.18.0, tokenizers 0.23.2, mlx 0.32.3, mlx-vlm 0.3.12); cambiarlas puede alterar los resultados.
- No hay mediciones en GPU ni datos de latencia o throughput en aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- GlyphWiki: https://glyphwiki.org
- Consulta de glifos: https://glyphwiki.org/wiki/NAME
- Repositorio MLX: https://github.com/ml-explore/mlx
- Organización en Hugging Face: https://huggingface.co/OpenGlyph
- Sitio de Open Glyph: https://openglyph.cn
- Snapshot bajo Apache-2.0: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0/tree/853865d73b108eeb8f1c74741e94126a0716a594
