# thomasliao/Lev

## Resumen

Lev es un modelo de decisión de conjunto cerrado desarrollado por thomasliao. No es un modelo generativo al uso: combina un codificador de texto congelado con dos cabezas de proyección minúsculas para responder, en un único forward pass, una elección entre un conjunto finito de opciones. El resultado es un diccionario con la opción elegida, su confianza y la distribución de probabilidades sobre todas las alternativas. Al no generar texto libre, elimina por construcción los fallos de parseo y las respuestas fuera de vocabulario.

El repositorio aloja la parte de inferencia: carga de checkpoints, la API `decide()` y `decide_batch()`, y un servidor HTTP (`lev.serve`) con formato de cable definido. Los checkpoints publicados corresponden a tareas de control tipo Flappy (flap/wait) y a cabezas condicionadas por texto de opciones y criterios (`lev_textproto_v1`), que admiten cualquier K ≤ 255 opciones como entrada.

La relevancia del proyecto está en su planteamiento de "System One": sustituir la generación autoregresiva por una clasificación calibrada cuando el espacio de acciones es cerrado y conocido. El repo ocupa 5,4 GB, principalmente por el codificador y la caché de embeddings de opciones, mientras que las cabezas en sí son de tamaño reducido y pueden servirse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer congelado + dos cabezas de proyección (clasificación de elección cerrada); variante textproto con embeddings de texto de opciones/criterios |
| Parametros totales | no disponible (las cabezas son "tiny"; el codificador es un modelo HF preentrenado no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del codificador; el ejemplo de serve reporta 47 tokens de entrada) |
| Tipos de cuantizacion | no disponible; el autor recomienda fp16 en GPU (sin BF16 en gfx906) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo) y checkpoints `.pt` con sidecar `.pt.json` |

## Arquitectura y entrenamiento

Lev separa representación y decisión. El codificador (`HfLastTokenEncoder`, basado en un modelo Hugging Face que toma el último token) permanece congelado y convierte el texto de estado en un vector. Sobre él se aplican dos cabezas de proyección pequeñas que producen la distribución sobre las opciones del conjunto cerrado. La variante textproto añade un `TextEmbedder` para codificar las opciones y criterios como entrada, con un registro de opciones y capas calibradoras por K incluidas en el sidecar de cada checkpoint.

Un aspecto central del diseño es que la plantilla de texto de estado forma parte del modelo. Cada checkpoint se entrenó con una única plantilla, y existen plantillas con los mismos nombres de campo e interpretación invertida (`flappy_screen_y_v1` frente a `flappy_height_above_floor_v2`). Alimentar una con el formato de la otra da puntuación cero en todas las semillas. Por eso `LevModel` rechaza cargar checkpoints sin plantilla declarada y `decide()` lanza `TemplateMismatchError` si detecta una plantilla distinta. La calibración se gestiona mediante capas ajustadas por K, con temperatura (por ejemplo T=0,8), sesgo de registro y ensemble de vistas (`n_views`), y negociación de K en despliegue con fallback explícito.

## Capacidades

- Decisión de conjunto cerrado en un solo forward pass, con salida `{choice, confidence, probabilities}`.
- Imposibilidad estructural de respuestas fuera de vocabulario o de fallos de parseo.
- Procesamiento por lotes mediante `decide_batch([...])` para mayor throughput.
- Condicionamiento por texto de opciones y criterios (textproto): conjunto de opciones como entrada, cualquier K ≤ 255.
- Calibración por capas ajustadas a K, con temperatura, sesgo de registro y ensemble de vistas.
- Negociación de K en despliegue sin errores, con `calibration.fallback` devuelto en la respuesta.
- Detección de opciones ajenas al registro (`registry.unregistered`) y abstención (`registry.abstain`).
- Servidor HTTP con formato de cable propio (`/v1/systemone`), con métricas de uso y latencia.
- No soporta generación de texto, tool calling, agentes ni multimodalidad; su alcance es la clasificación de acciones.

## Casos de uso

