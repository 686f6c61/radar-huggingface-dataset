# sayedM/arabic-page-reader-v7

## Resumen

Arabic page reader v7 es un modelo de vision-lenguaje especializado en lectura de documentos arabes, desarrollado por el usuario sayedM y publicado el 31 de diciembre de 2026. Toma una imagen completa de una pagina o diapositiva y devuelve el contenido en Markdown arabe: texto impreso, tablas y una descripcion detallada de cada grafico (tipo, ejes, colores, tabla de datos y lectura). Parte de Nuqta-Arabic-OCR-4B (licencia Apache 2.0) y anade entrenamiento propio fusionado en los pesos.

Con 4.754.234.880 parametros a precision completa (BF16, repositorio de 9,5 GB), el modelo resuelve un problema concreto: la conversion fiable de paginas de informes arabes densos en tablas, incluidos documentos girados 90 grados, cifras en digitos arabigos (٠١٢٣) y graficos con leyenda de colores. Es relevante porque la mayoria de modelos OCR genericos degradan notablemente con tablas rotadas y numerales arabigos orientales; aqui se documentan tasas de acierto especificas para esos casos.

El autor advierte explicitamente que v7 y v6 son aproximadamente equivalentes en conjunto: v7 mejora en filas de tabla de informes ineditos, pero empeora en algunos graficos, en flechas de variacion y en filas completas de tablas giradas, por lo que v6 sigue siendo la opcion mas segura para graficos y diapositivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (tag `qwen3_5` en el Hub), pipeline `image-text-to-text`; detalles internos no disponibles |
| Parametros totales | 4.754.234.880 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en BF16 a precision completa) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 9,5 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Nuqta-Arabic-OCR-4B (Apache 2.0) mediante fusion de pesos de entrenamiento propio: no es un adaptador ni un modelo base aparte, sino que el repositorio contiene el modelo completo a precision BF16 junto con los scripts de ejecucion. El pipeline declarado es `image-text-to-text` y la etiqueta de arquitectura del Hub es `qwen3_5`; no se publican detalles sobre atencion, capas ni entrenamiento multimodal en la informacion disponible.

El ultimo entrenamiento partio de v6 y utilizo 2.368 ejemplos: todo el conjunto con el que se entreno v6 mas 185 imagenes procedentes de 67 paginas de informe nuevas. Todos ellos forman la particion `train` del dataset sayedM/arabic-page-reader-dataset. La plantilla de chat se modifico para que el modo de razonamiento (etiquetas think) este desactivado por defecto, ya que el modelo no fue entrenado para razonar paso a paso. No se publican datos de RLHF, DPO ni composicion detallada del corpus.

## Capacidades

- Lectura de una imagen completa de pagina o diapositiva y salida en Markdown arabe estructurado: titulo de pagina, seccion de descripcion general y seccion de contenido con textos, tablas y graf ic os en orden.
- Extraccion de tablas, incluida la transcripcion literal de numeros impresos y el uso de `[blank]` para celdas vacias.
- Descripcion analitica de graf ic os: tipo, ejes, colores, tabla de datos asociada y lectura o interpretacion del grafico.
- Manejo de paginas giradas (orientacion lateral) con tasas de acierto documentadas superiores al 90 % en localizacion de numeros.
- Reconocimiento de digitos arabigos orientales (٠١٢٣).
- Marcado de valores estimados desde el eje con el simbolo «≈» para distinguirlos de cifras impresas.
- Entrada multimodal imagen + instruccion textual en arabe; el autor prescribe enviar la imagen primero y una instruccion fija, sin system prompt.
- Modo de razonamiento (etiquetas think) desactivado por defecto y no recomendado: el modelo no fue entrenado para usarlo.
- Soporte de tool calling, function calling, agentes y capacidades de audio: no disponible.

## Casos de uso

- Digitalizacion de informes estadisticos arabes: el modelo convierte cada pagina en un `.md` con las tablas transcritas, listo para ingesta en un indice de busqueda o un RAG sobre documentos financieros y administrativos, con la ventaja de transcripcion literal de cifras.
- Extraccion de datos para analitica regulatoria: sobre tablas de hasta 8 numeros por fila el autor reporta un 86-87 % de filas completamente correctas y 100 % en tablas de 9 o mas numeros por fila, lo que permite construir pipelines de extraccion con revision humana solo en los casos marcados.
- Procesamiento de documentos escaneados girados: en paginas de orientacion lateral se reporta un 97 % de numeros impresos localizados y un 91 % de numeros en la fila correcta, util para archivos historicos escaneados sin normalizar la orientacion.
- Lectura de graficos para resumenes ejecutivos: la descripcion automatica de tipo, ejes, colores y tabla de datos de cada grafico permite generar resumenes de informes con graficos sin transcribirlos manualmente.
- Normalizacion de numerales arabigos orientales: con un 98 % de numeros escritos correctos en ese alfabeto, sirve para convertir documentos arabes a representaciones numericas estandarizables.
- Procesamiento por lotes de carpetas de imagenes: los scripts incluidos generan un `.md` por imagen; la opcion `--batch 6` acelera el procesamiento de informes extensos, aunque el autor advierte de que puede alterar resultados en paginas dificiles.
- Extraccion sobre diapositivas: adecuado para convertir presentaciones en texto y descripciones, aunque el autor recomienda v6 para graficos y diapositivas por mejor comportamiento en esa clase.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre paginas reales no vistas en entrenamiento, comparando v6 y v7:

