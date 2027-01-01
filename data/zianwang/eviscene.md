# ZiAnwang/EviScene

## Resumen

EviScene es un agente multimodal desarrollado por ZiAnwang (wangzian828) que aborda la verificacion de la factualidad de imagenes: en lugar de limitarse a detectar si una imagen ha sido generada por IA, inspecciona los detalles visuales, busca evidencia externa y emite un veredicto acompanado de un informe fundamentado. El modelo se distribuye como un checkout de pesos en transformers con pipeline `image-text-to-text` y un runtime de agente con integraciones de herramientas (busqueda web, busqueda inversa de imagenes, OCR y lectura de paginas web).

La propuesta tecnica combina un unico bucle de politica ReAct que decide iterativamente entre inspeccion visual, busqueda web, recuperacion de imagenes y lectura de evidencia, entrenado mediante SFT sobre trayectorias de profesor revisadas y refinado con destilacion on-policy privilegiada (PSD) en la que pistas de entrenamiento no llegan al estudiante desplegado. El repositorio incluye ademas EviLens, un benchmark que evalua tanto la clasificacion de factualidad como la suficiencia de las pruebas que sustentan el informe final.

Su relevancia actual radica en el desplazamiento del problema: la verificacion de contenido visual deja de ser un clasificador binario de deteccion de IA y pasa a ser una investigacion con evidencia verificable, algo directamente aplicable a moderacion de contenido, fact-checking periodistico y auditoria de contenidos en redes. El modelo declara soporte para ingles y chino, y la informacion disponible no detalla el numero de parametros ni la arquitectura interna del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de tipo vision-language con politica de agente ReAct sobre un backbone no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (licencia personalizada; condiciones no detalladas en la model card) |
| Formato de pesos | No disponible (el repo ocupa 68,9 GB; se sirve via un servidor multimodal compatible con la API de chat-completions de OpenAI) |

## Arquitectura y entrenamiento

EviScene se articula como un agente de un solo bucle que sigue el paradigma ReAct: dada una imagen y sin necesidad de una afirmacion escrita por el usuario, la politica decide que accion ejecutar a continuacion para resolver lo que queda pendiente. Las acciones disponibles son inspeccion visual de detalles, busqueda web de texto, recuperacion de imagenes (busqueda inversa), lectura de paginas web a traves de Jina Reader y OCR mediante la API de Baidu. El modelo consume imagenes como entrada y produce texto, por lo que el pipeline declarado es `image-text-to-text`, y el checkpoint se ha de servir con un backend multimodal compatible con chat-completions con soporte de imagenes.

El entrenamiento tiene dos fases. Primero, un ajuste supervisado (SFT) sobre trayectorias de profesor revisadas, que ensena a la politica cuando llamar a cada herramienta y como estructurar la investigacion. Despues, una destilacion on-policy privilegiada (PSD) que refina decisiones seleccionadas usando pistas disponibles solo durante el entrenamiento; el estudiante desplegado no recibe esas pistas. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible. La evaluacion se realiza con EviLens, que mide tanto el rendimiento de clasificacion de factualidad como si el informe final contiene fundamentos facticos suficientes.

## Capacidades

- Generacion de informes textuales con veredicto y justificacion sobre si los hechos representados en una imagen estan respaldados por evidencia.
- Inspeccion visual iterativa de detalles de la imagen para formular hipotesis a verificar.
- Planeamiento multi-paso tipo ReAct: seleccion autonoma entre inspeccion visual, busqueda web, recuperacion de imagenes y lectura de evidencia segun lo que quede sin resolver.
- Uso de herramientas (tool calling) en un contexto de agente: busqueda de texto y busqueda inversa via Serper, lectura de paginas mediante Jina Reader, OCR via la API de Baidu e integracion de subida de imagenes a OSS para busqueda inversa.
- Evaluacion conjunta de classification y grounding del informe mediante el benchmark EviLens.
- Soporte multilingue limitado a ingles y chino.
- Flujo de inference sin afirmacion previa del usuario: solo la imagen.
- No se documentan capacidades de vision mas alla de la inspeccion y el analisis de imagenes (audio, video no disponibles).

## Casos de uso

