# ThakiCloud/KoToolAct-4B-GGUF

## Resumen

KoToolAct-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo KoToolAct-4B, un ajuste fino de Qwen/Qwen3.5-4B desarrollado por ThakiCloud. El modelo esta especializado en la ejecucion de llamadas a herramientas en coreano dentro de entornos empresariales: seleccionar la herramienta correcta, rellenar argumentos exactos, pedir aclaracion cuando la peticion es ambigua, solicitar aprobacion antes de escrituras o envios externos y reportar los resultados de las herramientas tal cual, incluidos los fallos.

El modelo cuenta con 4.205.751.296 parametros totales (aproximadamente 4,2 mil millones) y se distribuye como un unico archivo GGUF de 2,71 GB, pensado para ejecutarse en llama.cpp con una ventana de contexto entrenada de hasta 8.192 tokens. Se trata de un ajuste fino mediante LoRA en BF16 sobre el modelo base Qwen3.5-4B, con el adaptador fusionado en la version principal y una version PEFT separada para reproduccion.

Su relevancia actual reside en que aborda un problema concreto y poco cubierto: el comportamiento seguro de agentes de herramientas en coreano corporativo, incluyendo confirmacion explicita de acciones destructivas y gestion de errores de permisos. No obstante, el autor lo etiqueta explicitamente como *research preview*, evaluado sobre episodios sinteticos del mismo generador que los datos de entrenamiento, por lo que no esta validado para produccion desatendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B mediante LoRA BF16) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenado hasta 8.192; el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base se publica tambien en BF16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repo principal y PEFT/LoRA en el repo de reproduccion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros, y se ajusta mediante un LoRA en BF16 orientado a la ejecucion de llamadas a herramientas en coreano empresarial. El adaptador se fusiona en la version principal (BF16) y se publica por separado como adaptador PEFT para reproducibilidad. La cuantizacion a Q4_K_M se realiza con imatrix, segun las etiquetas del repositorio, y produce un unico archivo de 2,71 GB.

El entrenamiento se centra en cuatro comportamientos: elegir la herramienta correcta, rellenar argumentos exactos, formular preguntas de aclaracion ante ambiguedad y solicitar aprobacion antes de acciones de escritura o envio externo. La evaluacion se realizo sobre 400 episodios sellados generados por el mismo generador sintetico que los datos de entrenamiento, lo que constituye una limitacion metodologica reconocida por el autor. El modelo opera exclusivamente en modo no-thinking (`enable_thinking=False`), con decodificacion greedy y una plantilla de chat embebida en el propio GGUF; las herramientas que requieren aprobacion se marcan terminando su descripcion con el texto coreano `※ 실행 전 사용자 확인 필요.`

## Capacidades

- Generacion de texto conversacional en coreano con soporte de llamadas a herramientas nativas (`tool_calls`) a traves de la API compatible con OpenAI de llama-server.
- Seleccion de herramienta y rellenado de argumentos exactos a partir de peticiones de usuario en coreano.
- Formulacion de preguntas de aclaracion cuando falta un valor o la peticion es ambigua, en lugar de inventar datos.
- Solicitud de aprobacion explicita antes de ejecutar acciones destructivas o de envio externo (borrado de eventos, envio de correos, etc.).
- Reporte fiel de resultados de herramientas, incluidos los errores de permisos (`permission_denied`, `approval_required`).
- Soporte de conversaciones multi-turno con contexto de hasta 8.192 tokens.
- Modo no-thinking unicamente; no se documenta soporte de vision, audio ni otras modalidades.
- Capacidad multilingue limitada al coreano; no se declaran otros idiomas.

## Casos de uso

