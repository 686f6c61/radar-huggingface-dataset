# TextLayerAI/qwen3.5-9b-table-structure-recognition-lora

## Resumen

Qwen3.5-9B table structure recognition LoRA es un adaptador LoRA (PEFT) publicado por TextLayerAI que convierte el modelo multimodal Qwen/Qwen3.5-9B en un lector de tablas para documentos financieros. Dada una imagen de una tabla recortada, el adaptador genera su representacion en HTML conservando celdas combinadas mediante `rowspan` y `colspan`, de modo que los valores numericos puedan tratarse como datos estructurados.

El adaptador se entrena sobre tablas del dataset FinTabNet.c, procedentes de informes anuales de empresas del S&P 500, y forma parte de una estrategia de "un modelo base, un adaptador pequeno por tarea", siendo el segundo adaptador de TextLayerAI tras el de deteccion de firmas. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra que un adaptador LoRA de bajo coste puede llevar a un modelo multimodal de 9B a un TEDS de 0,984 en tablas financieras, superando ampliamente al modelo base sin adaptador (TEDS 0,791) y acercandose en precision numerica a modelos frontera alojados (98,2% frente a 99,5-99,6%), con la ventaja de ejecutarse en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal Qwen/Qwen3.5-9B (image-text-to-text) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se recomienda permitir hasta 16.000 tokens nuevos en generacion) |
| Tipos de cuantizacion | No disponible (compatible con MLX segun tags; cuantizaciones concretas no especificadas) |
| Idiomas soportados | No disponible (entrenado sobre tablas en ingles de informes anuales del S&P 500; otros idiomas no probados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); compatible con MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text de 9.000 millones de parametros. El adaptador en si es un LoRA gestionado con la libreria PEFT, con soporte adicional para MLX segun las etiquetas del repositorio. La tarea concreta es la conversion de una imagen de tabla recortada a HTML con etiquetas `<table>`, `<tr>`, `<th>` y `<td>`, incluyendo `rowspan` y `colspan` para celdas combinadas.

El entrenamiento se realizo sobre el dataset bsmock/FinTabNet.c, compuesto por tablas recortadas de informes anuales de empresas del S&P 500. El proceso tuvo al menos dos etapas: una primera fase general y una segunda fase focalizada en los errores observados en un conjunto de desarrollo de 60 tablas (las primeras 60 por nombre de fichero de una seleccion aleatoria de 200, procedentes de 14 empresas). Los otros dos conjuntos de evaluacion (60 tablas de siete o mas columnas y 100 tablas aleatorias) se reservaron antes de esa segunda etapa y no se consultaron hasta finalizar el entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

Una innovacion operativa destacable es el preprocesado de entrada: la imagen de la tabla se amplia al doble de su anchura y altura con interpolacion Lanczos. Segun la model card, en tablas de validacion con siete o mas columnas, duplicar la imagen redujo los numeros erroneos de 100 a 2 sobre 1.492. La inferencia recomendada usa decodificacion greedy con el modo de razonamiento desactivado en la plantilla de chat y un limite de hasta 16.000 tokens nuevos.

## Capacidades

- Conversion de imagenes de tablas financieras a HTML estructurado con `<table>`, `<tr>`, `<th>` y `<td>`.
- Preservacion de celdas combinadas mediante `rowspan` y `colspan`.
- Copia exacta del texto de cada celda tal como aparece impreso, incluidos simbolos de moneda dentro de la celda de su importe.
- Reconocimiento de estructura de tablas densas y dispersas, incluidas tablas con encabezados que abarcan varias filas.
- Procesamiento de tablas de hasta 67 filas (se necesitaron 5.202 tokens nuevos en ese caso).
- Capacidad multimodal de entrada imagen-texto heredada del modelo base Qwen3.5-9B.
- No se documenta soporte de tool calling, agentes, multi-step reasoning ni capacidades de audio en la informacion disponible.
- Capacidades multilingues: no disponibles (solo probado en tablas en ingles de documentos financieros estadounidenses).

## Casos de uso

- Extraccion de datos financieros de informes anuales: el adaptador convierte tablas de balances, cuentas de resultados y estados de flujos de caja del S&P 500 en HTML parseable, con un 98,2% de numeros correctos sobre 220 tablas de prueba, lo que permite alimentar bases de datos o pipelines de analisis financiero.
- Digitalizacion de archivos historicos de empresas cotizadas: al soportar tablas de hasta 67 filas y mantener celdas combinadas, es adecuado para reconstruir series historicas de resultados publicados en PDF.
- Automatizacion de pipelines de document AI: combinado con un detector de tablas (el adaptador no localiza tablas en una pagina, solo lee una tabla ya recortada), puede integrarse en un flujo de extraccion de documentos financieros completo.
- Validacion cruzada de extracciones: el HTML generado puede compararse con extracciones previas o con datos de referencia para detectar discrepancias en cifras, aprovechando la alta tasa de acierto numerico (99,5% en el conjunto aleatorio de 100 tablas).
- Ejecucion local en portatil para prototipado: con MLX en un Apple M5 Pro el modelo procesa una tabla en 17 a 33 segundos de mediana, lo que permite probar y ajustar prompts sin depender de APIs externas.
- Analisis de tablas con muchas columnas: en el conjunto de 60 tablas con siete o mas columnas el adaptador alcanza TEDS 0,967 y 98,0% de numeros correctos, por lo que es util para tablas financieras complejas con muchas series de datos.
- Extraccion de tablas para auditoria y compliance: al ejecutarse en local con licencia Apache 2.0, permite procesar documentos financieros sensibles sin enviar imagenes a servicios en la nube.

## Benchmarks y rendimiento

