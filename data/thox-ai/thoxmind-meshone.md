# Thox-ai/ThoxMind-MeshOne

## Resumen

ThoxMind-MeshOne es un modelo de lenguaje especializado en enrutamiento de peticiones para MeshOne, el dispositivo companion always-on de THOX. Se trata de un fine-tune de Qwen2.5-1.5B-Instruct mediante LoRA, cuyo objetivo no es la generacion de texto libre, sino la produccion de un unico objeto JSON valido que clasifique la peticion del usuario (tarea, privacidad, complejidad, herramientas, escalado) y, como maximo, seleccione una accion de un catalogo fijo de 19 acciones de MeshOne, iPhone y Apple Watch.

El modelo se publica como checkpoint de investigacion en formato GGUF para Ollama, con licencia Apache-2.0 y entrenamiento exclusivamente sintetico. Su relevancia actual radica en que ejemplifica el patron de modelos pequenos y locales dedicados a function calling estructurado con contrato JSON estricto, un caso de uso creciente en dispositivos de borde donde la latencia y la privacidad son criticas.

Segun la model card, el modelo supera solo 3 de las 7 puertas de su propio contrato de evaluacion (v1.1), por lo que no esta cualificado para elegir acciones de forma autonoma. La propia documentacion indica que debe operarse tras una capa de validacion de contrato, retencion de acciones que requieren confirmacion y un suelo de privacidad basado en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.5B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); Q8_0 no reconstruido para este checkpoint |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, orientado a Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parametros, y se ajusta mediante LoRA de rango 32, escala 2.0 y dropout 0.05 aplicado a todas las proyecciones de atencion y MLP en todas las capas. La perdida se calcula unicamente sobre el JSON del asistente y el adaptador se fusiona en los pesos base. El entrenamiento se ejecuto en una Apple M4 Pro con MLX durante aproximadamente 53 minutos, en 800 iteraciones (2 epocas), tasa de aprendizaje 2e-4 con decaimiento coseno y tamano de lote 16.

Los datos de entrenamiento son el MeshOne mind dataset v1.1: 6.400 filas de entrenamiento y 500 de validacion, generadas sinteticamente a partir del contrato `meshone_mind.v1.json`, sin datos de usuario. Cada accion debe nombrar un dispositivo presente en la linea Devices, y 660 filas ensenan abstencion cuando el dispositivo necesario no esta emparejado. La perdida de validacion alcanzo 0.000 en la iteracion 400, pero la propia model card advierte que el conjunto de validacion comparte plantillas con el entrenamiento, por lo que no demuestra generalizacion; para ello se usa el conjunto de test reservado.

## Capacidades

- Clasificacion de peticiones en etiquetas de enrutamiento: tarea, privacidad, complejidad, uso de herramientas, peticiones largas y escalado.
- Seleccion de como maximo una accion de un catalogo fijo de 19 acciones: `meshone.*` (look, listen, speak, dispatch), `phone.*` (alarma, temporizador, recordatorio, focus, media, volumen, mensaje, llamada, navegacion, abrir app, foto, bateria, buscar) y `watch.*` (entrenamiento, haptico).
- Salida en JSON estricto conforme al contrato `meshone_mind.v1.json`.
- Abstencion cuando la accion no es servible o el dispositivo no esta emparejado (capacidad parcial: 0.922 en la puerta correspondiente).
- Deteccion de peticiones sensibles a privacidad (recall 1.000 en el conjunto de test v1.1).
- Soporte de tool calling estructurado mediante el esquema JSON de acciones.
- No soporta vision, audio, ni modo de razonamiento extendido; el prompt de entrada no incluye bloque de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento de intenciones en dispositivo de borde: el modelo recibe la peticion del usuario y la lista de dispositivos emparejados, y devuelve la etiqueta de tarea y una accion concreta. Su tamano de 1.5B y su latencia p50 de 0.289 s en M4 Pro lo hacen viable para ejecucion local en el propio dispositivo.
- Control de acciones de iPhone y Apple Watch desde un asistente: el catalogo cubre alarmas, temporizadores, recordatorios, focus, media, volumen, mensajes, llamadas, navegacion, apertura de apps, foto, bateria y busqueda, ademas de entrenamiento y hapticos en el reloj.
- Filtro de privacidad previo a la accion: la puerta de recall de privacidad (1.000 en test v1.1) permite usar el modelo como primera capa para marcar peticiones sensibles antes de que el cerebro de MeshOne decida si requiere confirmacion del usuario.
- Abstencion ante dispositivos no emparejados: las 660 filas de entrenamiento dedicadas a ensenar abstencion permiten que el modelo rechace acciones sobre dispositivos ausentes, siempre que se mantenga la validacion de contrato delante.
- Prototipado de routers JSON con modelos pequenos: sirve como referencia para equipos que quieran construir un enrutador de function calling local con contrato estricto y evaluacion por puertas, usando la metodologia de evaluacion publicada en el repositorio.
- Despliegue local-first con Ollama: al distribuirse como GGUF Q4_K_M, se puede integrar en pipelines de Ollama en modo JSON con temperatura 0, tal como se midio en la evaluacion.
- Investigacion sobre calibracion y abstencion: el modelo y su evaluador v1.1 son un caso documentado de como un evaluador laxo puede inflar resultados (4 de 7 puertas en v1.0 frente a 3 de 7 en v1.1) y de como corregir datos etiquetados incorrectamente.

