# tobiaswuerth/sift-pp-doclayoutv4

## Resumen

`tobiaswuerth/sift-pp-doclayoutv4` es un empaquetado en ONNX del modelo de deteccion de layout documental `PaddlePaddle/PP-DocLayoutV4_safetensors`, preparado por el autor de `sift`, un motor de busqueda local. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los del modelo publicado por PaddlePaddle en la revision `129c3f7aa406953441d56d443ac6883733d69f24`, y el trabajo del autor consiste en reescribir la aritmetica del modelo como un unico grafo ONNX capaz de procesar de una a ocho paginas por inferencia.

El problema que resuelve es el de la lectura de paginas: localizar las regiones de un documento (texto, titulos, tablas, formulas, graficos e imagenes), clasificarlas por tipo y devolver su orden de lectura. Es la primera etapa de cualquier pipeline OCR o de extraccion documental, y la que determina la calidad de todo lo que viene despues. Su relevancia practica radica en que permite ejecutar el layout de PP-DocLayoutV4 fuera de PaddlePaddle, mediante ONNX Runtime, tanto en CPU como en GPU.

El repositorio ocupa 0,2 GB e incluye dos variantes del grafo: una en 32 bits para CPU y otra con pesos en 16 bits para GPU. El autor indica que el modelo base se distribuye bajo licencia Apache-2.0 y que este empaquetado no esta afiliado ni respaldado por el publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de deteccion de objetos (layout documental) de PaddlePaddle, exportado como grafo ONNX; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; procesa imagenes de pagina, no secuencias de texto) |
| Tipos de cuantizacion | Pesos en 32 bits (grafo CPU) y en 16 bits (grafo GPU); no se mencionan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`graphs.cpu/`, `graphs.gpu/`), acompanado de `package.json` y `reference.json` |
| Tamano del repositorio | 0,2 GB |
| Pipeline | object-detection |
| Revision del modelo base | `129c3f7aa406953441d56d443ac6883733d69f24` |
| Hash del paquete | `8c44206b517ab5e16cd768f534a45e21ca58c7eed4e95cd5d10f381ee068dd09` |
| Lote maximo | de 1 a 8 paginas por inferencia |

## Arquitectura y entrenamiento

El modelo base es `PaddlePaddle/PP-DocLayoutV4_safetensors`, un detector de layout documental de la familia PP-DocLayout de PaddlePaddle. Su tarea es devolver, para una imagen de pagina, las cajas de las regiones detectadas junto con su clase (texto, titulos, tablas, formulas, graficos, imagenes) y el orden de lectura. La informacion disponible no detalla el backbone, el numero de parametros ni la resolucion de entrada; `package.json` del paquete declara el lado de la imagen y los tipos de region, pero esos valores no se reproducen en la model card.

No hubo entrenamiento adicional: el autor indica explicitamente que los pesos no se reentrenaron. El empaquetador leyo los pesos del archivo publicado y escribio la aritmetica del modelo como un unico grafo ONNX para una a ocho paginas a la vez; para la variante GPU convirtio los pesos a 16 bits. Tampoco se mencionan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO, lo cual es coherente con que se trate de un modelo de vision y de un simple reempaquetado.

La innovacion practica del paquete es de despliegue, no de modelado: la inferencia se ejecuta con ONNX Runtime, el repositorio se descarga por nombre y cada archivo se verifica contra el checksum de la release, y cada carga se valida contra `reference.json`, que registra lo que el grafo de 32 bits detecta en una imagen de prueba. Esto da una comprobacion de integridad y de correccion funcional en el arranque.

## Capacidades

