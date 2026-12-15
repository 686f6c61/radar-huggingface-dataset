# ThyaTechnology/clipseg-rd64

## Resumen

CLIPSeg RD64 refined es un modelo de segmentacion de imagenes de vocabulario abierto (open-vocabulary) desarrollado originalmente por CIDAS y empaquetado por ThyaTechnology como un export ONNX dividido en dos grafos: un codificador de texto y una red de mascaras. El modelo permite generar mascaras binarias a partir de una frase en lenguaje natural, sin necesidad de clases predefinidas, lo que lo hace adecuado para prototipado rapido y aplicaciones de segmentacion guiada por texto.

ThyaTechnology publica una version refinada y cuantizada del export de Xenova, orientada a ejecucion en dispositivo (on-device) mediante ONNX Runtime Web dentro de una PWA movil. El repositorio ocupa aproximadamente 0,1 GB e incluye los ficheros `clipseg_text.onnx` y `clipseg_mask.onnx` con hashes SHA-256 publicados. La licencia declarada es Apache 2.0, aunque el codigo original de Lüddecke y Ecker tiene una licencia separada que conviene revisar.

La relevancia actual reside en su enfoque ligero y ejecutable en navegador: permite segmentacion guiada por texto sin GPU dedicada ni servidor, a costa de una resolucion de entrada fija de 352 x 352 y de una precision limitada en fronteras y en consultas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIPSeg (encoder CLIP + decoder de mascaras), exportado a ONNX en dos grafos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto como frase corta; sin contexto conversacional) |
| Tipos de cuantizacion | INT8 (export cuantizado de Xenova) |
| Idiomas soportados | no disponible (la model card recomienda frases cortas en ingles) |
| Licencia | Apache 2.0 (el codigo original de CLIPSeg tiene licencia separada) |
| Formato de pesos | ONNX (`clipseg_text.onnx`, `clipseg_mask.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIPSeg propuesta por Lüddecke y Ecker: un codificador de texto basado en CLIP que proyecta la frase a un vector de 512 dimensiones, y un decoder de mascaras que combina esa proyeccion con las caracteristicas visuales para producir un mapa de logits por pixel. ThyaTechnology separa el grafo tras la proyeccion de texto, de modo que el vector de 512 dimensiones se alimenta directamente al grafo de imagen sin normalizacion adicional. La entrada visual es una imagen RGB redimensionada a 352 x 352, en formato NCHW, normalizada con medias (0.485, 0.456, 0.406) y desviaciones (0.229, 0.224, 0.225). Los valores de `logits` superiores a cero definen la region segmentada combinada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El export procede de la version cuantizada de Xenova del modelo `CIDAS/clipseg-rd64-refined`, y el script `export_open.py` permite regenerar los grafos. La innovacion practica del empaquetado es la division en dos grafos ONNX y el soporte de ejecucion en navegador mediante ONNX Runtime Web, con persistencia en IndexedDB.

## Capacidades

- Segmentacion de imagenes de vocabulario abierto a partir de una frase en lenguaje natural.
- Generacion de mascaras binarias combinadas a partir de un unico prompt de texto.
- Ejecucion en dispositivo (on-device) en navegador mediante ONNX Runtime Web.
- Procesamiento local sin envio de imagenes a servidor, con almacenamiento en IndexedDB.
- Soporte de entrada de imagen RGB a resolucion fija de 352 x 352.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Segmentacion interactiva en aplicaciones web: el modelo puede integrarse en una PWA para que el usuario escriba una frase como "blue bus" y obtenga la mascara de la region correspondiente sin backend, gracias a la ejecucion via ONNX Runtime Web.
- Prototipado de pipelines de vision por computador: util para validar rapidamente la separacion de objetos por texto antes de invertir en modelos mayores, con una resolucion de 352 x 352 suficiente para pruebas exploratorias.
- Edicion de imagen en cliente: permite aplicar mascaras guiadas por texto en herramientas de recorte o retoque que se ejecutan integramente en el navegador, evitando subir fotos a un servidor.
- Filtrado y anonimizacion basica de imagenes: la segmentacion por frase puede aislar regiones de interes (por ejemplo, vehiculos o personas) en flujos de preprocesado ligeros.
- Demostraciones educativas de vision-lenguaje: el modelo sirve para ilustrar el funcionamiento de la segmentacion open-vocabulary en cursos y talleres, con un coste de despliegue minimo.
- Benchmarking de inferencia en navegador: la pestana Benchmark de la demo de Thya permite medir el tiempo de cinco pasadas de imagen tras el calentamiento, util para evaluar el rendimiento de ONNX Runtime Web en distintos dispositivos.
- Analisis de imagenes en entornos con conectividad limitada: al ejecutarse en dispositivo y almacenar el modelo en IndexedDB, es viable en escenarios sin acceso a servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la pestana Benchmark de la demo mide cinco pasadas de imagen tras el calentamiento con una foto fija de calle y la frase "blue bus", excluyendo la codificacion del prompt, pero no se proporcionan cifras concretas de latencia ni de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y en navegador, con un repositorio de aproximadamente 0,1 GB.
- GPU recomendadas: no aplica para el caso de uso principal (on-device en navegador); no se especifican GPU para inferencia acelerada.
- Cabe en consumer GPU: si, dado el tamano reducido del export ONNX cuantizado, aunque no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime Web (demo movil de Thya), ONNX Runtime en general; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la model card solo describe el metodo de medicion en la pestana Benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/clipseg-rd64 | no disponible | 352 x 352 | no disponible | Apache 2.0 | ONNX en Hugging Face |
| CIDAS/clipseg-rd64-refined | no disponible | 352 x 352 | no disponible | Apache 2.0 | Hugging Face (modelo original) |
| Xenova/clipseg-rd64-refined | no disponible | 352 x 352 | no disponible | Apache 2.0 | ONNX cuantizado en Hugging Face |

La version de ThyaTechnology se diferencia del modelo original de CIDAS y del export de Xenova por la separacion en dos grafos ONNX (texto y mascara) y por su integracion en una PWA movil con almacenamiento en IndexedDB. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- La model card advierte de posibles falsos positivos, omisiones y fronteras aproximadas en las mascaras generadas.
- La resolucion de entrada esta fija en 352 x 352, lo que limita el detalle en objetos pequenos o imagenes de alta resolucion.
- Se recomienda usar frases cortas en ingles; el soporte multilingue no esta documentado.
- Los ejemplos incluidos son exploratorios y no establecen precision.
- La licencia Apache 2.0 aplica al empaquetado, pero el codigo original de CLIPSeg de Lüddecke y Ecker tiene una licencia separada que debe revisarse antes de uso comercial.
- El modelo solo admite fotos en la aplicacion movil; no se documenta soporte de video ni de otros formatos.
- No se proporcionan datos de sesgos, datos de entrenamiento ni evaluaciones formales, lo que dificulta valorar su comportamiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/clipseg-rd64
- Modelo original CIDAS: https://huggingface.co/CIDAS/clipseg-rd64-refined
- Export cuantizado de Xenova: https://huggingface.co/Xenova/clipseg-rd64-refined/blob/924dc94f85f58739f353f94258b33bc47eae4862/onnx/model_quantized.onnx
- Implementacion original de CLIPSeg: https://github.com/timojl/clipseg
- Demo movil de Thya: https://demo.thya-technology.com/mobile/
