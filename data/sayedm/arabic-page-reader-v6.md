# sayedM/arabic-page-reader-v6

## Resumen

`arabic-page-reader-v6` es un modelo de visión-lenguaje especializado en lectura de páginas completas en árabe, desarrollado por el usuario de Hugging Face `sayedM`. Convierte una imagen de una página o diapositiva en Markdown en árabe, extrayendo texto impreso, tablas y descripciones de gráficos con sus datos. Está construido como un ajuste fino de `Nuqta-Arabic-OCR-4B` (licencia Apache 2.0), al que se han fusionado pesos de entrenamiento propios y se ha modificado la plantilla de chat para desactivar el modo de razonamiento por defecto.

El modelo tiene 4.754.234.880 parámetros en precisión completa BF16 (unos 9,5 GB en el repositorio) y se distribuye con los scripts de inferencia incluidos, sin dependencias de modelos base adicionales. Su relevancia radica en cubrir un nicho poco atendido: OCR estructurado de documentos árabes con tablas densas y gráficos, un caso frecuente en informes administrativos y financieros de la región. La model card reporta métricas concretas sobre páginas no vistas durante el entrenamiento, lo que permite evaluar su fiabilidad antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia `qwen3_5` segun metadatos de Hugging Face |
| Parametros totales | 4.754.234.880 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en BF16) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~9,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `SalahALHaismawi/Nuqta-Arabic-OCR-4B`, un modelo de 4B parámetros de la familia Qwen 3.5 orientado a OCR árabe, y le incorpora pesos de entrenamiento propios fusionados directamente en los pesos del modelo base. La plantilla de chat se modificó para que el modo de razonamiento esté desactivado por defecto, ya que el modelo no fue entrenado para razonar; la inferencia recomendada usa temperatura 0 y sin etiquetas think.

El flujo de uso está definido de forma estricta en la model card: la imagen se envía primero, seguida de una instrucción fija en árabe que pide un Markdown con título de página, sección de descripción y sección de contenido con textos, tablas y gráficos en orden. Las imágenes deben redimensionarse a unos 2,4 megapíxeles con ambos lados múltiplos de 32 (función `fit` en `common3.py`), y no se debe usar system prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Lectura de una página o diapositiva completa en árabe y salida en Markdown estructurado.
- Extracción de texto impreso y transcripción literal de números y cifras.
- Reconocimiento y reconstrucción de tablas, incluidas tablas densas de hasta 9 o más números por fila.
- Descripción de gráficos: tipo, ejes, colores, tabla de datos asociada y lectura de valores.
- Manejo de páginas rotadas (orientación lateral).
- Reconocimiento de dígitos árabes (٠١٢٣).
- Marcado de valores estimados desde ejes con el símbolo `≈` y de celdas vacías con `[blank]`.
- Modo conversacional según el pipeline declarado (`image-text-to-text`), aunque la model card no describe casos de conversación multi-turno.
- No soporta modo de razonamiento (thinking) por diseño.

## Casos de uso

- Digitalización de informes administrativos: el modelo procesa páginas completas de informes con tablas de hasta 8-9 columnas y devuelve Markdown listo para indexar; la métrica del 87-100 % de filas correctas en tablas lo hace adecuado para pipelines de extracción documental con revisión posterior.
- Extracción de tablas financieras: para tablas con 9 o más números por fila reporta un 100 % de filas completamente correctas, lo que permite automatizar la carga de balances y estados de cuenta en bases de datos estructuradas.
- Procesamiento de documentos escaneados rotados: con un 91 % de números en la fila correcta en páginas laterales, sirve para lotes de escaneos mal orientados sin preprocesado manual de rotación.
- Descripción de gráficos para accesibilidad o resumen: el modelo genera descripción de tipo, ejes, colores y lectura de cada gráfico, útil para convertir figuras de informes en texto consultable.
- Conversión de PDF a Markdown en lote: los scripts incluidos (`read_folder.py`) generan un `.md` por imagen; con `--batch 6` se acelera el procesado de muchos informes, aunque puede alterar respuestas en páginas difíciles.
- Extracción de cifras en dígitos árabes: con un 84 % de números impresos encontrados y un 97 % de números escritos correctos en dígitos árabes, es aplicable a documentos que usan numeración árabe-índica.
- Integración en un programa propio: cualquier cargador alternativo debe replicar el redimensionado a 2,4 MP, el orden imagen-instrucción, la ausencia de system prompt y temperatura 0 para no degradar la calidad.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre páginas reales no usadas en entrenamiento:

| Test | Resultado |
|---|---|
| Tablas de informe, hasta 8 números por fila: filas totalmente correctas | 87 % |
| Tablas de informe, 9 o más números por fila: filas totalmente correctas | 100 % |
| 23 páginas nuevas de informe: números impresos encontrados | 96,8 % |
| 23 páginas nuevas de informe: filas exactamente correctas (un carácter distinto invalida la fila) | 59 % |
| Dígitos árabes (٠١٢٣): números impresos encontrados | 84 % |
| Dígitos árabes: números escritos correctos | 97 % |
| Páginas laterales: números en la fila correcta | 91 % |
| Páginas laterales: filas totalmente correctas | 43 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para inferencia en BF16, según la model card; el equipo necesita además unos 13 GB de memoria libre durante la carga.
- GPU recomendadas: NVIDIA con ~16 GB o más; la model card cita una RTX 3090 Ti como referencia de rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 3090 Ti, RTX 4080/4090, RTX 5080/5090); no se indica soporte para GPUs de 8-12 GB.
- Opciones de despliegue: scripts propios del repositorio (`read_folder.py`, `common3.py`) sobre `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en una RTX 3090 Ti, entre 20 y 60 segundos por página; alrededor de 2 minutos en páginas llenas de tablas. El modo `--batch 6` es más rápido pero puede cambiar la respuesta en páginas difíciles.
- Sistema operativo y entorno: Windows o Linux, Python 3.12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arabic-page-reader-v6` | 4,75B | no disponible | OCR árabe de página completa con tablas y gráficos | Apache 2.0 | Hugging Face (repo de 9,5 GB con scripts) |
| `Nuqta-Arabic-OCR-4B` (modelo base) | ~4B | no disponible | OCR árabe | Apache 2.0 | Hugging Face |
| Otras alternativas de OCR árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que `arabic-page-reader-v6` es un ajuste fino con pesos fusionados y plantilla de chat modificada. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Puede colocar números en columnas incorrectas en tablas de páginas laterales (solo un 43 % de filas totalmente correctas en ese caso).
- Puede omitir algunos números escritos en dígitos árabes (84 % de números impresos encontrados).
- Puede asignar valores de gráficos al nombre equivocado cuando los nombres solo aparecen en la leyenda de colores.
- Puede dar años incorrectos en flechas de cambio y países incorrectos en emblemas y banderas.
- Puede leer mal texto pequeño, borroso o de logotipos.
- Los errores pueden parecer respuestas correctas; la model card recomienda verificar todo número relevante.
- El modelo no fue entrenado para razonar: usar thinking o temperatura distinta de 0 degrada la calidad.
- El redimensionado a ~2,4 MP con lados múltiplos de 32, el orden imagen-instrucción y la ausencia de system prompt son obligatorios para un rendimiento correcto.
- Solo soporta árabe; no hay soporte multilingüe declarado.
- El repositorio era privado en el momento de la publicación (requiere `hf auth login` para descargar); no se indica si sigue siéndolo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/sayedM/arabic-page-reader-v6
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Enlace de la búsqueda web (no relacionado con el modelo, contrato de Shadow Exchange): https://docs.shadow.so/pages/contract-addresses