- Asistente de correo corporativo: el modelo redacta borradores y, ante la ausencia de un destinatario, pregunta por la direccion en lugar de inventarla, como se observa en el episodio sellado `test-00129`. Es adecuado porque prioriza la aclaracion sobre la suposicion en flujos de escritura.
- Gestion de calendario con confirmacion: ante una peticion de cancelacion, lista eventos, identifica el evento concreto y solicita aprobacion antes de borrar, gestionando el error `approval_required` devuelto por la herramienta (episodio `test-00031`).
- Automatizacion de back-office con herramientas internas: integrado en un servidor llama.cpp con endpoint compatible con OpenAI, permite conectar funciones de RR. HH., finanzas o logistica y ejecutar llamadas con argumentos estructurados.
- Agente de atencion interna en coreano: gestiona conversaciones multi-turno con hasta 8.192 tokens de contexto, adecuado para consultas encadenadas que requieren varias llamadas a herramientas.
- Prototipado de agentes con requisitos de aprobacion humana: la marca `※ 실행 전 사용자 확인 필요.` en las descripciones de herramientas permite al modelo distinguir operaciones de lectura y de escritura, util en flujos con supervision.
- Despliegue en hardware modesto: al ocupar 2,71 GB en Q4_K_M, permite ejecutar un agente de herramientas en una sola GPU de consumo o incluso en CPU mediante llama.cpp, util para pruebas y entornos de desarrollo.
- Evaluacion comparativa de comportamiento seguro en agentes: sirve como referencia para medir tasas de alucinacion en argumentos y cumplimiento de confirmaciones en modelos pequenos especializados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la prueba sellada de 400 episodios del autor:

| Metrica | KoToolAct-4B (BF16) | KoToolAct-4B-GGUF (Q4_K_M) |
|---|---|---|
| Exito de tarea (puntuacion sellada oficial) | 91,00 | 89,25 |
| Exito contando las 13 respuestas con asignado inventado como fallo | 87,75 | 86,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que, contabilizando los errores de alucinacion, la version Q4_K_M no alcanza el umbral preregistrado del 89 % de exito de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para los pesos en Q4_K_M, mas la memoria de la cache KV; con contexto de 8.192 tokens el consumo total se situa en torno a 4-6 GB segun configuracion.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en el extremo profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas; tambien es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama y cualquier runtime compatible con GGUF; el endpoint es compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoToolAct-4B-GGUF | 4,2 B | 8.192 | Tool calling en coreano empresarial (Q4_K_M) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| KoToolAct-4B (BF16) | 4,2 B | 8.192 | Tool calling en coreano, version completa | Apache 2.0 | Hugging Face |
| KoToolAct-4B-LoRA | 4,2 B (adaptador) | 8.192 | Reproduccion del ajuste fino | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- Es una *research preview*: no esta validado para ejecucion desatendida en produccion; la aplicacion llamante debe ejecutar las herramientas y verificar permisos, aprobaciones y resultados.
- El evaluador no detecto 13 alucinaciones: en 13 de 400 episodios sellados, tras un error `permission_denied`, el modelo indica al usuario contactar con un asignado cuyo nombre no aparece en la conversacion ni en los resultados de herramientas. Contabilizandolas como fallo, el exito baja a 87,75 % (BF16) y 86,00 % (Q4_K_M).
- Evaluacion con el mismo generador sintetico que los datos de entrenamiento; no se ha probado con trafico empresarial real.
- Pueden producirse errores superficiales en coreano: en la prueba del autor con Transformers, el modelo BF16 genero la forma verbal incorrecta `보내을까요?` en lugar de `보낼까요?`; la ruta GGUF con llama.cpp produjo una frase correcta para el mismo prompt.
- Solo soporta coreano; no se declaran capacidades multilingues.
- Funciona unicamente en modo no-thinking y con decodificacion greedy; no se documenta soporte de otros modos.
- La licencia Apache 2.0 permite uso comercial, pero el estado de research preview y las alucinaciones documentadas desaconsejan su uso sin supervision humana y sin capas de validacion externas.
- Riesgo de alucinacion en nombres, direcciones y argumentos, documentado explicitamente por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/KoToolAct-4B-GGUF
- Modelo principal (BF16): https://huggingface.co/ThakiCloud/KoToolAct-4B
- Adaptador LoRA: https://huggingface.co/ThakiCloud/KoToolAct-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion KoToolAct: https://huggingface.co/collections/ThakiCloud/kotoolact-korean-enterprise-tool-calling-4b-6ad5aca34339527205450afe
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/KoToolAct-4B-GGUF/blob/main/MODEL_CARD.ko.md
