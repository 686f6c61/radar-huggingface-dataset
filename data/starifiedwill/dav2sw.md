# starifiedwill/DAV2SW

## Resumen

DAV2SW es un empaquetado en formato ONNX del modelo Depth Anything V2 Small (pesos `depth_anything_v2_vits.pth`, commit `a561b849`) preparado para ejecutarse en el navegador del visitante mediante ONNX Runtime Web. No es una publicacion oficial de los autores originales de Depth Anything V2: el modelo y sus pesos pertenecen a sus creadores, y lo unico nuevo es el empaquetado. El objetivo es permitir la estimacion de profundidad monoculo directamente en el cliente, de modo que la imagen analizada nunca abandona el dispositivo del usuario.

El modelo resuelve la tarea de estimacion de profundidad relativa a partir de una unica imagen RGB. La arquitectura subyacente es la variante Small de Depth Anything V2, basada en un encoder ViT-S (Vision Transformer Small, 384 dimensiones de embedding) con un decodificador de profundidad densa. Con unos 24,6 millones de parametros y un contexto de parches fijo por imagen (por ejemplo, rejilla de 37 x 37 para una entrada de 518 pixeles de lado corto), esta pensado para inferencia ligera en hardware modesto.

Su relevancia actual reside en el formato: al estar exportado a ONNX con el tamano de imagen libre y los pesos almacenados en float16 (divididos en cinco fragmentos binarios), permite desplegar estimacion de profundidad en aplicaciones web sin backend de inferencia. Es un caso practico de privacidad por diseno: el procesamiento ocurre en el navegador y la foto no se transmite a ningun servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S) con decodificador de profundidad densa (Depth Anything V2 Small) |
| Parametros totales | 24.183.040 valores de pesos (aprox. 24,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); rejilla de parches de 37 x 37 para entrada de 518 px de lado corto |
| Tipos de cuantizacion | pesos en float16 en disco, expandidos a float32 en tiempo de ejecucion (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`graph.onnx`) con datos externos en binarios float16 (`weights-0.bin` a `weights-4.bin`), mas `manifest.json` con SHA-256 de cada fichero |

## Arquitectura y entrenamiento

El modelo es la variante Small de Depth Anything V2, un transformer de vision con encoder ViT-S de 384 dimensiones y 12 capas (arquitectura estandar de ViT-Small), acoplado a un decodificador DPT que produce un mapa de profundidad densa a la resolucion de entrada. La entrada se prepara segun el codigo de los autores: lado corto redimensionado a 518 pixeles, cada lado multiplo de 14, redimensionado cubico y normalizacion con media y desviacion de ImageNet. La salida es profundidad relativa (mayor valor indica mayor cercania) a la resolucion de la imagen alimentada.

El empaquetado introduce dos cambios respecto a la publicacion original. Primero, la exportacion a ONNX deja libre el tamano de imagen y convierte las posiciones de los parches en una segunda entrada (`pos`, de forma `[1, 1 + filas x columnas, 384]`), porque los autores las redimensionan en Python puro y una exportacion directa las fijaria a un unico tamano; para rejillas distintas de 37 x 37, la parte de los parches se redimensiona de forma cubica con el factor de recuento de parches mas 0,1. Segundo, los pesos se almacenan en float16 en lugar de float32 para reducir a la mitad la descarga (49.418.240 bytes en cinco fragmentos, expandidos a 96.732.160 bytes en float32). La diferencia de profundidad frente al codigo original es como maximo 0,0094 del rango de profundidad de una imagen (media maxima 0,0007).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre si hubo etapas de ajuste fino con datos sinteticos o reales en esta ficha; esos detalles pertenecen a la publicacion original de Depth Anything V2 y no se incluyen en la informacion proporcionada.

## Capacidades

- Estimacion de profundidad relativa monoculo a partir de una imagen RGB.
- Inferencia en navegador mediante ONNX Runtime Web, sin backend de servidor.
- Procesamiento local: la imagen no abandona el dispositivo del visitante.
- Entrada de imagen de tamano libre (lado corto normalizado a 518 px, lados multiplos de 14).
- Salida de mapa de profundidad denso a la resolucion de la imagen de entrada.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Edicion fotografica en el navegador: aplicar desenfoque de fondo selectivo o bokeh sintetico usando el mapa de profundidad generado localmente, sin subir la foto a un servidor.
- Realidad aumentada web: colocar objetos virtuales en una escena capturada por la camara del navegador, usando la profundidad relativa para ocluir correctamente los objetos segun su distancia.
- Herramientas de accesibilidad: generar descripciones de relieve o mapas de profundidad para personas con discapacidad visual, procesando la imagen en el propio dispositivo.
- Prototipado rapido de pipelines 3D: extraer mapas de profundidad para reconstruccion aproximada de escenas o generacion de mallas en demos web sin infraestructura de GPU.
- Aplicaciones de privacidad sensible: analisis de imagenes medicas, documentos o fotos personales en los que el cumplimiento normativo exige que los datos no salgan del cliente.
- Filtros y efectos en tiempo real en aplicaciones web de videollamada o streaming, usando la profundidad para segmentar primer plano y fondo.
- Educacion y demos interactivas: mostrar en el navegador como funciona un modelo de profundidad sin necesidad de instalar dependencias ni disponer de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos expandidos a float32 ocupan 96.732.160 bytes (aprox. 92 MB) mas el grafo y activaciones, por lo que el consumo de memoria es modesto.
- GPU recomendadas: no disponible; al ejecutarse en navegador mediante ONNX Runtime Web, puede usar WebGPU o WebGL segun el runtime y el navegador.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo (aprox. 24,6 M de parametros); no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime Web en navegador; el grafo ONNX tambien podria ejecutarse con otros runtimes compatibles con ONNX, aunque no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DAV2SW (este) | aprox. 24,6 M | imagen de tamano libre, lado corto 518 px | Apache 2.0 | ONNX + binarios float16 | Empaquetado para navegador, no oficial |
| Depth Anything V2 Small (original) | aprox. 24,6 M | imagen de tamano libre, lado corto 518 px | Apache 2.0 | PyTorch (`.pth`) | Publicacion oficial de los autores |
| Depth Anything V2 Base / Large | no disponible | no disponible | no comercial (segun la model card) | PyTorch | Modelos mayores de los autores, no incluidos aqui |
| Otros estimadores de profundidad monoculo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es una publicacion oficial: el modelo y los pesos son de los autores de Depth Anything V2; solo el empaquetado es nuevo.
- La licencia Apache 2.0 corresponde al modelo Small; los modelos mayores de Depth Anything V2 estan bajo licencia no comercial y no estan incluidos.
- La profundidad es relativa, no metrica: los valores no representan distancias absolutas en metros.
- La precision se degrada respecto al original por el almacenamiento en float16 (diferencia maxima de 0,0094 del rango de profundidad, media maxima 0,0007).
- El rendimiento en navegador depende de la disponibilidad de WebGPU/WebGL y del hardware del visitante; no se documentan latencias.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especificos (imagenes medicas, nocturnas, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que los binarios no estan completamente subidos o que la metadata no refleja el contenido real; conviene verificar la integridad con los SHA-256 del `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/starifiedwill/DAV2SW
- Repositorio oficial de Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
