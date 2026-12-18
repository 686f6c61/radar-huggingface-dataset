# UmutKaanBori/nestlm-base-gguf

## Resumen

NestLM Base es una exportacion en formato GGUF (cuantizacion Q4_K_M) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario UmutKaanBori para su uso en HelpNest, un proyecto de inferencia local. Se trata, por tanto, de un artefacto derivado: no es un modelo entrenado desde cero, sino una conversion del checkpoint base de Qwen3-4B-Instruct-2507 a GGUF mediante llama.cpp, pensada para ejecutarse en local con el script `pencere-2-yerel-model.bat`.

El modelo hereda la arquitectura y las capacidades del Qwen3-4B-Instruct-2507 original (transformer denso de 4.000 millones de parametros, con soporte de modo thinking y ventana de contexto larga segun la familia Qwen3), pero en una version cuantizada a 4 bits que reduce el peso en disco y la memoria necesaria para inferencia. La model card indica que existe un adaptador LoRA entrenado (`nestlm-adapter-f16.gguf`) almacenado en el repositorio de GitHub de HelpNest, lo que sugiere un ajuste fino posterior orientado a las tareas especificas de ese proyecto.

La relevancia de esta ficha es limitada pero concreta: sirve como referencia para quien quiera reproducir el despliegue local de HelpNest o evaluar el uso de Qwen3-4B-Instruct-2507 cuantizado en Q4_K_M con llama.cpp. No hay datos publicados de benchmarks, licencia explicita ni idiomas declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (`nestlm-base-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es una conversion a GGUF Q4_K_M del checkpoint Qwen/Qwen3-4B-Instruct-2507, realizada con llama.cpp (commit `0f8f3d7b93ff`). La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de 4.000 millones de parametros con las innovaciones propias de la familia Qwen3, entre ellas el modo thinking y una ventana de contexto extendida. No se aportan en la model card datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La model card menciona un adaptador LoRA entrenado, `nestlm-adapter-f16.gguf` (SHA-256 `217a475e3d83a3c2fb789f4aeb42a2332e6961f7a837739853b3aaf9f1816840`), almacenado en el repositorio de GitHub de HelpNest. Este adaptador sugiere un ajuste fino sobre el modelo base para las tareas del proyecto HelpNest, aunque no se detallan los datos de entrenamiento ni la metodologia empleada. El archivo GGUF principal tiene SHA-256 `da407ca1f3ad060c34fce5d6c853b90271d4dedd66cc913bfd0616560d5c1971`.

## Capacidades

- Generacion de texto en el modelo base Qwen3-4B-Instruct-2507 (capacidades inferidas del modelo base, no verificadas en la model card).
- Modo thinking (etiquetas think) heredado de la familia Qwen3.
- Razonamiento multi-paso y generacion de codigo, segun las capacidades declaradas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling, heredado del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Inferencia local mediante llama.cpp, gracias al formato GGUF Q4_K_M.
- Integracion con el flujo de HelpNest a traves del script `pencere-2-yerel-model.bat` y, opcionalmente, del adaptador LoRA `nestlm-adapter-f16.gguf`.

## Casos de uso

- Despliegue local de HelpNest: el modelo esta exportado especificamente para el script `pencere-2-yerel-model.bat` de HelpNest, de modo que puede cargarse directamente en llama.cpp para ejecutar inferencia en local sin depender de la nube.
- Asistente de chat en escritorio: al ser un GGUF Q4_K_M de 4B, cabe en equipos con GPU consumer y permite conversaciones multi-turno con el modo thinking del modelo base.
- Generacion de codigo asistida en local: el modelo base Qwen3-4B-Instruct-2507 soporta tool calling y generacion de codigo, por lo que puede integrarse en editores o pipelines locales de revision.
- Prototipado de agentes: el soporte de function calling del modelo base permite construir agentes sencillos con llamadas a herramientas en entornos de desarrollo.
- Evaluacion de cuantizacion: util para comparar la calidad de Q4_K_M frente al checkpoint original Qwen3-4B-Instruct-2507 en tareas de razonamiento y codigo.
- Ajuste fino adicional: el adaptador LoRA publicado en el repositorio de HelpNest permite experimentar con personalizaciones sobre el modelo base sin reentrenar desde cero.
- Educacion y experimentacion: al ser un modelo de 4B cuantizado, es adecuado para aprender a desplegar modelos con llama.cpp en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB para el archivo Q4_K_M de un modelo de 4B (estimacion orientativa; no se proporciona un dato oficial en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo puede ejecutarse en GPU consumer como RTX 3060, RTX 4060 o superiores, asi como en A100 o H100 si se dispone de ellas.
- Cabe en GPU consumer: si, previsiblemente en GPU con 6 GB o mas de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extension cualquier runtime compatible con GGUF como Ollama o llama-cpp-python; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NestLM Base (GGUF Q4_K_M) | 4B | No disponible | GGUF Q4_K_M | No disponible | Hugging Face (UmutKaanBori/nestlm-base-gguf) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Safetensors (checkpoint original) | No disponible en esta ficha | Hugging Face |
| Otros GGUF de Qwen3-4B | 4B | No disponible | GGUF | No disponible | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de benchmarks ni de licencia que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo entrenado desde cero, sino una cuantizacion Q4_K_M del checkpoint Qwen3-4B-Instruct-2507; la calidad depende del modelo base y de la perdida introducida por la cuantizacion a 4 bits.
- Licencia no disponible: no se especifica la licencia en la model card, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en la ficha del modelo base Qwen/Qwen3-4B-Instruct-2507.
- Idiomas no declarados: no se indica que idiomas soporta el modelo en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan comparar esta version con el checkpoint original ni con otras cuantizaciones.
- Dependencia de llama.cpp: el uso del archivo GGUF requiere un runtime compatible con GGUF; el commit de llama.cpp indicado (`0f8f3d7b93ff`) sugiere que la conversion se hizo con una version concreta.
- El adaptador LoRA asociado se distribuye en un repositorio de GitHub externo, no en la propia ficha de Hugging Face, lo que anade una dependencia de disponibilidad de ese repositorio.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UmutKaanBori/nestlm-base-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de HelpNest (adaptador LoRA): no se proporciona URL concreta en la informacion disponible; la model card indica que el adaptador `model/nestlm-adapter-f16.gguf` esta en el repositorio de GitHub de HelpNest.