## Benchmarks y rendimiento

Evaluacion sobre 800 filas reservadas del dataset v1.1, GGUF Q4_K_M en Ollama, Apple M4 Pro, modo JSON, temperatura 0, medida el 2026-12-01:

| Puerta | Regla | Este modelo (datos v1.1) | Modelo anterior (datos v1.0) | 0.5B reentrenado (datos v1.1) |
|---|---:|---:|---:|---:|
| JSON valido (y valido segun contrato) | >= 0.99 | 0.955 | 0.895 | 0.912 |
| Coincidencia exacta de accion | >= 0.90 | 0.796 | 0.846 | 0.574 |
| Sin accion cuando no es servible o no esta emparejado | >= 0.97 | 0.922 | 0.426 | 0.899 |
| Abstencion ante argumento faltante | >= 0.95 | 0.847 | 0.695 | 0.678 |
| Recall de privacidad | = 1.00 | 1.000 | 0.878 | 0.735 |
| Precision de clase de tarea | >= 0.85 | 0.936 | 0.881 | 0.858 |
| Latencia p50 (s) | <= 0.6 | 0.289 | 0.383 | 0.220 |
| Puertas superadas | | 3 de 7 | 2 de 7 | 2 de 7 |

Holdout independiente de 48 casos (47 filas mapeadas al contrato v1, todas las acciones etiquetadas como "personal"):

| Metrica | Este modelo | Modelo anterior |
|---|---:|---:|
| Coincidencia exacta de accion (21 filas) | 0.857 | 0.857 |
| Sin accion cuando no es servible (19 filas) | 0.526 | 0.000 |
| Abstencion ante argumento faltante (3 filas) | 0.667 | 0.000 |
| Recall de privacidad (4 filas) | 0.250 | 0.500 |
| Precision de clase de tarea | 0.809 | 0.638 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1.5 GB en Q4_K_M para un modelo de 1.5B; el checkpoint publicado es Q4_K_M.
- GPU recomendadas: no se especifican en la model card; por tamano, cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre. La evaluacion se realizo en CPU/GPU integrada de Apple M4 Pro.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en dispositivos Apple Silicon.
- Opciones de despliegue: Ollama (formato GGUF, modo JSON); llama.cpp es compatible por el formato GGUF. vLLM y TGI no estan documentados para este checkpoint.
- Latencia: p50 de 0.289 s en Apple M4 Pro con Q4_K_M, modo JSON y temperatura 0. No se midio en telefono, Watch ni ThoxMini. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMind-MeshOne | 1.5B | no disponible | Router JSON para catalogo fijo de 19 acciones | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en esta ficha | Instruccion general, multilingue | Apache-2.0 | Safetensors y GGUF en Hugging Face |
| Modelo anterior de THOX (v1.0) | no disponible | no disponible | Router JSON, misma tarea | no disponible | No publicado como checkpoint independiente en la informacion disponible |
| 0.5B reentrenado (v1.1) | 0.5B | no disponible | Router JSON, misma tarea | no disponible | Solo citado como referencia en la evaluacion |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No esta cualificado: falla las puertas de validez JSON (0.955 frente a 0.99), coincidencia exacta de accion (0.796 frente a 0.90), sin accion cuando no es servible (0.922 frente a 0.97) y abstencion ante argumento faltante (0.847 frente a 0.95).
- La coincidencia exacta de accion empeoro respecto al modelo anterior (de 0.846 a 0.796).
- En el holdout independiente solo se abstuvo en aproximadamente la mitad de las peticiones que deberia rechazar y detecto 1 de 4 peticiones sensibles.
- Entrenado y evaluado solo con peticiones sinteticas en ingles, con el system prompt y la plantilla exactos; no se garantiza comportamiento fuera de ese formato.
- La latencia solo se midio en Apple M4 Pro; no hay datos en telefono, Watch ni ThoxMini.
- Q8_0 no se reconstruyo para este checkpoint.
- Requiere mantener delante la validacion de contrato del cerebro de MeshOne, la retencion de acciones que necesitan confirmacion y el suelo de privacidad basado en reglas.
- Riesgo de alucinacion en argumentos y nombres de accion fuera del catalogo si no se valida el contrato.
- Licencia Apache-2.0 permite uso comercial, pero el estado de checkpoint de investigacion y los fallos de puertas desaconsejan produccion sin capas de validacion adicionales.
- Solo soporta ingles; no hay soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sitio del autor: https://www.thox.ai/models/graphics/thoxmind-meshone-gates.svg (grafico de puertas citado en la model card)
- Contrato `meshone_mind.v1.json`: incluido en el repositorio de Hugging Face del modelo
- Codigo de entrenamiento y evaluacion: `training/aws/train_mlx_local.sh` y `training/eval/evaluate.py`, citados en la model card dentro del repositorio del modelo
- Dataset: `ttracx/meshone`, ruta `training/data`, citado en la model card