- Control de agentes en entornos con acciones discretas: para un juego o simulador con acciones como flap/wait, el modelo decide la acción en un forward pass con latencia de decenas de milisegundos, adecuado para bucles de control en tiempo real.
- Política de decisión en robótica de conjunto cerrado: cuando las acciones posibles están enumeradas (avanzar, girar, parar), la cabeza calibrada devuelve probabilidades utilizables directamente por un planificador.
- Enrutamiento de peticiones: dado un texto de estado y un conjunto fijo de rutas o intenciones, el modelo elige la ruta con confianza calibrada y marca abstención cuando la opción no está registrada.
- Clasificación de intenciones en atención al cliente: con un registro de intenciones definido, la variante textproto permite añadir o cambiar opciones sin reentrenar la cabeza, codificándolas como texto.
- Triaje y moderación con abstención: la señal `registry.abstain` permite derivar casos ambiguos a revisión humana en lugar de forzar una decisión.
- Evaluación y calibración de políticas: el ensemble de vistas y las capas por K permiten reproducir resultados de benchmark de forma determinista (`views: 1`) o desplegar en modo producción (`n_views`).
- Servicio ligero en CPU: las cabezas y el trunk son pequeños y el embedder de opciones se sirve desde caché npz, lo que permite desplegar el servidor en un nodo CPU (el autor cita un R740 con p50 en caliente de ~50 ms).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "benchmark winners" y celdas de benchmark "k-aug K-flex", pero no incluye cifras comparativas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; las cabezas y el trunk son pequeños y el autor indica que pueden servirse sin lane de GPU. El codificador HF congelado y el embedder de opciones de 16 GB son los componentes pesados.
- GPU recomendadas: no especificadas; el autor documenta trabajo en GPU AMD MI50 (gfx906) con ROCm 6.2.4 y fp16.
- GPU de consumo: no confirmado; el serve de textproto se ejecuta en CPU con caché estricta.
- Despliegue: paquete Python instalable con `pip install -e ".[serve]"`, servidor uvicorn sobre `lev.serve:app`, endpoint `/v1/systemone`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~48 ms por petición en el ejemplo verificado (R740, CPU, caché estricta), con p50 en caliente de ~50 ms; la primera llamada paga la construcción única del scorer.
- Notas de entorno: en gfx906 exportar `ROCBLAS_TENSILE_LIBPATH=/opt/rocm-6.2.4/lib/rocblas/library` y usar fp16.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia |
|---|---|---|---|---|---|
| Lev (thomasliao) | Codificador congelado + cabezas de clasificación | no disponible | no disponible | Elección cerrada calibrada | apache-2.0 |
| LLM generativo pequeño (p. ej. familia de 1-3B) | Transformer decoder | miles de millones | miles de tokens | Texto libre | variable |
| Clasificador BERT fine-tuneado | Encoder + cabeza lineal | cientos de millones | cientos de tokens | Etiqueta única | variable |

La comparación con alternativas concretas no está disponible en la información proporcionada. Frente a un LLM generativo, Lev elimina el parseo y garantiza opciones válidas, pero no genera texto ni razona de forma abierta; frente a un clasificador BERT fine-tuneado, añade calibración por K, registro de opciones y abstención, a costa de una interfaz de plantilla de estado estricta.

## Limitaciones y advertencias

- La plantilla de texto de estado es parte del modelo: usar una plantilla distinta a la declarada invalida la política (puntuación cero en todas las semillas); hay que convertir el estado, nunca reescribir la cabeza.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, agentes multi-paso ni multimodalidad.
- El conjunto de opciones debe ser cerrado y conocido; las opciones ajenas al registro se marcan como no registradas y pueden provocar abstención.
- La calibración depende de la capa ajustada para cada K; pedir un K no ajustado devuelve fallback con advertencia, lo que puede degradar la fiabilidad de las probabilidades.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de decisión errónea si el estado se codifica mal o si la distribución de estados en producción difiere del entrenamiento.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el rendimiento fuera del idioma del codificador no está documentado.
- Licencia apache-2.0 permite uso comercial, pero el codificador HF subyacente puede tener su propia licencia no declarada en la información disponible.
- El proyecto tiene 0 descargas y 1 like, con documentación centrada en tareas de juego; madurez y soporte limitados para producción general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasliao/Lev
- Repositorio clonable: `git clone https://huggingface.co/thomasliao/Lev`
- Documentación interna citada: `LESSONS.md` (2026-10-11, "state-text INTERFACE")
- Configuración de serve citada: `configs/serve_textproto.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
