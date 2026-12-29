# SynastriaNetworks/Uirapuru-U1.1

## Resumen

Uirapuru U1.1 (publicado como U1 0817) es un modelo multimodal de generacion de texto y comprension imagen-texto desarrollado por SynastriaNetworks, pensado como una iteracion de mantenimiento (hotfix) de Uirapuru U1. El modelo cubre tareas de conversacion, razonamiento, codigo, agentic workflows y procesamiento de imagenes, con enfasis en portugues de Brasil (incluido registro informal) e ingles.

Con 9.653.104.368 parametros (~9,65 mil millones) en pesos completos y un repositorio de 19,3 GB en formato safetensors, U1.1 se entrenó sobre el modelo base Uirapuru U1 mediante un nuevo ciclo de ajuste con LoRA de rango superior, orientado a reforzar identidad, coherencia de razonamiento, nuevas capacidades y comportamiento agentico en tareas de varios pasos. No utiliza el mecanismo *adaptive thinking* de iteraciones anteriores: el razonamiento se incorpora de forma directa en el comportamiento aprendido.

La relevancia practica es doble: por un lado, es un modelo Apache 2.0 de tamano medio-grande, compatible con el ecosistema transformers y endpoints, y utilizable en producción sin restricciones comerciales; por otro, el autor ya indica que existe una version posterior (Uirapuru U2), por lo que U1.1 funciona como una revision estable y ligera dentro de una familia de modelos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (campo `model_type`: `qwen3_5`); multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues (Brasil) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Etiquetas | transformers, safetensors, qwen3_5, image-text-to-text, text-generation, conversational, pt, en, endpoints_compatible |
| Tamano del repositorio | 19.3 GB |
| Modelo base | SynastriaNetworks/Uirapuru-U1 |
| Fecha de creacion | 2026-08-17 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura se declara bajo el identificador `qwen3_5`, lo que sitúa la estructura en la familia Qwen 3.5 optimizada para tareas conversacionales y multimodal imagen-texto. Todo indica un modelo transformer denso con parametros totales cercanos a los 9,65 mil millones y repositorio de 19,3 GB, consistente con pesos en safetensors en precision nativa. El autor tambien lo clasifica como `image-text-to-text`, por lo que incorpora codificacion visual ademas del componente de lenguaje, aunque en la informacion disponible no se detalla el numero de parametros del encoder visual ni la resolucion de imagen soportada.

El entrenamiento parte del modelo base Uirapuru U1 (sin indicar si a su vez se deriva de un modelo publico qwen3.5). La diferencia principal en este ciclo es el uso de una LoRA de mayor rango para ampliar la capacidad representacional del adaptador y capturar cambios behaviorales y de capacidades en cinco ejes: identidad, razonamiento, nuevas capacidades, portugues brasileño informal y tareas agenticas de varios pasos. El autor indica que el modelo fue reentrenado sin nadie de los mecanismos de *adaptive thinking* empleados en experimentos previos, y que el razonamiento se ha integrado en el comportamiento aprendido para hacerlo mas consistente entre prompts. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues (Brasil) e ingles, incluyendo lenguaje informal y cotidiano.
- Razonamiento y resolucion de problemas con patrones mas consistentes que la version U1.
- Capacidades de codigo y matematicas segun lo esperado en la clase Qwen 3.5, aunque el autor no detalla tareas concretas.
- Procesamiento multimodales de imagen y texto (pipeline `image-text-to-text`), con respuestas sobre imagenes.
- Instrucciones con seguimiento de objetivos y tareas de varios pasos (agentic workflows).
- Compatibilidad con endpoints de inferencia y con tooling estandar del Hub (`endpoints_compatible`).
- Sin modo *thinking* adaptativo: la etiqueta correspondiente no se declara y el autor indica expresamente que se ha retirado ese mecanismo.
- Soporte conversacional multi-turno via plantilla de chat, segun etiqueta `conversational`.

## Casos de uso

