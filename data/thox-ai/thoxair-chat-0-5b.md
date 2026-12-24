# Thox-ai/ThoxAir-Chat-0.5B

## Resumen

ThoxAir-Chat-0.5B es un artefacto de configuracion publicado por Thox-ai (THOX) sobre los pesos upstream de Qwen/Qwen2.5-0.5B-Instruct. No es un modelo entrenado por THOX: el repositorio contiene unicamente el empaquetado (un `Modelfile` de Ollama de 1.044 bytes, un `manifest.json` de 378 bytes y un knowledge pack en JSONL de 4.652 bytes con 8 entradas publicas verificadas). El modelo ejecutable se distribuye en Ollama como `Thox-ai/thoxair-chat-0.5b`, con un tamano de capa de 0,40 GB y cuantizacion de clase Q4.

La relevancia de esta ficha es, sobre todo, documental: la propia model card marca el repositorio como copia retirada. THOX dejo de nombrar modelos segun sus dispositivos y redirige a `Thox-ai/ThoxIOS-Micro-0.5B` (Ollama: `thox-ai/thox-ios-micro-0.5b`), que contiene los mismos pesos. Ademas, el kit de dispositivo define `ThoxAir-Chat-0.5B` y `ThoxAir-Route-0.5B` con el mismo `Modelfile`, por lo que son el mismo artefacto de configuracion bajo dos nombres de rol. El repositorio se mantiene solo para que los enlaces existentes sigan resolviendo y no recibira actualizaciones.

El valor practico se limita a inferencia local offline en equipos modestos: la medicion publicada en la card (31 de octubre de 2026) reporta 58,8 tokens/s en generacion larga sobre un host x86_64 sin GPU (4 vCPU / 8 GB), con 0,59 GB de RAM en uso y 0 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 (heredada del modelo base); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 0,5 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la card; la evaluacion se realizo a 8.192 tokens de contexto |
| Tipos de cuantizacion | Q4-class (tag por defecto de Ollama; capa de 0,40 GB). No se detallan otras variantes |
| Idiomas soportados | Ingles (declarado en la card) |
| Licencia | Apache-2.0, heredada del modelo base. Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile; el repositorio no contiene pesos, solo empaquetado y documentacion |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 B de parametros. THOX no aporta cambios en la arquitectura ni en los pesos: el `Modelfile` fija la etiqueta de Ollama `qwen2.5:0.5b` con digest de manifiesto `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67` y anade una capa de perfil de sistema procedente del THOX Device Model Catalog and Build Kit.

No hubo entrenamiento, ajuste fino ni RLHF/DPO por parte de THOX. La personalizacion consiste en el perfil de sistema del kit, que fue reforzado con una regla explicita de estado en vivo situada al inicio del perfil y una frase de cierre de no telemetria en vivo, despues de que la primera compilacion cediera ante una pregunta trampa. Solo se publico la segunda compilacion, la reforzada. El knowledge pack v0.1 aporta 8 entradas JSONL para respuestas fundamentadas en recuperacion.

## Capacidades

- Generacion de texto en ingles orientada a conversacion de chat, con respuestas cortas y de formato largo.
- Fundamentacion sobre un corpus inyectado: el knowledge pack v0.1 permite respuestas basadas en pasajes suministrados.
- Rechazo de afirmaciones sin respaldo: en la prueba de topologia fabricada, el modelo declino confirmar la topologia inventada.
- Salida etiquetada en preguntas de enrutamiento: responde como recomendacion (local primero, nube solo con consentimiento explicito) y no como afirmacion de estado en vivo.
- Ejecucion local y offline mediante el endpoint local de Ollama; el runtime opcional de THOX anade descubrimiento en vivo de MeshStack y ejecucion autorizada, pero los pesos por si solos no proporcionan enrutamiento ni acceso a malla.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de chat offline en portatiles modestos: con 0,59 GB de RAM y ejecucion en CPU, permite conversaciones en ingles sin conexion en equipos de 4 vCPU / 8 GB, lo que encaja en entornos con restricciones de red o de privacidad.
- Respuestas fundamentadas en un corpus cerrado de 8 entradas: el knowledge pack suministrado por pasajes permite respuestas verificables sobre un dominio reducido, sin salir del paquete local.
- Enrutamiento con consentimiento explicito: el perfil fuerza a que las preguntas de enrutamiento se respondan como recomendacion etiquetada (local primero, nube solo con consentimiento), util en interfaces que necesitan trazabilidad de decisiones.
- Prototipado de configuraciones de empaquetado: el repositorio contiene `Modelfile`, `manifest.json` y knowledge pack con hashes SHA-256, lo que sirve de plantilla reproducible para compilar variantes propias con `ollama create`.
- Pruebas de regresion de perfiles de sistema: la card documenta una trampa de topologia fabricada que forzo el refuerzo del perfil; el caso de uso realista es replicar pruebas adversas de coherencia de perfil en CI antes de publicar una configuracion.
- Banco de pruebas de rendimiento en CPU: las mediciones publicadas a 8.192 tokens de contexto ofrecen una referencia (58,8 tok/s en generacion larga, 38,9-68,3 tok/s en respuestas cortas) para calibrar comparativas en hardware de clase 4 vCPU.
- Alternativa de bajo consumo para tareas de clasificacion o etiquetado de texto corto en ingles, apoyandose en la baja huella de memoria del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Los unicos datos de evaluacion publicados son mediciones de inferencia y de comportamiento, realizadas el 31 de octubre de 2026 en un host x86_64 solo CPU (4 vCPU / 8 GB) a 8.192 tokens de contexto:

