# sandpies/magi2-exp-01

## Resumen

MAGI-2 experiment 01 (repositorio `sandpies/magi2-exp-01`) es un conjunto parcial de pesos de expertos cuantizados derivados del modelo MAGI-2, publicado por el usuario `sandpies` y atribuido en su model card a SANDAI PTE. LIMITED. No es un modelo ejecutable de forma autonoma: contiene unicamente ficheros `.mmqgpu` con expertos cuantizados a partir del checkpoint original en BF16, y solo cubre las capas 2, 17, 31 y 37.

La relevancia practica de esta publicacion es limitada y de caracter experimental: sirve como material de inspeccion o como pieza parcial para quien ya disponga del checkpoint completo de MAGI-2 y del runtime capaz de cargar el formato `.mmqgpu`. El repositorio ocupa 27,3 GB, lo que da una idea del volumen de pesos incluidos pese a ser un subconjunto de capas.

No se dispone de informacion publicada en el repositorio sobre arquitectura, numero de parametros, longitud de contexto, idiomas o resultados de evaluacion. La model card solo documenta el origen de los ficheros, su caracter parcial y el regimen de licencia aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MAGI-2; esta publicacion solo contiene expertos cuantizados de 4 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de expertos cuantizados en formato `.mmqgpu`, derivados de un checkpoint BF16 |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement (con restricciones de uso, anexo de politica de uso aceptable y uso comercial sujeto a autorizacion escrita expresa) |
| Formato de pesos | `.mmqgpu` (expertos cuantizados); el checkpoint fuente esta en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base. La model card indica que se trata de una modificacion basada en el modelo MAGI y que los ficheros `.mmqgpu` son pesos de expertos cuantizados a partir del checkpoint original en BF16, lo que sugiere una arquitectura con componentes de tipo mezcla de expertos (MoE), aunque el numero de expertos, la dimension oculta, el regimen de enrutamiento y el total de parametros no se detallan en el repositorio.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni sobre fases de ajuste como RLHF o DPO. El unico dato tecnico verificable es la cobertura parcial del conjunto: las capas 2, 17, 31 y 37, explicitamente insuficiente para ejecutar el modelo de forma autonoma segun el propio autor.

## Capacidades

- Generacion de texto: no verificable en esta publicacion, al no ser un modelo ejecutable de forma autonoma.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Inspeccion y analisis de pesos: el material permite examinar expertos cuantizados de determinadas capas del checkpoint MAGI-2.

## Casos de uso

- Investigacion sobre cuantizacion de expertos: analizar como se comportan los pesos `.mmqgpu` frente al checkpoint BF16 de referencia en las capas 2, 17, 31 y 37, midiendo error de reconstruccion o divergencia de activaciones.
- Desarrollo de runtimes compatibles: usar estos ficheros como muestra reducida para implementar o depurar cargadores de `.mmqgpu` sin necesidad de manejar el checkpoint completo.
- Validacion parcial de pipelines de despliegue: comprobar que el proceso de carga, mapeo de tensores y asignacion de memoria funciona con un subconjunto acotado de capas antes de escalar al modelo completo.
- Auditoria de formato y metadatos: revisar cabeceras, cuantizacion y estructura interna de los ficheros antes de integrarlos en un flujo de conversion hacia GGUF u otros formatos.
- Experimentos de reemplazo selectivo de capas: sustituir capas concretas de un checkpoint MAGI-2 completo por estas versiones cuantizadas y medir el impacto en perplejidad o tareas especificas.
- Documentacion de cumplimiento: estudiar la aplicacion practica de la MAGI Model Community License Agreement sobre artefactos derivados, incluida la seccion de uso comercial y la politica de uso aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia autonoma: no aplica, porque el autor indica explicitamente que este conjunto parcial no puede ejecutarse como modelo independiente.
- Almacenamiento: el repositorio ocupa 27,3 GB, por lo que se requiere al menos ese espacio en disco para descargarlo y procesarlo.
- VRAM para ejecutar el modelo completo: no disponible, ya que no se publican parametros totales ni activos del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion proporcionada.
- Opciones de despliegue: no disponible; el formato `.mmqgpu` no aparece entre los backends estandar documentados (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de publicacion |
|---|---|---|---|---|
| sandpies/magi2-exp-01 | no disponible | no disponible | MAGI Model Community License (uso comercial restringido) | Subconjunto parcial de expertos cuantizados, no ejecutable |
| sand-ai/MAGI-2 | no disponible | no disponible | MAGI Model Community License | Checkpoint base en BF16 del que derivan estos pesos |
| Otros modelos MoE abiertos de gran tamano | no disponible | no disponible | variable | no disponible |

No se dispone de informacion suficiente para comparar rendimiento, parametros o contexto con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: solo incluye expertos cuantizados de las capas 2, 17, 31 y 37, y el propio autor advierte de que no puede ejecutarse aislado.
- Licencia restrictiva: la MAGI Model Community License Agreement impone restricciones de uso y exige autorizacion escrita expresa para uso comercial; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier integracion en producto.
- Sin informacion sobre arquitectura, parametros, contexto, idiomas o datos de entrenamiento, no es posible evaluar riesgos de sesgo, alucinacion o calidad de generacion a partir de este repositorio.
- Formato propietario: `.mmqgpu` no es un formato estandar de la comunidad, lo que limita las opciones de despliegue y aumenta la dependencia del runtime del autor original.
- Tamano relevante (27,3 GB) para tratarse de un subconjunto parcial, lo que conviene tener en cuenta en entornos con almacenamiento o ancho de banda limitados.
- Publicacion sin descargas ni likes y con fecha de creacion muy reciente: no hay evidencia de uso en la comunidad ni validacion independiente.
- Riesgo de deriva si el checkpoint fuente `sand-ai/MAGI-2` se actualiza, dado que la model card fija una revision concreta como origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/magi2-exp-01
- Checkpoint fuente MAGI-2: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Licencia referenciada en el repositorio: `LICENSE` (MAGI Model Community License Agreement)
- Aviso legal referenciado en el repositorio: `NOTICE`
