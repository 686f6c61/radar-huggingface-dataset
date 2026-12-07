# pipestream-ai/granite-docling-v2-2b-openvino

## Resumen

Granite Docling V2 2B en formato OpenVINO IR es una exportación del modelo multimodal ibm-granite/granite-docling-v2-2b, desarrollado originalmente por IBM Research, realizada por el usuario pipestream-ai. El modelo base está especializado en conversión de documentos a representaciones estructuradas (DocTags), es decir, transforma imágenes de páginas en un formato de marcado que preserva tablas, fórmulas, encabezados y disposición en columnas. Esta exportación concreta comprime los pesos a fp16 y los empaqueta en el layout que esperan los pipelines VLM de OpenVINO GenAI.

El modelo base es de 2.000 millones de parámetros, con arquitectura transformer multimodal (torre de visión más decodificador de lenguaje con estado) y una ruta única de 256 tokens de imagen por tile, sin enrutador de densidad. La relevancia de esta ficha radica en que permite ejecutar la conversión de documentos en hardware Intel (GPU Arc, CPU) mediante OpenVINO, una alternativa a las pilas CUDA/vLLM habituales.

Es importante señalar que esta exportación concreta no carga en versiones estándar de OpenVINO GenAI ni de OpenVINO Model Server: requiere builds parcheados localmente que el autor no ha publicado. Por tanto, su utilidad práctica inmediata es limitada salvo que se repliquen esos parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + embeddings de texto + decodificador de lenguaje con estado, con caracteristicas DeepStack al estilo Qwen3-VL) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (exportacion OpenVINO IR); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin), tokenizadores OpenVINO (.xml/.bin) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por tres partes diferenciadas que en esta exportación se materializan en ficheros separados: una torre de visión que convierte tiles de imagen en tokens visuales más tres características DeepStack, un modelo de embeddings de texto y un decodificador de lenguaje con estado que recibe las entradas DeepStack. La ruta de visión es única, con 256 tokens de imagen por tile, y no existe enrutador de densidad para la variante de 2B.

La exportación a OpenVINO introduce una innovación técnica relevante: como el flujo residual del modelo de 2B supera el rango de fp16 en el plugin GPU (una activación en la MLP de la capa 4 alcanza aproximadamente 91.500 antes del multiplicador residual, por encima del máximo fp16 de 65.504), el script de exportación aplica un factor de escala de flujo de 1/128. Esto multiplica por 1/128 los embeddings, las sumas DeepStack, la entrada de cada o_proj y la salida de cada up_proj, y ajusta el epsilon de RMSNorm por 1/128 al cuadrado. Como todo lector del flujo es una RMSNorm, la función matemática no cambia y ningún peso se modifica. La máscara de atención es aditiva en coma flotante para que el plugin GPU mantenga la atención fusionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Conversión de documentos a DocTags: transforma imágenes de páginas en marcado estructurado que preserva tablas, fórmulas, encabezados, listas y disposición en columnas.
- Reconocimiento de tablas: extrae celdas de tabla de forma fiel (en las pruebas, 669 de 669 celdas idénticas respecto a la referencia CUDA).
- Reconocimiento de fórmulas: reproduce fórmulas matemáticas de forma idéntica (117 de 117 fórmulas idénticas en las pruebas).
- Procesamiento de imágenes por tiles: cada tile aporta 256 tokens de imagen al decodificador.
- Generación de texto conversacional: el pipeline es image-text-to-text y admite formato conversacional.
- Soporte de decodificación con logprobs: verificado en el cliente de conversión de documentos.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Digitalización de documentación administrativa: el modelo convierte páginas escaneadas en DocTags estructurados, preservando tablas y encabezados, lo que facilita su posterior indexación y búsqueda. Es adecuado porque su salida mantiene la estructura semántica del documento original.
- Extracción de tablas financieras: en pruebas con 669 celdas, la salida fue idéntica a la referencia CUDA, lo que lo hace apto para pipelines de contabilidad y auditoría donde la fidelidad de las celdas es crítica.
- Conversión de artículos científicos con fórmulas: con 117 de 117 fórmulas idénticas, puede alimentar bases de conocimiento técnico que requieran notación matemática correcta.
- Procesamiento por lotes en hardware Intel: con OpenVINO y GPU Arc Pro B70, el modelo alcanza 0,275 páginas por segundo con 8 peticiones en vuelo, lo que permite desplegar conversión de documentos en infraestructura Intel sin depender de CUDA.
- Digitalización de prensa con maquetación en columnas: el modelo maneja páginas a dos columnas con gráficos, aunque con diferencias en la lectura de etiquetas de gráficos respecto a la referencia CUDA.
- Servicio de conversión de documentos vía API: el grafo de OpenVINO Model Server incluido permite exponer un endpoint compatible con /v3/chat/completions para integrar la conversión en aplicaciones web.
- Archivado de sentencias judiciales: el modelo etiqueta encabezados y texto plano en documentos legales, aunque se observaron diferencias de clasificación en una página de opinión judicial respecto a CUDA.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones de rendimiento de esta exportación en Intel Arc Pro B70 (una GPU, GPU.0) con OpenVINO Model Server parcheado, comparadas con el mismo modelo en CUDA (vLLM, sin MTP) sobre una RTX 4080. El conjunto de 21 páginas es el mismo conjunto de 7 páginas repetido tres veces.