Resultados sobre 220 tablas del split de test de FinTabNet.c (empresas del S&P 500 no vistas en entrenamiento):

| Conjunto de prueba | Tablas | Numeros | TEDS | TEDS solo estructura | Numeros correctos | Tablas con todos los numeros correctos |
|---|---|---|---|---|---|---|
| 60 usadas en desarrollo (14 empresas) | 60 | 1.862 | 0,984 | 0,988 | 97,3% | 53 de 58 |
| 60 con siete o mas columnas (36 empresas, reservadas) | 60 | 2.940 | 0,967 | 0,974 | 98,0% | 54 de 60 |
| 100 aleatorias (44 empresas, reservadas) | 100 | 2.052 | 0,989 | 0,993 | 99,5% | 95 de 98 |

Comparacion con el mismo modelo base sin adaptador (primeras 60 tablas, mismo prompt y tratamiento de imagen):

| Medida | Este adaptador | Modelo base sin adaptador |
|---|---|---|
| TEDS | 0,984 | 0,791 |
| Numeros correctos | 97,3% | 86,2% |
| Tablas con todos los numeros correctos | 53 de 58 | 29 de 58 |

De los 120 numeros contados como erroneos sobre 6.854 en las 220 tablas, 48 tenian el valor correcto pero con una columna o celda de encabezado dispuesta de forma distinta a la etiqueta, y 3 tenian la etiqueta erronea, dejando 69 errores reales (aproximadamente 1 de cada 100 numeros): 37 digitos mal leidos y 32 valores bajo el encabezado incorrecto o ausentes.

Comparacion con modelos frontera alojados (mismas 220 tablas y mismo prompt): obtuvieron 99,6% y 99,5% de numeros correctos frente al 98,2% de este adaptador, aunque su TEDS fue menor (0,88 a 0,92), en parte por diferencias de convencion de maquetacion de celdas.

Nota: estas cifras proceden de scripts propios del autor, no del conjunto de test completo de FinTabNet ni de ningun leaderboard oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 9B de parametros, por lo que en precision completa (FP16/BF16) rondaria los 18-20 GB, y cuantizado en 4 bits cabria en torno a 6-8 GB (estimacion general, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor solo documenta ejecucion en Apple M5 Pro con MLX.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano del modelo base (9B), es plausible en tarjetas de 24 GB en cuantizacion de 4-8 bits, pero no hay datos oficiales.
- Opciones de despliegue: transformers + PEFT (codigo de ejemplo en la model card); MLX (etiqueta del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 17 a 33 segundos por tabla en Apple M5 Pro segun el conjunto de prueba; 344 segundos para una tabla de 67 filas. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tablas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B table structure recognition LoRA (este) | LoRA sobre multimodal 9B | Base 9B + adaptador | No disponible | TEDS 0,967-0,989; 97,3-99,5% numeros correctos | Apache 2.0 | Hugging Face (TextLayerAI) |
| Qwen/Qwen3.5-9B sin adaptador | Multimodal base | 9B | No disponible | TEDS 0,791; 86,2% numeros correctos | No disponible | Hugging Face (Qwen) |
| Modelos frontera alojados (dos probados, sin nombrar) | Propietarios | No disponible | No disponible | TEDS 0,88-0,92; 99,5-99,6% numeros correctos | Propietaria | APIs comerciales |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Valores bajo el encabezado incorrecto: en tablas dispersas con muchas celdas vacias y encabezados que abarcan varias filas puede colocar un valor bajo el encabezado equivocado u omitirlo (32 numeros en 4 de las 220 tablas).
- Imagenes muy pequenas: en tablas de 33 a 90 pixeles de altura malinterpreta digitos; 35 de los 37 errores de lectura de digitos ocurren en cuatro imagenes de ese tipo (los modelos frontera alojados tambien fallan en ellas).
- Menor precision numerica que modelos frontera: 98,2% frente a 99,5-99,6% en las mismas 220 tablas, aunque con TEDS superior.
- Convenciones de maquetacion de FinTabNet.c: el simbolo de moneda permanece en la celda de su importe y un encabezado que abarca varias filas es una celda combinada; a veces fusiona una columna de indice estrecha con la celda contigua o elimina una columna espaciadora vacia.
- Datos de entrenamiento estrechos: solo tablas recortadas de informes anuales del S&P 500; no probado en escaneos, fotos, paginas inclinadas, otros idiomas ni tablas fuera de finanzas.
- Una tabla recortada por imagen: no localiza tablas en una pagina; debe combinarse con un detector de tablas.
- Muestra de prueba pequena: 220 tablas, y las primeras 60 provienen de solo 14 empresas; dos o tres tablas dificiles mueven notablemente los porcentajes.
- Lento en portatil: mediana de 17 a 33 segundos por tabla en Apple M5 Pro y minutos para tablas muy largas (344 segundos para 67 filas).
- Prompt fijo: el adaptador se entreno con un prompt concreto; otra redaccion no esta probada.
- Ampliacion obligatoria de la imagen: debe duplicarse la anchura y altura con Lanczos; sin ello la precision cae drasticamente en tablas con muchas columnas.
- Limite de tokens: hay que permitir hasta 16.000 tokens nuevos; un limite menor trunca silenciosamente las tablas largas.
- Decodificacion greedy con el modo de razonamiento desactivado en la plantilla de chat; no se ha probado con otras configuraciones.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones anteriores aplican en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TextLayerAI/qwen3.5-9b-table-structure-recognition-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/bsmock/FinTabNet.c
- Adaptador previo de deteccion de firmas: https://huggingface.co/TextLayerAI/qwen3.5-9b-signature-detection-lora
