# Xylolabs/smolvla-base-Tenstorrent-Tensix

## Resumen

SmolVLA for Tenstorrent Tensix es un paquete de componentes de inferencia extraidos de SmolVLA (`lerobot/smolvla_base`), un modelo de vision-lenguaje-accion (VLA) para robotica desarrollado originalmente por Hugging Face dentro del ecosistema LeRobot. El repositorio, publicado por Xylolabs, no contiene el modelo completo sino un subconjunto seleccionado de pesos (vision mas conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblaje) preparados para su despliegue en hardware Tenstorrent Tensix. Se omite la cabeza del modelo de lenguaje, que no se usa en inferencia de politica robotica.

El paquete ocupa 0,81 GB en el directorio `components-bf16/`, con pesos en FP32 y BF16 en formato safetensors. La relevancia de esta ficha radica en que permite ejecutar la politica SmolVLA sobre aceleradores Tenstorrent (Blackhole, Wormhole) en lugar de GPU convencionales, un nicho emergente para robotica de bajo coste y edge computing. No es un modelo de proposito general: es un artefacto de despliegue que requiere la implementacion original de LeRobot, el tokenizador, el preprocesado y un adaptador de nombres de componentes para reconstruir la politica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SmolVLM2; prefijo de texto de 16 capas y experto de accion de 16 capas |
| Parametros totales | no disponible (el repo contiene solo componentes seleccionados, 0,81 GB en disco) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y BF16 (no se distribuyen versiones cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `components-bf16/`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion construido sobre el backbone SmolVLM2, disenado para generar acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural. La arquitectura combina un codificador visual con un conector, un prefijo de texto de 16 capas y un experto de accion de 16 capas con proyecciones especificas de accion y tiempo, siguiendo el esquema de flow matching utilizado en politicas VLA modernas. El repositorio de Xylolabs extrae precisamente esos bloques y omite la cabeza del modelo de lenguaje, que resulta innecesaria durante la inferencia de la politica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base (`lerobot/smolvla_base`) fue publicado por Hugging Face como parte de LeRobot y cuenta con un paper asociado (arXiv:2506.01844) que documenta su entrenamiento y evaluacion; esta ficha no reproduce esos datos porque no aparecen en la model card consultada. La innovacion principal de este repositorio concreto es el empaquetado de componentes para el backend Tensix de Tenstorrent, con un cargador propio (`load_components.py`) bajo licencia Apache 2.0.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (politica VLA).
- Procesamiento de vision mediante el codificador visual y el conector incluidos en `components-bf16/`.
- Razonamiento de prefijo de texto con 16 capas para interpretar la instruccion y el contexto de la tarea.
- Generacion de trayectorias de accion mediante el experto de accion de 16 capas con proyecciones de tiempo.
- Soporte de estado del robot y tensores de ensamblaje para integrar la observacion en la politica.
- Capacidades multilingues limitadas al ingles segun la model card.
- No incluye la cabeza del modelo de lenguaje, por lo que no genera texto libre ni responde preguntas generales.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en brazo de bajo coste: el paquete permite desplegar SmolVLA sobre un acelerador Tenstorrent Blackhole o Wormhole en un robot de escritorio, generando acciones a partir de la camara y una instruccion en ingles, con un footprint de 0,81 GB en disco.
- Investigacion en politicas VLA sobre hardware no-GPU: laboratorios que evaluan alternativas a CUDA pueden integrar estos componentes en su pipeline LeRobot y medir latencia y throughput en Tensix frente a GPU consumer.
- Prototipado de tareas pick-and-place: el prefijo de texto de 16 capas y el experto de accion de 16 capas son suficientes para tareas de agarre y colocacion con instrucciones cortas en ingles, sin necesidad de la cabeza LM.
- Educacion y demos de robotica open source: al ser Apache 2.0 y requerir solo PyTorch y safetensors para cargar los pesos, es adecuado para talleres y cursos que ensenan el flujo completo de una politica VLA.
- Integracion en cadenas de ensamblaje con estado del robot: los tensores de estado y ensamblaje permiten condicionar la accion al estado articular actual, util en tareas que requieren realimentacion proprioceptiva.
- Evaluacion comparativa de backends: el mismo conjunto de componentes puede ejecutarse en GPU via LeRobot y en Tensix via este paquete, facilitando estudios de portabilidad y precision numerica BF16 frente a FP32.
- Base para fine-tuning de tareas especificas: al conservar el prefijo de texto y el experto de accion, es posible adaptar la politica a un robot concreto manteniendo el backbone preentrenado de SmolVLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete de componentes ocupa 0,81 GB en disco en FP32/BF16, por lo que la huella en memoria del subconjunto es del orden de 1 GB, a la que hay que sumar el tokenizador, el preprocesado y los buffers de la politica completa.
- GPU recomendadas: no aplica como requisito principal, ya que el destino es hardware Tenstorrent Tensix (Blackhole, Wormhole). Para ejecutar la politica completa en GPU se usaria la implementacion original de LeRobot.
- Cabe en GPU consumer: si, el subconjunto de componentes cabe en cualquier GPU con 4 GB o mas; la politica completa de SmolVLA esta disenada para ser ligera, aunque no se proporcionan cifras exactas en la informacion disponible.
- Opciones de despliegue: carga via PyTorch y safetensors con el script `load_components.py` incluido; para la politica completa se requiere LeRobot, tokenizador, preprocesado y un adaptador de nombres de componentes; en Tensix se usa el stack de Tenstorrent.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA for Tenstorrent Tensix (este repo) | no disponible (0,81 GB en componentes) | no disponible | VLA robotica en Tensix | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA robotica en GPU/CPU | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | no disponible | VLA robotica | no disponible en la informacion | Hugging Face |
| pi0 (Physical Intelligence) | no disponible en la informacion | no disponible | VLA robotica | no disponible en la informacion | no disponible |

La comparativa se limita a categorias porque la informacion proporcionada no incluye cifras de parametros, contexto ni benchmarks de los modelos alternativos. La diferencia clave de este repositorio frente a `lerobot/smolvla_base` es el empaquetado para Tensix y la omision de la cabeza LM; frente a OpenVLA o pi0, el objetivo es el mismo (politica VLA) pero con un enfoque de despliegue en hardware Tenstorrent.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere la implementacion de LeRobot, el tokenizador, el preprocesado y un adaptador de nombres de componentes para construir la politica completa.
- La cabeza del modelo de lenguaje esta omitida, por lo que no puede generar texto ni responder preguntas generales.
- Solo soporta ingles segun la model card; instrucciones en otros idiomas no estan garantizadas.
- No se distribuyen pesos cuantizados (solo FP32 y BF16), lo que limita el despliegue en hardware con memoria muy reducida.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de una politica robotica, los fallos se manifiestan como acciones incorrectas mas que como texto inventado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y sin validacion comunitaria extensa.
- Fue renombrado el 2026-11-27 desde `smolvla-base-Tenstorrent-Tensix-Components`; enlaces antiguos pueden romperse.
- No se proporcionan datos de latencia, throughput ni requisitos exactos de memoria para el hardware Tensix.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion LeRobot: https://github.com/huggingface/lerobot
- Repositorio del cargador Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
