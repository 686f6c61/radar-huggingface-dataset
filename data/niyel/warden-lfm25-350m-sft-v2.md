# niyel/warden-lfm25-350m-sft-v2

## Resumen

Warden LFM2.5-350M (v2) es un ajuste fino completo del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario niyel. Su proposito es convertir una peticion hablada o escrita en una unica llamada a herramienta estructurada en formato JSON para Warden, un asistente de voz local que opera un portatil con Windows. Forma parte de un diseno de dos modelos: esta variante pequena resuelve comandos sencillos en menos de un segundo y un modelo mayor se encarga de lo que no puede abordar.

El modelo tiene 354.483.968 parametros reales segun los pesos en safetensors y se distribuye bajo licencia lfm1.0. Esta especializado en function calling y tool use, con un catalogo de 57 herramientas en diez grupos (aplicaciones y ventanas, ajustes del sistema, archivos, web, control de pantalla y equipo, mensajeria, productividad, memoria, codigo y seguridad). El entrenamiento fue un ajuste fino completo de todos los pesos, no un LoRA.

La version v2 ha sido superada por v3, que ademas soporta Mac y Linux y lee la descripcion de la maquina; v2 es exclusivamente para Windows. El autor indica que las cifras publicadas son una primera medicion y no una garantia, y que la latencia en portatil aun no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de entrenamiento se limitaron a 1.024 tokens) |
| Tipos de cuantizacion | se esta produciendo una build GGUF de 4 bits; no disponible en el momento de la ficha |
| Idiomas soportados | ingles (en la practica); algunas peticiones en portugues se manejaron mal |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM2.5-350M, un transformer de 354 millones de parametros. El ajuste fue completo sobre todos los pesos, con pesos maestros en fp32 y autocast en fp16, durante 2 epocas (2.197 pasos), tasa de aprendizaje 5e-5 con decaimiento coseno, tamano de lote efectivo 16 y checkpointing de activaciones. La perdida se calculo solo sobre los tokens de respuesta. El entrenamiento completo tardo unos 36 minutos en una Kaggle T4.

El conjunto de datos consta de 17.694 ejemplos, de los que se usaron 17.580 (114 superaban los 1.024 tokens). De ellos, 13.695 se escribieron para el proyecto: 7.420 comandos simples (entre 120 y 500 por herramienta, generados por gpt-oss-120b con dieciseis personas de usuario), 2.761 ejemplos estilo JARVIS (planes multi-paso, seguimientos dependientes de turnos anteriores, rutinas guardadas y eventos del sistema), 2.518 ejemplos dirigidos (seguimientos dependientes del historial, pares emparejados de preguntar-o-actuar, pares de herramientas parecidas, restricciones explicitas y planes ordenados) y 996 planes adicionales. Cada ejemplo se conservo solo si un segundo modelo independiente, respondiendo a ciegas, eligio la misma herramienta o la misma secuencia ordenada; este contraste descarto unos 1.700 de los 11.870 originales y 480 de los 3.000 ejemplos dirigidos. Los otros 4.000 ejemplos (aproximadamente el 23% de la mezcla) proceden de conjuntos abiertos convertidos: xLAM function-calling 60K (CC-BY-4.0), NVIDIA When2Call (CC-BY-4.0), NousResearch Hermes function-calling v1 (Apache-2.0) y Glaive function-calling v2 (Apache-2.0). Cada ejemplo se valido contra un esquema JSON de su herramienta y se eliminaron duplicados y valores no mencionados en la peticion.

Una innovacion destacable es que el catalogo de herramientas esta aprendido en los pesos, de modo que el system prompt se mantiene corto y se puede cachear. Ademas, cerca de una cuarta parte de la mezcla de entrenamiento mostraba una lista de herramientas dentro del prompt, lo que permite al modelo leer herramientas con las que no fue entrenado, aunque con menor fiabilidad.

## Capacidades

- Generacion de una unica llamada a herramienta en JSON puro: `{"tool": ..., "args": {...}}`.
- Generacion de planes ordenados de dos a cuatro acciones: `{"steps": [...]}`.
- Function calling y tool use sobre un catalogo de 57 herramientas en diez grupos.
- Manejo de seguimientos dependientes de hasta tres turnos anteriores de conversacion.
- Lectura de herramientas no vistas en entrenamiento cuando se incluyen en el prompt (fiabilidad reducida).
- Herramientas especiales de control conversacional: `ask_user`, `cancel` y `reply`.
- Capacidad multilingue limitada: solo ingles en la practica.
- No dispone de modo de vision, audio ni thinking (el autor indica que el thinking se desactiva en la plantilla de chat).

## Casos de uso

