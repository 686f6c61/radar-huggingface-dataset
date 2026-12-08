# niyel/warden-lfm25-350m-sft-v3

## Resumen

Warden LFM2.5-350M (v3) es un ajuste fino completo del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario niyel, que convierte una peticion hablada o escrita en una unica llamada de herramienta estructurada en JSON para Warden, un asistente de voz local-first que opera el ordenador del usuario. El modelo forma parte de un diseno de dos niveles: esta variante pequena resuelve los comandos sencillos en menos de un segundo y un modelo mayor se encarga del resto.

El modelo tiene 354.483.968 parametros y un unico proposito: dado un system prompt fijo mas una linea con la descripcion de la maquina (sistema operativo, usuario y carpetas no estandar), devuelve exactamente un objeto JSON con la herramienta y argumentos, o un plan ordenado de dos a cuatro acciones. El catalogo de 57 herramientas en diez grupos esta aprendido en los pesos, de modo que el prompt se mantiene corto y cacheable.

La version v3 unifica Windows, macOS y Linux en un solo modelo y anade la lectura de la descripcion de la maquina desde el prompt. Es relevante porque demuestra que un modelo de 350M puede manejar function calling de precision en el dominio acotado de un asistente de escritorio, con resultados medidos en cinco conjuntos de prueba independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer de LiquidAI, base LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ha sometido a un ajuste fino completo de todos los pesos (fp32 en pesos maestros, autocast fp16), durante 2 epocas y 2.620 pasos, con learning rate 5e-5 y decaimiento coseno, batch efectivo de 16 y perdida calculada solo sobre los tokens de respuesta. El entrenamiento completo duro aproximadamente 47 minutos en una GPU Kaggle T4. El template de chat desactiva el modo de razonamiento (thinking off).

El conjunto de datos consta de 21.076 ejemplos: 17.076 escritos especificamente para el proyecto y 4.000 convertidos de datasets abiertos (xLAM function-calling 60K, NVIDIA When2Call, Hermes function-calling v1 y Glaive function-calling v2, con sus respectivas atribuciones CC-BY-4.0 y Apache-2.0). Cada ejemplo del proyecto se conservo solo si un segundo modelo independiente, respondiendo a ciegas, eligio la misma herramienta o la misma secuencia ordenada. Los datos propios se generaron con gpt-oss-120b usando dieciseis personas de usuario: 7.420 comandos simples, 2.761 ejemplos estilo JARVIS (planes multi-paso, seguimientos, rutinas guardadas, eventos del sistema), 2.518 ejemplos dirigidos, 996 planes extra, y como novedad en v3: 1.352 ejemplos dependientes de estado en Windows, 1.153 ejemplos de Mac y 907 de Linux con el vocabulario y rutas propios de cada sistema. Todos los ejemplos se validaron contra un esquema JSON por herramienta.

## Capacidades

- Generacion de llamadas de herramienta en JSON estricto: devuelve un unico objeto `{"tool": ..., "args": {...}}` o un plan `{"steps": [...]}` de dos a cuatro acciones.
- Function calling sobre un catalogo de 57 herramientas en diez grupos: apps y ventanas, ajustes del sistema, archivos, web, control de pantalla y ordenador, mensajeria, productividad, memoria, codigo y seguridad.
- Herramientas especiales de control conversacional: `ask_user`, `cancel` y `reply`.
- Razonamiento multi-paso acotado: planes ordenados y seguimientos dentro de una misma peticion.
- Conocimiento del estado de la maquina: usa la linea `os=... user=...` del system prompt y la lista de apps abiertas (`open: ...`) para resolver rutas y seleccionar aplicaciones por descripcion.
- Soporte de hasta tres turnos previos de conversacion como contexto.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistente de voz de escritorio: el modelo traduce ordenes habladas ("pon un temporizador de diez minutos") en llamadas de herramienta ejecutables, con latencia inferior al segundo gracias a sus 350M de parametros.
- Automatizacion de tareas del sistema en Windows: cerrar o cambiar de aplicacion por descripcion usando la lista de apps abiertas del prompt, o abrir carpetas resolviendo rutas como `C:\Users\ada\Downloads`.
- Gestion de archivos y productividad: crear, mover o buscar archivos y organizar notas o recordatorios mediante las herramientas de archivos y productividad del catalogo.
- Control multiplataforma en macOS y Linux: el mismo modelo sirve para las tres plataformas resolviendo rutas y vocabulario propios de cada sistema (`/Users/<user>` y `/home/<user>`), util para productos que despliegan en entornos heterogeneos.
- Enrutador de primer nivel en arquitecturas de dos modelos: al resolver los comandos faciles de forma barata, reduce el coste y la latencia frente a enviar todo al modelo grande.
- Planificacion de rutinas multi-paso: encadenar dos a cuatro acciones en un solo plan, por ejemplo abrir una app y ajustar el brillo, para macros o rutinas guardadas.
- Integracion en pipelines de agentes locales: al ser un modelo pequeno con salida JSON validable por esquema, encaja en sistemas de ejecucion de herramientas con verificacion automatica.