| Paginas | En vuelo | Tiempo total | Paginas/s | Celdas de tabla identicas | Formulas identicas | Paginas con texto identico |
|---|---|---|---|---|---|---|
| 7 | 1 | 80,1 s | 0,087 | 223/223 | 39/39 | 4/7 |
| 7 | 2 | 51,0 s | 0,137 | 223/223 | 39/39 | 4/7 |
| 7 | 4 | 32,0 s | 0,219 | 223/223 | 39/39 | 4/7 |
| 21 | 4 | 95,2 s | 0,221 | 669/669 | 117/117 | 12/21 |
| 21 | 8 | 76,4 s | 0,275 | 669/669 | 117/117 | 12/21 |

Datos adicionales de rendimiento:

- Las mismas 7 páginas una a una tardaron 51,6 s en una NVIDIA RTX 4080 con vLLM (sin MTP), por lo que esta configuración es aproximadamente 1,6 veces más lenta que la 4080 con una petición en vuelo.
- Memoria del proceso del servidor en la GPU: 4.830 MiB tras la carga y 6.450 MiB en pico.
- Con 8 peticiones en vuelo, todas las respuestas fueron idénticas a las obtenidas de una en una para la misma página.
- Diferencias de texto plano respecto a CUDA en tres páginas: una página de opinión judicial con un elemento etiquetado como encabezado donde CUDA tiene texto plano; una página de fórmulas donde la letra "l" en línea aparece como "/lscript" en algunos puntos (similitud de texto 0,9975); y una página a dos columnas con gráfico cuyas etiquetas se leen de forma distinta (18 elementos frente a 29 de CUDA, similitud 0,9960).
- Respuestas en bruto: 2 de 7 idénticas byte a byte a CUDA; el resto difieren mayoritariamente en 1 en los tokens de localización.
- No se observó el síntoma de desbordamiento fp16 en ninguna página; todas terminaron en `</doclang>`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.830 MiB tras la carga y 6.450 MiB en pico en el proceso del servidor, medido en Intel Arc Pro B70.
- GPU recomendadas: Intel Arc Pro B70 (verificada); el plugin GPU de OpenVINO requiere que las tres partes (visión, embeddings de texto y decodificador) compilen en la GPU solicitada, o la carga falla.
- Cabe en GPU de consumo: no verificado en la información disponible; el modelo en fp16 ocupa 5,0 GB de repositorio, por lo que en teoría cabría en GPUs con 8 GB o más, pero no se ha verificado.
- Opciones de despliegue: OpenVINO Model Server con builds parcheados (no publicados) y OpenVINO GenAI con builds parcheados (no publicados). Las versiones estándar no están verificadas para cargar este modelo.
- Latencia y throughput: 0,087 páginas/s con 1 petición en vuelo; 0,275 páginas/s con 8 peticiones en vuelo en Arc Pro B70. Configuración del servidor: 2.048 bloques de caché KV, 8 secuencias, 512 tokens por lote, lote de tiles de visión de 8.
- Nota: la GPU estaba compartida durante las mediciones (otros servicios ocupaban unos 20 GB de los 31 GB de la tarjeta) y la carga media de la máquina oscilaba entre 3 y 12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pipestream-ai/granite-docling-v2-2b-openvino | 2B | no disponible | Apache 2.0 | OpenVINO IR fp16 | Requiere builds parcheados; verificado en Intel Arc Pro B70 |
| ibm-granite/granite-docling-v2-2b | 2B | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original de IBM; referencia para la exportación |
| Mismo modelo en CUDA (vLLM, sin MTP) | 2B | no disponible | Apache 2.0 | safetensors | Referencia de calidad y velocidad: 51,6 s para 7 páginas en RTX 4080 |

No se dispone de información sobre otros modelos comparables de conversión de documentos en la documentación proporcionada.

## Limitaciones y advertencias

- Esta exportación no carga en versiones estándar de OpenVINO GenAI ni de OpenVINO Model Server: requiere builds parcheados localmente que el autor no ha publicado. Las versiones estándar no están verificadas.
- El autor indica explícitamente que la sección "Not verified" de la model card está incompleta en la información disponible, por lo que pueden existir caveats adicionales no documentados aquí.
- Diferencias de calidad respecto a la referencia CUDA: solo 4 de 7 páginas (12 de 21) tienen texto idéntico; se observaron errores de etiquetado de encabezados, artefactos en fórmulas en línea ("/lscript" en lugar de "l") y lecturas distintas de etiquetas de gráficos (18 frente a 29 elementos).
- El desbordamiento fp16 del flujo residual exige el factor de escala de 1/128 en la exportación; sin él, el decodificador produce tokens basura en el plugin GPU. Una comprobación en CPU (f32) no revela el desbordamiento.
- Riesgo de alucinación: no documentado en la información disponible, pero inherente a los modelos generativos de conversión de documentos.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base se hereda; conviene revisar los términos de ibm-granite/granite-docling-v2-2b.
- Para producción: la falta de parches publicados y la ausencia de verificación en builds estándar hacen arriesgado desplegar esta exportación sin replicar el entorno del autor.
- El rendimiento medido se obtuvo con la GPU compartida y carga del sistema elevada, por lo que las cifras pueden variar en un entorno dedicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipestream-ai/granite-docling-v2-2b-openvino
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- OpenVINO GenAI (commit base 9731050): no disponible como enlace directo en la información proporcionada
- OpenVINO Model Server (commit base d31591d): no disponible como enlace directo en la información proporcionada
