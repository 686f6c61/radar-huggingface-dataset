# Tohirju/sl-corrie

## Resumen

`Tohirju/sl-corrie` es un modelo publicado en Hugging Face por el usuario Tohirju bajo una licencia de tipo "other" y con acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de poder descargar los pesos. El repositorio ocupa aproximadamente 0,1 GB y contiene pesos en formato safetensors, un tamano que sugiere un modelo de muy pocos parametros o un adaptador (LoRA/adapter) mas que un modelo base completo. No se ha publicado informacion sobre arquitectura, contexto, datos de entrenamiento ni capacidades en la informacion disponible.

La ficha se ha elaborado exclusivamente a partir de los metadatos publicos del repositorio. No hay model card accesible, pipeline declarado ni idiomas listados, por lo que la mayoria de las especificaciones tecnicas figuran como "no disponible". Se recomienda tratar cualquier dato no confirmado como desconocido y verificar directamente el repositorio tras solicitar acceso.

Dado el caracter restringido del acceso y la ausencia de documentacion publica, este modelo no deberia considerarse para evaluaciones comparativas ni para despliegues en produccion sin una revision previa de sus condiciones de licencia y de la model card interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repo de 0,1 GB, compatible con modelo pequeno o adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en los metadatos disponibles. El tag `safetensors` confirma unicamente el formato de serializacion de los pesos, no la familia arquitectonica (transformer denso, MoE, SSM o hibrido). El tamano del repositorio, en torno a 0,1 GB, es coherente con un modelo de menos de 100 millones de parametros en precision reducida o con un conjunto de adaptadores, pero no permite determinar la arquitectura ni el numero de parametros con certeza.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. No se documentan innovaciones tecnicas (atencion lineal, decodificacion especulativa, destilacion, etc.). Toda esta seccion queda pendiente de la model card a la que se accede tras aceptar las condiciones del repositorio.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas en los metadatos).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Generacion de texto, codigo o matematicas: no confirmado.

## Casos de uso

- Evaluacion interna controlada: solicitar acceso al repositorio y ejecutar pruebas de humo (perplejidad, generacion basica) antes de considerar cualquier integracion, dado que no hay documentacion publica.
- Investigacion sobre adaptadores de bajo rango: si el contenido del repositorio resulta ser un adaptador, podria emplearse para experimentar con fine-tuning sobre un modelo base, siempre que la licencia "other" lo permita.
- Prototipado offline en entornos con recursos limitados: el tamano de 0,1 GB permite cargar los pesos en CPU o en GPUs de gama baja para pruebas de concepto.
- Verificacion de pipelines de Hugging Face: util como caso de prueba para flujos que requieren gestion de acceso gated y aceptacion de terminos.
- Analisis de licencias: estudio comparativo de modelos con licencia "other" y acceso restringido en el ecosistema open source.
- Docencia sobre publicacion de modelos: ejemplo de repositorio con metadatos minimos para discutir buenas practicas de model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con un repositorio de 0,1 GB, la carga en memoria seria inferior a 1 GB en la mayoria de configuraciones, pero se desconoce el modelo real.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente (RTX 3060 o superior) seria suficiente si se trata de un modelo pequeno o un adaptador.
- Compatibilidad con GPU consumer: probable por el tamano del repo, no confirmada.
- Opciones de despliegue: no documentadas; al no haber variantes GGUF, llama.cpp y Ollama no son utilizables directamente salvo conversion manual. vLLM y TGI requeririan confirmar la arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre parametros, contexto o rendimiento para establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que impide su uso inmediato en pipelines automatizados.
- Licencia "other": las condiciones reales de uso comercial no se detallan en los metadatos; es imprescindible revisar el texto completo de la licencia antes de cualquier despliegue.
- Ausencia de model card publica: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones, lo que impide valorar riesgos de alucinacion o sesgo.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningun otro idioma.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion por parte de la comunidad.
- Repositorio de 0,1 GB: si se trata de un adaptador, requiere un modelo base no especificado, lo que anade una dependencia no documentada.
- No apto para produccion sin auditoria previa del contenido del repositorio y de sus terminos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-corrie
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
