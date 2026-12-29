# sirfreeze/Nova-hf-SLM-1.0

## Resumen

Nova-hf-SLM-1.0 es un modelo de lenguaje pequeno (SLM) de 5.082.368 parametros publicado por el usuario sirfreeze en Hugging Face. Se trata del "cerebro" por defecto de Nova, un asistente de escritorio local desarrollado por el mismo autor que combina un SLM entrenado desde cero con herramientas de sistema (operaciones de archivos, comandos de terminal, navegacion web, reconocimiento de gestos por webcam, entrada y salida de voz) sin necesidad de clave API ni conexion a la nube.

El modelo es un transformer de 6 capas, 256 dimensiones de embedding y 4 cabezas de atencion, con un tokenizador BPE a nivel de byte de 1.024 tokens y una ventana de contexto de 384 tokens. Se distribuye en formato safetensors con codigo personalizado (`custom_code`), disenado para ejecutarse en CPU dentro de la aplicacion de escritorio Nova, que se distribuye como proyecto PyQt5 con exportacion/importacion compatible con `transformers`.

Su relevancia radica en que ejemplifica la tendencia de asistentes de escritorio completamente offline basados en modelos diminutos: por su tamano minimo (5,1 M de parametros, ~0,2 GB de repositorio) no compite en capacidad generativa general, sino que sirve como backend local por defecto de un agente con herramientas, con la opcion de delegar en Claude u OpenAI cuando se necesita mas capacidad. Es un caso de estudio de ingenieria de agentes mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 256 dim de embedding, 4 cabezas de atencion) |
| Parametros totales | 5.082.368 (~5,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `custom_code` y `config.json`) |

Datos adicionales del Hub: pipeline no disponible, descargas 46, likes 0, tamano del repositorio 0,2 GB, creado el 2026-12-22 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder-only de 6 bloques, 256 dimensiones de embedding y 4 cabezas de atencion, con un tokenizador BPE a nivel de byte de 1.024 tokens y una ventana de contexto maxima de 384 tokens. Segun la documentacion del proyecto Nova, los pesos incluidos en `nova-hf/` provienen de un proceso de SFT (supervised fine-tuning) exportado desde una ejecucion nativa de entrenamiento (`runs/nova/`) mediante el script `export_hf.py`, que genera un directorio compatible con `transformers`. El pipeline de entrenamiento del proyecto se divide en construccion de corpus (`build_nova_corpus.py`), preparacion de datos, preentrenamiento y SFT (`train_chat_model.py`).

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El uso en produccion del modelo por defecto es de un solo turno (prompts de un turno para coincidir con el formato de entrenamiento); la memoria conversacional persistente y la consolidacion de correcciones en adaptadores solo estan disponibles en las ejecuciones nativas, no en los pesos SFT fijos de `nova-hf/`.

## Capacidades

- Generacion de texto en ingles con prompts de un solo turno.
- Integracion como backend de un agente de escritorio con herramientas: operaciones de archivos, comandos de terminal, obtencion de paginas web, analisis de codigo, lanzamiento de aplicaciones y reconocimiento de gestos con la webcam (MediaPipe).
- Entrada de voz mediante Windows Speech Recognition y salida hablada mediante la pila `System.Speech`, ambas offline.
- Gestion de modelos integrada en la aplicacion: cambio entre el modelo HF incluido y ejecuciones nativas en `runs/`, importacion y exportacion en formato Hugging Face.
- Capacidad de conmutar por conversacion a backends externos (Claude u OpenAI) a traves de la misma interfaz.
- No dispone de tool calling nativo del propio modelo: las herramientas las orquesta la capa de agente (`agent.py`, `tools.py`), no el LLM.
- Capacidades multilingues limitadas al ingles.
- No soporta razonamiento multi-paso autonomo del modelo en si; la memoria y el bucle de agente los aporta la aplicacion.

## Casos de uso

