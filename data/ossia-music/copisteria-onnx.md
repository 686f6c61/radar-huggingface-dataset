# ossia-music/copisteria-onnx

## Resumen

Copisteria ONNX es un conjunto de tres grafos ONNX en FP32 exportados a partir del modelo Copista-28M y del modelo de evidencias Copisteria, ambos desarrollados por KobiMusic y empaquetados por Ossia para su uso en pipelines de reconocimiento optico de partituras (OMR, optical music recognition). No se trata de un modelo generativo autonomo, sino de componentes de un sistema mayor: la red troncal detecta objetos musicales sobre la imagen, el verificador clasifica candidatos y el grafo de evidencias produce predicciones semanticas contextuales. El resultado final en MusicXML lo construye el codigo del llamante.

El modelo base, Copista-28M, tiene aproximadamente 28 millones de parametros, lo que lo situa en la categoria de modelos ligeros orientados a inferencia en CPU. La exportacion a ONNX busca facilitar el despliegue multiplataforma mediante ONNX Runtime, eliminando la dependencia de PyTorch en produccion. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

La relevancia actual reside en que el OMR sigue siendo una tarea con pocas soluciones abiertas y ligeras. Este paquete ofrece grafos verificados con sumas de comprobacion SHA-256 publicadas y comparaciones numericas frente a PyTorch, lo que facilita la auditoria y la integracion en herramientas de edicion musical, digitalizacion de archivos o investigacion musicologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales y de evidencia exportadas a ONNX (opset 17); arquitectura interna exacta no disponible |
| Parametros totales | 28M (modelo base Copista-28M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el grafo de evidencias admite secuencias de longitud variable |
| Tipos de cuantizacion | Solo FP32 en esta exportacion (el modelo base figura como quantized en los tags) |
| Idiomas soportados | No disponible (tarea de vision, no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (tres grafos) mas un JSON de metadatos |

Artefactos incluidos:

| Fichero | Proposito |
|---|---|
| `copista-28m-trunk.onnx` | Imagen a caracteristicas, objectness y tensores de regresion |
| `copista-28m-verifier.onnx` | Caracteristicas de candidatos y posiciones a predicciones de clase y atributos |
| `copista-evidence.onnx` | Evidencia contextual y predicciones semanticas musicales |
| `copista-meta.json` | Vocabularios de clases y atributos, metadatos de decodificacion |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Copista-28M ni su procedimiento de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la topologia de la exportacion: tres grafos ONNX con interfaces bien definidas. El trunk acepta imagenes en escala de grises FP32 con forma `[1, 1, H, W]`, donde blanco equivale a 1 y las dimensiones espaciales deben ser multiplos de 32. El verificador consume caracteristicas del trunk, mapas de regresion y coordenadas de candidatos en int64. El grafo de evidencias trabaja con tensores nombrados y longitud de secuencia variable.

La innovacion tecnica destacable es el propio proceso de exportacion y verificacion: se fijaron los checkpoints upstream con sumas SHA-256 (`9f1db282...` para el detector y `7a3eb036...` para evidencias), se adapto un exportador basado en el proyecto MusicOCR (MIT) y se valido cada grafo con el comprobador oficial de ONNX. Las comparaciones numericas entre ONNX Runtime en CPU y PyTorch sobre datos sinteticos arrojan errores maximos absolutos de 2,15e-5 en el trunk, entre 3,05e-5 y 4,48e-5 en el verificador (37, 500 y 1500 candidatos) y entre 1,81e-5 y 2,00e-5 en el grafo de evidencias (longitudes 120 y 300). El decodificador reescrito del verificador difiere del original en PyTorch como maximo 1,24e-5.

## Capacidades

- Deteccion de objetos musicales sobre imagenes de partituras mediante el grafo trunk (objectness y regresion de posiciones).
- Clasificacion y prediccion de atributos de candidatos detectados mediante el grafo verifier.
- Prediccion de evidencia contextual y semantica musical mediante el grafo evidence.
- Procesamiento de imagenes en escala de grises con normalizacion a cargo del llamante.
- Manejo de secuencias de longitud variable en el grafo de evidencias.
- No incluye normalizacion de imagen, seleccion de picos, analisis de layout, decodificacion ni escritura de MusicXML: todo ello corresponde al codigo del llamante.
- No soporta tool calling, function calling, agentes ni generacion de texto.
- No es multilingue en sentido linguistico; opera sobre notacion musical.
- No escribe letras de canciones (limitacion documentada del lector upstream).

## Casos de uso

- Digitalizacion de archivos musicales: integrado en un pipeline propio que aporte normalizacion, seleccion de picos y decodificacion, el paquete permite convertir imagenes de partituras escaneadas en representaciones estructuradas para su posterior conversion a MusicXML.
- Herramientas de edicion de partituras: un editor puede usar los tres grafos para detectar simbolos sobre una imagen importada y ofrecer al usuario una capa editable, aprovechando la ligereza del modelo de 28M para ejecutarse en local.
- Investigacion musicologica a gran escala: el bajo coste computacional del modelo permite procesar corpus extensos de partituras historicas en CPU, extrayendo detecciones y atributos para analisis estadistico.
- Aplicaciones de escritorio sin GPU: al ser grafos ONNX en FP32 de 28M de parametros, pueden desplegarse con ONNX Runtime en equipos sin acelerador dedicado, lo que facilita herramientas offline.
- Ensenanza musical asistida: un sistema puede detectar notas y simbolos en ejercicios escaneados por el alumno y compararlos con una referencia, usando las predicciones del verificador y del grafo de evidencias.
- Verificacion de pipelines OMR existentes: las sumas SHA-256 publicadas y las cotas de error frente a PyTorch permiten usar estos grafos como referencia reproducible en pruebas de regresion de sistemas propios.
- Prototipado de investigacion en OMR: al estar todo bajo Apache-2.0 y con el exportador documentado en EXPORT.md y export.py, sirve como base para experimentar con nuevas etapas de decodificacion o layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision OMR en la informacion disponible. Los unicos datos numericos son las diferencias entre ONNX Runtime y PyTorch sobre datos sinteticos:

| Grafo | Comparacion | Error maximo absoluto |
|---|---|---|
| Trunk | ONNX Runtime CPU vs PyTorch | 2,15e-5 |
| Verifier | 37 candidatos | 3,05e-5 |
| Verifier | 500 candidatos | 4,48e-5 (rango 3,05e-5 a 4,48e-5) |
| Verifier | 1500 candidatos | 4,48e-5 (rango 3,05e-5 a 4,48e-5) |
| Evidence | longitud 120 | 1,81e-5 a 2,00e-5 |
| Evidence | longitud 300 | 1,81e-5 a 2,00e-5 |
| Decodificador verifier | Reescrito vs original PyTorch | 1,24e-5 |

Estos datos miden equivalencia numerica, no calidad de reconocimiento sobre partituras reales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 28M de parametros en FP32 el peso de los tensores ronda los 112 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con posibilidad de integracion en frameworks que consuman ONNX; no se documentan otros runners.
- Latencia y throughput: no disponibles. La exportacion se valido en macOS arm64 con opset 17 y ONNX Runtime CPU, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Copisteria ONNX (este) | 28M | No aplica | OMR por componentes (deteccion, verificacion, evidencia) | Apache-2.0 | Hugging Face, ONNX FP32 |
| Copista-28M (KobiMusic) | 28M | No aplica | OMR | Apache-2.0 | Hugging Face, pesos PyTorch |
| MusicOCR (pauldubois98) | No disponible | No aplica | OMR | MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Los grafos no convierten por si solos una pagina en MusicXML: requieren normalizacion de imagen, seleccion de picos, analisis de layout, decodificacion y escritura del formato por parte del llamante.
- Las verificaciones realizadas no establecen precision OMR de extremo a extremo ni comportamiento sobre partituras reales.
- No se ha validado el comportamiento en Windows; la exportacion se realizo en macOS arm64.
- No se garantiza equivalencia para todos los tamanos de imagen y secuencia; las pruebas cubren solo casos concretos.
- El lector upstream no escribe letras de canciones.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones de clase y atributos pueden ser erroneas sin una evaluacion OMR formal.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con partituras de un dominio concreto, puede degradarse en notacion historica o manuscrita.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar los avisos LICENSE, NOTICE y MUSICOCR-NOTICE, que incluyen atribucion a KobiMusic y a los autores de MusicOCR.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se implica ninguna integracion downstream con Ossia.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/copisteria-onnx
- Modelo base: https://huggingface.co/kobimusic/copista-28m
- Repositorio del lector y definiciones: https://github.com/kobimusic/copisteria
- Exportador de referencia MusicOCR: https://github.com/pauldubois98/OpticalMusicRecognition
