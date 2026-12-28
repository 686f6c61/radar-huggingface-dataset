# Neurobrix/mochi-1-preview-nbx

## Resumen

Mochi-1-preview-nbx es una variante reempaquetada y ajustada del modelo de generacion de video texto-a-video Mochi 1 Preview, publicada por Neurobrix bajo su libreria propia `neurobrix` y con soporte de kernels Triton para inferencia local. El artefacto es un fine-tune del checkpoint `caralhox/mochi-1-preview` y se distribuye como un repositorio de gran tamano (61 GB) pensado para ejecucion en maquinas locales, no como un pipeline estandar de Diffusers.

El modelo resuelve la tarea de sintesis de video a partir de una descripcion textual. Su relevancia radica en que el empaquetado nbx anade una capa de ejecucion optimizada con Triton que busca reducir la friccion de despliegue en local frente al pipeline de referencia, manteniendo la licencia Apache 2.0 del modelo base y un acceso restringido mediante condiciones que deben aceptarse en Hugging Face.

No se dispone en la informacion proporcionada de datos sobre arquitectura interna, numero de parametros, longitud de contexto multimodal ni resultados de benchmarks. Esta ficha documenta exclusivamente lo verificable en la model card y en los metadatos del repositorio, marcando como "no disponible" todo aquello que no aparece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 61.0 GB, libreria `neurobrix`; no se especifica safetensors ni GGUF) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | Neurobrix/mochi-1-preview-nbx |
| Autor | Neurobrix |
| Pipeline | text-to-video |
| Modelo base | caralhox/mochi-1-preview |
| Tipo de relacion | finetune del modelo base |
| Libreria | neurobrix |
| Etiquetas | neurobrix, nbx, triton, local-inference, video, text-to-video, region:us |
| Descargas | 760 |
| Likes | 0 |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 61.0 GB |
| Creado | 2026-11-13 |
| Actualizado | 2026-12-28 |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo: no consta si emplea un backbone de difusion sobre transformer de video, un transformer espaciotemporal o un esquema hibrido, ni el numero de parametros, capas o dimensiones de los tensores latentes. Tampoco se especifica la resolucion de salida, la tasa de fotogramas soportada ni la duracion maxima del clip generado.

Respecto al entrenamiento, los metadatos indican unicamente que se trata de un fine-tune del checkpoint `caralhox/mochi-1-preview`. No se detallan el volumen de datos de video, la composicion del dataset, los pasos de ajuste ni si hubo tecnicas de preferencia como RLHF o DPO. La unica innovacion tecnica explicitamente citada en las etiquetas es el uso de Triton para la ejecucion local de la inferencia, lo que sugiere kernels optimizados en Python para GPU, pero no se documenta el detalle de dichos kernels, el ahorro de memoria esperado ni la ganancia de latencia.

## Capacidades

- Generacion de video a partir de texto (`text-to-video`), segun declara el campo `pipeline` del repositorio.
- Inferencia local habilitada por la libreria `neurobrix` y por etiquetas `local-inference` y `triton`.
- Ejecucion con kernels Triton, orientada a despliegue en GPU propia.
- Capacidades de generacion de imagen fija, audio o vision por comprension: no disponibles.
- Soporte de tool calling o function calling: no disponible; el pipeline declarado es exclusivamente generativo de video.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues en la salida de video: no disponibles; el campo de idiomas del repositorio figura como no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado de clips publicitarios en local: el modelo genera video a partir de prompts de texto sin depender de APIs externas, lo que resulta adecuado para equipos que necesitan iterar sobre variaciones de una escena sin coste por llamada y sin salida de datos hacia terceros.
- Generacion de material de storyboard para preproduccion audiovisual: permite convertir descripciones de plano en clips de referencia que validan encuadre y ritmo antes de rodar, aprovechando que el pipeline `text-to-video` no requiere infraestructura en la nube.
- Creacion de contenido para redes sociales con requisitos de privacidad: al ejecutarse en la propia GPU con la libreria `neurobrix`, el material no abandona el entorno del usuario, lo que encaja en flujos con datos sensibles o bajo NDA.
- Evaluacion e investigacion de modelos de difusion de video: el repositorio es un fine-tune publico y con licencia Apache 2.0, por lo que puede emplearse como punto de partida reproducible en experimentos academicos sobre calidad de generacion y consumo de memoria.
- Integracion en entornos con soporte Triton ya existente: equipos que ya usan kernels Triton en sus pipelines de vision pueden incorporar la generacion de video sin anadir una pila de dependencias distinta, segun sugiere la etiqueta `triton`.
- Generacion de B-roll y fondos animados para demos de producto: util cuando se necesita material de video corto para documentacion tecnica o paginas de producto y no se dispone de un presupuesto de produccion.

