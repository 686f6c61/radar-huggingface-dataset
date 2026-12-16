# TextLayerAI/qwen3.5-9b-table-grid-detection-lora

## Resumen

`TextLayerAI/qwen3.5-9b-table-grid-detection-lora` es un adaptador LoRA (PEFT) que convierte el modelo multimodal Qwen/Qwen3.5-9B en un detector de rejilla de tablas para documentos financieros. Dado un recorte de imagen con una sola tabla, el adaptador devuelve las coordenadas de filas, columnas, cabecera de columna, encabezados de fila y celdas combinadas, expresadas como cajas normalizadas de 0 a 1000 sobre la imagen. Lo publica TextLayerAI (TextLayer Labs) bajo licencia Apache 2.0.

Forma parte de una familia de adaptadores de tarea sobre el mismo modelo base: deteccion de firmas y reconocimiento de estructura de tabla (que devuelve HTML con texto), a los que se suma este, que aporta posiciones sin texto. El adaptador pesa aproximadamente 0,3 GB en el repositorio y se distribuye en formato safetensors para PEFT, con soporte adicional para MLX en Apple Silicon.

Su relevancia practica es concreta: el modelo base sin adaptador no produce respuestas utilizables en este formato (F1 de cajas 0,000 en 40 tablas de prueba), mientras que el adaptador alcanza un F1 de cajas de 0,964 en 100 tablas aleatorias de FinTabNet.c, lo que lo hace directamente desplegable en pipelines de extraccion documental financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B (modelo multimodal image-text-to-text) |
| Parametros totales | No disponible (adaptador de ~0,3 GB; parametros del modelo base no detallados en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre tablas en ingles de informes anuales del S&P 500) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); compatible con MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango sobre el modelo base Qwen/Qwen3.5-9B, un modelo multimodal con pipeline `image-text-to-text`. La tarea se formula como deteccion de objetos sobre la imagen de la tabla: el modelo genera un texto estructurado con el numero de filas y columnas, el numero de filas de cabecera, las coordenadas x de cada borde vertical, las coordenadas y de cada fila (precedidas por las primeras palabras de la fila como ancla posicional), la coordenada y del borde inferior, los indices de filas que actuan como encabezado de grupo y las celdas que abarcan varias filas o columnas.

El entrenamiento se realizo sobre el dataset bsmock/FinTabNet.c, compuesto por tablas recortadas de informes anuales de empresas del S&P 500. La evaluacion se hizo sobre 160 tablas del split de test de FinTabNet.c, con la garantia de que ninguna empresa de test aparece en entrenamiento y de que ninguna tabla de test se evaluo hasta finalizar el entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El prompt de entrada es fijo y el adaptador fue entrenado con esa redaccion exacta; no se han probado otras formulaciones.

## Capacidades

- Deteccion de la rejilla de una tabla en imagen: devuelve cajas para filas, columnas, cabecera de columna, encabezados de fila y celdas combinadas.
- Salida estructurada en texto con coordenadas normalizadas de 0 a 1000 sobre el ancho y alto de la imagen.
- Identificacion del numero de filas y columnas de la tabla y del numero de filas de cabecera.
- Deteccion de filas que actuan como encabezado de grupo (`projected`) y de celdas con spanning multi-fila o multi-columna.
- Anclaje posicional mediante las primeras palabras de cada fila (escritas con `#` por cada digito), que no se verifican y no sustituyen a una extraccion de texto.
- Capacidad multimodal heredada del modelo base (procesamiento de imagen y texto), aunque el adaptador solo ha sido entrenado y evaluado para la tarea de deteccion de rejilla.
- No soporta deteccion de tablas en una pagina completa: requiere un recorte con una sola tabla.

## Casos de uso

