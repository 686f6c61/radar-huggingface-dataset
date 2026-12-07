# syed-waleed-ahmed/fastapi-assistant-lora

## Resumen

FastAPI Assistant es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario syed-waleed-ahmed. Su proposito es responder preguntas tecnicas sobre el framework web FastAPI, un framework de Python para construir APIs, proporcionando respuestas concisas acompanadas de ejemplos de codigo minimos y ejecutables. El adaptador no es un modelo autonomo: debe cargarse sobre el modelo base mediante la libreria PEFT.

El modelo resuelve un problema de especializacion vertical: en lugar de un asistente generico de codigo, se enfoca exclusivamente en el ecosistema FastAPI, con un system prompt fijo que instruye al modelo a responder solo sobre ese framework y a admitir brevemente cuando una pregunta queda fuera de su dominio. Esto lo hace util para herramientas de documentacion, asistentes integrados en IDE o bots de soporte para equipos que trabajan con FastAPI.

Tecnicamente, se trata de un fine-tune LoRA de rango 16 sobre un transformer decoder-only de aproximadamente 1.1B parametros, con una ventana de contexto de 2.048 tokens y licencia Apache 2.0. El repositorio contiene unicamente los pesos del adaptador (unos 0,1 GB), lo que facilita su despliegue junto al modelo base. Es relevante ahora por su enfoque en evaluacion automatica con puertas de calidad y por su pipeline de servicio open source con recuperacion sobre la documentacion de FastAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | Aproximadamente 1.1B en el modelo base; el adaptador LoRA es una fraccion adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (mencionado en la model card para despliegue cuantizado); no se detallan variantes concretas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para despliegue cuantizado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 orientado a codigo. El fine-tune emplea LoRA con rango r=16, alpha=32 y dropout de 0,05, aplicado a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se usa perdida completion-only, es decir, solo se entrenan los tokens de respuesta, manteniendo el mismo chat template en entrenamiento, evaluacion y servicio. La configuracion de entrenamiento incluye 3 epocas, learning rate de 0,0002 y longitud maxima de secuencia de 512 tokens.

Los datos de entrenamiento son pares pregunta-respuesta curados sobre FastAPI, alojados en el repositorio de origen, con un conjunto de evaluacion reservado que nunca se usa para entrenamiento ni para seleccion de checkpoints. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. Como innovacion operativa, el autor define una puerta de calidad automatica que puntua cada respuesta con recall de palabras clave, validez del codigo Python y ROUGE-L frente a una respuesta de referencia.

## Capacidades

- Generacion de texto conversacional especializado en preguntas sobre el framework FastAPI.
- Generacion de ejemplos de codigo Python minimos y ejecutables para endpoints, validacion, dependencias y respuestas HTTP.
- Respuestas concisas con formato de chat mediante el chat template del modelo base.
- Adherencia a un system prompt fijo que delimita el dominio a FastAPI y admite brevemente preguntas fuera de alcance.
- Capacidad de servir como API HTTP con streaming y recuperacion sobre la documentacion de FastAPI a traves del repositorio de origen.
- Soporte de endpoint compatible con OpenAI en el pipeline de servicio del autor.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de documentacion para equipos: integrado en un portal interno, responde dudas sobre como declarar endpoints, dependencias o codigos de estado en FastAPI, con ejemplos de codigo que el desarrollador puede copiar y verificar.
- Bot de soporte en canales de desarrollo: desplegado como API HTTP con streaming, atiende preguntas frecuentes de un equipo que migra a FastAPI, reduciendo consultas repetitivas a los ingenieros senior.
- Autocompletado contextual en IDE: cargado localmente sobre el modelo base, sugiere fragmentos de codigo FastAPI mientras el desarrollador escribe, aprovechando su especializacion y su bajo requisito de VRAM.
- Generacion de ejemplos para tutoriales: produce snippets minimos para articulos o cursos sobre FastAPI, que el autor revisa antes de publicar.
- Pruebas de concepto de fine-tuning vertical: sirve como referencia reproducible para equipos que quieran entrenar adaptadores LoRA especializados en un dominio concreto, dado que el pipeline, los datos y las puertas de evaluacion son publicos.
- Servicio de bajo coste en el edge: por su tamano reducido y su despliegue cuantizado en GGUF, puede ejecutarse en hardware modesto para responder consultas de un dominio acotado.
- Filtro de primera linea en soporte tecnico: clasifica y responde consultas claramente dentro del dominio FastAPI, derivando al equipo humano las que quedan fuera o requieren verificacion.

## Benchmarks y rendimiento

Resultados de la puerta de evaluacion del autor sobre 108 preguntas reservadas de FastAPI, con decodificacion greedy, comparando el adaptador con el modelo base:

| Metrica | Este release | Modelo base |
|---|---|---|
| Puntuacion compuesta | 0,672 | 0,558 |
| Recall de palabras clave | 0,711 | 0,622 |
| Validez del codigo | 0,856 | 0,721 |
| ROUGE-L | 0,455 | 0,345 |

Las metricas son automaticas y lexicas: premian nombrar las APIs correctas y que el codigo parsee, no la correccion semantica. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precision completa ocupa aproximadamente 2-3 GB; en cuantizacion de 4 bits puede caber en torno a 1 GB, aunque no se detallan variantes concretas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base de 1.1B; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers con peft para cargar el adaptador, llama.cpp para el GGUF cuantizado, y el pipeline de servicio propio del autor con endpoint compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastAPI Assistant (este) | ~1.1B (base) + LoRA | 2.048 | FastAPI | Apache 2.0 | Hugging Face, demo y repo |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 (segun modelo base) | Codigo general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos de codigo | Variable | Variable | Codigo general | Variable | Hugging Face |

El adaptador mejora al modelo base en las metricas lexicas del autor (compuesta 0,672 frente a 0,558) a costa de restringir el dominio a FastAPI y reducir el contexto efectivo a 2.048 tokens. No se dispone de comparaciones con otros adaptadores especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Con aproximadamente 1.1B parametros, el modelo se equivoca a menudo, incluso en codigo que parsee: inventa parametros y APIs y los afirma con seguridad. Las respuestas deben verificarse contra la documentacion oficial de FastAPI.
- El codigo generado no es de confianza: debe revisarse y ejecutarse solo en un entorno aislado (sandbox).
- Dominio limitado a FastAPI e idioma limitado al ingles, con ventana de contexto de 2.048 tokens.
- El modelo no emite siempre el token de fin de secuencia y puede continuar con un turno inventado; es necesario detener la generacion en los marcadores de rol del template.
- Las metricas de evaluacion son automaticas y lexicas, por lo que no garantizan correccion semantica.
- Riesgo de alucinacion en nombres de funciones, parametros y comportamientos del framework.
- No se documentan sesgos especificos ni evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base de Qwen se mantiene la atribucion y el aviso NOTICE correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/syed-waleed-ahmed/fastapi-assistant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demo en vivo: https://fastapi-assistant-edge.fastapi-assistant-edge.workers.dev
- Codigo fuente y pipeline: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model
- Documentacion: https://syed-waleed-ahmed.github.io/Niche-Finetuned-Model/
- Model card completa: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/blob/main/MODEL_CARD.md
- Datos de entrenamiento: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/tree/main/data
- Documentacion de FastAPI: https://fastapi.tiangolo.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
