# niyel/warden-lfm3-17b-lora-v3

## Resumen

Warden LFM3-1.7B LoRA (v3) es un adaptador LoRA desarrollado por el usuario niyel sobre el modelo base LiquidAI/LFM3-1.7B. Su proposito es convertir peticiones habladas o escritas en una unica llamada de herramienta estructurada en formato JSON para Warden, un asistente de voz local que opera el ordenador del usuario. Forma parte de un diseno de dos modelos, donde este adaptador actua como el modelo de accion capaz para tareas que el modelo pequeno de 350M no deberia decidir por si solo.

El adaptador cubre un catalogo de 57 herramientas agrupadas en diez categorias (aplicaciones y ventanas, ajustes del sistema, archivos, web, control de pantalla y ordenador, mensajeria, productividad, memoria, codigo y seguridad). La version v3 unifica Windows, macOS y Linux en un solo modelo y anade la lectura de una descripcion de la maquina (sistema operativo, nombre de usuario y aplicaciones abiertas) desde el prompt del sistema. El modelo base sobre el que se aplica tiene 1.700 millones de parametros y la licencia resultante es lfm1.0.

La relevancia de este adaptador radica en su enfoque de function calling compacto y cacheable: el catalogo de herramientas se aprende en los pesos, de modo que el prompt se mantiene corto y puede cachearse en servidor. Esta pensado para ejecucion local en portatiles con capacidad suficiente, lo que lo hace util para asistentes de voz que requieren privacidad y baja latencia sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre LiquidAI/LFM3-1.7B (transformer) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA con rango 32 y alpha 64 sobre el modelo base LiquidAI/LFM3-1.7B, durante 2 epocas (2.626 pasos), con tasa de aprendizaje 2e-4, batch efectivo de 16 (4 x 4 de acumulacion), checkpointing de gradientes y calculo de la perdida unicamente sobre los tokens de respuesta. El entrenamiento completo supuso aproximadamente 2,6 horas en una GPU Kaggle T4, realizado en paralelo con el modelo de 350M en una segunda T4.

Los datos de entrenamiento constan de 21.076 ejemplos: 17.076 escritos especificamente para el proyecto (comandos simples, ejemplos multi-paso estilo JARVIS, ejemplos de seguimiento, ejemplos dirigidos y de plan, y novedades de la v3 con 1.352 ejemplos dependientes de estado para Windows, 1.153 para Mac y 907 para Linux), cada uno conservado solo si un segundo modelo independiente, respondiendo a ciegas y viendo la misma descripcion de maquina, eligio la misma herramienta u orden de herramientas. A estos se suman 4.000 ejemplos abiertos convertidos de xLAM function-calling 60K (CC-BY-4.0), NVIDIA When2Call (CC-BY-4.0), NousResearch Hermes function-calling v1 (Apache-2.0) y Glaive function-calling v2 (Apache-2.0). Cada ejemplo se valido contra un esquema JSON de su herramienta, eliminando duplicados y valores no mencionados en la peticion. El modo de razonamiento (thinking) esta desactivado en la plantilla de chat.

## Capacidades

- Generacion de llamadas de herramienta estructuradas en JSON: devuelve un unico objeto `{"tool": ..., "args": {...}}` o un plan ordenado `{"steps": [...]}` para entre dos y cuatro acciones en una misma peticion.
- Soporte de function calling y tool use sobre un catalogo de 57 herramientas en diez grupos.
- Razonamiento multi-paso para planes de acciones encadenadas.
- Lectura de contexto de maquina: interpreta sistema operativo, nombre de usuario y aplicaciones abiertas para resolver rutas y seleccionar aplicaciones.
- Manejo de conversaciones multi-turno: acepta hasta tres turnos anteriores como contexto.
- Herramientas especiales de control: `ask_user`, `cancel` y `reply` para gestionar aclaraciones, cancelaciones y respuestas directas.
- Capacidad multilingue limitada al ingles.
- Integracion en asistente de voz local para Windows, macOS y Linux.

## Casos de uso

