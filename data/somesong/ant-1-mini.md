# SomeSong/Ant-1-Mini

## Resumen

Ant-1-Mini es un runtime de composicion a nivel de inferencia publicado por el usuario SomeSong en Hugging Face. No distribuye un checkpoint unico fusionado, sino que coordina dos ramas complementarias tras un unico endpoint compatible con la API de OpenAI: una rama `core` orientada a codigo, razonamiento y tareas con herramientas, y una rama `vision` orientada a entrada multimodal, contexto largo y failover.

Un router de politica ligero inspecciona cada peticion, selecciona una lista ordenada de candidatos y recorre esa lista cuando un backend falla o rechaza la peticion. El cliente habla con un solo nombre de modelo y un solo contrato de API, mientras las ramas subyacentes pueden desplegarse en maquinas, precisiones y aceleradores distintos.

El repositorio incluye el servicio FastAPI (`scripts/gateway.py`), el fichero de configuracion de backends y reglas de enrutado (`ant1mini.yaml`), un comprobador de compatibilidad para fusion de pesos (`scripts/compatibility.py`), una CLI (`scripts/compose_tool.py`) y una suite de tests (`scripts/test_gateway.py`). Su relevancia actual radica en que propone un patron de despliegue pragmatico para combinar modelos especializados sin necesidad de un merge valido de pesos, algo frecuente cuando las arquitecturas no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de composicion de inferencia con router de politica; backends `http` (OpenAI-compatible) y `local-gguf` (llama-cpp-python) |
| Parametros totales | no disponible (depende de las ramas conectadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configurable por backend: `n_ctx` en `local-gguf`; longitud de contexto de cada servidor HTTP) |
| Tipos de cuantizacion | no disponible como especificacion propia; el ejemplo validado usa un GGUF de vision a 2.5 bpw cargado en proceso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No distribuye pesos; consume pesos GGUF (rama `local-gguf`) o endpoints HTTP de servidores OpenAI-compatible (vLLM, SGLang, TGI, llama.cpp server, API gestionada) |

## Arquitectura y entrenamiento

Ant-1-Mini no es un modelo entrenado con un corpus propio, sino una capa de orquestacion. El componente central es un gateway FastAPI que expone `/v1/chat/completions`, `/v1/models`, `/health` y `/compose/check`. La configuracion `ant1mini.yaml` declara los backends, las reglas de enrutado, el orden por defecto y la cascada de fallback. El router aplica reglas deterministas basadas en palabras clave y tipos de contenido: `vision_and_media` (imagen, foto, video, OCR, captura, diagrama, grafico, `data:image/`) prefiere `vision` y luego `core`; `code_and_reasoning` (codigo, Python, JavaScript, HTML/CSS, SQL, debug, refactor, algoritmo, matematicas, razonamiento, tool, agent, JSON) y `default` prefieren `core` y luego `vision`. La regla `fallback` se anade a toda lista de candidatos con el orden `vision`, `core`. Enviar `model: "core"` o `model: "vision"` fija una sola rama y desactiva la cascada.

Los backends `http` apuntan a cualquier servidor compatible con OpenAI (vLLM, SGLang, TGI, llama.cpp server o API gestionada). Los backends `local-gguf` ejecutan GGUF en proceso mediante `llama-cpp-python` y aceptan `n_ctx`, `n_gpu_layers`, `n_threads` y un `mode: completion` opcional para checkpoints de completado de texto sin plantilla de chat. El comprobador de compatibilidad compara familia de arquitectura, numero de capas, tamano oculto, cabezas de atencion, dimension de cabeza, tamano de vocabulario, formato de cuantizacion y soporte de mergekit; si la fusion de pesos no es viable, `compose_tool.py compose` conserva la configuracion de composicion en lugar de emitir una receta de merge invalida. La validacion reportada son 6/6 tests pasados en `scripts/test_gateway.py` (ruta de codigo, ruta de vision, cascada tras un HTTP 503 simulado, `/v1/models`, `/health` y `/compose/check`) y una ejecucion en vivo en T4 con 3/3 pruebas pasadas usando una rama de vision GGUF de 2.5 bpw en proceso con `mode: completion` y ejecucion en CPU. No se documenta entrenamiento, conjunto de datos, RLHF ni DPO: no disponible.

## Capacidades

- Generacion de texto conversacional a traves de un endpoint compatible con `/v1/chat/completions`.
- Enrutado automatico entre una rama de codigo y razonamiento y una rama multimodal de vision.
- Entrada multimodal de imagen cuando la rama `vision` esta disponible (pipeline declarado `image-text-to-text`).
- Deteccion de contenido multimodal por palabras clave y por prefijos `data:image/`.
- Failover en cascada: si un backend devuelve error o rechaza la peticion, se intenta el siguiente candidato de la lista.
- Fijacion explicita de rama mediante `model: "core"` o `model: "vision"`.
- Ejecucion local de checkpoints GGUF en proceso via `llama-cpp-python`, con control de `n_ctx`, `n_gpu_layers` y `n_threads`.
- Modo `completion` para checkpoints de texto sin plantilla de chat.
- Comprobacion de compatibilidad de fusion de pesos entre dos checkpoints de Hugging Face.
- Trazabilidad: la respuesta incluye `_gateway_backend` para identificar que rama respondio.
- Compatibilidad con tool calling, agentes o razonamiento multi-paso: no disponible como capacidad documentada del runtime; depende de las ramas conectadas.

## Casos de uso

