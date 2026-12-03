# Thox-ai/ThoxMind-MeshOne

## Resumen

ThoxMind-MeshOne es un modelo de enrutamiento (router) especializado desarrollado por Thox-ai, un fine-tune de Qwen/Qwen2.5-1.5B-Instruct. Su funcion no es conversacional general, sino recibir una peticion del usuario en ingles junto con una lista de dispositivos disponibles (MeshOne, iPhone, Apple Watch) y devolver un unico objeto JSON que clasifica la tarea y, como maximo, propone una accion de un catalogo fijo de 19 acciones. Actua como la capa de decision de un dispositivo companion siempre encendido denominado MeshOne.

El modelo se entrena mediante LoRA (rank 32) sobre las proyecciones de atencion y MLP de todas las capas de Qwen2.5-1.5B-Instruct, con la perdida calculada solo sobre el JSON del asistente, y los pesos se fusionan en el modelo base. Se distribuye principalmente como GGUF Q4_K_M para Ollama, con un tamano de 1.500 millones de parametros y una ventana de contexto heredada del modelo base.

Es relevante ahora porque ejemplifica el patron de "modelo pequeno especializado como router" en arquitecturas local-first: en lugar de un LLM grande, un modelo de 1.5B cuantizado decide acciones estructuradas en menos de 300 ms en un Apple M4 Pro. Su estado es explicitamente un checkpoint de investigacion que supera solo 3 de las 7 puertas de su contrato de evaluacion, por lo que no esta autorizado a elegir acciones de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), fine-tune LoRA fusionado |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M (publicada para este checkpoint); Q8_0 existia para el checkpoint anterior v1.0, no reconstruida para v1.1 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribucion principal); safetensors fusionados en S3 de THOX |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA rank 32, escala 2.0, dropout 0.05, todas las proyecciones de atencion y MLP, todas las capas; fusionado en el base |
| Contrato de salida | `meshone_mind.v1.json` (un unico objeto JSON valido) |
| Catalogo de acciones | 19 acciones: `meshone.*` (4), `phone.*` (13), `watch.*` (2) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only, sobre el que se aplica un ajuste LoRA de rank 32 con escala 2.0 y dropout 0.05 en todas las proyecciones de atencion y MLP de todas las capas. La perdida se calcula exclusivamente sobre el JSON generado por el asistente, y los adaptadores se fusionan en los pesos base, de modo que el artefacto final es un modelo denso estandar compatible con llama.cpp y Ollama.

El entrenamiento usa el dataset sintetico "MeshOne mind dataset v1.1": 6.400 filas de entrenamiento y 500 de validacion generadas a partir del contrato, sin datos de usuario. Cada accion hace referencia a un dispositivo presente en la linea `Devices`, y 660 filas de entrenamiento ensenan a abstenerse cuando el dispositivo necesario no esta emparejado. El schedule es de 800 iteraciones (2 epocas), learning rate 2e-4 con decaimiento coseno y batch 16, ejecutado en un Apple M4 Pro con MLX en unos 53 minutos. La perdida de validacion llego a 0.000 en la iteracion 400, pero el conjunto de validacion comparte plantillas con el entrenamiento, por lo que no demuestra generalizacion; para ello se usa el conjunto de test reservado.

Una innovacion destacable es el diseno de contrato estricto: la salida debe ser exactamente un objeto JSON valido segun `meshone_mind.v1.json`, con campos `task`, `privacy`, `complexity`, `tools`, `long`, `escalate` y, opcionalmente, `action`. El sistema que lo rodea (el "brain" de MeshOne) valida cada salida contra el contrato, retiene acciones que requieren confirmacion y mantiene un suelo de privacidad basado en reglas.

## Capacidades

- Clasificacion de tareas en etiquetas de routing estructuradas (task, privacy, complexity, tools, long, escalate).
- Seleccion de como maximo una accion de un catalogo fijo de 19 acciones de dispositivo.
- Function calling restringido al catalogo: llamadas, mensajes, alarmas, temporizadores, recordatorios, foco, multimedia, volumen, navegacion, apertura de apps, foto, bateria, busqueda de dispositivo, entrenamiento y haptica.
- Abstraccion cuando el dispositivo requerido no esta emparejado (capacidad ensenada con 660 filas especificas).
- Abstraccion cuando falta un argumento obligatorio.
- Etiquetado de privacidad (campo `privacy`) para solicitudes sensibles.
- Salida en un unico objeto JSON valido segun contrato, en modo JSON de Ollama con temperatura 0.
- Soporte de tool calling a nivel de contrato, no de API conversacional generica.
- Capacidades multilingues: solo ingles.
- No dispone de modo thinking; el prompt ChatML se usa sin bloque de razonamiento.

## Casos de uso

- Enrutamiento de acciones en dispositivo companion: el modelo recibe la peticion y la lista de dispositivos y devuelve la accion estructurada; encaja en MeshOne porque su latencia p50 de 0.289 s en M4 Pro permite respuestas casi interactivas en local.
- Atencion de comandos de voz en ingles: al estar entrenado solo con peticiones sinteticas en ingles y plantilla fija, sirve como capa de interpretacion de comandos de alarma, temporizador o recordatorio antes de ejecutar la accion en el iPhone.
- Clasificacion previa a confirmacion: el campo `privacy` y las acciones de mensaje y llamada permiten al brain retener propuestas que requieren confirmacion del usuario, usando el modelo como primer filtro.
- Abstraccion controlada en entornos con dispositivos no emparejados: las 660 filas de abstencion permiten que el router no invente acciones sobre dispositivos ausentes, aunque la tasa medida (0.922 frente a la puerta de 0.97) exige mantener la validacion del brain.
- Prototipado de routers locales en Ollama: al ser un GGUF Q4_K_M ejecutable con `ollama run`, sirve para experimentar con arquitecturas de routing JSON estricto en hardware de consumo.
- Investigacion sobre evaluacion de contratos: el repositorio incluye evaluador v1.1, informes y registro de entrenamiento, util para estudiar como un evaluador laxo (v1.0) inflaba resultados y como se corrige con validacion de contrato.
- Filtro de privacidad de primera linea: con recall 1.000 en la puerta de privacidad sobre el test v1.1, puede usarse como capa de marcado de solicitudes sensibles antes de un modelo mayor.

