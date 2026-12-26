# ZiAnwang/EviScene

## Resumen
EviScene es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por ZiAnwang (publicado bajo su cuenta de Hugging Face) que aborda la verificacion de hechos en imagenes desde una perspectiva mas profunda que la mera deteccion de imagenes generadas por IA. En lugar de recibir una afirmacion del usuario, el modelo actua como un agente que, dada una imagen, inspecciona sus detalles visuales, busca evidencia externa y emite un veredicto acompanado de un informe fundamentado en dicha evidencia.

El modelo se presenta como una politica compacta entrenada mediante ajuste supervisado (SFT) sobre trayectorias de profesores revisadas, seguido de destilacion auto-on-policy privilegiada (PSD) para refinar decisiones durante el entrenamiento. Se distribuye bajo el pipeline `image-text-to-text`, con soporte de transformers y compatibilidad con endpoints, y el repositorio ocupa 73,3 GB, lo que apunta a un modelo de escala grande aunque no se detalla la cifra exacta de parametros.

Su relevancia actual radica en la creciente necesidad de evaluar factualidad visual en un contexto en el que las imagenes sinteticas o manipuladas son habituales, y en el que el agente puede operar sin que el usuario redacte una afirmacion previa, reduciendo asi la dependencia de un pipeline manual de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer multimodal de tipo ReAct agent, sin detalle explicito) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | other (condiciones no especificadas) |
| Formato de pesos | no disponible (compatible con transformers y endpoints) |

## Arquitectura y entrenamiento
EviScene se estructura como un agente multimodal basado en una politica ReAct que decide, en funcion de lo que queda por resolver, si realizar una inspeccion visual, una busqueda web, una recuperacion de imagenes o una inspeccion de evidencia. La arquitectura concreta del modelo subyacente no se detalla en la informacion disponible, aunque se describe como una politica compacta y entrenada, lo que sugiere un diseno optimizado para tomar decisiones de herramienta en lugar de un modelo de proposito general de gran escala sin especializacion.

El entrenamiento sedivide en dos fases: primero, ajuste supervisado (SFT) a partir de trayectorias de profesores revisadas; despues, destilacion auto-on-policy privilegiada (PSD), que refina determinadas decisiones mediante pistas disponibles solo durante el entrenamiento y no en el despliegue. El estudiante final no recibe dichas pistas, lo que mantiene la inferencia alineada con un escenario sin informacion privilegiada. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto e investigacion multimodal imagen-texto-a-texto, tomando la imagen como entrada y produciendo un informe textual fundamentado.
- Verificacion de factualidad de imagenes: inspecciona detalles visuales y contrasta con evidencia externa.
- Agente multi-paso: planificacion iterativa con seleccion entre distintas herramientas segun lo que quede sin resolver.
- Soporte de busqueda web, recuperacion y busqueda inversa de imagenes, e inspeccion de evidencia web.
- Inspeccion de texto en imagenes mediante OCR a traves de la API de Baidu (dependencia externa, no local).
- Operacion sin afirmacion previa del usuario: el propio modelo determina que verificar a partir de la imagen.
- Soporte multilingue en ingles (en) y chino (zh).
- Compatibilidad con servidores de chat-completions de tipo OpenAI con soporte de imagenes.

## Casos de uso
- Verificacion de noticias con imagenes: el agente inspecciona una fotografia virica, busca cobertura en fuentes web y emite un veredicto con informe de evidencia, util en redacciones y equipos de fact-checking.
- Moderacion de contenidos visuales en plataformas: integrado en un pipeline de revision, analiza imagenes sospechosas y emite un veredicto de factualidad para priorizar revision humana.
- Seguros y pericias: a partir de fotografias de un siniestro, el agente inspecciona detalles y recupera informacion externa para apoyar la evaluacion de un caso.
- Comercio electronico: verificacion de imagenes de producto frente a descripciones y catalogos para detectar informacion enganosa.
- Investigacion periodistica acelerada: reduccion del tiempo de comprobacion mediante la seleccion automatica de busqueda web, recuperacion y busqueda inversa de imagenes.
- Analisis de desinformacion en redes sociales: clasificacion de imagenes compartidas y generacion de informes fundamentados para equipos de analisis.
- Educacion y alfabetizacion mediatica: generacion de informes explicativos sobre si la informacion de una imagen es consistente con la evidencia disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona la evaluacion EviLens para factualidad de imagenes y codigo de evaluacion que mide tanto el rendimiento de clasificacion como si el informe final cuenta con fundamento factico suficiente, pero no se adjuntan cifras concretas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 73,3 GB, lo que impide inferencia en GPU de consumo para pesos sin cuantizar.
- GPU recomendadas: no disponibles en la informacion (depende del checkpoint concreto, no especificado).
- Viabilidad en GPU de consumo: no confirmable con los datos proporcionados; los 73,3 GB del repo apuntan a requisitos propios de centros de datos.
- Opciones de despliegue: servidor compatible con chat-completions de tipo OpenAI con soporte de imagenes; soporte de la libreria transformers. El paquete `eviscene` expone puntos de entrada para inferencia y `eviscene-train` para preparacion de entrenamiento.
- Latencia y throughput: no disponibles.
- Dependencias externas: requisitos de entorno Python 3.11 o 3.12, ademas de APIs de busqueda (Serper), Jina Reader, almacenamiento OSS y OCR de Baidu.

## Comparativa con modelos similares
No se dispone de datos comparativos en la informacion proporcionada. El modelo se diferencia de clasificadores binarios de imagenes por IA en que produce un informe fundamentado en evidencia con un agente multi-paso, pero no se han publicado cifras que permitan una comparacion cuantitativa con alternativas concretas; se indica, por tanto, "no disponible".

## Limitaciones y advertencias
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y requieren consulta directa al autor.
- El agente depende de servicios externos de pago y de terceros (Serper, Jina, OSS, OCR de Baidu), lo que condiciona la operativa y la privacidad: el OCR envia imagenes a Baidu, sin modelo local ni alternativa de proveedor.
- Idiomas limitados exclusivamente a ingles y chino.
- No se especifican parametros totales, contexto ni cuantizaciones, lo que dificulta el dimensionamiento en produccion.
- Existe riesgo de alucinacion en el informe de evidencia y en la busqueda web: cualquier despliegue requiere verificacion humana en dominios criticos.
- Las recomendaciones de cuantizacion y despliegue no estan disponibles en la informacion publicada.
- No se han publicado benchmarks que respalden el rendimiento en tareas concretas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZiAnwang/EviScene
- Repositorio de codigo: https://github.com/wangzian828/EVISCENE
- Sitio del proyecto: https://wangzian828.github.io/EVISCENE/
- Paper en arXiv: https://arxiv.org/abs/2610.14609
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.14609
- Version en chino de la model card: https://huggingface.co/ZiAnwang/EviScene/blob/main/README_zh-CN.md