- Asistentes conversacionales en portugues de Brasil: el modelo esta ajustado para registro informal, por lo que resulta adecuado en chats de atencion al cliente con linguaje cotidiano, manteniendo consistencia de identidad y tono en conversaciones de varios turnos.
- Automatizacion de tareas agenticas en back-office: por su enfasis en seguir objetivos y ejecutar flujos de varios pasos, puede orquestar llamadas a herramientas y secuencias de acciones en pipelines internos de extraccion o clasificacion documental.
- Procesamiento de documentos con imagenes: gracias al pipeline `image-text-to-text` puede responder preguntas sobre capturas, recibos o formularios, extrayendo informacion y devolviendo respuestas en castellano, portugues o ingles segun se solicite.
- Generacion de codigo asistida en produccion: integrable en herramientas de desarrollo o scripts de refactorizacion, con la cautela de que el autor advierte de errores de razonamiento en tareas complejas.
- Prototipado de investigacion sobre modelos de ~9,65 B sin coste de licencia: la licencia Apache 2.0 permite experimentar en benchmarks propios, ajustes finos y estudios de alineacion sin restricciones comerciales.
- Chat de soporte tecnologico binlingue portugues/ingles: combinando conocimiento tecnico y fluidez informal en portugues brasileño, util en empresas con mercados de Brasil y del Reino Unido/Irlanda o mercados de habla inglesa.
- Casos de automatizacion de marketing y contenido en portugues: generacion de copys, respuestas a reseñas y atencion en redes sociales, gracias a su capacidad de cambiar de registro informal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19,3 GB solo de pesos, mas overhead de activaciones y KV cache (del orden de 22-26 GB segun contexto). No disponible el tamaño de contexto, por lo que el KV cache no puede calcularse con precision.
- Cuantizacion en 8 bits: ~9,6 GB de pesos; en 4 bits (GGUF/MXFP4) estimacion teorica de ~5-6 GB, aunque no hay confirmacion de que existan conversiones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para servicio en precision completa; L40S / A6000 48 GB como alternativas de inferencia.
- Cabe en consumidoras de gama alta (RTX 4090 24 GB) solo en BF16 con ventanas de contexto moderadas o en cuantizacion; en GPUs de 16 GB requiere 8 bits o inferencia por CPU.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI son candidatos por el `model_type` qwen3_5; llama.cpp/Ollama y GGUF no estan confirmados pero son viables si existieran conversiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uirapuru U1.1 (este modelo) | 9,65 B | No disponible | Apache 2.0 | Hugging Face, endpoints compatibles | Multimodal, enfasis en portugues BR; en produccion |
| Uirapuru U1 (modelo base) | No disponible | No disponible | Apache 2.0 | Hugging Face | Version anterior; no incluye las mejoras de U1.1 |
| Uirapuru U2 (version posterior) | No disponible | No disponible | No disponible | Hugging Face | El autor lo declara como `new_version` en la model card |
| Qwen 3.5 (familia de referencia, `model_type`) | No disponible | No disponible | No disponible | No disponible | Usado como identificador de arquitectura; sin datos comparativos |

No se dispone de datos publicos de benchmarks de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a estado, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de generacion de informacion falsa o inventada, errores de razonamiento, malinterpretacion de instrucciones e inconsistencia en tareas complejas.
- Riesgo de alucinacion: no debe usarse como fuente unica de verdad en decisiones de alto impacto; requiere validacion y supervision humana.
- Fallos en workflows agenticos: los flujos de varios pasos pueden no completarse correctamente; se recomienda disenar reintentos y verificaciones.
- Rendimiento reducido en idiomas distintos del portugues y el ingles; no soporta castellano de forma declarada.
- Sin modo de pensamiento adaptativo; el comportamiento de razonamiento es menos controlable temporalmente que en variantes con *adaptive thinking*.
- Buena practica de seguridad: es obligatorio implementar salvaguardas y validaciones en producción.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero requiere mantener avisos de attribution; no se han declarado restricciones adicionales.
- Existe una version posterior (U1.2 / U2) indicada en la model card, por lo que conviene evaluar actualizaciones antes de desplegar.
- El repositorio ocupa 19,3 GB, lo que afecta a costes de descarga, almacenamiento y despliegue en entornos con cuota.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U1.1
- Modelo base: https://huggingface.co/SynastriaNetworks/Uirapuru-U1
- Version posterior (indicada en la model card): https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Logo / asset: https://ol0qculvfdcjt1p5.public.blob.vercel-storage.com/112%20Sem%20T%C3%ADtulo_20260718173634.png