- Asistente de escritorio offline por defecto: Nova usa este modelo para mantener conversaciones basicas en el chat sin enviar datos a la nube; su tamano permite ejecutarlo en CPU y cumplir con requisitos de privacidad y ausencia de conexion.
- Automatizacion de archivos locales: a traves de `FileTools`, la aplicacion puede leer y escribir archivos del sistema cuando el usuario lo solicita, usando el SLM como capa de interpretacion de la peticion en ingles.
- Ejecucion de comandos de terminal supervisada: `TerminalTools` permite al agente lanzar comandos del sistema a partir de instrucciones en lenguaje natural, util en scripts de mantenimiento personal.
- Consulta web bajo demanda: `WebTools` realiza peticiones HTTP cuando el usuario pide informacion en linea, combinando la salida con la respuesta del modelo o delegando en un backend mayor si la complejidad lo requiere.
- Interaccion multimodal local: reconocimiento de gestos con la webcam (`GestureTools`, MediaPipe) y dictado por voz (`voice.py`) para controlar la aplicacion sin teclado, todo sin servicios en la nube.
- Base para formacion y experimentacion: el proyecto incluye constructor de corpus, script de entrenamiento end-to-end y suite de evaluacion (`eval_suite.json`, `analyze_eval.py`) que escribe `eval_report.md`, lo que permite usar el modelo como punto de partida para entrenar SLM propios ajustados a dominios concretos.
- Como componente de respaldo en aplicaciones con presupuesto cero de API: la arquitectura multi-backend permite mantener continuidad de servicio cuando no hay claves de Claude u OpenAI configuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: disenado explicitamente para ejecutarse en CPU con 5,1 M de parametros (el proyecto indica que el modelo por defecto corre en CPU).
- VRAM estimada: no disponible en detalle; por tamano de pesos (~10-20 MB en fp32 para 5,08 M de parametros) cabria en cualquier GPU consumer, aunque el empaquetado del repositorio (0,2 GB) incluye otros artefactos y codigo.
- GPU recomendadas: no se especifican; innecesarias, al ser un modelo pensado para CPU.
- Compatibilidad con GPU consumer: si, tecnicamente cabe en cualquier GPU actual e incluso en iGPU, aunque no es su escenario objetivo.
- Opciones de despliegue: la aplicacion Python del proyecto (PyQt5, `run_app.bat`/`ui.py`), backend `transformers` con `trust_remote_code` (requiere `custom_code`), e importacion en la propia app como directorio con `model.safetensors` + `config.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion proporcionada (se trata de un SLM de 5 M de parametros con contexto de 384 tokens, fuera de las escalas habituales de la categoria). Como referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nova-hf-SLM-1.0 | ~5,1 M | 384 tokens | MIT | Hugging Face (safetensors, custom_code), repo de 0,2 GB |
| Alternativas de la misma escala | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tamano extremadamente reducido (5,1 M de parametros): la calidad generativa sera muy limitada, adecuada solo para respuestas cortas, plantillas y tareas simples.
- Ventana de contexto de 384 tokens: restringe historial de conversacion y documentos largos; el uso por defecto en `nova-hf/` es de un solo turno.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de comportamiento no fiable fuera del dominio de entrenamiento, que no esta documentado.
- Requiere `trust_remote_code` al cargar con `transformers` por el codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor.
- Licencia MIT: permisiva para uso comercial, pero sin garantias implicitas del autor.
- Particularidades de plataforma: la entrada y salida de voz dependen de `System.Speech` de Windows; las herramientas operan sobre el sistema local y deben revisarse permisos al conceder acceso a terminal y archivos.
- La memoria conversacional persistente y la consolidacion de feedback en adaptadores no estan disponibles en los pesos SFT fijos (`nova-hf/`).
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde decisiones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfreeze/Nova-hf-SLM-1.0
- Repositorio y documentacion del proyecto Nova (referenciados en la model card): no se proporciona URL directa en la informacion disponible.