En todos los casos, el acceso restringido obliga a aceptar las condiciones del repositorio en Hugging Face antes de descargar los 61 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas objetivas de calidad de video (FVD, CLIP score, VBench), de fidelidad al prompt ni comparaciones cuantitativas con otros modelos texto-a-video en los metadatos facilitados.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 61.0 GB, por lo que se necesita al menos esa capacidad libre en disco para la descarga completa de los pesos.
- VRAM para inferencia: no disponible. No se especifica en la informacion proporcionada el consumo de memoria del modelo ni el de la libreria `neurobrix` con kernels Triton.
- GPU recomendadas: no disponibles. No hay indicacion de que el modelo quepa en GPU de consumo; el tamano del repositorio sugiere un checkpoint de gran formato, pero no se puede afirmar compatibilidad con tarjetas concretas.
- Compatibilidad con GPU de consumo (RTX 4090, RTX 3090 y similares): no disponible.
- Opciones de despliegue: la via documentada es la libreria `neurobrix` con kernels Triton. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio; el pipeline declarado es `text-to-video`, no de generacion de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de arquitectura para construir una comparativa cuantitativa. Las unicas referencias utiles son la relacion de linaje con el modelo base y la licencia.

| Modelo | Relacion | Licencia | Acceso | Parametros | Contexto | Benchmarks |
|---|---|---|---|---|---|---|
| Neurobrix/mochi-1-preview-nbx | Finetune empaquetado con libreria `neurobrix` y Triton | apache-2.0 | Restringido, requiere aceptar condiciones | no disponible | no disponible | no disponible |
| caralhox/mochi-1-preview | Modelo base del finetune | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos texto-a-video | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos; no es posible clonarlo ni integrarlo en CI sin un token con permisos concedidos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero requiere conservar avisos de copyright y la declaracion de cambios sobre el modelo base. Debe verificarse adicionalmente que el termino de uso del modelo base `caralhox/mochi-1-preview` no anada restricciones incompatibles, pues no esta documentado en la informacion disponible.
- Ausencia total de datos tecnicos: no hay informacion sobre resolucion, duracion del clip, tasa de fotogramas, ni calidad esperada; cualquier decision de produccion basada en este modelo debe hacerse tras pruebas propias.
- Sin resultados de benchmarks: no es posible estimar de forma objetiva la fidelidad al prompt ni la coherencia temporal del video generado.
- Sesgos: no disponibles. Al no documentarse la composicion del dataset de entrenamiento ni del finetune, no puede acotarse el sesgo demografico, cultural o de estilo del contenido generado.
- Riesgo de alucinacion visual: no cuantificado, aunque es una caracteristica habitual en generacion de video a partir de texto; no hay evidencia en la informacion proporcionada que lo confirme ni lo descarte.
- Idiomas: el campo de idiomas figura como no disponible, por lo que no se garantiza el comportamiento del modelo con prompts en idiomas distintos de aquellos con los que se ajusto.
- Soporte comunitario: 0 likes y 760 descargas en los metadatos, sin senales de un ecosistema amplio de usuarios o incidencias resueltas.
- Dependencia de la libreria `neurobrix`: el despliegue esta atado a una libreria propia cuya documentacion, mantenimiento y compatibilidad de versiones no se detallan.
- Uso en produccion: sin datos de latencia, throughput ni consumo de memoria, la planificacion de capacidad y los acuerdos de nivel de servicio no pueden establecerse a partir de la ficha del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurobrix/mochi-1-preview-nbx
- Modelo base en Hugging Face: https://huggingface.co/caralhox/mochi-1-preview
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