- Extraccion de estructura de tablas financieras en pipelines de document AI: el adaptador devuelve las coordenadas de filas, columnas y celdas combinadas de tablas de informes anuales, lo que permite reconstruir la rejilla y despues aplicar OCR por celda o emparejar con el adaptador de estructura de tabla para obtener el texto en HTML.
- Digitalizacion de estados financieros de empresas cotizadas: al estar entrenado sobre FinTabNet.c (informes anuales del S&P 500), encaja en flujos de ingestion de 10-K y similares donde las tablas tienen rejillas regulares y celdas combinadas frecuentes.
- Construccion de un pipeline hibrido tabla-imagen a tabla-estructurada: combinar este adaptador (posiciones) con `qwen3.5-9b-table-structure-recognition-lora` (HTML con texto) sobre el mismo modelo base permite obtener tanto la geometria como el contenido de cada celda con un unico modelo desplegado y dos adaptadores pequenos.
- Alimentacion de sistemas de extraccion de entidades financieras: las cajas de fila y columna sirven para segmentar la imagen y pasar cada celda a un OCR o a un modelo de comprension, reduciendo errores de lectura en tablas densas.
- Indexacion y busqueda sobre documentos escaneados: las coordenadas de cabecera y filas permiten asociar cada valor con su encabezado de columna, lo que facilita la generacion de registros clave-valor para busqueda posterior.
- Control de calidad y validacion de extracciones: la comparacion entre el numero de filas detectado y el esperado por reglas de negocio (por ejemplo, coherencia con el numero de periodos de un estado financiero) permite marcar tablas para revision humana; en la evaluacion, el adaptador acerto el numero de filas en 85 de 100 tablas aleatorias.
- Prototipado en portatiles Apple Silicon: la version MLX del adaptador funciona en un Apple M5 Pro con una mediana de 8 a 10 segundos por tabla, lo que permite validar la tarea antes de desplegar en GPU en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de FinTabNet.c (160 tablas, empresas no vistas en entrenamiento). Una caja se considera correcta con IoU >= 0,5; el Box F1 se calcula sobre todas las cajas de todas las tablas del conjunto.

| Conjunto de test | Tablas | Cajas | Box F1 | Filas | Columnas | Cabecera de columna | Celdas combinadas | Encabezados de fila | Tablas con numero de filas correcto |
|---|---|---|---|---|---|---|---|---|---|
| 100 aleatorias (44 empresas) | 100 | 1.796 | 0,964 | 0,969 | 0,981 | 0,984 | 0,906 | 0,825 | 85 de 100 |
| 60 con 7 o mas columnas (36 empresas) | 60 | 1.469 | 0,931 | 0,957 | 0,991 | 0,958 | 0,703 | 0,636 | 41 de 60 |

Comparativa con el mismo modelo base sin adaptador, sobre las primeras 40 de las 100 tablas aleatorias, con el mismo prompt y tamano de imagen:

| Medida | Este adaptador | Modelo base sin adaptador |
|---|---|---|
| Box F1 | 0,972 | 0,000 |
| Respuestas utilizables | 40 de 40 | 0 de 40 |
| Tablas con numero de filas correcto | 32 de 40 | 0 de 40 |

Preguntando de forma mas simple (bordes de la rejilla en JSON con imagenes a tamano original), el modelo base obtuvo Box F1 0,18 sobre 40 tablas de validacion y respuestas utilizables en 22 de ellas.

Rendimiento por tamano de tabla (datos del autor):

| Subconjunto | Box F1 |
|---|---|
| Tablas de 10 filas o menos | 0,979 (100 aleatorias) / 0,945 (60 anchas) |
| Tablas de 21 filas o mas | 0,917 (10 tablas) / 0,862 (4 tablas) |