- Asistente de voz local en Windows: el modelo traduce una orden hablada en una llamada estructurada (por ejemplo, `set_timer` con 600 segundos) y permite que el runtime la ejecute tras validarla contra el esquema de la herramienta.
- Automatizacion de ajustes del sistema: comandos como bajar el brillo o abrir una aplicacion se resuelven con una sola llamada JSON, adecuada para un bucle de baja latencia en portatil.
- Control de aplicaciones y ventanas: el catalogo incluye herramientas de apps y ventanas, de modo que el modelo puede emitir la accion de abrir Spotify o cambiar el foco de una ventana.
- Gestion de archivos y busqueda web: las herramientas de archivos y web permiten al modelo emitir operaciones de lectura o busqueda dentro de un flujo de asistente personal.
- Mensajeria y productividad: con las herramientas de mensajeria y productividad, el modelo puede preparar el envio de un mensaje, aunque el runtime debe pedir confirmacion antes de enviarlo.
- Planes multi-paso en una sola peticion: peticiones que combinan dos a cuatro acciones se resuelven con un plan ordenado, util para rutinas guardadas o eventos del sistema.
- Enrutado de bajo coste en una arquitectura de dos modelos: al resolver los comandos faciles en menos de un segundo, libera al modelo mayor para las peticiones complejas.

## Benchmarks y rendimiento

Conjunto de validacion retenido de 1.135 peticiones escritas por otra familia de modelos (Qwen 3.8 27B) con personas no usadas en entrenamiento. Solo se conservaron las peticiones en las que un segundo modelo eligio independientemente la misma herramienta o secuencia, y se elimino todo lo presente tambien en entrenamiento.

| Tipo | Ejemplos | Herramienta correcta (v1 a v2) | Todo exactamente correcto (v2) |
|---|---|---|---|
| Comandos simples | 893 | 87,6% a 88,2% | 60,4% |
| Seguimientos | 133 | 80,5% a 85,0% | 56,4% |
| Planes | 109 | 72,5% a 77,1% | 47,7% |
| **Global** | **1.135** | **aprox. 85% a 86,8%** | **58,7%** |

La comparacion con el modelo LoRA de 1,7B sobre el mismo conjunto da 92,4% en herramienta correcta y 66,0% en exacto. La mejora global de v1 a v2 (unos 1,5 puntos) es pequena; las mejoras en seguimientos y planes son mayores pero se apoyan en 133 y 109 ejemplos, por lo que estan dentro del ruido. La columna "exactamente correcto" compara todos los argumentos y es estricta; no se compara la redaccion de respuestas ni de preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 354 millones de parametros, en fp16 ocupa aproximadamente 0,7 GB de pesos, y en 4 bits alrededor de 0,2 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: el autor entreno en una Kaggle T4; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, con amplio margen dado su tamano.
- Opciones de despliegue: transformers (libreria declarada); se esta produciendo una build GGUF de 4 bits, lo que habilitaria llama.cpp u Ollama, aunque no se confirma su disponibilidad.
- Latencia y throughput estimados: el autor afirma que responde comandos faciles en bien menos de un segundo, pero indica que la latencia en portatil aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Herramienta correcta | Exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Warden LFM2.5-350M v2 | 354 M | no disponible | 86,8% | 58,7% | lfm1.0 | Hugging Face |
| Warden LFM2.5-350M v3 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (sucesor) |
| Modelo LoRA de 1,7B (mismo conjunto) | 1,7 B | no disponible | 92,4% | 66,0% | no disponible | no disponible |

## Limitaciones y advertencias

- No es una capa de seguridad: alrededor del 13% de las elecciones de herramienta son erroneas. El runtime de Warden debe validar cada llamada contra los esquemas de las herramientas y aplicar niveles de permiso (las acciones de solo lectura se ejecutan automaticamente; las destructivas y cualquier envio de mensaje o correo piden confirmacion primero). Nunca se debe ejecutar la salida del modelo sin comprobar.
- Los planes son el area mas debil: 77,1% de herramienta correcta y 47,7% exacto.
- Errores frecuentes: preguntar cuando deberia actuar, adivinar cuando deberia preguntar, confundir herramientas parecidas (click y type, scan y read, remember y remind) e ignorar restricciones explicitas como "sin calculadora".
- Idioma: solo ingles en la practica; algunas peticiones de prueba en portugues se manejaron mal.
- Sesgo del conjunto de prueba: las etiquetas de test fueron acordadas por dos modelos maestros y las de entrenamiento se limpiaron con una de esas mismas familias, por lo que la puntuacion mide en parte la concordancia con el juicio de esos modelos.
- Restricciones de licencia: licencia lfm1.0 (other); debe revisarse el enlace de licencia del modelo base antes de cualquier uso comercial.
- Version superada: v2 ha sido reemplazada por v3, que ademas soporta Mac y Linux; v2 es exclusivamente para Windows.
- La build GGUF de 4 bits estaba en produccion en el momento de la ficha y la latencia en portatil no se habia medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niyel/warden-lfm25-350m-sft-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Version sucesora v3: https://huggingface.co/niyel/warden-lfm25-350m-sft-v3
- Dataset xLAM function-calling 60K: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset NousResearch Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
