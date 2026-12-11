# ppkk12/neuromesh-qwen38-27b-q4_0

## Resumen

Neuromesh-qwen38-27b-q4_0 es un paquete de pesos cuantizados en formato NeuroMesh derivado de huihui-ai/Huihui-Qwen3.8-27B-abliterated, una version "abliterated" (con los mecanismos de rechazo eliminados) del modelo Qwen3.8-27B del equipo Qwen. Lo publica el usuario ppkk12 en Hugging Face y no constituye un checkpoint compatible con transformers ni con GGUF, sino un conjunto de shards por capas en cuantizacion Q4_0 acompanados de un manifest.json que fija el SHA-256 de cada fichero. Esta pensado para el runtime NeuroMesh, que carga los pesos desde la URL resolve/main/ del repositorio y reparte las capas entre varios dispositivos.

El interes practico del paquete es doble: por un lado, permite ejecutar un modelo de aproximadamente 27.000 millones de parametros en un unico GPU de 24 GB o repartido entre tres o mas dispositivos, gracias a los cerca de 15 GB de shards Q4_0; por otro, al provenir de una variante abliterated, elimina las negativas aprendidas del modelo original, lo que lo hace relevante para investigacion sobre alineamiento, red teaming y generacion sin restricciones, pero tambien conlleva riesgos evidentes de uso.

La informacion publicada es escasa: el repositorio no declara pipeline, idiomas ni resultados de evaluacion, y en el momento de redactar esta ficha no registra descargas ni likes. La licencia es Apache-2.0, heredada del modelo base, y el credito de los pesos corresponde al equipo Qwen y a huihui-ai por la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | ~27.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unica incluida en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NeuroMesh (shards Q4_0 por capas + manifest.json con SHA-256); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no aporta informacion propia sobre arquitectura ni entrenamiento: hereda integramente los pesos de huihui-ai/Huihui-Qwen3.8-27B-abliterated (revision 739e3c5), que a su vez es una version del Qwen3.8-27B con la tecnica de abliteration aplicada. Esta tecnica elimina la direccion de rechazo en el espacio de activaciones del modelo, de modo que las respuestas que el modelo original rechazaria pasan a generarse. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni innovaciones de decodificacion.

La unica innovacion tecnica documentada es el propio formato NeuroMesh: los pesos se dividen en 68 ficheros que suman 14,10 GiB, cada uno con su SHA-256 fijado en manifest.json, y el runtime verifica cada shard al cargarlo. El modelo se distribuye por capas entre varios dispositivos, lo que permite inferencia colaborativa o en un solo GPU de 24 GB.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen3.8-27B subyacente (sin evaluacion publicada en este repositorio).
- Generacion sin rechazo: al ser abliterated, responde a peticiones que el modelo original declinaria.
- Carga verificada por hash: cada shard se valida con SHA-256 al cargar, lo que protege la integridad de los pesos.
- Ejecucion distribuida: el runtime NeuroMesh reparte las capas entre varios dispositivos.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: comparar las respuestas del modelo abliterated con las del Qwen3.8-27B original para estudiar como se distribuye la direccion de rechazo en las activaciones y que capacidades se ven afectadas.
- Red teaming y evaluacion de seguridad: generar respuestas a peticiones adversarias para probar filtros, clasificadores y guardrails en pipelines de moderacion antes de desplegarlos.
- Inferencia en un unico GPU de 24 GB: los cerca de 15 GB de shards Q4_0 permiten ejecutar un modelo de ~27B en una RTX 4090 o similar, sin necesidad de infraestructura multi-GPU.
- Despliegue distribuido en nodos: el formato NeuroMesh esta disenado para repartir capas entre tres o mas dispositivos, util en clusters pequenos o entornos de computacion voluntaria.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido experimental donde las negativas del modelo original resultan un obstaculo, con revision humana posterior.
- Pruebas de integridad de artefactos: el manifest con SHA-256 por shard sirve como ejemplo de cadena de custodia de pesos en pipelines de distribucion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB para los pesos Q4_0, mas overhead de activaciones y KV cache (no cuantificado en la model card).
- Un unico GPU de 24 GB (por ejemplo, RTX 4090, A10G o L4 de 24 GB) es suficiente segun el autor.
- Alternativa multi-dispositivo: tres o mas dispositivos, ya que el runtime NeuroMesh reparte las capas.
- GPU de datacenter (A100, H100) compatibles por VRAM, aunque no se documenta soporte especifico.
- Despliegue: exclusivamente mediante el runtime NeuroMesh; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppkk12/neuromesh-qwen38-27b-q4_0 | ~27B | no disponible | NeuroMesh Q4_0 | Apache-2.0 | Hugging Face, runtime NeuroMesh |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27B | no disponible | safetensors (formato habitual del autor) | Apache-2.0 | Hugging Face, transformers |
| Qwen3.8-27B (original) | ~27B | no disponible | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: acepta peticiones que el modelo original rechazaria; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido danino, sesgado o inexacto sin las salvaguardas originales; no recomendado para aplicaciones de cara al publico sin moderacion adicional.
- La abliteration puede degradar capacidades generales del modelo, aunque no se publican evaluaciones que lo cuantifiquen.
- Formato propietario: solo funciona con el runtime NeuroMesh; no se puede cargar en transformers, llama.cpp, Ollama, vLLM ni TGI.
- Sin datos de contexto, idiomas ni benchmarks: dificil evaluar su idoneidad para produccion.
- Repositorio sin descargas ni likes y con pipeline no declarado: madurez y mantenimiento inciertos.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y eticas del contenido generado por un modelo sin rechazo son responsabilidad del desplegador.
- Verificacion por SHA-256 disponible solo si se usa el manifest oficial; descargas parciales o modificadas deben rechazarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ppkk12/neuromesh-qwen38-27b-q4_0
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Manifest del paquete: https://huggingface.co/ppkk12/neuromesh-qwen38-27b-q4_0/resolve/main/manifest.json
