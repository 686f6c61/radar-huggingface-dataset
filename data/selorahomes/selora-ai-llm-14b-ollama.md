# selorahomes/Selora-AI-LLM-14B-ollama

## Resumen

Selora AI LLM 14B es un ajuste fino de Qwen3-14B desarrollado por SeloraHomes, orientado específicamente a la automatización del hogar con Home Assistant. El modelo resuelve un problema concreto: en lugar de mantener cinco adaptadores LoRA especializados (uno por tipo de respuesta), ofrece un único modelo capaz de clasificar y generar por sí mismo cinco tipos de respuesta distintos (`command`, `automation`, `answer`, `clarification`, `utilities`) a partir de un prompt de enrutador incluido en el mensaje de sistema. La versión publicada en este repositorio es la variante empaquetada para Ollama en formato GGUF.

Técnicamente se trata de un transformer denso de 14.768.307.200 parámetros, derivado de Qwen3-14B mediante un único adaptador LoRA entrenado sobre ejemplos de los cinco tipos de respuesta y fusionado en el modelo base. La ventana de contexto está limitada a 4096 tokens, suficiente para el caso de uso previsto (listas de entidades disponibles, automatizaciones existentes y documentación relevante), pero muy por debajo del contexto nativo de Qwen3-14B. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en que demuestra un patrón de despliegue práctico para asistentes domésticos locales: un solo GGUF de 10,3 GB que cabe en equipos de consumo y se integra con Home Assistant mediante el backend Ollama de la integración oficial. El modelo está entrenado y evaluado únicamente en inglés, y su salida es siempre un objeto JSON de uno de los cinco tipos, lo que facilita su consumo programático.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | Q5_K_S (GGUF publicado, 10,3 GB); otras cuantizaciones GGUF no disponibles en el repo |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `Modelfile`, `system`, `template`, `params` y `manifest.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso de la familia Qwen3, y aplica un único adaptador LoRA entrenado conjuntamente sobre ejemplos de los cinco tipos de respuesta bajo el prompt de enrutador que se inyecta en el mensaje de sistema. El adaptador se fusiona posteriormente en el modelo base, de modo que la inferencia no requiere cargar adaptadores adicionales. Hasta la versión v0.8.1 existía un paquete alternativo con el modelo base más cinco LoRA especializados que se intercambiaban por petición; ese paquete está retirado y el repositorio correspondiente queda congelado en esa versión.

El entrenamiento emplea formato ChatML con el prefijo `/no_think` en el turno de usuario para suprimir el bloque de razonamiento de Qwen3 y obtener JSON limpio. La plantilla de chat incluye un bloque think vacío que forma parte del prompt (enmascarado durante el entrenamiento) y que la plantilla Go embebida en el GGUF emite siempre; sin él, el modelo genera como si la apertura `{"` ya estuviera escrita y devuelve `q=[...]` en lugar de `{"q":[...]}`. Los parámetros de generación fijados son temperatura 0.0, `repeat_penalty` 1.0 (deliberadamente, para no penalizar los tokens estructurales repetidos del JSON), `repeat_last_n` 256, `num_ctx` 4096 y paradas en `<|im_end|>` y `<|endoftext|>`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset más allá de los ejemplos por tipo de respuesta.

## Capacidades

- Generación de comandos para Home Assistant: produce respuestas de tipo `command` con la estructura JSON esperada por la integración.
- Generación de automatizaciones: responde con YAML de blueprint de automatización, con las entradas solicitadas cableadas, cuando se le pide una automatización.
- Respuesta a preguntas: tipo `answer`, apoyado en un bloque `RELEVANT DOCS` para preguntas de utilidades.
- Clarificación: tipo `clarification` cuando la petición es ambigua o falta información.
- Utilidades: tipo `utilities`, orientado a consultas sobre el propio sistema doméstico.
- Enrutamiento autónomo: el propio modelo decide cuál de los cinco tipos de respuesta emitir a partir del prompt de sistema, sin clasificador externo.
- Salida JSON estricta: exactamente un objeto JSON por turno, lo que simplifica el parseo en producción.
- Modo sin razonamiento: el prefijo `/no_think` suprime el bloque de razonamiento de Qwen3 para obtener JSON directo.
- Capacidades multilingües: limitadas al inglés según la model card y los metadatos del repositorio.

## Casos de uso

- Asistente de voz o chat para Home Assistant: el modelo recibe la lista de entidades disponibles y las automatizaciones existentes en el turno de usuario y devuelve un comando JSON ejecutable, lo que permite controlar dispositivos por lenguaje natural sin un clasificador de intenciones separado.
- Creación de automatizaciones por descripción: el usuario describe una rutina y el modelo devuelve un blueprint YAML que Home Assistant acepta, con las entradas solicitadas correctamente cableadas; es adecuado porque el entrenamiento incluye ejemplos específicos de este tipo de respuesta.
- Respuesta a preguntas sobre el hogar y el sistema: con el bloque `RELEVANT DOCS` inyectado, el modelo responde consultas de tipo `utilities` sobre configuración o estado, manteniendo el formato JSON que la integración consume.
- Desambiguación en conversaciones multi-turno: cuando la petición es incompleta, el modelo emite `clarification` en lugar de inventar un comando, lo que reduce acciones erróneas en un dominio donde los fallos tienen consecuencias físicas.
- Despliegue local en hardware de consumo: al publicarse como GGUF Q5_K_S de 10,3 GB y requerir unos 16 GB de memoria, puede ejecutarse con Ollama en un equipo doméstico o en un mini-PC junto al propio Home Assistant, sin dependencia de la nube.
- Integración en pipelines de validación: la salida JSON determinista (temperatura 0.0) permite tests automatizados de esquema y regresión sobre el conjunto de datos Allen, útil para validar actualizaciones antes de desplegarlas.
- Prototipado de asistentes domésticos en inglés: sirve como referencia de ajuste fino con LoRA fusionado y plantilla ChatML para equipos que quieran replicar el patrón con su propio conjunto de entidades.

## Benchmarks y rendimiento

Resultados medidos en el benchmark Allen a través del backend Ollama de la integración de Home Assistant, temperatura 0, sobre los conjuntos completos. La columna "solo modelo" desactiva las anulaciones deterministas de la integración; "con anulaciones" las mantiene activas. En ambas ejecuciones se desactivaron la aprobación y la lista blanca de comandos seguros.

| Dataset | Casos | Solo modelo | Con anulaciones |
|---|---|---|---|
| assist | 460 | 85,9% | 90,2% |
| assist-mini | 196 | 95,9% | 100,0% |
| questions | 370 | 94,6% | 94,6% |
| automations | 20 | 100,0% | 100,0% |

Una respuesta de `automations` se considera válida si Home Assistant la acepta como blueprint con todas las entradas solicitadas cableadas; la automatización no se ejecuta. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria estimada: unos 16 GB según la model card; el GGUF Q5_K_S ocupa 10,3 GB (9,6 GiB) en disco.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 12-16 GB de VRAM permite cargar el modelo cuantizado, y configuraciones con más VRAM permiten mayor offload y menor latencia.
- GPU de consumo: cabe en tarjetas de 16 GB (por ejemplo, RTX 4080 o RTX 4060 Ti de 16 GB) y, con offload parcial a CPU, en tarjetas de 12 GB; también puede ejecutarse íntegramente en CPU con suficiente RAM.
- Despliegue: Ollama es la vía principal (`ollama run hf.co/selorahomes/Selora-AI-LLM-14B-ollama:selora-ollama.Q5_K_S.gguf` o construcción desde el `Modelfile`); llama.cpp es compatible por el formato GGUF; la integración de Home Assistant usa el backend Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selora AI LLM 14B | 14,8 B | 4096 | Home Assistant, 5 tipos de respuesta JSON | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-14B (base) | 14,8 B | mayor que 4096 (contexto nativo de Qwen3; valor exacto no disponible en la información) | Propósito general, razonamiento, código | Apache 2.0 | Pesos completos y GGUF en Hugging Face |
| Modelos generalistas de ~14 B | variable | variable | Propósito general | variable | variable |

La comparación relevante es con el propio Qwen3-14B: Selora sacrifica contexto (4096 frente al nativo del base) y generalidad a cambio de una salida JSON estricta y un enrutamiento integrado para Home Assistant. No se dispone de datos de benchmarks del base en la información proporcionada para comparar rendimiento directamente.

## Limitaciones y advertencias

- Idioma: entrenado y evaluado solo en inglés; el rendimiento en castellano u otros idiomas no está validado.
- Contexto reducido: 4096 tokens, muy inferior al contexto nativo de Qwen3-14B; listas de entidades o documentación extensas pueden truncarse.
- Dependencia estricta de la plantilla: la inferencia debe coincidir byte a byte con el entrenamiento; omitir el bloque think vacío o el prefijo `/no_think` produce JSON inválido (`q=[...]` en lugar de `{"q":[...]}`).
- Salida restringida: el modelo solo emite uno de los cinco tipos de respuesta; no es adecuado como modelo de propósito general.
- Riesgo de alucinación: en el dominio de automatización, una entidad o servicio inventado puede generar comandos inválidos; los benchmarks se midieron con aprobación y lista blanca de comandos seguros desactivadas, por lo que en producción conviene mantener esas salvaguardas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución a Qwen3 incluido en `NOTICE`.
- Mantenimiento: los ficheros `Modelfile`, `system`, `template` y `params` se regeneran en cada release desde el repositorio de modelos del autor; editarlos localmente no persiste.
- Madurez: 628 descargas y 0 likes en el momento de la consulta; el paquete anterior con cinco LoRA está retirado, lo que indica cambios de arquitectura recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selorahomes/Selora-AI-LLM-14B-ollama
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio retirado con base más cinco LoRA: https://huggingface.co/selorahomes/Selora-AI-LLM-14B
- Integración de Home Assistant: https://github.com/SeloraHomes/ha-selora-ai
- Benchmark Allen: https://github.com/allenporter/home-assistant-datasets
- Repositorio de modelos del autor: https://gitlab.com/selorahomes/products/selora-ai/models