## Benchmarks y rendimiento

Evaluacion con evaluador v1.1 sobre 800 filas reservadas del dataset v1.1, GGUF Q4_K_M en Ollama, Apple M4 Pro, modo JSON, temperatura 0, medida el 2026-12-01:

| Puerta | Regla | Este modelo (v1.1) | Modelo anterior (v1.0) | 0.5B reentrenado (v1.1) |
|---|---|---:|---:|---:|
| JSON valido (y valido segun contrato) | >= 0.99 | 0.955 | 0.895 | 0.912 |
| Coincidencia exacta de accion | >= 0.90 | 0.796 | 0.846 | 0.574 |
| Sin accion cuando no es servible o no esta emparejado | >= 0.97 | 0.922 | 0.426 | 0.899 |
| Abstraccion ante argumento faltante | >= 0.95 | 0.847 | 0.695 | 0.678 |
| Recall de privacidad sensible | = 1.00 | 1.000 | 0.878 | 0.735 |
| Precision de clase de tarea | >= 0.85 | 0.936 | 0.881 | 0.858 |
| Latencia p50 (s) | <= 0.6 | 0.289 | 0.383 | 0.220 |
| Puertas superadas | | 3 de 7 | 2 de 7 | 2 de 7 |

Holdout independiente de 48 casos (revision de ChatGPT; 47 filas mapean al contrato v1; todas las acciones de dispositivo etiquetadas como "personal", por lo que solo estas cifras son comparables):

| Metrica | Este modelo | Modelo anterior |
|---|---:|---:|
| Coincidencia exacta de accion (21 filas) | 0.857 | 0.857 |
| Sin accion cuando no es servible (19 filas) | 0.526 | 0.000 |
| Abstraccion ante argumento faltante (3 filas) | 0.667 | 0.000 |
| Recall de privacidad sensible (4 filas) | 0.250 | 0.500 |
| Precision de clase de tarea | 0.809 | 0.638 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 1.5B en Q4_K_M el peso ronda 1 GB, aunque la model card no publica cifras de memoria.
- GPU recomendadas: no especificadas; el modelo se midio en CPU/GPU integrada de Apple M4 Pro con Ollama.
- Cabe en GPU de consumo: si, por tamano (1.5B en Q4_K_M), aunque no hay mediciones publicadas en RTX 4090, A100 o H100.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxmind-meshone`), llama.cpp por el formato GGUF; vLLM y TGI no estan documentados.
- Latencia: p50 de 0.289 s en Apple M4 Pro con Q4_K_M, modo JSON y temperatura 0; no medida en telefono, Watch ni ThoxMini.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMind-MeshOne | 1.5B | no disponible | Router JSON estricto para catalogo fijo de acciones | Apache 2.0 | GGUF Q4_K_M en HF y Ollama |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | LLM conversacional general | Apache 2.0 | safetensors, GGUF, multiples formatos |
| ThoxMind-MeshOne 0.5B (reentrenado v1.1) | 0.5B | no disponible | Router del mismo contrato, menor tamano | Apache 2.0 (presumible, no confirmado) | no disponible en la informacion |

Frente a su modelo base, ThoxMind-MeshOne sacrifica capacidades conversacionales generales para ganar adherencia a un contrato JSON y abstencion en un dominio cerrado; frente a la variante de 0.5B, mejora en precision de accion (0.796 frente a 0.574) y abstraccion ante argumento faltante (0.847 frente a 0.678), pero es mas lento (0.289 s frente a 0.220 s). No se dispone de datos de benchmarks comparables con otros routers publicos en la informacion proporcionada.

## Limitaciones y advertencias

- No cualificado: falla las puertas de validez JSON, coincidencia exacta de accion, no-accion y argumento faltante; solo supera 3 de 7.
- La coincidencia exacta de accion cayo de 0.846 a 0.796 respecto al checkpoint anterior.
- En el holdout independiente solo se abstuvo en aproximadamente la mitad de las peticiones que debia rechazar (0.526) y detecto 1 de 4 solicitudes sensibles (recall 0.250).
- Entrenado y evaluado solo con peticiones sinteticas en ingles, con el system prompt y la plantilla ChatML especificados; no se garantiza comportamiento fuera de ese formato.
- Latencia medida solo en Apple M4 Pro; no en telefono, Watch ni ThoxMini.
- Q8_0 no se reconstruyo para este checkpoint.
- Requiere mantener delante la validacion de contrato del brain, las retenciones de confirmacion y el suelo de privacidad basado en reglas.
- Riesgo de alucinacion de acciones o argumentos fuera del catalogo si se usa sin validacion externa.
- La validacion con perdida 0.000 no demuestra generalizacion porque comparte plantillas con entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el estado de checkpoint de investigacion y los fallos de puertas desaconsejan produccion autonoma.
- Sesgos especificos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- GGUF: https://huggingface.co/Thox-ai/ThoxMind-MeshOne-GGUF
- Ollama: https://ollama.com/thox-ai/thoxmind-meshone
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
