# nvidia/EgoHand-v2-EA

## Resumen

EgoHand-v2-EA es un modelo publicado por NVIDIA en Hugging Face como un ajuste fino (finetune) del modelo base Cosmos3-Nano, con EgoHand-v1 como referencia previa de la familia. El identificador del repositorio y la nomenclatura sugieren un modelo orientado a la generacion y comprension de manos en escenarios de vision en primera persona (egocentrica), aunque la informacion disponible no detalla la tarea exacta ni el pipeline asociado. El repositorio ocupa 5,8 GB y esta sujeto a acceso restringido (gated), lo que exige aceptar las condiciones de la licencia antes de la descarga.

El modelo se distribuye bajo la licencia NVIDIA Software and Model Evaluation License, una licencia propia de NVIDIA que no es de codigo abierto estandar y que impone condiciones especificas de evaluacion y uso. No se dispone de datos publicos sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada. Su relevancia actual radica en que NVIDIA lo mantiene activamente (creado en diciembre de 2026 y actualizado pocos dias despues) como parte de su linea Cosmos de modelos de mundo y vision, aunque la documentacion publica accesible es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-software-and-model-evaluation-license (acceso restringido) |
| Formato de pesos | no disponible (tamano del repo: 5,8 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. El unico dato estructural es que se trata de un ajuste fino sobre nvidia/Cosmos3-Nano, un modelo de la familia Cosmos de NVIDIA orientada a modelos de mundo y generacion/comprension visual. La referencia a EgoHand-v1 como modelo base previo indica una evolucion iterativa de la familia EgoHand.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. El tamano del repositorio (5,8 GB) es compatible con pesos en precision media (por ejemplo, fp16 o bf16) de un modelo de varios miles de millones de parametros, pero no permite inferir el numero exacto de parametros sin conocer el formato de pesos.

## Capacidades

- No se dispone de una lista oficial de capacidades en la informacion proporcionada.
- Por su nombre y su base Cosmos3-Nano, es plausible que el modelo aborde tareas de vision por computador relacionadas con manos y escenas egocentricas, pero esto no esta confirmado en la documentacion disponible.
- No hay informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre capacidades de audio u otras modalidades.

## Casos de uso

Dado que no se dispone de documentacion detallada sobre las capacidades del modelo, los siguientes casos son orientativos y deben validarse tras aceptar la licencia y acceder a la model card completa:

- Investigacion en vision egocentrica: el modelo podria emplearse como base para experimentos de deteccion, seguimiento o generacion de manos en videos grabados desde un punto de vista en primera persona, aprovechando su origen en la familia Cosmos.
- Generacion de datos sinteticos para entrenamiento: si el modelo hereda capacidades generativas de Cosmos3-Nano, podria usarse para sintetizar imagenes o clips de manos en contextos variados y aumentar datasets de entrenamiento.
- Anotacion asistida de datasets: en pipelines de etiquetado de manos o gestos, el modelo podria predecir anotaciones que luego revisaria un humano, reduciendo el coste de etiquetado manual.
- Evaluacion comparativa de modelos de mundo: como finetune de Cosmos3-Nano, sirve para medir el efecto del ajuste especifico sobre tareas de manos frente al modelo base.
- Prototipado en realidad aumentada o virtual: en aplicaciones que requieran comprender la pose o presencia de manos del usuario, el modelo podria integrarse como componente de percepcion, sujeto a validacion empirica.
- Investigacion academica comparativa: bajo la licencia de evaluacion de NVIDIA, el modelo esta pensado para evaluacion, por lo que encaja en estudios que comparen modelos de vision de NVIDIA frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (5,8 GB) sugiere que los pesos en precision media caben en GPUs con al menos 8-12 GB de VRAM, pero no se confirma el formato ni el pico de memoria en ejecucion.
- GPU recomendadas: no disponible. Por el origen NVIDIA y el tamano, es razonable esperar compatibilidad con GPUs NVIDIA Ampere o superiores (A100, H100, RTX 3090/4090), pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si en GPUs con 12 GB o mas, aunque no confirmado.
- Opciones de despliegue: no disponible (no se especifica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. El unico punto de referencia claro es el modelo base declarado:

| Modelo | Relacion | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| nvidia/EgoHand-v2-EA | Finetune de Cosmos3-Nano | no disponible | no disponible | NVIDIA Software and Model Evaluation License | Restringido (gated) |
| nvidia/Cosmos3-Nano | Modelo base | no disponible | no disponible | no disponible | no disponible |
| nvidia/EgoHand-v1 | Version previa de la familia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion publica disponible es minima: no hay arquitectura, parametros, contexto, idiomas ni benchmarks, lo que impide evaluar el modelo con rigor sin acceder a la model card completa tras aceptar la licencia.
- La licencia NVIDIA Software and Model Evaluation License no es de codigo abierto y esta orientada a evaluacion; el uso comercial en produccion requiere revisar los terminos y probablemente permisos adicionales de NVIDIA.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a pipelines automatizados.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible; en modelos de vision generativa conviene validar cualitativamente las salidas antes de usarlas en produccion.
- Al tratarse de un finetune especializado (EgoHand), es esperable un rendimiento inferior al modelo base en tareas generales fuera de su dominio, aunque esto no esta cuantificado.
- No se especifican limitaciones de contexto ni de idioma porque no hay datos al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/EgoHand-v2-EA
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Version previa EgoHand-v1: https://huggingface.co/nvidia/EgoHand-v1
- Web oficial de NVIDIA: https://www.nvidia.com/
- Pagina de drivers de NVIDIA: https://www.nvidia.com/fr-fr/drivers/