Diferencias entre runtimes: los resultados anteriores son de la copia MLX en Apple M5 Pro; los mismos pesos con transformers y PEFT obtuvieron 0,963 en las 100 tablas aleatorias y 0,930 en las 60 anchas. El adaptador dio respuesta utilizable en 159 de las 160 tablas y acerto todas las cajas en 72 de las 100 y 25 de las 60. La caja de la tabla completa fue correcta en las 159 respuestas utilizables. Son muestras puntuadas con scripts propios del autor, no el conjunto de test completo de FinTabNet ni una entrada en leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa ~0,3 GB; el requisito dominante es el del modelo base Qwen/Qwen3.5-9B, que no se detalla en la informacion.
- GPU recomendadas: no disponibles. El autor solo reporta mediciones en Apple M5 Pro con MLX.
- Cabe en GPU de consumo: no disponible como dato verificado; depende del modelo base.
- Opciones de despliegue: transformers + PEFT (verificado por el autor, 0,963 y 0,930 de Box F1) y MLX en Apple Silicon (0,964 y 0,931). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 8 a 10 segundos por tabla en Apple M5 Pro con MLX, hasta 50 segundos en las tablas mas largas. No se publican datos de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TextLayerAI/qwen3.5-9b-table-grid-detection-lora | LoRA sobre Qwen3.5-9B | Adaptador ~0,3 GB; base no disponible | No disponible | Box F1 0,964 (100 tablas) y 0,931 (60 anchas) | Apache 2.0 | Hugging Face, PEFT y MLX |
| Qwen/Qwen3.5-9B sin adaptador | Modelo base multimodal | No disponible | No disponible | Box F1 0,000 con el prompt de la tarea; 0,18 con prompt JSON simplificado | No disponible en la informacion | Hugging Face |
| TextLayerAI/qwen3.5-9b-table-structure-recognition-lora | LoRA sobre Qwen3.5-9B, salida HTML | Adaptador; base no disponible | No disponible | No disponible en la informacion | Apache 2.0 segun la informacion del autor | Hugging Face |
| TextLayerAI/qwen3.5-9b-signature-detection-lora | LoRA sobre Qwen3.5-9B, deteccion de firmas | Adaptador; base no disponible | No disponible | No disponible en la informacion | Apache 2.0 segun la informacion del autor | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros detectores de rejilla de tablas (por ejemplo, modelos especializados en estructura de tabla) ni de sus cifras en FinTabNet.c.

## Limitaciones y advertencias

- Tablas largas: en tablas de 21 filas o mas el Box F1 baja a 0,917 (10 tablas) y 0,862 (4 tablas), frente a 0,979 y 0,945 en tablas de 10 filas o menos. Cuando falla el numero de filas casi siempre omite filas (13 de 14 casos en las 100 aleatorias y 18 de 19 en las 60 anchas), y en la mayoria de esos casos yerra por una sola fila.
- Encabezados de fila y celdas combinadas: se detectan peor que filas y columnas, y especialmente en tablas anchas (0,636 y 0,703).
- La imagen debe ampliarse: una fila de estas tablas mide unos 16 pixeles de alto, menos que un parche del modelo. El autor recomienda ampliar a tres veces el ancho y alto (Lanczos) o hasta dos millones de pixeles; a tamano original una version anterior repartia las filas de forma uniforme.
- Rejilla estricta: todas las filas tienen el ancho de la tabla y todas las columnas su altura, tal como etiqueta FinTabNet.c. No describe tablas que no sean una rejilla ni filas solapadas.
- Una sola tabla recortada por imagen: no localiza tablas en una pagina; hay que combinarlo con un detector de tablas.
- Posiciones, no texto: las palabras que escribe junto a cada fila son solo un ancla posicional y no se han verificado. Para el texto hay que usar el adaptador de reconocimiento de estructura de tabla.
- Datos de entrenamiento estrechos: tablas recortadas de informes anuales del S&P 500. Sin probar en escaneos, fotos, paginas inclinadas, otros idiomas ni tablas fuera de finanzas.
- Muestra de test pequena: 160 tablas; dos o tres tablas dificiles mueven las cifras de forma apreciable y las tablas largas son solo 14.
- Prompt fijo: el adaptador se entreno con una redaccion exacta del prompt; otras formulaciones no estan probadas.
- Velocidad: mediana de 8 a 10 segundos por tabla en Apple M5 Pro con MLX y hasta 50 segundos en las mas largas; no hay datos de latencia en GPU.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B, que no se detallan en la informacion.
- Riesgo de alucinacion: el modelo puede generar coordenadas o numeros de fila plausibles pero incorrectos; en la evaluacion erro el numero de filas en 15 de 100 tablas aleatorias y 19 de 60 anchas, por lo que conviene validar la salida en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TextLayerAI/qwen3.5-9b-table-grid-detection-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador de deteccion de firmas: https://huggingface.co/TextLayerAI/qwen3.5-9b-signature-detection-lora
- Adaptador de reconocimiento de estructura de tabla: https://huggingface.co/TextLayerAI/qwen3.5-9b-table-structure-recognition-lora
- Dataset FinTabNet.c: https://huggingface.co/datasets/bsmock/FinTabNet.c