- Asistente de voz local para control del ordenador: el modelo traduce una peticion hablada como "pon una alarma en diez minutos" en una llamada `set_timer` con el argumento correcto, adecuado por su baja huella y su capacidad de ejecucion en portatiles.
- Automatizacion de tareas de escritorio: convierte ordenes como "abre Spotify y baja el brillo" en un plan de dos pasos ordenado, util para usuarios que quieren operar el sistema sin tocar el raton.
- Gestion de archivos guiada por voz: resuelve rutas segun el sistema operativo y el usuario ("muestrame la carpeta de descargas" se traduce en `C:\Users\ada\Downloads` o `/Users/ada/Downloads`), apropiado por su lectura de la descripcion de maquina.
- Control de aplicaciones abiertas: identifica la aplicacion correcta a partir de la lista de apps abiertas para ordenes como "cierra la aplicacion de musica", gracias a los ejemplos dependientes de estado de la v3.
- Asistencia de productividad y mensajeria: genera llamadas a herramientas de productividad y mensajeria dentro del catalogo, adecuado para flujos de trabajo que requieren encadenar acciones en una sola peticion.
- Integracion en pipelines de agentes locales: al devolver JSON estricto validado contra esquema, puede conectarse a ejecutores de herramientas en el propio dispositivo sin necesidad de infraestructura en la nube.
- Prototipado de asistentes de voz privados: su naturaleza local-first y su licencia permiten desplegar el asistente sin enviar datos del usuario a servidores externos, apropiado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los resultados se miden sobre conjuntos de prueba escritos por una familia de modelos distinta (Qwen 3.8 27B) con personas no usadas en entrenamiento, conservados solo cuando un segundo modelo (gpt-oss-120b) coincidio de forma independiente en la herramienta u orden de herramientas. "Herramienta correcta" indica que la herramienta elegida (u orden de herramientas para un plan) es correcta; "exacto" compara todos los argumentos de forma estricta.

| Conjunto de prueba | Peticiones | v3 herramienta correcta / exacto | v3 sin descripcion de maquina | v2 en las mismas peticiones |
|---|---|---|---|---|
| Windows principal | 1.132 | 90,4% / 65,0% | no disponible | 92,4% / 65,9% (version anterior de 1.135 peticiones) |
| Windows, respuesta depende de apps abiertas o usuario | 265 | 84,9% / 67,5% | 75,8% / 50,9% | 52,1% / 23,8% |
| Mac | 249 | 91,6% / 73,9% | 91,2% / 59,8% | 89,6% / 56,6% |
| Linux | 250 | 91,2% / 74,0% | 91,2% / 62,0% | 88,4% / 52,8% |
| Escrito a mano, independiente de los modelos maestros | 132 | 93,2% / 66,7% | no disponible | 89,4% / 63,6% |

Desglose del conjunto Windows principal por tipo: comandos simples (890) 91,2% / 66,1%, seguimientos (133) 88,7% / 69,9%, planes (109) 85,3% / 50,5%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 1.700 millones de parametros y el repositorio ocupa 3,4 GB, por lo que en precision completa requeriria aproximadamente 3,4 GB de VRAM y menos con cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo en una Kaggle T4.
- Cabe en GPU de consumo: probable por el tamano del modelo base, aunque no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT sobre safetensors, requeriria cargarse junto al modelo base LiquidAI/LFM3-1.7B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden LFM3-1.7B LoRA v3 | 1,7B (base) | no disponible | Function calling para asistente de voz local | lfm1.0 | Hugging Face (PEFT) |
| Warden LFM2.5-350M SFT v3 | 350M | no disponible | Modelo pequeno del mismo diseno de dos modelos | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Modelo base de proposito general | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion de rendimiento directa.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas.
- Los resultados de Mac y Linux miden unicamente las respuestas del modelo: los ejecutores de herramientas de Warden para Mac y Linux aun no existen, por lo que no se demuestra que esas acciones se ejecuten.
- En las peticiones antiguas de Windows, la v3 es aproximadamente dos puntos inferior en herramienta correcta respecto a la v2 y esta a la par en exacto; el autor lo atribuye al borde del ruido (aproximadamente mas o menos 2 puntos en este tamano).
- Eliminar la descripcion de maquina reduce la precision en respuestas exactas (8 puntos segun el texto de la model card, que aparece truncado).
- Riesgo de alucinacion en la seleccion de herramientas o argumentos, mitigado en parte por la validacion contra esquema JSON durante el entrenamiento, pero no eliminado.
- La licencia lfm1.0 puede imponer restricciones para uso comercial; debe revisarse el enlace de licencia del modelo base.
- El adaptador depende del modelo base LiquidAI/LFM3-1.7B y no funciona de forma autonoma.
- El modo de razonamiento (thinking) esta desactivado en la plantilla de chat, lo que limita el razonamiento explicito.
- El repositorio registra cero descargas y cero likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/niyel/warden-lfm3-17b-lora-v3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Modelo de 350M del mismo proyecto: https://huggingface.co/niyel/warden-lfm25-350m-sft-v3
- Dataset xLAM function-calling 60K: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset NousResearch Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
