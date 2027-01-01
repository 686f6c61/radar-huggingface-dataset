# syncrea/stillscan-page-detector

## Resumen
stillscan-page-detector es un modelo de deteccion de keypoints disenado para localizar las cuatro esquinas de una pagina dentro de una fotografia e indicar si hay una pagina presente. Lo desarrolla syncrea como modelo por defecto de stillscan, un escaneador de documentos que funciona integramente en el navegador sin enviar imagenes a ningun servidor. El modelo esta pensado para ejecutarse en un telefono, por lo que su huella es minima: el archivo ONNX ocupa alrededor de 1 MB y la entrada se reduce a 256 x 256 pixeles.

Su relevancia practica radica en que resuelve una etapa critica de los pipelines de escaneo movil, la deteccion y el recorte perspectivo de la pagina, con un coste computacional apto para inferencia en cliente. El modelo fue entrenado desde pesos aleatorios unicamente con imagenes sinteticas generadas por el propio proyecto, sin fotografias reales de documentos en el conjunto de entrenamiento. La salida no son coordenadas finales sino mapas de calor por esquina mas una probabilidad global de presencia de pagina, que un postprocesado deterministico convierte en cuatro puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (no se detalla la topologia exacta en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 256 x 256 pixeles) |
| Tipos de cuantizacion | Pesos mixtos: la mitad almacenados en 4 bits y la otra mitad en 8 bits; se convierten a float32 al cargar el archivo |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (archivo de ~1 MB) |

## Arquitectura y entrenamiento
El modelo es una red de deteccion de keypoints que opera sobre una imagen RGB de 1 x 3 x 256 x 256 (valores normalizados entre 0 y 1, sin normalizacion adicional). Produce dos salidas float32: `heatmaps`, de forma 1 x 4 x 128 x 128, con un mapa de calor por esquina (superior izquierda, superior derecha, inferior derecha e inferior izquierda), y `page`, de forma 1 x 1, con la probabilidad de que haya una pagina en la imagen. Los pesos se almacenan en precision mixta de 4 y 8 bits y se expanden a float32 en tiempo de carga, una eleccion de compresion que explica el tamano de aproximadamente 1 MB del archivo.

El entrenamiento se realizo desde pesos aleatorios con un dataset completamente sintetico: documentos ficticios sobre superficies fotografiadas, con iluminacion simulada, renderizados durante el propio entrenamiento. Se ejecutaron 300.000 pasos repartidos en tres tandas con 128 imagenes cada una, aproximadamente diez horas sobre una unica RTX 5090. No se emplearon fotografias reales de paginas en el entrenamiento ni datos de SmartDoc, aunque lo observado en SmartDoc con versiones previas guio la seleccion de escenas a renderizar.

El modelo no devuelve las esquinas finales: el postprocesado recomendado (implementado en `page_detector.py`) anade un margen del 15 % del lado largo continuando los pixeles del borde, redimensiona a 256 x 256 ignorando proporciones con promedio de pixeles, declara pagina presente si `page` >= 0.5 y todos los mapas superan 0.3, y toma como esquina el centro ponderado por valores de la mayor region conectada por encima de 0.3. El pixel `i` del heatmap cubre la posicion `(i + 0.5) / 128`.

## Capacidades
- Deteccion de las cuatro esquinas de una pagina en una imagen, en orden horario desde la esquina superior izquierda tal como aparece en la foto (no detecta la orientacion del texto).
- Clasificacion binaria de presencia de pagina mediante la salida `page`.
- Inferencia en navegador y en dispositivos moviles, con un modelo de ~1 MB y entrada de 256 x 256.
- Postprocesado determinista documentado para obtener coordenadas precisas a partir de los mapas de calor.
- Soporte nativo en Python via ONNXRuntime y en JavaScript/TypeScript via el paquete npm `@syncrea/stillscan-model`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision semantica, tool calling ni agentes: es un modelo puramente geometrico de keypoint detection.

## Casos de uso
- Escaneo de documentos en el navegador: un usuario fotografia una pagina con el movil y el modelo localiza las esquinas para aplicar despues una transformacion de perspectiva; todo el proceso ocurre en el dispositivo, lo que evita subir datos sensibles a un servidor.
- Digitalizacion de facturas y recibos en aplicaciones web: integrado en un pipeline de camara, permite recortar cada documento antes de enviarlo a un OCR, reduciendo el ruido de fondo y mejorando la tasa de reconocimiento.
- Captura de apuntes y libros en movilidad: la ventana de entrada de 256 x 256 y el coste de 22 ms por inferencia en Chromium con un solo hilo permiten procesar fotogramas de video en tiempo casi real sobre hardware modesto.
- Automatizacion de archivo documental en lotes: procesando fotografias de archivo con un script Python (`page_detector.py`), se pueden obtener las coordenadas normalizadas de cada pagina como paso previo al recorte y almacenamiento.
- Integracion en aplicaciones Electron o PWA sin backend: el peso de 1 MB y la licencia MIT permiten incluirlo directamente en el bundle de la aplicacion y distribuirlo sin infraestructura de inferencia.
- Demo y validacion rapida con optimizacion de margen: en escenarios simulados, el postprocesado con 15 % de margen elevo la proporcion de paginas correctas del 82 % al 99,5 % con 200 fotos simuladas, lo que lo hace util como componente base en pruebas automatizadas de pipelines de escaneo.