- Enrutado unificado de dos modelos especializados: desplegar una rama de codigo en un servidor vLLM con GPU y una rama de vision en otra maquina, y exponer ambas tras un unico nombre de modelo y un unico contrato de API para los clientes.
- Alta disponibilidad sin duplicar infraestructura: configurar la cascada para que, ante un HTTP 503 de la rama `core`, la peticion se derive a la rama `vision` o a un backend local GGUF, manteniendo el servicio operativo.
- Entornos con GPU limitada: cargar una rama de vision en cuantizacion GGUF de 2.5 bpw en proceso con `llama-cpp-python` y enrutar el trafico pesado de codigo a un endpoint remoto, reservando la VRAM local para el caso multimodal.
- Prototipado rapido de asistentes multimodales: usar el gateway para alternar peticiones de texto y de imagen sin reescribir el cliente, aprovechando la deteccion automatica por prefijos `data:image/` y palabras clave como OCR o diagrama.
- Evaluacion previa a una fusion de pesos: ejecutar `compose_tool.py check <repo-a> <repo-b>` para decidir si dos checkpoints son candidatos a merge antes de invertir en una receta de mergekit.
- Pruebas de integracion en CI: usar `scripts/test_gateway.py` como suite end-to-end para validar rutas de codigo, rutas de vision y comportamiento de failover tras un 503 simulado antes de desplegar cambios de configuracion.
- Orquestacion de backends heterogeneos: mezclar vLLM, SGLang, TGI o llama.cpp server en la misma configuracion y cambiar precisiones o aceleradores por rama sin modificar a los consumidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento reportados por el autor: 6/6 pruebas pasadas en `scripts/test_gateway.py`; 3/3 pruebas en vivo en una GPU T4 con una rama de vision GGUF de 2.5 bpw ejecutada en CPU a traves de `local-gguf`, con aproximadamente 0,14 tok/s en CPU, y una cascada real desde un HTTP 503 de la rama `core` hacia la rama local de vision. El autor indica que para velocidad de produccion conviene un runtime CUDA sm80 o superior, o un endpoint alojado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma intrinseca; depende de las ramas conectadas. El requisito propio del gateway es minimo (proceso Python con FastAPI y, opcionalmente, `llama-cpp-python`).
- GPU recomendadas: el autor menciona un runtime CUDA sm80 o superior para velocidad de produccion; no especifica modelos concretos.
- Cabe en GPU de consumo: si, siempre que se usen ramas en cuantizacion baja (el ejemplo validado usa un GGUF de 2.5 bpw en CPU); el gateway en si no requiere GPU.
- Opciones de despliegue: FastAPI + uvicorn para el gateway (`scripts/compose_tool.py serve --host --port`); backends HTTP sobre vLLM, SGLang, TGI, llama.cpp server o API gestionada; backends locales con `llama-cpp-python` en modo GGUF.
- Latencia y throughput estimados: no disponible como cifra general; el unico dato publicado es ~0,14 tok/s para la rama de vision GGUF de 2.5 bpw ejecutada en CPU en una T4.
- Dependencias declaradas: `fastapi`, `uvicorn`, `requests`, `pyyaml`, `huggingface_hub`; opcional `llama-cpp-python` solo para backends `local-gguf`.

## Comparativa con modelos similares

| Modelo / sistema | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ant-1-Mini | Runtime de composicion de inferencia | no disponible (depende de las ramas) | no disponible (por backend) | Apache-2.0 | Enrutado por reglas y failover en cascada; sin checkpoint fusionado |
| Modelos multimodales empaquetados de proposito general | Modelo unico | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |
| Orquestadores de modelos tipo router de terceros | Runtime de enrutado | no aplica | no aplica | no disponible | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; cualquier comparacion numerica seria inventada.

## Limitaciones y advertencias

- El repositorio no incluye un fichero de pesos fusionado: el tamano, el rendimiento y la calidad dependen por completo de las ramas que el usuario conecte.
- El enrutado se basa en coincidencia de palabras clave y prefijos (`code`, `Python`, `image`, `OCR`, `data:image/`), por lo que peticiones ambiguas o en otros idiomas pueden ir a la rama equivocada.
- Las etiquetas y la documentacion estan en ingles y no se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- La rama de vision del ejemplo validado se ejecuto en CPU a ~0,14 tok/s, una velocidad no apta para produccion sin un runtime CUDA sm80+ o un endpoint alojado.
- La composicion no garantiza coherencia de estilo ni de comportamiento entre ramas: cada backend mantiene su propio entrenamiento, cuantizacion y plantilla de chat.
- El modo `completion` existe para checkpoints sin plantilla de chat; usarlo con modelos conversacionales puede degradar la calidad de las respuestas.
- La licencia Apache-2.0 cubre el codigo y la configuracion del runtime; las licencias de las ramas conectadas deben verificarse por separado antes de uso comercial.
- Riesgo de alucinacion, sesgos conocidos y limitaciones especificas de contexto o idioma de las ramas: no disponible en la informacion proporcionada.
- El proyecto declara 0 descargas y 0 likes, y fue creado el 2027-01-01; el ecosistema de pruebas y usuarios es practicamente inexistente.
- La compatibilidad de fusion de pesos solo cubre las comprobaciones listadas (familia de arquitectura, capas, tamano oculto, cabezas, dimension de cabeza, vocabulario, cuantizacion y soporte de mergekit); no valida la calidad resultante de un merge.

## Enlaces

- Hugging Face: https://huggingface.co/SomeSong/Ant-1-Mini
- Fichero de configuracion de backends y reglas: `ant1mini.yaml` (en el repositorio del modelo)
- Servicio gateway: `scripts/gateway.py`
- Comprobador de compatibilidad: `scripts/compatibility.py`
- CLI de composicion: `scripts/compose_tool.py`
- Suite de tests: `scripts/test_gateway.py`
- Diagrama de arquitectura: `assets/ant1mini-routing.svg`
- Licencia: `LICENSE` (Apache-2.0)