| Prueba | v6 | v7 |
|---|---|---|
| Informes de Sudan, Libia y Egipto, 14 imagenes: numeros impresos encontrados | 82,9 % | 82,7 % |
| Mismas imagenes: filas de tabla exactamente correctas | 61 % | 65 % |
| Cuatro informes mas, 23 paginas: numeros impresos encontrados | 96,8 % | 97,1 % |
| Mismas paginas: filas de tabla exactamente correctas | 59 % | 62 % |
| Tablas de informe de hasta 8 numeros por fila: filas totalmente correctas | 87 % | 86 % |
| Tablas de informe de 9 o mas numeros por fila: filas totalmente correctas | 100 % | 100 % |
| Digitos arabigos (٠١٢٣): numeros impresos encontrados | 84 % | 84 % |
| Digitos arabigos: numeros escritos correctos | 97 % | 98 % |
| Paginas giradas: numeros impresos encontrados | 95 % | 97 % |
| Paginas giradas: numeros en la fila correcta | 91 % | 91 % |
| Paginas giradas: filas totalmente correctas | 43 % | 39 % |

El autor advierte de que muchas de estas diferencias provienen de una o dos paginas y pueden ser azar estadistico. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en GPU NVIDIA, segun la model card; requisito adicional de unos 13 GB de memoria libre del sistema durante la carga del modelo.
- Precision en el repositorio: BF16 completo (9,5 GB de pesos).
- GPU recomendadas: el autor solo cita ejemplos de consumo; en una RTX 3090 Ti la mayoria de paginas tardan entre 20 y 60 segundos y las paginas densas de tablas alrededor de 2 minutos. No se documentan pruebas con A100, H100 ni otras GPU de datacenter.
- Encaje en GPU de consumo: SI, en tarjetas con aproximadamente 16 GB de VRAM en BF16; no se detallan opciones de cuantizacion para reducir ese requisito.
- Sistema operativo y entorno: Windows o Linux, Python 3.12. Dependencias en `requirements.txt`.
- Opciones de despliegue documentadas: scripts propios del repositorio (`read_folder.py`) con la libreria `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 20-60 s por pagina en RTX 3090 Ti; cerca de 2 minutos en paginas con muchas tablas. La opcion `--batch 6` acelera el procesamiento de informes extensos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-page-reader v7 | 4,75 mil millones | no disponible | Tabla de pruebas propia (ver seccion de benchmarks) | Apache 2.0 | Hugging Face (safetensors, BF16) |
| arabic-page-reader v6 | no disponible | no disponible | Mejor en filas de tablas giradas (43 % frente a 39 %), en graficos, flechas de variacion y diapositivas | Apache 2.0 | Hugging Face |
| Nuqta-Arabic-OCR-4B | no disponible | no disponible | No comparado con v7 en informacion disponible | Apache 2.0 | Hugging Face |

Otros modelos comparables de OCR arabe de tamano similar a 4B: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Puede colocar numeros en la columna equivocada en tablas giradas; solo el 39 % de las filas de paginas giradas resultan totalmente correctas en la evaluacion del autor.
- Puede omitir algunos numeros escritos en digitos arabigos (84 % de numeros impresos localizados).
- En graficos con leyenda basada solo en colores, puede asignar valores al nombre equivocado o colocar el total de un grafico apilado en la columna de una de sus partes.
- Puede repetirse sin terminar en tablas densas giradas.
- Puede errar los anios en flechas de variacion y el pais en emblemas y banderas.
- Puede leer mal texto pequeno, borroso o de logos.
- Riesgo de alucinacion operativa: el autor avisa de que los errores pueden parecer respuestas correctas; recomienda comprobar todo numero que importe. El prompt prescribe no escribir nada que no aparezca en la imagen y marcar con «≈» las estimaciones de grafico, pero la salida no esta garantizada.
- El modelo solo esta entrenado para arabe; el resto de idiomas no estan soportados segun la model card.
- Obligatorio en integraciones propias: redimensionar cada pagina a unos 2,4 megapixeles con ambos lados multiplos de 32, enviar la imagen primero y la instruccion fija indicada, sin system prompt, con temperatura 0 y razonamiento desactivado. Omitir estas condiciones degrada las respuestas.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo se apoya en Nuqta-Arabic-OCR-4B (tambien Apache 2.0); no se documentan restricciones adicionales.
- El conjunto de evaluacion es pequeno (14 y 23 imagenes en los informes citados), por lo que las diferencias entre versiones pueden no ser significativas.
- Descargas y likes registrados: 0, sin evidencia de uso o validacion comunitaria; la fiabilidad a escala de produccion no esta contrastada por terceros.
- Creado y actualizado el 31 de diciembre de 2026; codigo del autor distribuido con el repositorio mientras este fue privado, segun el texto de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayedM/arabic-page-reader-v7
- Version anterior (v6): https://huggingface.co/sayedM/arabic-page-reader-v6
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/sayedM/arabic-page-reader-dataset
- Paper, blog y demo: no disponibles en la informacion proporcionada.
