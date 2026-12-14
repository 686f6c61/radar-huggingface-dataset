# rez-zed/rezoin-web-v6

## Resumen

Rezoin web (v6) es un modelo de vision artificial especializado en numismatica romana, desarrollado por Reza Ramji (Princeton University). Su funcion es sugerir tipos de catalogo RIC (Roman Imperial Coinage) y RPC (Roman Provincial Coinage) a partir de fotografias de monedas romanas, ejecutandose integramente en el navegador del usuario. No es un modelo de lenguaje: es un clasificador de imagen multi-cabeza basado en vision transformer (ViT) segun la denominacion interna "roman-coin-vit v6".

El modelo recibe una unica imagen de 512 x 512 pixeles y devuelve las probabilidades de cada "cabeza" de clasificacion, cuyas posiciones en la salida del modelo estan documentadas en el fichero `heads.json`. El repositorio incluye ademas los artefactos necesarios para la busqueda y presentacion de resultados: los 127.691 tipos de catalogo codificados (`types.npz`), el texto de catalogo por tipo con etiquetas y enlaces a fotografias de referencia (`cat.pkl.gz`) y el registro de catalogo de cada tipo (`rows.bin`).

Su relevancia es acotada y muy especifica: cubre una tarea de nicho (identificacion asistida de monedas romanas) con un despliegue ligero en formato ONNX con pesos en float16, lo que permite inferencia local sin servidor. La licencia es de solo uso para investigacion, con prohibicion explicita de publicar o monetizar el software, los datos o el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) multi-cabeza, denominacion interna "roman-coin-vit v6" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 512 x 512 pixeles) |
| Tipos de cuantizacion | pesos almacenados en float16 en el fichero ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de catalogo en alfabeto latino) |
| Licencia | research-use-only (licencia "other" con nombre research-use-only) |
| Formato de pesos | ONNX (`v6.onnx`), float16 |
| Tamano del repositorio | 0,3 GB |
| Entrada | una imagen de 512 x 512 pixeles |
| Salida | probabilidades por cada cabeza de clasificacion (posiciones en `heads.json`) |
| Tipos de catalogo | 127.691 |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un vision transformer ("roman-coin-vit v6") con multiples cabezas de clasificacion: una unica imagen de 512 x 512 pixeles atraviesa el modelo y la salida contiene las probabilidades de cada cabeza, cuyas posiciones exactas en el tensor de salida se describen en `heads.json`. Los pesos se distribuyen en formato ONNX con precision float16, pensados para ejecucion en navegador (runtime ONNX web).

No se han publicado en la informacion disponible detalles sobre el numero de parametros, el volumen o la composicion del dataset de entrenamiento, el regimen de entrenamiento (supervisado, aumentacion de datos, fine-tuning) ni el uso de tecnicas como RLHF o DPO, que en un clasificador de vision no resultan de aplicacion directa. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio diseno multi-cabeza y la optimizacion para inferencia en el navegador.

## Capacidades

- Clasificacion de imagenes de monedas romanas: sugiere tipos de catalogo RIC y RPC a partir de una fotografia.
- Salida multi-cabeza: probabilidades por cabeza de clasificacion, lo que permite combinar distintos criterios de identificacion (posiciones documentadas en `heads.json`).
- Busqueda sobre 127.691 tipos de catalogo, con texto de catalogo, etiquetas y enlaces a fotografias de referencia incluidos en el repositorio.
- Inferencia local en el navegador mediante ONNX, sin necesidad de backend.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni modo thinking.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Identificacion asistida de monedas en colecciones privadas: el usuario fotografia una moneda y el modelo devuelve los tipos RIC/RPC mas probables, que se contrastan manualmente con el catalogo incluido en el repositorio.
- Catalogacion en museos y archivos numismaticos: como primer filtro para asignar un tipo de catalogo a piezas sin identificar, acelerando el trabajo del especialista que valida cada atribucion.
- Docencia e investigacion en numismatica: herramienta de apoyo para estudiantes que necesitan orientarse sobre la clasificacion de una pieza antes de consultar la bibliografia.
- Aplicaciones web de divulgacion: integracion del modelo ONNX en una pagina estatica para que visitantes suban una foto y reciban sugerencias de tipos, sin coste de servidor.
- Verificacion preliminar en comercio de antiguedades: contraste rapido de la descripcion de un lote con los tipos sugeridos por el modelo, siempre con revision humana posterior.
- Confeccion de datasets etiquetados: uso de las sugerencias del modelo como preetiquetado para revisar y corregir manualmente, agilizando la creacion de corpus numismaticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se ejecuta en el navegador mediante ONNX, por lo que el requisito principal es un navegador con soporte de WebAssembly y/o WebGPU.
- VRAM estimada: no disponible; el repositorio completo ocupa 0,3 GB y los pesos estan en float16, por lo que la huella de memoria es moderada para un modelo de vision.
- GPU recomendadas: no se especifican; al ejecutarse en cliente, cualquier GPU integrada o dedicada con soporte WebGPU puede acelerar la inferencia.
- Cabe en GPU de consumo: si, al tratarse de un modelo de vision de 0,3 GB en repositorio; no se detalla el reparto exacto entre pesos y artefactos de catalogo.
- Opciones de despliegue: ONNX Runtime Web (navegador); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de monedas romanas ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Las coincidencias son sugerencias del modelo, no identificaciones: el autor exige verificar cada atribucion contra el catalogo.
- Licencia de solo uso para investigacion: prohibido publicar o monetizar el software, los datos o el modelo.
- Se distribuye "as is", sin garantia de ningun tipo.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado sobre un catalogo concreto, su cobertura queda limitada a los 127.691 tipos incluidos y a la calidad de las fotografias de referencia.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de asignaciones erroneas con alta confianza en imagenes degradadas, fuera de distribucion o de tipos no representados.
- No se documentan limitaciones de idioma ni de contexto, al no ser un modelo de lenguaje.
- Para produccion: la licencia research-use-only impide su uso comercial sin autorizacion expresa; contactar con Rezoin@rezaramji.com.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rez-zed/rezoin-web-v6
- Aplicacion web: https://rezaramji.com/rezoin-web/
- Cita: Ramji, Reza (ORCID 0009-0007-1469-0670). 2026. Rezoin: identification of ancient coin types from photographs. Unpublished software, Princeton University.
- Correcciones: Rezoin@rezaramji.com
