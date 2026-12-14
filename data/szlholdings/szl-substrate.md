# SZLHOLDINGS/szl-substrate

## Resumen

szl-substrate es un repositorio publicado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un "mirror pointer" (un puntero espejo) hacia el repositorio de GitHub `szl-holdings/szl-substrate`, descrito por el autor como un "estate alignment pass C". La model card indica explicitamente que la fuente de verdad permanece en GitHub y que este repositorio de Hugging Face es un "discoverability/alignment stub", es decir, un marcador de presencia sin artefactos de inferencia.

No se dispone de informacion sobre arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni capacidades del supuesto modelo. El repositorio no incluye pesos, no declara licencia, no especifica idiomas y no registra descargas ni interacciones en el momento de la consulta. Cualquier evaluacion tecnica del modelo resulta por tanto imposible con los datos disponibles.

La relevancia practica de esta ficha es limitada: sirve para documentar que el identificador `SZLHOLDINGS/szl-substrate` no corresponde a un modelo desplegable y que quien busque los artefactos reales debe acudir al repositorio de GitHub referenciado. Se recomienda precaucion antes de integrar este identificador en cualquier pipeline, ya que no hay pesos que cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card indica "No weights uploaded") |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, tokenizador, corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas. El unico contenido sustantivo es la declaracion de que se trata de un puntero a un repositorio externo y que no se han subido pesos.

El termino "alignment pass C" que aparece en la descripcion sugiere un proceso interno de la organizacion, pero no se aporta definicion, documentacion ni artefactos que permitan interpretarlo tecnicamente.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingues.
- No se mencionan modos especiales (thinking mode, vision, audio u otros).
- El repositorio no contiene pesos, por lo que no es ejecutable como modelo.

## Casos de uso

- Verificacion de procedencia: usar el repositorio como punto de entrada para localizar el repositorio de GitHub `szl-holdings/szl-substrate`, que el autor declara como fuente de verdad.
- Auditoria de catalogo: inventariar identificadores de Hugging Face que no contienen artefactos de modelo para evitar incluirlos en pipelines de evaluacion automatica.
- Documentacion interna: registrar en la wiki de un equipo que este identificador es un stub y no un modelo desplegable, evitando intentos fallidos de descarga.
- Trazabilidad de linaje: enlazar este puntero con el repositorio de GitHub en herramientas de gestion de dependencias o SBOM para mantener la cadena de origen.
- Monitorizacion de repositorios: incluir el identificador en un job que detecte si en el futuro se suben pesos o se declara licencia, y notifique al equipo.
- Formacion y revision: emplear el caso como ejemplo documentado de repositorio "discoverability stub" en guias internas sobre como evaluar model cards antes de adoptar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, ya que no hay artefactos que cargar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no hay informacion sobre arquitectura, tamano, tarea ni rendimiento que permita establecer una categoria de comparacion.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier intento de cargarlo como modelo fallara.
- La licencia no esta declarada, por lo que no puede asumirse ningun permiso de uso comercial ni de redistribucion.
- No se declaran idiomas soportados ni sesgos conocidos, al no existir un modelo subyacente descrito.
- El riesgo de alucinacion no es evaluable sin pesos ni documentacion tecnica.
- La fuente de verdad declarada es un repositorio de GitHub externo; la disponibilidad, licencia y contenido reales dependen de ese repositorio, no de Hugging Face.
- El identificador puede confundirse con un modelo real en busquedas automatizadas; conviene filtrarlo en catalogos y pipelines.
- No se debe citar este repositorio como evidencia de existencia de un modelo entrenado sin verificar previamente el repositorio de GitHub referenciado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-substrate
- Repositorio de GitHub referenciado en la model card: https://github.com/szl-holdings/szl-substrate
