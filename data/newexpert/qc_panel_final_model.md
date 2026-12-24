# newexpert/qc_panel_final_model

## Resumen

`newexpert/qc_panel_final_model` es un clasificador de control de calidad (QC) de paneles, publicado en Hugging Face por el usuario `newexpert` el 24 de diciembre de 2026. La model card describe el proceso de seleccion entre candidatos ("Ship canD curated v1") para detectar defectos como grietas capilares (*hairline crack*), un caso de inspeccion visual industrial donde la recall inicial era del 8 % y el conjunto de validacion automatico estaba sesgado hacia ejemplos faciles.

El modelo final corresponde al candidato D ("Cand D curated v1"), entrenado con ejemplos dificiles curados y validado contra un conjunto de validacion propio que permitio una evaluacion honesta. La model card indica una entrada de 299x299 y un tamano de fichero de 50 KB, lo que sugiere una red convolucional ligera exportada a Core ML para ejecucion en dispositivo.

La relevancia de esta ficha es limitada pero ilustrativa: el repositorio no incluye pipeline, licencia, idiomas ni pesos en un formato estandar de Hugging Face (el tamano del repo es 0,0 GB), por lo que la mayor parte de los datos tecnicos detallados no esta disponible y habria que consultar al autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card sugiere red neuronal ligera para clasificacion de imagenes, compatible con Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision con entrada de imagen 299x299) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (etiqueta `coreml`; tamano de repo 0,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. La model card menciona que el modelo es un clasificador de paneles ("Panle QC Classifier"), que la entrada tiene dimensiones 299x299 y que el artefacto pesa 50 KB. Este conjunto de datos es compatible con una red convolucional compacta orientada a inferencia en dispositivo mediante Core ML, pero no se especifica el numero de capas, el backbone ni el numero de parametros.

Respecto al entrenamiento, la model card documenta un proceso de seleccion de candidatos (candidatos A, B, C y D, con "Cand D curated v1" como elegido). El punto clave es la construccion de un conjunto de validacion propio con ejemplos dificiles, porque la validacion automatica original "parecia perfecta" al muestrear grietas faciles del conjunto de entrenamiento, mientras que la recall en grietas capilares (*hairline crack*) era solo del 8 %. No se indica el numero de ejemplos, la composicion del dataset, ni si se empleo RLHF/DPO (no procede en un clasificador de vision) u otros metodos de ajuste.

## Capacidades

- Clasificacion de imagenes de paneles para control de calidad industrial.
- Deteccion de defectos concretos como grietas capilares (*hairline crack*), segun la model card.
- Inferencia en dispositivo via Core ML (etiqueta `coreml` en el repo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Capacidades especiales (vision, audio, thinking mode): clasificacion de imagen segun la model card; no se documentan otras.

## Casos de uso

- Inspeccion de calidad en linea de produccion: el modelo recibe imagenes de 299x299 y devuelve una clasificacion de defecto, integrándose en una cadena de vision industrial para descartar paneles con grietas capilares.
- Filtrado previo en camara de inspeccion: al ser un modelo compacto (50 KB segun la model card) y exportado a Core ML, puede ejecutarse en el propio dispositivo de captura sin depender de la nube.
- Revision asistida por operario: el clasificador puede priorizar imagenes sospechosas para revision humana, dado el interes del autor en mejorar la recall de defectos dificiles frente a un sesgo previo hacia ejemplos faciles.
- Monitorizacion de deriva del modelo en produccion: el conjunto de validacion propio con ejemplos dificiles descrito en la card puede reutilizarse para vigilar la recall sobre casos reales a lo largo del tiempo.
- Prototipado rapido de pipelines de vision en macOS/iOS: la exportacion Core ML permite iterar sobre la app de captura sin infraestructura de servidor.
- Estudio metodologico de validacion: el caso documentado (recall del 8 % en el baseline frente a una validacion "perfecta" sesgada) es un ejemplo practico para ilustrar por que hay que curar conjuntos de validacion con casos dificiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica citada en la model card es que la recall de grietas capilares del baseline era del 8 % y que el conjunto de validacion original estaba sesgado hacia grietas faciles del conjunto de entrenamiento. No se han dado cifras finales del candidato D.

## Requisitos de hardware

- VRAM estimada: no disponible, pero el artefacto pesa 50 KB segun la model card, lo que sugiere requisitos minimos y ejecucion en CPU o NPU.
- GPU recomendadas: no disponible; por las caracteristicas descritas, no requiere GPU de datacenter.
- Cabida en GPU de consumo: previsiblemente si, aunque no se documentan pesos ni arquitectura para confirmarlo con medidas.
- Opciones de despliegue: Core ML (etiqueta `coreml`); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `newexpert/qc_panel_final_model` | no disponible (50 KB segun la card) | no disponible (entrada 299x299) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Clasificadores de defectos industriales genericos (ResNet/MobileNet fine-tuned) | no disponible | no disponible | no disponible | variable segun backbone | no disponible |
| Otros modelos de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables directamente identificados en la informacion proporcionada; para una comparativa siginificativa habria que consultar benchmarks publicos de inspeccion visual de superficies (por ejemplo, MVTec AD), que no se han facilitado.

## Limitaciones y advertencias

- La model card indica que el baseline tenia una recall del 8 % en grietas capilares y que la validacion original estaba sesgada; no se han publicado cifras finales de recall/precision del candidato D.
- El repositorio no contiene licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- El repositorio tiene tamano 0,0 GB y no declara pipeline: los pesos podrian no estar disponibles o no ser utilizables directamente desde Hugging Face.
- No se documentan idiomas ni dominio de etiquetas (clases) ni umbrales de decision.
- Al tratarse de un clasificador especifico de paneles, no generaliza a otras tareas de vision sin reentrenamiento.
- La ejecucion descrita es via Core ML, lo que la limita al ecosistema Apple salvo conversion adicional.
- El texto de la model card contiene errores tipograficos y frases ambiguas; los datos tecnicos concretos quedan pendientes de confirmacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/newexpert/qc_panel_final_model
- Paper, blog, repositorio o demo adicionales: no disponible
