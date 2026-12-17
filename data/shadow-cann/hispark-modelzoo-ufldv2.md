# shadow-cann/hispark-modelzoo-ufldv2

## Resumen

UFLDv2 (Ultra-Fast-Lane-Detection-v2) es un modelo de deteccion de lineas de carril para conduccion autonoma y sistemas ADAS, empaquetado en el repositorio `shadow-cann/hispark-modelzoo-ufldv2` como parte del modelzoo de HiSpark para chips HiSilicon. El modelo emplea un enfoque de clasificacion ordenada guiada por anclas hibridas (hybrid anchor-driven ordered classification) y combina un backbone ResNet18 con una red de parseo (ParsingNet) para localizar carriles en imagenes de carretera.

El repositorio se distribuye en dos formatos: un modelo fuente ONNX (`ufldv2.onnx`) y un modelo compilado para la NPU Hi3516CV610 (`ufldv2.om`) con cuantizacion A8W8. El modelo esta pensado para despliegue en dispositivos con recursos limitados bajo OpenHarmony/Linux, con una entrada fija de 800 x 320 pixeles, 96,365 M de parametros y 18,753 GFLOPs de computo.

Su relevancia radica en que ofrece una implementacion lista para inferencia en hardware HiSilicon, un nicho poco cubierto por los modelzoo habituales centrados en GPU. No obstante, el repositorio es un espejo con cero descargas y sin licencia declarada en la ficha de Hugging Face, por lo que su evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (backbone) + ParsingNet, clasificacion ordenada guiada por anclas hibridas |
| Parametros totales | 96,365 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 800 x 320) |
| Tipos de cuantizacion | A8W8 (modelo compilado `.om`); ONNX en precision original |
| Idiomas soportados | zh (etiqueta declarada; el modelo procesa imagenes, no texto) |
| Licencia | no disponible en la ficha de Hugging Face; se referencia la licencia del repositorio upstream |
| Formato de pesos | ONNX (`.onnx`) y modelo compilado HiSilicon (`.om`) |
| Entrada | Imagen 800 x 320 |
| Computo | 18,753 GFLOPs |
| Plataforma objetivo | NPU Hi3516CV610, Linux |
| Framework | PyTorch (origen), ONNX, HiSilicon OM |

## Arquitectura y entrenamiento

UFLDv2 es un detector de carriles basado en una formulacion de clasificacion ordenada con anclas hibridas. El backbone es una ResNet18 que extrae caracteristicas de la imagen de entrada (800 x 320), y sobre ella se aplica una red de parseo (ParsingNet) que predice la posicion de los carriles mediante clasificacion ordenada en lugar de regresion directa de coordenadas. Este diseno busca reducir el coste computacional manteniendo precision en la localizacion de carriles.

La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni si se emplearon tecnicas de ajuste fino adicionales. Tampoco se documenta ninguna innovacion de decodificacion o atencion especifica mas alla del esquema de anclas hibridas. El modelo se distribuye ya entrenado y convertido a ONNX, y compilado a formato `.om` con cuantizacion A8W8 para la NPU Hi3516CV610.

## Capacidades

- Deteccion de lineas de carril en imagenes de carretera con entrada fija de 800 x 320 pixeles.
- Inferencia optimizada para NPU HiSilicon Hi3516CV610 mediante el formato compilado `.om`.
- Ejecucion en entornos Linux y, segun las etiquetas del repositorio, orientada a OpenHarmony.
- Exportacion en ONNX para integracion en pipelines de inferencia fuera del ecosistema HiSilicon.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues de texto.
- No se documenta modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Deteccion de carriles en sistemas ADAS embebidos: el modelo se despliega en la NPU Hi3516CV610 con el archivo `ufldv2.om` cuantizado A8W8, lo que permite ejecutar la inferencia en camaras de vehiculo con presupuesto de computo reducido (18,753 GFLOPs por imagen de 800 x 320).
- Alerta de salida de carril (LDW): integrado en un pipeline de vision a bordo que procesa fotogramas de la camara frontal y compara la trayectoria estimada con la posicion de los carriles detectados.
- Asistencia de mantenimiento de carril (LKA): la salida de carriles alimenta un controlador de direccion que corrige la trayectoria cuando el vehiculo se aproxima a una linea.
- Robotica movil en interiores y exteriores: deteccion de marcas viales o lineas guia para navegacion de robots autonomos con hardware HiSilicon de bajo consumo.
- Prototipado en OpenHarmony: validacion de pipelines de vision en dispositivos con ese sistema operativo usando el modelo ya compilado.
- Analisis offline de video de carretera: uso del modelo ONNX en servidores o estaciones de trabajo para etiquetar carriles en grabaciones y generar datasets de entrenamiento o auditoria.
- Vehiculos de bajo coste y edge computing: al caber en una NPU de gama de entrada, permite incorporar deteccion de carriles en productos donde una GPU dedicada no es viable economicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo esta orientado a NPU HiSilicon Hi3516CV610, no a GPU; el computo declarado es de 18,753 GFLOPs por imagen de 800 x 320.
- GPU recomendadas: no disponible. No se documenta soporte GPU; el despliegue previsto es en la NPU Hi3516CV610.
- Cabe en consumer GPU: no disponible. Existe la variante ONNX (`ufldv2.onnx`) que podria ejecutarse en GPU mediante runtime ONNX, pero no se aportan requisitos ni medidas.
- Opciones de despliegue: runtime HiSilicon para el archivo `.om`; ONNX Runtime u otros runtimes ONNX para el archivo `.onnx`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UFLDv2 (este repo) | 96,365 M | Imagen 800 x 320 | No disponible | No disponible en la ficha; referencia a licencia upstream | ONNX y OM en Hugging Face |
| UFLDv2 original (cfzd) | No disponible | No disponible | No disponible | Licencia del repositorio upstream (no detallada aqui) | Repositorio GitHub upstream |
| Otras alternativas de deteccion de carriles | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La ficha de Hugging Face no declara licencia; solo se enlaza la licencia del repositorio upstream. Antes de uso comercial hay que verificar los terminos exactos de esa licencia.
- El repositorio es un espejo del portal de HiSilicon con 0 descargas y 0 likes; no hay evidencia de validacion por la comunidad.
- El modelo esta especializado exclusivamente en deteccion de lineas de carril; no es un modelo de proposito general.
- La entrada es fija (800 x 320), lo que limita su uso con resoluciones o relaciones de aspecto distintas sin preprocesado.
- La variante `.om` esta compilada y cuantizada A8W8 para la NPU Hi3516CV610; puede perder precision frente al modelo ONNX en precision original.
- No se documentan sesgos, tasas de alucinacion (no aplica a un modelo de vision) ni evaluaciones de robustez en condiciones adversas (lluvia, noche, oclusiones).
- La etiqueta de idioma `zh` no implica capacidades linguisticas; el modelo procesa imagenes.
- El despliegue esta orientado a Linux y OpenHarmony; no se documenta soporte en Windows, macOS ni otras plataformas.
- El tamano del repositorio es de 0,5 GB, lo que debe tenerse en cuenta en dispositivos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-ufldv2
- Ficha del portal HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=ku57c46cj400
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/detection/ufldv2/README.md
- Licencia de referencia (UFLDv2 original): https://github.com/cfzd/Ultra-Fast-Lane-Detection-v2/blob/master/LICENSE
