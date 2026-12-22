# prithivMLmods/Infinity-Parser3-Preview-GGUF

## Resumen

Infinity-Parser3-Preview es un modelo de visión-lenguaje (VLM) de código abierto con 2.000 millones de parámetros, desarrollado por el equipo INF y publicado originalmente bajo el identificador `infly/Infinity-Parser3-Preview`. Su propósito es el análisis de documentos completos (document parsing): a partir de la imagen de una página extrae la estructura de maquetación en un array JSON en orden de lectura, con cajas delimitadoras normalizadas en el rango [0, 1000], 13 categorías de layout, texto y tablas en HTML, cadenas vacías para figuras y matemáticas en LaTeX.

Está construido sobre `Qwen/Qwen3.5-2B` y entrenado con el Synthetic Data Engine 3.0, que genera documentos con estructura de referencia exacta (tablas, gráficos, formularios, maquetación multicolumna y casos límite de formato), complementado con un bucle automático de auto-mejora recursiva guiada por datos (RSI). Según su model card, ocupa el primer puesto entre los parsers de código abierto en ParseBench-2 v2.14 con una puntuación global de 87,48, superando en 9,00 puntos al modelo de 35B Infinity-Parser2-Pro.

La ficha que nos ocupa es la versión GGUF publicada por el usuario `prithivMLmods`, que añade cuantizaciones con matriz de importancia (imatrix) y soporte de Multi-Token Prediction (MTP) para decodificación especulativa integrada en los propios pesos, sin necesidad de un modelo borrador separado. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen/Qwen3.5-2B) con cabezas MTP para decodificación especulativa |
| Parametros totales | 2B (según la model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K (configuración de evaluación en ParseBench-2; 4K píxeles máximos) |
| Tipos de cuantizacion | BF16, F16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M (y otras variantes del repositorio) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio GGUF); el modelo base se distribuye para Transformers |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer vision-language, y se especializa en extracción de layout de página completa. La salida es un array JSON en orden de lectura con cajas delimitadoras normalizadas [0, 1000], 13 categorías de layout, texto y tablas en HTML, cadenas vacías para figuras y fórmulas en LaTeX (`$...$` y `$$...$$`).

El entrenamiento combina dos componentes: el Synthetic Data Engine 3.0, que genera programáticamente documentos con estructura de referencia exacta cubriendo tablas, gráficos, formularios, maquetación multicolumna y casos límite de formato; y un bucle automático de Data-driven Recursive Self-Improvement (RSI) que itera apuntando a las debilidades actuales del modelo. La versión GGUF añade cuantización con matriz de importancia (imatrix calibration) y repacking MTP: las cabezas de Multi-Token Prediction se integran en los pesos para predecir varios tokens futuros en un solo paso, acelerando la inferencia local mediante decodificación especulativa sin modelo borrador externo.

## Capacidades

- Análisis de documentos completos (whole-page layout extraction) a partir de imagen.
- Extracción de layout con 13 categorías y cajas delimitadoras normalizadas [0, 1000].
- Salida en JSON con orden de lectura.
- Conversión de tablas a HTML y de fórmulas a LaTeX.
- Reconocimiento óptico de caracteres (OCR) integrado en el flujo de parsing.
- Soporte de decodificación especulativa mediante MTP integrado en los pesos GGUF.
- Capacidad multilingüe limitada a inglés y chino.
- Inferencia compatible con Transformers (>=5.3.0 con `qwen-vl-utils`) y vLLM (decodificación greedy, contexto de 64K).
- No se documentan en la información disponible capacidades de tool calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos históricos o administrativos: el modelo procesa la imagen de cada página y devuelve JSON con orden de lectura, texto y tablas en HTML, lo que permite indexar documentos escaneados en un pipeline de búsqueda sin OCR separado.
- Extracción de tablas de informes financieros: con una puntuación de 93,24 en la categoría de tablas de ParseBench-2, es adecuado para convertir tablas complejas de PDF a HTML estructurado para su carga en bases de datos.
- Procesamiento de formularios: su puntuación de 88,07 en formularios lo hace útil para extraer campos y valores de formularios escaneados en flujos de back-office.
- Comprensión de gráficos en publicaciones: con 80,85 en gráficos (+25,29 respecto a v2-Pro), puede localizar y describir gráficos dentro de páginas densas para sistemas de análisis documental.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (1,24 GB) e IQ4_NL (1,28 GB) permiten ejecutar el parser en equipos con poca VRAM, con MTP para acelerar la generación.
- Integración en pipelines de document AI con vLLM: el soporte de vLLM con decodificación greedy y contexto de 64K facilita el servicio de parsing por lotes en producción.
- Anonimización y auditoría documental: al devolver cajas delimitadoras por elemento, permite localizar regiones sensibles (firmas, datos personales) antes de redactar el documento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ParseBench-2 v2.14 (4.317 páginas, scorer `parse-bench v2.3.0`, 4K píxeles máximos / 64K de contexto):

| Categoría | Puntuación |
|---|---|
| Global | 87,48 |
| Tablas | 93,24 |
| Visual grounding | 92,47 |
| Formularios | 88,07 |
| Formato | 88,40 |
| Texto | 81,87 |
| Gráficos | 80,85 |

Comparación declarada: supera en 9,00 puntos al modelo de 35B Infinity-Parser2-Pro en la puntuación global, y en 25,29 puntos en la categoría de gráficos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,4 GB para cuantizaciones de 3-4 bits (IQ3_XXS 976 MB, Q4_K_M 1,32 GB), y unos 4 GB para BF16/F16 (3,9 GB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna con 4-6 GB de VRAM es suficiente para las cuantizaciones de 4 bits; para BF16 se recomienda al menos 8 GB. En servidor, A100/H100 no son necesarias dado el tamaño de 2B.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en equipos con 4 GB de VRAM usando IQ4_XS.
- Opciones de despliegue: llama.cpp y derivados para GGUF; vLLM (decodificación greedy, 64K de contexto) y Transformers >=5.3.0 con `qwen-vl-utils` para el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada; el MTP integrado está diseñado para acelerar la inferencia local mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ParseBench-2 v2.14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinity-Parser3-Preview | 2B | 64K | 87,48 global | Apache 2.0 | GGUF y Transformers |
| Infinity-Parser2-Pro | 35B | No disponible | 78,48 global (9,00 puntos menos) | No disponible | No disponible |
| Otros parsers open-weight | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- El recuento de parámetros (2B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación en la extracción de texto y estructura, especialmente en documentos de baja calidad o con maquetación atípica.
- La evaluación se realizó con 4K píxeles máximos y 64K de contexto; el rendimiento puede degradarse fuera de esas condiciones.
- El modelo está orientado exclusivamente a parsing documental; no se documentan capacidades de razonamiento general, tool calling ni agentes.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Es una versión "Preview" del modelo base y una republicación GGUF de un tercero (`prithivMLmods`), con 0 descargas y 1 like en el momento de la consulta; la reproducibilidad de las cuantizaciones no está garantizada por el autor original.
- El repositorio ocupa 42,0 GB por incluir múltiples cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Infinity-Parser3-Preview-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Modelo base de arquitectura: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