- Verificacion de contenidos en redes sociales: dada una imagen viral, el agente la inspecciona, busca la fuente original y cruza la evidencia para emitir un veredicto con un informe justificable, util para equipos de moderacion que necesitan trazabilidad.
- Fact-checking periodistico: el agente puede recuperar imagenes y articulos relacionados y contrastar fechas, lugares y personajes, devolviendo un informe que un redactor puede auditar.
- Auditoria de contenido en plataformas publicitarias: deteccion de anuncios con imagenes manipuladas o fuera de contexto, aprovechando el bucle de busqueda inversa para localizar la imagen original antes de sancionar.
- Control de calidad de catalogos y e-commerce: verificacion de que un producto mostrado en una imagen coincide con los atributos declarados, combinando OCR sobre etiquetas y busqueda externa de especificaciones.
- Investigacion sobre desinformacion: herramientas de analisis que registran el rastro de evidencias y las decisiones del agente (que busco, que encontro, por que concluyo), facilmente integrables en pipelines de research.
- Flujos de confianza y seguridad en marketplaces: escrutinio de imagenes subidas por usuarios para detectar reciclado de imagenes o suplantacion, con el informe como prueba para el equipo de riesgos.
- Asistencia a verificadores humanos: el agente actua como primer filtro y entrega un resumen de evidencia estructurado, reduciendo el tiempo de revision manual de cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark propio, EviLens, y un apartado de "Results", pero los numeros concretos no aparecen en el extracto proporcionado. No se han inventado valores; se recomienda consultar la pagina del proyecto y el paper de arXiv para cifras de clasificacion y de suficiencia de evidencia frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inference: no disponible en la informacion proporcionada. El repositorio ocupa 68,9 GB, lo que sugiere pesos de gran tamano, pero no se especifica la cifra de parametros ni la precision de almacenamiento.
- GPU recomendadas: no disponibles. Dado el tamano del checkout (68,9 GB), es razonable esperar que un despliegue completo requiera GPUs de clase datacenter (A100/H100) o un par de GPUs de gama alta, pero esto es una inferencia a partir del tamano del repositorio, no un dato confirmado.
- Cabeza en GPU consumer: no disponible. Con 68,9 GB de repositorio, un unico RTX 4090 (24 GB) probablemente no albergaria el checkpoint en precision completa; no hay datos de cuantizaciones disponibles.
- Opciones de despliegue: el servidor multimodal debe exponer un endpoint compatible con chat-completions de OpenAI con soporte de imagenes; la configuracion de ejemplo apunta a `http://127.0.0.1:8000/v1`. No se documentan recetas concretas de vLLM, llama.cpp, Ollama o TGI. El runtime del agente se instala con `pip install -e .` (y `.[all]` para todas las dependencias).
- Latencia y throughput: no disponibles.
- Dependencias externas: Serper (busqueda de texto e imagen), Jina Reader (lectura de paginas), OSS (subida de imagenes para busqueda inversa) y Baidu OCR. La cache de herramientas y de percepcion se desactiva por defecto en la configuracion de ejemplo (`TOOL_CACHE_ENABLED=0`, `PERCEPTION_CACHE_ENABLED=0`).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados ni descripcion de modelos comparables en la misma categoria (agentes de verificacion de factualidad en imagenes).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EviScene | No disponible | No disponible | No disponible (benchmark EviLens propio) | other | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un agente que genera informes y busca evidencia, puede construir veredictos a partir de evidencia insuficiente o mal interpretada; el propio proyecto introduce EviLens para medir la suficiencia de fundamentos, lo que sugiere que el fallo de grounding es un riesgo reconocido.
- Dependencia de servicios externos: el funcionamiento completo requiere credenciales y disponibilidad de Serper, Jina Reader, OSS y Baidu OCR. El OCR envia el contenido de las imagenes a Baidu, sin modelo local ni proveedor alternativo declarado, lo que plantea implicaciones de privacidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia `other`: no se detallan las condiciones de uso comercial en la informacion disponible; es necesario revisar el archivo de licencia del repositorio antes de industrializar el modelo.
- Los pesos se sirven desde un servidor compatible con chat-completions con imagenes: la simplicidad del despliegue depende de que ese servidor soporte el checkpoint.
- Riesgo de sesgo por la cobertura de las herramientas de busqueda: el veredicto hereda los sesgos y los sesgos de disponibilidad de los resultados de Serper, Jina y la busqueda inversa de imagenes.
- La cache desactivada por defecto implica costes y latencias mayores por cada llamada a herramientas.
- No se publican cifras de benchmarks en la informacion disponible, por lo que no es posible respaldar afirmaciones de rendimiento con datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZiAnwang/EviScene
- README en chino: https://huggingface.co/ZiAnwang/EviScene/blob/main/README_zh-CN.md
- Pagina del proyecto: https://wangzian828.github.io/EVISCENE/
- Paper en arXiv: https://arxiv.org/abs/2610.14609
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.14609
- Repositorio GitHub: https://github.com/wangzian828/EVISCENE
- Documentacion y datos: https://huggingface.co/ZiAnwang/EviScene (badge de modelos y datos)