## Benchmarks y rendimiento

Resultados publicados en la model card. "Right tool" indica que la herramienta elegida (u orden de herramientas para un plan) es correcta; "exact" compara todos los argumentos de forma estricta.

| Conjunto de prueba | Peticiones | v3 right tool / exact | v3 sin descripcion de maquina | v2 en las mismas peticiones |
|---|---|---|---|---|
| Windows principal | 1.132 | 86,0% / 59,2% | no disponible | 86,8% / 58,7% (version de 1.135 peticiones) |
| Windows, respuesta depende de apps abiertas o usuario | 265 | 76,2% / 66,8% | 76,6% / 46,8% | 44,9% / 18,9% |
| Mac | 249 | 88,3% / 67,5% | 87,2% / 55,0% | 82,7% / 45,8% |
| Linux | 250 | 88,4% / 66,0% | 86,0% / 52,8% | 85,2% / 51,2% |
| Escrito a mano, independiente de los modelos profesor | 132 | 88,6% / 59,1% | no disponible | 85,6% / 60,6% |

En el conjunto principal de Windows, por tipo, los comandos simples (890) alcanzan un 86,6% de herramienta correcta. Los conjuntos de prueba se generaron con una familia de modelos distinta (Qwen 3.8 27B) y se filtraron por acuerdo independiente de gpt-oss-120b, eliminando cualquier solapamiento con el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 354M parametros, en fp16 ocupa aproximadamente 0,7 GB de pesos y en cuantizaciones de 8 o 4 bits cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizo en una T4, por lo que la inferencia es viable en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre, y previsiblemente en CPU.
- Opciones de despliegue: transformers (libreria declarada); compatible con endpoints. Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput: la model card afirma que responde comandos faciles en menos de un segundo, sin cifras detalladas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden LFM2.5-350M v3 | 354M | no disponible | Function calling de escritorio | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M | 350M (aprox.) | no disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| xLAM function-calling (familia) | no disponible | no disponible | Function calling general | no disponible | Hugging Face (dataset y modelos) |
| Hermes function-calling (familia) | no disponible | no disponible | Function calling general | Apache-2.0 (datos) | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Dominio muy acotado: esta especializado en el catalogo de 57 herramientas de Warden; fuera de ese esquema su utilidad es limitada.
- Los resultados de Mac y Linux miden unicamente las respuestas del modelo; los ejecutores de herramientas de Warden para Mac y Linux no existen todavia, por lo que no se demuestra que esas acciones se ejecuten.
- La precision estricta de argumentos es moderada (59,2% en Windows principal), lo que implica un riesgo apreciable de argumentos incorrectos aunque la herramienta elegida sea la adecuada; conviene validar la salida contra el esquema JSON antes de ejecutar.
- Riesgo de alucinacion en valores de argumentos no mencionados en la peticion, aunque el entrenamiento filtro valores no referenciados.
- Licencia lfm1.0: es necesario revisar sus terminos para uso comercial antes de desplegar en produccion.
- El modelo depende de que el system prompt y la linea de descripcion de la maquina se proporcionen con el formato exacto; sin ella, la precision exacta cae notablemente (por ejemplo, de 66,8% a 46,8% en el conjunto dependiente de estado de Windows).
- Sin datos publicados sobre sesgos, contexto maximo o cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niyel/warden-lfm25-350m-sft-v3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Dataset xLAM function-calling 60K: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset NousResearch Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
