# onocloud/onoai-basalt-2.6-pro-GGUF

## Resumen

OnoAI Basalt 2.6 Pro es un modelo de generacion de texto desarrollado por OnoCloud, distribuido en formato GGUF bajo una licencia propia denominada "onocloud-sovereign-license". El modelo se presenta como parte de la familia Basalt, orientada a despliegues soberanos (sovereign) y compatible con el ecosistema Ollama, segun los tags de la model card. La libreria declarada es "basalt", un runtime propio del autor, lo que sugiere un stack de inferencia especifico en lugar de los frameworks habituales (transformers, llama.cpp generico).

La informacion publica disponible es muy limitada: el repositorio acumula 0 descargas y 0 likes en el momento de la consulta, y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de poder descargar los pesos. Los unicos idiomas declarados son arabe (ar) e ingles (en), sin soporte declarado de castellano.

Por el momento no se han publicado detalles sobre arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento en la informacion disponible. Esta ficha recoge exclusivamente los metadatos verificables del repositorio y marca como "no disponible" cualquier dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | onocloud-sovereign-license (licencia propia, acceso gated) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer denso, MoE, hibrido u otra) en los metadatos disponibles. La libreria declarada, "basalt", apunta a un runtime propietario de OnoCloud, y el formato de distribucion es GGUF, lo que indica que los pesos estan preparados para inferencia cuantizada en CPU/GPU mediante herramientas compatibles con dicho formato.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modo de razonamiento, etc.). Toda esta seccion queda pendiente de la documentacion que OnoCloud publique junto con el modelo.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Idiomas: arabe e ingles segun los tags del repositorio; no se declara castellano.
- Compatibilidad con Ollama: el tag "ollama" sugiere que el modelo puede desplegarse mediante dicho runtime.
- Enfoque "sovereign": el tag sugiere un posicionamiento orientado a despliegues con control de datos y posible uso on-premise, aunque no se detalla en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking o razonamiento explicito: no disponible.

## Casos de uso

- Despliegue on-premise en entornos con requisitos de soberania del dato: el tag "sovereign" y el formato GGUF permiten ejecutar el modelo en infraestructura propia sin depender de APIs externas, siempre que se acepten las condiciones de la licencia.
- Procesamiento de texto en arabe e ingles: adecuado para pipelines bilingues en esos dos idiomas, dado que son los unicos declarados.
- Integracion con Ollama: el tag correspondiente facilita probar el modelo en flujos de desarrollo local mediante `ollama run` una vez obtenido el acceso.
- Prototipado rapido en CPU/GPU consumer: al distribuirse en GGUF, puede ejecutarse en equipos sin GPUs de datacenter, aunque el rendimiento dependera del tamano real del modelo (no disponible).
- Evaluacion interna antes de adopcion: al ser un modelo gated con licencia propia, encaja en procesos de revision legal y tecnica previos a su uso en produccion.
- Experimentacion con el runtime "basalt": util para equipos que quieran evaluar el stack propietario de OnoCloud frente a alternativas basadas en llama.cpp o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el numero de parametros y las variantes de cuantizacion publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmable sin conocer el tamano del modelo; el formato GGUF sugiere que existe al menos una variante ejecutable en CPU o GPU consumer.
- Opciones de despliegue: Ollama (tag declarado), runtime "basalt" (libreria declarada) y, previsiblemente, herramientas compatibles con GGUF; no se confirma soporte de vLLM, TGI o llama.cpp generico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable sin conocer el tamano, la arquitectura y el rendimiento del modelo. Se indica "no disponible" para los tres ejes de comparacion habituales (parametros, contexto, benchmarks). Como referencia de categoria, el modelo se posiciona en el espacio de modelos GGUF bilingues arabe/ingles con licencia propia, pero no se dispone de datos para contrastarlo con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de OnoCloud en Hugging Face antes de descargar los pesos.
- Licencia propia: la "onocloud-sovereign-license" no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribution.
- Idiomas limitados: solo se declaran arabe e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Falta de transparencia tecnica: no se publican parametros, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad y adecuacion.
- Riesgo de alucinacion y sesgos: no evaluable sin documentacion ni resultados de evaluacion.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento sin traccion publica verificable.
- Dependencia de runtime propietario: la libreria "basalt" puede limitar la portabilidad frente a stacks abiertos.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.6-pro-GGUF
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
