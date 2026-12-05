# theatechcorporation/amaara-code-4b-v8-GGUF

## Resumen

Amaara Code 4B v8 es un modelo de lenguaje especializado en tareas de agente de programacion, desarrollado por The A Tech Corporation mediante fine-tuning de Qwen/Qwen3.5-4B-Base. Se distribuye en este repositorio exclusivamente en formato GGUF Q8_0 (4,61 GB) para su ejecucion en llama.cpp, y cuenta con 4.326.350.848 parametros totales segun los pesos safetensors del modelo base. El modelo forma parte de una linea completa (Amaara Code) en la que todos los tamanos se entrenan desde un unico corpus conversacional canonico, de modo que las diferencias de rendimiento entre tamanos son atribuibles al modelo y no a los datos.

La propuesta del modelo es acotada y concreta: aprender trayectorias de edicion de codigo verificadas. El corpus de entrenamiento selecciona por forma de trayectoria (traza de edicion, ejecucion de tests y correccion), conservando solo aquellas con verificacion de exito y descartando las ediciones sin verificacion posterior. Esto lo orienta a flujos de tipo SWE-bench y a agentes CLI de programacion, no a generacion de texto general.

Es relevante ahora por dos motivos: por un lado, es un ejemplo de modelo pequeno (4B) afinado especificamente para agentes de codigo, una categoria donde el ajuste de datos de trayectoria importa mas que el escalado bruto; por otro, el autor declara explicitamente que se trata de un lanzamiento experimental que no debe usarse en produccion. La licencia combina una licencia propia (A-TECH Model License) con la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | a-tech-model-license-plus-upstream (A-TECH Model License + Apache-2.0 upstream) |
| Formato de pesos | GGUF (archivo `acm-code-4b-v8-Q8_0.gguf`, 4,61 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only de aproximadamente 4,3 mil millones de parametros. Sobre esa base se aplica un fine-tuning supervisado con el corpus conversacional canonico de la linea Amaara Code, usando la plantilla de chat Qwen ChatML. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica declarada esta en la curaduria de datos, no en la arquitectura. El corpus selecciona trayectorias por su forma: se conservan las trazas verificadas de tipo edicion, test y exito, asi como las trazas de autocorreccion, y se descartan las ediciones sin verificacion posterior. Las trazas largas no se eliminan, sino que se recortan en ventanas alrededor de la cola de edicion y verificacion. El autor afirma que todos los tamanos de la linea se renderizan desde un unico almacen canonico, de modo que los resultados entre tamanos son comparables. No se mencionan tecnicas de decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de codigo orientada a tareas de edicion y correccion sobre repositorios existentes.
- Razonamiento multi-paso en forma de trayectorias de agente: editar, ejecutar tests, interpretar el fallo y autocorregir.
- Soporte declarado de function calling, segun las etiquetas de la model card.
- Orientacion a agentes CLI de programacion (el autor evalua con su herramienta A-Coder-CLI).
- Conversacion multi-turno segun la etiqueta `conversational`.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Agente de correccion de bugs en CI: el modelo puede recibir un fallo de test, proponer una edicion en el codigo y volver a ejecutar la suite, aprovechando que fue entrenado con trazas verificadas de edicion, test y exito.
- Asistente de terminal para desarrolladores: integrado en una CLI, el modelo puede interpretar la salida de comandos y proponer la siguiente accion en un bucle de agente, que es exactamente el escenario con el que el autor lo evalua.
- Refactorizacion guiada por tests: dado un repositorio con cobertura de tests, el modelo puede aplicar cambios incrementales y autocorregirse cuando la verificacion falla.
- Generacion de parches en pipelines de revision: el modelo puede producir diffs acotados sobre un archivo concreto dentro de un flujo automatizado de pull requests, aunque solo en entornos de evaluacion dado su caracter experimental.
- Prototipado local en equipos con hardware modesto: al publicarse en GGUF Q8_0 y pesar 4,61 GB, puede ejecutarse en estaciones de trabajo sin GPU de datacenter para experimentar con agentes de codigo.
- Investigacion sobre curaduria de datos: util como referencia para estudiar como la seleccion de trayectorias verificadas afecta al comportamiento de un modelo de 4B en tareas de agente.
- Evaluacion comparativa entre tamanos: al compartir corpus canonico con el resto de la linea Amaara Code, sirve para aislar el efecto del tamano del modelo en tareas de programacion.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluo con A-Coder-CLI sobre una suite de 20 tareas derivada de SWE-bench, con 3 ejecuciones por tarea y puntuacion mediante bootstrap agrupado por tareas. Sin embargo, no se incluyen los resultados numericos en la informacion disponible; el autor remite a su "training logbook" para las cifras medidas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 4,61 GB, por lo que se necesitan aproximadamente 5-6 GB de memoria para cargar los pesos, mas el espacio de contexto KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) es suficiente para Q8_0; en A100 o H100 se puede ejecutar con holgura y mayor contexto.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante con la cuantizacion Q8_0 publicada.
- Opciones de despliegue: llama.cpp es el runtime indicado por el autor; tambien es compatible con Ollama y otros frontends basados en llama.cpp. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amaara Code 4B v8 | 4,3 B | no disponible | Agente de codigo (fine-tuning de Qwen3.5-4B-Base) | A-TECH + Apache-2.0 | GGUF Q8_0 en HF |
| Qwen3.5-4B-Base | ~4,3 B | no disponible | Modelo base generalista | Apache-2.0 | Pesos safetensors en HF |
| Alternativas de 4B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que no es posible establecer una comparacion cuantitativa. El unico contraste fiable es con su modelo base: Amaara Code 4B v8 anade fine-tuning sobre trayectorias verificadas de agente y se distribuye solo en GGUF Q8_0, mientras que el base se publica en safetensors y con licencia Apache-2.0 pura.

## Limitaciones y advertencias

- Lanzamiento experimental: el autor indica explicitamente que no debe usarse en produccion hasta que se publiquen las versiones oficiales.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-4B-Base hereda los sesgos de sus datos de preentrenamiento, que no se detallan.
- Riesgo de alucinacion: no cuantificado; en tareas de agente de codigo el riesgo se manifiesta como ediciones plausibles pero incorrectas, mitigado en parte por el bucle de verificacion con tests.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide planificar su uso en repositorios grandes o en entornos no anglosajones.
- Licencia: la A-TECH Model License se aplica de forma adicional a la Apache-2.0 upstream; el autor afirma que la concesion upstream fluye y que el umbral de ingresos no bloquea los pesos, pero conviene revisar el texto completo antes de cualquier uso comercial.
- Unica cuantizacion publicada: solo Q8_0, lo que limita el despliegue en hardware con menos de 8 GB de VRAM.
- Evaluacion limitada: la suite de evaluacion consta de 20 tareas con 3 ejecuciones, un tamano reducido que no permite extrapolar a rendimiento general en programacion.
- Sin datos de benchmarks publicados en la informacion disponible, ni metricas de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theatechcorporation/amaara-code-4b-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia A-TECH: https://github.com/hamishfromatech/a-tech-license/blob/main/A-TECH-MODEL-LICENSE.md
- Herramienta de evaluacion A-Coder-CLI: https://github.com/hamishfromatech/a-coder-cli
- Comunidad AI Owner's Club: https://www.skool.com/open-source-ai-builders-club/about