- Deteccion de regiones de pagina: texto, titulos, tablas, formulas, graficos e imagenes.
- Clasificacion de cada region detectada por tipo.
- Estimacion del orden de lectura de las regiones.
- Procesamiento por lotes de entre 1 y 8 paginas en una sola inferencia.
- Ejecucion en CPU con pesos de 32 bits y en GPU con pesos de 16 bits mediante ONNX Runtime.
- Verificacion de integridad por checksum y de correccion por comparacion con `reference.json`.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general, audio ni modo de pensamiento: es un detector, no un modelo generativo.
- No se declara soporte multilingue; el reconocimiento de texto (OCR) es una etapa posterior y distinta de este modelo.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo segmenta cada pagina escaneada en texto, titulos y tablas antes de pasar las regiones a un motor OCR, de modo que el OCR se aplica solo a las zonas de texto y no a imagenes o graficos.
- Extraccion de tablas en informes financieros: al identificar y aislar las regiones de tabla, se pueden enviar unicamente esas cajas a un extractor de tablas, reduciendo errores de maquetacion en el resultado final.
- Conversion de PDF a Markdown o HTML: el orden de lectura devuelto por el modelo permite reconstruir la secuencia de parrafos y titulos de un documento con maquetacion compleja.
- Indexacion para busqueda local: es el caso de uso declarado por `sift`; el modelo alimenta el lector de paginas de un motor de busqueda local que despues indexa el contenido extraido.
- Procesamiento de articulos cientificos: la deteccion de formulas y figuras como clases propias permite tratarlas de forma diferenciada (por ejemplo, conservar las formulas como imagen o aplicarles un OCR especifico).
- Pipeline por lotes en servidor: al aceptar de 1 a 8 paginas por inferencia, encaja en un servicio de digitalizacion masiva que procesa documentos completos en tandas, con la variante GPU para mayor rendimiento.
- Control de calidad previo en un pipeline OCR: al validar la carga contra `reference.json`, es posible detectar en el arranque una instalacion corrupta o un grafo mal exportado antes de procesar documentos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que `reference.json` contiene la salida del grafo de 32 bits sobre una imagen de prueba, que se usa como comprobacion de correccion y no como metrica de calidad. Tampoco se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- El repositorio completo ocupa 0,2 GB; el grafo de 32 bits (CPU) y el de 16 bits (GPU) se distribuyen por separado, por lo que en la practica solo se descarga la variante que se vaya a usar.
- VRAM estimada: no disponible de forma explicita. Con un paquete de 0,2 GB y pesos en 16 bits, el modelo es de talla pequena y cabe con holgura en cualquier GPU con unos pocos GB de memoria, pero no se publican cifras concretas.
- GPU recomendadas: no se especifican modelos. Cualquier GPU con soporte de ONNX Runtime en fp16 deberia ser suficiente, pero es una inferencia no confirmada por el autor.
- GPU de consumo: por el tamano del paquete, es razonable esperar que quepa en GPU de consumo tipo RTX 3060 o superiores, si bien no hay datos publicados que lo confirmen.
- CPU: existe una variante especifica de 32 bits para ejecucion en CPU, lo que permite despliegue sin GPU.
- Opciones de despliegue: ONNX Runtime es el unico runtime mencionado; el paquete esta pensado para el cargador de `sift`, que descarga el repositorio por nombre, verifica checksums y ejecuta los grafos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible (ni parametros, ni contexto, ni rendimiento de alternativas como otros detectores de layout de la familia PP-DocLayout o de otras familias). La unica comparacion posible es con el propio modelo base: `PaddlePaddle/PP-DocLayoutV4_safetensors` conserva los mismos pesos y requiere PaddlePaddle, mientras que este paquete ofrece los mismos pesos en ONNX, con variante fp16 para GPU, lote de hasta 8 paginas y verificacion por checksum, a cambio de no estar respaldado por el publicador original.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo nuevo: no se ha reentrenado, por lo que cualquier sesgo o limitacion del modelo base se hereda integramente.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un detector, el fallo tipico seria una deteccion erronea o una clasificacion de region incorrecta, no texto inventado.
- No hay informacion sobre el dominio de entrenamiento, la resolucion optima de entrada ni el comportamiento con documentos degradados, manuscritos o maquetaciones atipicas.
- Los idiomas soportados no estan disponibles; el modelo no reconoce texto, solo localiza regiones.
- La licencia Apache-2.0 se aplica al modelo base; el autor senala que el repositorio original no incluye ficheros `LICENSE` ni `NOTICE` y que los ha anadido aqui, nombrando publicador, revision y cambios. Es un punto a revisar si se necesita trazabilidad legal estricta en un producto comercial.
- El repositorio no esta afiliado ni respaldado por PaddlePaddle; la responsabilidad del empaquetado recae en el autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 30 de diciembre de 2026: es un artefacto recien publicado y sin validacion de la comunidad.
- El grafo GPU usa pesos en 16 bits, lo que puede introducir diferencias numericas frente a la salida de referencia del grafo de 32 bits; no se documenta el margen de tolerancia de esa comparacion.
- No se especifican requisitos de version de ONNX Runtime ni del conjunto de operadores, un caveat relevante para despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiaswuerth/sift-pp-doclayoutv4
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Proyecto sift: https://github.com/tobiaswuerth/sift
