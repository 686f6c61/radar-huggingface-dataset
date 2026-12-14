# PenguinBMDevs/lumino-canary

## Resumen

Lumino-canary es un modelo publicado en Hugging Face por el colectivo PenguinBMDevs bajo licencia AGPL-3.0. La model card distribuida con el repositorio no contiene ningun contenido tecnico: unicamente incluye el bloque de metadatos con la licencia, sin descripcion, sin arquitectura declarada, sin datos de entrenamiento ni instrucciones de uso. El repositorio ocupa 23,4 GB, un tamano compatible con pesos en precision completa o media de un modelo de varios miles de millones de parametros, pero no hay informacion que permita confirmar la arquitectura, el numero de parametros ni la longitud de contexto.

El modelo no registra descargas en el momento de la consulta y cuenta con un solo "like", lo que sugiere una publicacion reciente o de muy baja difusion. La fecha de creacion indicada es el 4 de octubre de 2026 y la ultima actualizacion el 14 de diciembre de 2026.

Por tanto, esta ficha se limita a documentar los escasos datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier evaluacion de capacidades, rendimiento o idoneidad para produccion requeriria que el autor completase la model card o que un tercero realizase una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repo de 23,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se declaran ficheros GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio no especifica safetensors, GGUF ni otros formatos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no indica si se trata de un transformer denso, un mixture of experts, un modelo hibrido con componentes de espacio de estados o cualquier otra variante. Tampoco se documenta el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares.

El unico dato estructural disponible es el tamano del repositorio (23,4 GB), que sirve como cota superior del espacio ocupado por los pesos y artefactos asociados, pero no permite inferir de forma fiable el numero de parametros sin conocer la precision de almacenamiento y si el repositorio incluye multiples copias o ficheros auxiliares.

## Capacidades

- No se han documentado capacidades en la model card.
- No hay informacion sobre generacion de texto, razonamiento, codigo o matematicas.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas cubiertos.
- No se mencionan modos especiales (modo de razonamiento, vision, audio u otros).

## Casos de uso

- Evaluacion exploratoria en laboratorio: el modelo puede descargarse y probarse en un entorno aislado para determinar empiricamente sus capacidades, dado que el autor no las documenta. Requiere disponer de al menos 23,4 GB de almacenamiento y recursos de inferencia adecuados al tamano real de los pesos.
- Pruebas de integracion con frameworks de inferencia: util para verificar si los pesos cargan correctamente en herramientas como transformers, vLLM o llama.cpp, siempre que el formato de pesos sea compatible, algo que no se especifica.
- Investigacion sobre licencias copyleft en IA: el modelo sirve como caso de estudio de publicacion bajo AGPL-3.0, una licencia poco habitual en modelos de lenguaje y con implicaciones relevantes para el despliegue comercial.
- Reproduccion y auditoria por terceros: al no haber model card tecnica, un equipo de evaluacion puede generar su propia documentacion a partir de pruebas controladas.
- Uso educativo: como ejemplo de repositorio con metadatos incompletos, util en formacion sobre buenas practicas de publicacion de modelos.
- No se recomienda ningun caso de uso en produccion hasta que el autor publique especificaciones verificables y resultados de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (23,4 GB) sugiere que la inferencia en precision completa o media podria requerir del orden de 24 GB o mas de memoria, pero no puede confirmarse sin conocer el numero de parametros y el formato de los pesos.
- GPU recomendadas: no disponible. Como referencia general, un repositorio de este tamano encaja en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4 con cuantizacion) o en aceleradores de datacenter (A100, H100) si el modelo resulta ser de mayor escala.
- Compatibilidad con GPU de consumo: incierta; depende del formato de pesos y de si existen cuantizaciones publicadas, que no se declaran.
- Opciones de despliegue: no documentadas por el autor. La viabilidad de vLLM, llama.cpp, Ollama o TGI depende del formato de pesos, que no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La ausencia de informacion sobre parametros, contexto y capacidades impide establecer una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no contiene informacion tecnica: no hay descripcion, arquitectura, datos de entrenamiento ni instrucciones de uso.
- No se puede verificar el numero de parametros, la longitud de contexto ni los idiomas soportados.
- Riesgo de alucinacion y sesgos: desconocidos, al no existir evaluacion publicada.
- La licencia AGPL-3.0 es una licencia copyleft fuerte: el uso del modelo a traves de servicios en red puede obligar a liberar el codigo fuente de la aplicacion que lo integra. Es imprescindible revisar las implicaciones con asesoria legal antes de cualquier despliegue comercial.
- El modelo no registra descargas y tiene una difusion minima, lo que reduce la probabilidad de que haya sido auditado por terceros.
- No debe utilizarse en produccion sin una evaluacion independiente previa de calidad, seguridad y comportamiento.
- El repositorio no declara pipeline ni tarea en Hugging Face, lo que complica la integracion automatica con herramientas del ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PenguinBMDevs/lumino-canary
- Texto de la licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- No se han encontrado papers, blogs, repositorios adicionales ni demos asociados al modelo en la informacion disponible.
