# SS-AI-Advance/Stockmark-OCR-GGUF

## Resumen

Stockmark-OCR-GGUF es una conversión a formato GGUF del modelo Stockmark-OCR, un modelo multimodal de tipo visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) sobre documentos en japonés. Lo desarrolla Stockmark Inc. y esta versión concreta la publica el usuario SS-AI-Advance como artefacto de cuantización listo para usarse con llama.cpp. El modelo resuelve el problema de extraer texto e interpretar el contenido de imágenes de documentos (facturas, formularios, páginas escaneadas) en el ecosistema japonés, donde las herramientas OCR tradicionales tienen dificultades con la escritura mixta de kanji, hiragana, katakana y caracteres latinos.

El modelo base cuenta con 772.845.888 parámetros (aproximadamente 773 millones), lo que lo sitúa en la categoría de modelos pequeños y desplegables en hardware modesto. La conversión incluye dos artefactos: el modelo de lenguaje cuantizado en Q8_0 (833 MB) y un proyector de visión en F16 (205 MB), lo que refleja una arquitectura multimodal con un codificador visual separado conectado a un modelo de lenguaje. Los pesos no se han reentrenado ni ajustado: la conversión solo aplica cuantización.

Su relevancia actual radica en que permite ejecutar un OCR multimodal especializado en japonés de forma local y sin dependencia de servicios en la nube, con licencia Apache 2.0 y compatibilidad directa con `llama-server`. No se dispone de información publicada sobre la longitud de contexto, los idiomas soportados más allá del japonés ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal visión-lenguaje (modelo de lenguaje + proyector de visión) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (proyector de visión) |
| Idiomas soportados | no disponible (el modelo base está orientado a japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo multimodal con un componente de lenguaje y un proyector de visión independiente. El tamaño de 773 millones de parámetros y la existencia de un `mmproj` en F16 de 205 MB sugieren un codificador visual compacto acoplado a un transformer de lenguaje de escala pequeña. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp build b11122 (commit `5e48b310002969656da9ce7bf2692320ddae9879`), usando Python 3.12, transformers 5.3.0 y torch 2.11.0. El proceso es reproducible de forma determinista: ejecutarlo dos veces produce archivos idénticos byte a byte. No se modificaron ni reentrenaron los pesos, solo se cuantizaron. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con foco en texto japonés.
- Comprensión de imágenes combinada con generación de texto (modelo visión-lenguaje conversacional).
- Extracción e interpretación de contenido de documentos escaneados o fotografías.
- Procesamiento de escritura japonesa mixta (kanji, hiragana, katakana) presumiblemente junto a caracteres latinos, aunque no se detalla en la información disponible.
- Ejecución local mediante `llama-server` con soporte de proyector de visión (`--mmproj`).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, modo thinking, audio o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos japoneses: el modelo puede recibir la imagen de un documento y transcribir los campos de texto, integrándose en un pipeline de contabilidad que procese lotes de imágenes localmente con `llama-server`.
- Extracción de datos de formularios escaneados: dado que el modelo combina visión y lenguaje, puede leer formularios administrativos japoneses y devolver el contenido estructurado para su volcado en bases de datos.
- Procesamiento de archivo documental sin conexión: al ejecutarse en local con llama.cpp, es adecuado para organizaciones que manejan documentos sensibles y no pueden enviarlos a APIs en la nube.
- Enriquecimiento de sistemas de gestión documental: transcripción de páginas escaneadas para alimentar índices de búsqueda de texto completo en repositorios internos.
- Digitalización de publicaciones y material impreso japonés: conversión de imágenes de páginas a texto editable para su revisión o traducción posterior.
- Prototipado y evaluación de OCR multimodal: al ser un artefacto pequeño (menos de 1 GB en Q8_0), permite desplegar y comparar rápidamente la calidad del OCR japonés en entornos de desarrollo con hardware limitado.
- Automatización de entrada de datos en flujos RPA: el modelo puede actuar como paso de lectura de documentos dentro de un pipeline de automatización de procesos, devolviendo texto que alimente los siguientes pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB para los pesos en Q8_0 más el proyector F16, a lo que se suma el espacio de contexto y el búfer de imágenes; una estimación práctica razonable es de 2-4 GB en función de la longitud de contexto y la resolución de imagen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues de mayor concurrencia, A100 o H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más de VRAM, e incluso en modo CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`; también es posible usar otros frontends compatibles con GGUF (Ollama, llama-cpp-python), aunque la model card solo documenta el uso con `llama-server`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, este modelo compite con otros OCR multimodales de escala pequeña, pero no se han publicado datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Stockmark-OCR-GGUF | 773 M | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al estar especializado en japonés, su rendimiento en otros idiomas no está documentado y probablemente sea limitado; no se declaran idiomas soportados en la ficha.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precisión en OCR ni de tasas de alucinación.
- La cuantización Q8_0 puede introducir una degradación menor frente al modelo base en precisión de transcripción, aunque no se han publicado mediciones al respecto.
- Es un artefacto de conversión de terceros (SS-AI-Advance), no oficial de Stockmark; la responsabilidad sobre el comportamiento del modelo recae en el modelo base.
- La ventana de contexto no está documentada, lo que impide planificar el procesamiento de documentos largos o de múltiples páginas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la model card original de Stockmark para conocer las condiciones de uso previstas y las limitaciones declaradas por el autor.
- Al ser un modelo de 773 M de parámetros, su capacidad de razonamiento general y de seguir instrucciones complejas es limitada en comparación con modelos de mayor escala; debe usarse para la tarea OCR para la que fue diseñado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SS-AI-Advance/Stockmark-OCR-GGUF
- Modelo base: https://huggingface.co/stockmark/Stockmark-OCR
