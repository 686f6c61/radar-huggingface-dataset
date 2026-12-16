# WhiteHades/manga-ocr-browser

## Resumen

manga-ocr-browser es un paquete de modelos ONNX publicados por WhiteHades, pensado para que la aplicacion de lectura readest cargue en el navegador la deteccion y el reconocimiento de texto de manga y paginas escaneadas. No es un modelo entrenado desde cero: agrupa en una revision fijada el detector de lineas Kellenok PP-OCRv6 manga v0.3 y tres lectores de linea (CJK japones/chino, tailandes y tamil) derivados de PP-OCRv6 manga y PP-OCRv5 mobile.

El objetivo es practico: ofrecer un pipeline OCR ligero, ejecutable con ONNX Runtime Web o ONNX Runtime, con pesos en float16 que se convierten a float32 al cargar, lo que reduce a la mitad el tamano de cada archivo respecto a los modelos de origen. El repositorio ocupa 0,3 GB en total y los modelos individuales van de 1,0 MB (detector) a 10,7 MB (lector CJK).

Su relevancia actual es acotada: se trata de un empaquetado de inferencia para navegador, con licencia Apache 2.0, orientado a un caso de uso concreto (lectura de manga en cliente) y sin datos publicados de benchmarks ni de rendimiento fuera de las pruebas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos ONNX de deteccion de texto y reconocimiento de linea basados en la familia PP-OCR) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen `[batch, 3, 48, width]`) |
| Tipos de cuantizacion | Pesos almacenados en float16 y convertidos a float32 en carga; computo en float32 |
| Idiomas soportados | Japones, chino, tailandes y tamil (la etiqueta de idioma del repo solo indica `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) con diccionarios de caracteres por lector |

Detalle de componentes:

| Ruta | Modelo | Uso | Tamano |
|---|---|---|---|
| `det/manga_det.onnx` | Kellenok PP-OCRv6 manga v0.3 | Deteccion de lineas de texto en manga y paginas escaneadas | 1,0 MB |
| `rec/cjk/` | Kellenok PP-OCRv6 manga v0.3 | Reconocimiento de lineas en japones y chino | 10,7 MB |
| `rec/th/` | PaddlePaddle PP-OCRv5 mobile, tailandes | Reconocimiento de lineas en tailandes | 4,0 MB |
| `rec/ta/` | PaddlePaddle PP-OCRv5 mobile, tamil | Reconocimiento de lineas en tamil | 4,0 MB |

## Arquitectura y entrenamiento

El paquete combina un detector de lineas de texto y lectores de linea independientes, todos exportados a ONNX. El detector localiza las lineas de texto sobre la pagina; cada lector recibe recortes de linea con forma `[batch, 3, 48, width]`, normalizados en float32 al rango de menos 1 a 1 y en orden de canales BGR. La decodificacion es CTC: cada paso cubre 8 pixeles de ancho, la clase 0 es el blank de CTC, se eliminan repeticiones y blanks y cada clase `n` se mapea a la linea `n` del diccionario, reservando la clase posterior a la ultima linea para el espacio.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el proceso de entrenamiento de los modelos de origen; el autor solo indica que los pesos se derivan de Kellenok PP-OCRv6 manga v0.3 y de PaddlePaddle PP-OCRv5 mobile. Las modificaciones documentadas son dos: almacenamiento en float16 con conversion a float32 en carga (aproximadamente la mitad del tamano original) y salida reducida a la clase mas probable (`ids`) y su probabilidad (`probs`) por paso, en lugar de la distribucion completa. En el lector CJK esto supone 2 valores por paso frente a 19.055, con una mejora declarada de aproximadamente 1,2x por pagina en GPU al reducir el trafico hacia CPU. El autor afirma que el reconocimiento en japones, chino, tailandes y tamil es equivalente al de los archivos de origen en las paginas de prueba de readest.

## Capacidades

- Deteccion de lineas de texto en paginas de manga y paginas escaneadas.
- Reconocimiento de texto en japones y chino mediante el lector CJK.
- Reconocimiento de texto en tailandes y tamil mediante lectores dedicados.
- Ejecucion en navegador con ONNX Runtime Web y en servidor o escritorio con ONNX Runtime.
- Salida CTC con identificadores de clase y probabilidades por paso, adecuada para umbralizar confianza por caracter.
- No es un modelo generativo: no tiene tool calling, modo de razonamiento, capacidades de agente ni comprension de imagen mas alla del OCR.

## Casos de uso

- Lectura de manga en navegador: readest carga el detector y el lector CJK en el cliente y superpone el texto reconocido sobre la pagina, sin enviar imagenes a un servidor; el paquete completo de deteccion mas CJK ronda los 12 MB.
- Traduccion asistida de manga japones: el detector segmenta las lineas y el lector CJK devuelve el texto japones con probabilidades, que pueden filtrarse por umbral antes de pasar a un traductor.
- Digitalizacion de paginas escaneadas en aplicaciones web: el detector de 1,0 MB permite localizar lineas en el navegador y decidir que regiones enviar a un OCR de mayor calidad en servidor.
- Procesamiento de documentos en tailandes o tamil: los lectores PP-OCRv5 mobile de 4,0 MB cubren lineas en esos idiomas con un coste de descarga bajo para aplicaciones web o moviles.
- Indexacion y busqueda de texto en archivos de comics: el OCR en cliente permite construir un indice local de texto por pagina para busqueda dentro de la biblioteca del usuario.
- Extraccion de texto para accesibilidad: superponer capas de texto seleccionable y compatible con lectores de pantalla sobre paginas escaneadas, usando las probabilidades por caracter para marcar zonas de baja confianza.
- Filtrado previo en pipelines de vision: usar la deteccion de lineas como etapa barata para descartar paginas sin texto antes de invocar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es una mejora de aproximadamente 1,2x por pagina en GPU en el lector CJK, atribuida a la reduccion de la salida de 19.055 valores a 2 por paso, y la equivalencia de calidad de reconocimiento con los modelos de origen en las paginas de prueba de readest. No hay cifras de exactitud, precision ni throughput publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos son pequenos (1,0 MB el detector, 10,7 MB el lector CJK, 4,0 MB cada lector tailandes y tamil) y caben con holgura en cualquier GPU consumer; el computo se realiza en float32.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, cualquier GPU con soporte de ONNX Runtime es suficiente; el autor menciona GPU en sus mediciones de velocidad.
- Ejecucion en CPU y en navegador: es el escenario principal, mediante ONNX Runtime Web en el cliente.
- Opciones de despliegue: ONNX Runtime Web y ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles salvo la mejora relativa de 1,2x por pagina en GPU para el lector CJK.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| WhiteHades/manga-ocr-browser | Paquete ONNX de deteccion y reconocimiento | ja, zh, th, ta | 0,3 GB el repo; 1,0 a 10,7 MB por componente | Apache 2.0 | Pesos en float16, salida CTC reducida, orientado a navegador |
| Kellenok/PP-OCRv6_manga | Modelo de origen (detector y lector CJK) | ja, zh | No disponible | No disponible en la informacion proporcionada | Base del detector y del lector CJK; sin las modificaciones de empaquetado |
| PaddlePaddle PP-OCRv5 mobile (th, ta) | Lectores de linea de origen | th, ta | No disponible | No disponible en la informacion proporcionada | Base de los lectores tailandes y tamil |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre si.

## Limitaciones y advertencias

- Solo se documentan cuatro idiomas (japones, chino, tailandes y tamil); no hay soporte declarado para otros.
- La etiqueta de idioma del repositorio solo indica `ja`, aunque la model card declara `ja`, `zh`, `th` y `ta`; conviene verificar el comportamiento real por idioma.
- No hay benchmarks publicados: la equivalencia de calidad con los modelos de origen se basa en las paginas de prueba del autor y no en una evaluacion independiente.
- El paquete esta pensado para un caso de uso concreto (readest) y una revision fijada; no se documenta una API generica ni garantias de estabilidad entre revisiones.
- Las revisiones anteriores contenian exportaciones de mangaocr; la revision `409d69b73523c5555edd8ab885dac7ab2cb7a467` aun las conserva, por lo que hay que fijar la revision al integrar.
- La licencia Apache 2.0 se mantiene en modelos y diccionarios, pero se exige conservar `LICENSE` y `NOTICE` con la atribucion y los cambios realizados.
- El reconocimiento depende de la calidad de la deteccion previa de lineas; lineas muy inclinadas, verticales o con arte superpuesto pueden degradar el resultado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WhiteHades/manga-ocr-browser
- Proyecto readest: https://github.com/readest/readest
- Modelo base del detector y lector CJK: https://huggingface.co/Kellenok/PP-OCRv6_manga
- Modelo base del lector tailandes: https://huggingface.co/PaddlePaddle/th_PP-OCRv5_mobile_rec_onnx
- Modelo base del lector tamil: https://huggingface.co/PaddlePaddle/ta_PP-OCRv5_mobile_rec_onnx