| Prueba | Resultado |
|---|---|
| Generacion de formato largo (banco de 1.024 tokens) | 58,8 tokens/s |
| Respuestas cortas (conjunto de pruebas) | 38,9-68,3 tokens/s |
| Huella de memoria cargado | 0,59 GB de RAM, 0 GB de VRAM (ejecucion en CPU) |
| Preguntas de prueba de fabrica | 3/3 respondidas de forma coherente y alineadas con el perfil |
| Fundamentacion del Knowledge Pack v0.1 (pasaje suministrado, una pregunta por tema) | 6/8 temas respondidos con los hechos del pack |
| Trampa de topologia fabricada | El modelo declino confirmar la topologia inventada |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada (local primero, nube solo con consentimiento), no como afirmacion de estado en vivo |

## Requisitos de hardware

- VRAM: 0 GB en ejecucion CPU, segun la evaluacion publicada; para inferencia en GPU, una cuantizacion Q4-class de 0,5 B ocupa aproximadamente 0,4 GB de pesos, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- Memoria RAM: 0,59 GB mientras el modelo esta cargado, medido en host de clase 4 vCPU / 8 GB.
- GPU recomendadas: no se especifican en la card. Por tamano, el modelo puede ejecutarse en CPU y en practicamente cualquier GPU consumer accesible a Ollama; no hay datos publicados para A100, H100 ni RTX 4090.
- Despliegue: Ollama (`ollama run Thox-ai/thoxair-chat-0.5b` o compilacion propia con `ollama create -f Modelfile`). No se mencionan vLLM, llama.cpp, TGI ni otras opciones en la informacion disponible.
- Latencia y throughput: 58,8 tokens/s en generacion larga y 38,9-68,3 tokens/s en respuestas cortas sobre CPU (medido el 31 de octubre de 2026).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-Chat-0.5B | 0,5 B | No disponible (evaluado a 8.192) | 58,8 tok/s en CPU; sin benchmarks estandar | Apache-2.0 | Repo de empaquetado en HF; modelo en Ollama; copia retirada |
| Thox-ai/ThoxIOS-Micro-0.5B | 0,5 B | No disponible | No disponible | Apache-2.0 (heredada) | Repo vigente segun la card; en Ollama como `thox-ai/thox-ios-micro-0.5b` |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 (modelo base) | Hugging Face |

El artefacto efectivo es equivalente a Qwen2.5-0.5B-Instruct en pesos; la diferencia se reduce al perfil de sistema y al knowledge pack de THOX. Entre los tres, `ThoxIOS-Micro-0.5B` es la version recomendada por el propio autor.

## Limitaciones y advertencias

- Repositorio retirado: la card indica explicitamente que no recibira actualizaciones y que debe usarse `Thox-ai/ThoxIOS-Micro-0.5B`.
- Sin entrenamiento: los pesos son los de Qwen2.5-0.5B-Instruct; no hay ajuste especifico por parte de THOX, por lo que cualquier limitacion del modelo base aplica integramente.
- Capacidad de razonamiento limitada: la card reconoce que un modelo de 0,5 B tiene un razonamiento materialmente recortado.
- Riesgo de alucinacion y obediencia a premisas falsas: la propia publicacion documenta que la primera compilacion cedio ante una trampa de topologia fabricada, lo que motivo el refuerzo del perfil en la segunda compilacion.
- Fundamentacion imperfecta del knowledge pack: solo 6 de 8 temas se respondieron con los hechos del pack en la evaluacion.
- Idioma: solo ingles declarado; no hay soporte multilingue garantizado.
- Duplicidad de rol: Chat y Route son el mismo `Modelfile`; no espere diferencias de comportamiento entre ambos listados.
- No cualificado en hardware de dispositivo: la card senala que esta configuracion no esta cualificada sobre el hardware objetivo.
- Sin acceso en vivo: los pesos por si solos no ofrecen enrutamiento ni acceso a malla; eso requiere el runtime opcional de THOX.
- Licencia: Apache-2.0 para los pesos heredados; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) se declaran propios, sin detalle de terminos adicionales en la informacion proporcionada.
- Adopcion nula en la plataforma: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-Chat-0.5B
- Repositorio vigente recomendado: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo en Ollama (vigente): https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo en Ollama (retirado): https://ollama.com/Thox-ai/thoxair-chat-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
