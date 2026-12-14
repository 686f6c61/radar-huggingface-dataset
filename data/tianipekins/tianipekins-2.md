# tianipekins/TianiPekins

## Resumen

TianiPekins es un repositorio publicado en Hugging Face bajo el identificador `tianipekins/TianiPekins` por el autor del mismo nombre, Tiani Pekins Ebika, ingeniero de software e investigador en IA radicado en Buea (Camerún). El contenido de la model card no describe un modelo de lenguaje: se trata de una página de perfil personal en la que el autor presenta su trayectoria académica y profesional, su tesis de máster en la Universidad de Buea sobre ajuste fino de modelos de lenguaje pequeños para traducción texto-a-SQL en lenguajes africanos de bajos recursos y con mezcla de código (proyecto `KamtokSQL`), y su actividad en LAB 237 y LocalHands.

No se proporciona información sobre arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni resultados de evaluación. El repositorio está etiquetado con el idioma inglés y licencia Apache 2.0, pero no declara pipeline de inferencia ni pesos publicados en los metadatos disponibles.

Por tanto, esta ficha documenta lo que el repositorio contiene realmente y marca como no disponible toda especificación técnica que no haya sido publicada. Cualquier evaluación de capacidades, rendimiento o idoneidad para producción queda pendiente de que el autor publique un modelo con pesos y documentación técnica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se listan ficheros de pesos en la informacion proporcionada) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no menciona transformer, MoE, SSM ni ninguna variante hibrida, y tampoco describe el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico contenido tecnico relacionado con investigacion es la descripcion de la tesis de master del autor: ajuste fino de modelos de lenguaje pequenos (SLM) para traduccion texto-a-SQL en lenguajes africanos de bajos recursos con mezcla de codigo, bajo el nombre de proyecto `KamtokSQL`, co-supervisada por el Dr. Sop Deffo Lionel Landry (Universidad de Buea) y el Dr. Ndivhuwo Makondo (IBM Research / Wits). No se especifica que modelo base se utiliza, que tamano tiene ni que resultados se han obtenido.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision para este repositorio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- El unico idioma declarado en los metadatos es el ingles.
- No se declara modo de razonamiento (thinking mode), vision, audio ni ninguna capacidad especial.
- El repositorio no expone pipeline de inferencia, por lo que no es posible invocarlo como modelo en la plataforma.

## Casos de uso

No es posible enumerar casos de uso practicos para un modelo del que no se han publicado pesos, arquitectura ni capacidades. Los unicos escenarios que el contenido del repositorio permite describir son los relacionados con la actividad investigadora del autor, no con el uso del repositorio como modelo:

- Consulta de trayectoria profesional: el repositorio puede usarse como tarjeta de presentacion del autor, con enlaces a su portafolio, ORCID, GitHub y LinkedIn.
- Seguimiento de la investigacion en texto-a-SQL para lenguajes africanos: la model card referencia el proyecto `KamtokSQL` y el dataset de LAB 237, que podrian ser puntos de partida para colaboraciones o replicas.
- Localizacion de recursos de LAB 237: el enlace a la organizacion en Hugging Face permite explorar datasets y modelos del grupo de investigacion.
- Contacto academico: los enlaces a la Universidad de Buea y a los supervisores permiten iniciar contacto para colaboracion en NLP de bajos recursos.
- Referencia para proyectos de HCI y sistemas distribuidos: el perfil describe la interseccion entre sistemas distribuidos, HCI y NLP aplicado.
- Difusion de la comunidad Silicon Mountain: el repositorio puede servir para dar visibilidad al ecosistema tecnologico de Buea.

Ninguno de estos casos implica ejecutar el repositorio como modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamano del modelo ni los formatos de cuantizacion.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se listan pesos ni configuracion de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No es posible establecer una comparativa porque no se ha publicado informacion sobre parametros, contexto, rendimiento ni formato de pesos del repositorio, y no se identifica una categoria funcional a la que pertenezca.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tianipekins/TianiPekins | no disponible | no disponible | Apache 2.0 | repositorio sin pesos declarados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene, segun la informacion disponible, un modelo de lenguaje con pesos publicados; la model card es una pagina de perfil personal.
- No se puede evaluar sesgo, alucinacion ni calidad de generacion porque no hay modelo que ejecutar.
- El unico idioma declarado es el ingles; no hay soporte multilingue documentado, a pesar de que la investigacion del autor se centra en lenguajes africanos.
- La licencia Apache 2.0 figura en los metadatos, pero al no existir artefactos de modelo no queda claro a que se aplica exactamente.
- No debe citarse este repositorio como un modelo de IA en publicaciones tecnicas sin verificar antes si el autor publica pesos y documentacion en el futuro.
- La fecha de creacion indicada en los metadatos (2026-09-09) es posterior a la fecha actual de referencia habitual; conviene verificar la coherencia temporal de los metadatos antes de citarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tianipekins/TianiPekins
- Portafolio del autor: https://tianipekins.com
- ORCID: https://orcid.org/0009-0007-2550-3797
- LAB 237: https://lab237.org
- GitHub del autor: https://github.com/Tpekins
- LinkedIn: https://cm.linkedin.com/in/tiani-pekins-ebika
- Correo de contacto: tiani@tianipekins.com
- LocalHands: https://localhands.africa
- Organizacion LAB 237 en Hugging Face: https://huggingface.co/datasets/lab-237
