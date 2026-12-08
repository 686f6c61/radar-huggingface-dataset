# raidium/Jolia

## Resumen

Jolia es un modelo de extraccion de caracteristicas (feature extraction) desarrollado por Raidium, disenado especificamente para imagenes medicas de tomografia computarizada (CT) en tres dimensiones. Se trata de un foundation model auto-supervisado orientado al dominio radiologico, cuyo proposito es generar representaciones vectoriales densas de volumenes CT que puedan reutilizarse como backbone en tareas downstream como segmentacion de organos, deteccion de lesiones o clasificacion diagnostica. Con aproximadamente 27 millones de parametros, es un modelo compacto pensado para integrarse en pipelines clinicos donde el coste computacional y la latencia importan.

El modelo se distribuye a traves de Hugging Face bajo la libreria transformers, con pesos en formato safetensors y codigo personalizado (custom_code), lo que implica que su carga requiere confiar en implementaciones especificas del repositorio. El acceso esta restringido (gated): es necesario aceptar las condiciones del autor en la plataforma antes de poder descargar los pesos, algo habitual en modelos medicos por las implicaciones regulatorias y de privacidad asociadas a datos clinicos.

La relevancia de Jolia radica en la escasez de foundation models publicos especializados en CT 3D frente a la abundancia de modelos de vision 2D generalistas. Al ofrecer representaciones preentrenadas sobre volumenes radiologicos, reduce la necesidad de grandes datasets etiquetados en cada nueva tarea clinica, un cuello de botella clasico en imagen medica. No obstante, la informacion publica disponible sobre su entrenamiento, datos y evaluacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision 3D para extraccion de caracteristicas, con custom_code) |
| Parametros totales | 27.104.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre volumenes CT 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion publica no detalla la arquitectura interna concreta. Por las etiquetas del repositorio (3d, vision, ct, self-supervised, foundation-model) y el pipeline de feature-extraction, se infiere que Jolia es un encoder de vision 3D entrenado de forma auto-supervisada sobre volumenes de tomografia computarizada. El numero de parametros (27,1 M) sugiere una red de tamano moderado, compatible con arquitecturas tipo CNN 3D o transformer volumetrico ligero, pero no se especifica cual. El repositorio incluye codigo personalizado (custom_code), lo que indica que la definicion del modelo no es estandar en transformers y debe cargarse con `trust_remote_code=True`.

No se han publicado en la informacion disponible datos sobre el numero de tokens o volumenes de entrenamiento, la composicion del dataset, el regimen de preentrenamiento (por ejemplo, aprendizaje contrastivo, enmascaramiento volumetrico o prediccion de rotaciones) ni si hubo etapas de ajuste supervisado o preferencias. Tampoco se documentan innovaciones tecnicas especificas como atencion lineal o decodificacion especulativa, que en cualquier caso no aplicarian a un encoder de vision. Cualquier afirmacion sobre estos puntos seria especulativa.

## Capacidades

- Extraccion de caracteristicas (embeddings) de volumenes CT 3D para tareas downstream.
- Generacion de representaciones densas por volumen o por region, reutilizables como backbone congelado o con fine-tuning.
- Aplicable a clasificacion, segmentacion, deteccion y recuperacion de imagenes medicas tras anadir cabezas especificas.
- Modelo auto-supervisado: no requiere etiquetas para producir embeddings.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo de razonamiento (thinking), vision 2D general, audio ni generacion de texto.
- Dominio acotado a radiologia CT; su uso fuera de ese dominio no esta documentado.

## Casos de uso

- Segmentacion de organos en CT abdominal: usar los embeddings de Jolia como backbone congelado y entrenar una cabeza de segmentacion ligera, reduciendo el numero de estudios etiquetados necesarios frente a entrenar desde cero.
- Deteccion de lesiones pulmonares o nodulos: extraer caracteristicas por parche volumetrico y alimentar un clasificador binario o un detector, aprovechando el preentrenamiento auto-supervisado sobre CT toracica.
- Recuperacion de estudios similares (image retrieval): indexar embeddings de volumenes CT y buscar casos radiologicamente parecidos para apoyo a la decision clinica o docencia.
- Clasificacion de subtipos patologicos: emplear el modelo como extractor y entrenar un clasificador para diferenciar, por ejemplo, tipos de tejido o grados de afectacion.
- Preprocesado en pipelines de investigacion: generar representaciones compactas de grandes cohortes CT para analisis estadistico, clustering no supervisado o estudios de poblacion.
- Control de calidad y triaje: detectar estudios anomalos o fuera de distribucion comparando embeddings frente a una referencia, util para priorizar revisiones en un servicio de radiologia.
- Transferencia a modalidades cercanas: evaluar fine-tuning sobre CBCT o reconstrucciones derivadas, siempre validando el rendimiento antes de uso clinico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,1 M de parametros, por lo que los pesos en precision FP32 ocupan aproximadamente 108 MB y en FP16 unos 54 MB. La VRAM real dependera del tamano del volumen de entrada y del batch, no de los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia en lotes pequenos; A100, H100 o RTX 4090 sobran para este tamano y permiten lotes mayores o volumenes completos.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutarlo dada la baja huella de parametros.
- Opciones de despliegue: al ser un modelo de vision con custom_code, la via principal es transformers con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. Dependeran del tamano del volumen CT, del preprocesado y del hardware.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Jolia que permitan una comparacion cuantitativa rigurosa con otros foundation models de CT 3D. La siguiente tabla recoge solo lo que puede afirmarse con la informacion disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jolia (raidium) | 27,1 M | volumenes CT 3D | other (gated) | Hugging Face, acceso restringido |
| Alternativas de foundation models CT 3D | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Informacion publica muy escasa: no se documentan arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta auditar su calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; revisar los terminos antes de cualquier uso, especialmente comercial.
- Licencia "other": las condiciones exactas de uso comercial, redistribucion y modificacion no estan claras en la informacion disponible; hay que leer el acuerdo del repositorio.
- Modelo de dominio especifico (CT): no debe esperarse buen rendimiento en rayos X 2D, resonancia magnetica u otras modalidades sin validacion previa.
- Riesgo de sesgo por dataset de entrenamiento: al no conocerse la composicion de los datos, no puede descartarse sesgo demografico, de equipo o de protocolo de adquisicion.
- No es un modelo generativo ni linguistico: no produce texto ni respuestas; su salida son embeddings que requieren cabezas o pipelines adicionales.
- No apto para uso clinico directo sin validacion regulatoria y estudios prospectivos; es una herramienta de investigacion y desarrollo.
- Dependencia de custom_code: la carga exige confiar en el codigo del repositorio, con el riesgo de seguridad que ello implica; conviene revisarlo antes de ejecutarlo.
- Sin garantias de calibracion ni de robustez ante artefactos, ruido o reconstrucciones de baja dosis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raidium/Jolia
- Perfil del autor en Hugging Face: https://huggingface.co/raidium
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