## Benchmarks y rendimiento
Criterio de exito: solapamiento (IoU) con la pagina real superior a 0,9. Las cifras se midieron sin el margen adicional de postprocesado.

| Prueba | Imagenes | Este modelo | DocAligner (lcnet100) |
|---|---|---|---|
| SmartDoc, fotogramas de video reales | 24.889 | 97,9 % | 99,9 % |
| De estos, paginas sobre pila de hojas blancas | 2.577 | 80,7 % | 100 % |
| Escenas simuladas con otro renderizador | 400 | 100 % | 98,8 % |
| Tiempo por ejecucion en Chromium de escritorio, 1 hilo | no aplica | 22 ms | 52 ms |

Notas de interpretacion: DocAligner se entreno con SmartDoc, por lo que sus resultados en ese conjunto no indican generalizacion a fotos nuevas. En 180 imagenes simuladas de hasta 640 pixeles, `page_detector.py` ofrece exactamente las mismas esquinas que el escaneador; en 60 imagenes mayores ambos coincidieron en 27 paginas, la mitad dentro del 0,04 % del lado largo de la imagen.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX ocupa ~1 MB y la entrada es de 256 x 256, por lo que la memoria de trabajo es minima (float32 en carga).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En la documentacion del proyecto la referencia de rendimiento es Chromium de escritorio con un solo hilo (22 ms por ejecucion).
- Compatibilidad con GPU de consumo: si, cualquier GPU de consumo o incluso la CPU de un telefono son suficientes.
- Opciones de despliegue: ONNXRuntime en Python (>= 1.23.2), ONNXRuntime Web o el paquete npm `@syncrea/stillscan-model` en el navegador; tambien puede ejecutarse en un entorno Node o empaquetado en aplicaciones de escritorio.
- Latencia y throughput estimados: 22 ms por ejecucion en Chromium de escritorio con 1 hilo (frente a 52 ms de DocAligner en la misma prueba). No se proporcionan mediciones en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (IoU > 0,9) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stillscan-page-detector | no disponible (~1 MB ONNX) | 256 x 256 pixeles | SmartDoc 97,9 %; simulado 100 %; 22 ms/ejec. | MIT | Hugging Face y npm |
| DocAligner (lcnet100) | no disponible | no disponible | SmartDoc 99,9 %; simulado 98,8 %; 52 ms/ejec. | no disponible en la informacion | GitHub (DocsaidLab) |

No se han identificado en la informacion proporcionada otros modelos comparables en la misma categoria.

## Limitaciones y advertencias
- El entrenamiento no incluyo ninguna fotografia real de paginas; todo es sintetico, lo que puede provocar una brecha de dominio frente a fotografias de camara en condiciones no representadas.
- Paginas sobre una pila de hojas blancas: puede confundir una esquina con la hoja inferior (80,7 % de acierto en SmartDoc frente a 100 % de DocAligner).
- Barras estrechas de color a lo largo de un borde pueden interpretarse como el escritorio y recortarse; en paginas renderizadas con una barra del 3 al 8 % de la altura sobre un escritorio de color casi igual, ocurrio en el 52,2 % de los casos (DocAligner: 74,5 %).
- Paginas muy luminosas que casi llenan la imagen pueden no detectarse.
- Solo detecta una pagina por imagen: dispone de un unico mapa de calor por esquina y no esta disenado para varias paginas.
- No determina la orientacion del texto; las esquinas se devuelven en sentido horario segun la imagen.
- Es una version temprana, identica al archivo del paquete `@syncrea/stillscan-model` en npm.
- El postprocesado de Python `page_detector.py` no incluye el ajuste fino de esquinas a los bordes del papel que realiza el escaneador completo, por lo que sus coordenadas son menos precisas que las de stillscan.
- No se han publicado datos de sesgos, alucinacion o restricciones de uso comercial mas alla de la licencia MIT; al ser un modelo de vision sobre documentos, la privacidad de los datos depende de donde se ejecute la inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/syncrea/stillscan-page-detector
- Repositorio del escaneador: https://github.com/syncrea/stillscan
- Demo: https://stillscan.syncrea.ch
- Paquete npm del modelo: https://www.npmjs.com/package/@syncrea/stillscan-model
- Informe completo de entrenamiento y pruebas: https://github.com/syncrea/stillscan/blob/main/training/reports/balanced.md
- Modelo comparable DocAligner: https://github.com/DocsaidLab/DocAligner
- Archivo Python de referencia: https://huggingface.co/syncrea/stillscan-page-detector/blob/main/page_detector.py
