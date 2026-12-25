# robinsonbonilha/ilha-ia-gemma4-e2b

## Resumen

`robinsonbonilha/ilha-ia-gemma4-e2b` es un ajuste fino mediante LoRA sobre el modelo base `google/gemma-4-E2B-it`, publicado por el usuario robinsonbonilha en Hugging Face bajo licencia Apache 2.0. El objetivo es especializar el modelo en la generacion de intervenciones breves en portugues de los habitantes de una isla ambientada en 1820, destinadas a un videojuego que ejecuta la inferencia de forma local en un telefono movil.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M, y el repositorio ocupa aproximadamente 3,4 GB, lo que lo hace viable en dispositivos con recursos limitados. Segun los metadatos del Hub, el checkpoint contiene 4.647.450.147 parametros, aunque el modelo base pertenece a la familia Gemma 4 E2B, lo que sugiere que el dato de parametros corresponde a los pesos almacenados y no necesariamente a los parametros activos.

Su relevancia radica en el caso de uso: un ajuste muy acotado (roleplay historico en portugues) pensado para integrarse en un bucle de juego con un verificador externo que comprueba cada linea generada. No es un modelo generalista, sino un componente de una arquitectura de producto concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, familia E2B) |
| Parametros totales | 4.647.450.147 (metadatos del Hub); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre `google/gemma-4-E2B-it`. La model card no detalla la arquitectura del modelo base (transformer denso, MoE u otra variante), ni el numero de tokens de entrenamiento, ni el rango y alpha del adaptador LoRA, ni si se aplicaron etapas de RLHF, DPO o similar. Tampoco se especifica el procedimiento de fusion del adaptador ni la herramienta de conversion a GGUF.

El dato de entrenamiento mas relevante es la composicion del dataset: los ejemplos consisten en conversaciones ficticias generadas por otro modelo abierto, Gemma 4 26B, y no en material escrito por humanos. El autor advierte explicitamente de que los personajes pueden inventar detalles, y que en el juego un verificador comprueba cada linea emitida. Esta combinacion (datos sinteticos de un modelo mayor, destilados hacia uno menor y especializado) es la innovacion practica del ajuste: reduce el coste de inferencia manteniendo un estilo de habla concreto.

## Capacidades

- Generacion de texto conversacional en portugues, orientada a intervenciones cortas de personajes.
- Roleplay con estilo y registro propios de una ambientacion historica (isla, ano 1820).
- Dialogo multi-turno dentro del bucle de conversacion del juego.
- Inferencia local en dispositivo movil gracias al formato GGUF Q4_K_M.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).
- Multilingue: el modelo declara unicamente portugues; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Dialogo de PNJ en videojuegos moviles: el modelo genera lineas breves de los habitantes de la isla en portugues, con la cuantizacion Q4_K_M pensada para ejecucion en el propio telefono.
- Prototipado rapido de narrativa interactiva: al estar especializado en un unico registro, permite iterar sobre guiones y personajes sin coste de API.
- Verificacion asistida en pipelines de contenido: el autor menciona un verificador que valida cada fala antes de mostrarla, un patron aplicable a sistemas donde se filtra la salida del modelo.
- Educacion y simulacion historica: recreacion de conversaciones con personajes de 1820 para talleres o museos interactivos en portugues.
- Generacion de variantes de dialogo en produccion de contenido: lineas de personajes para guiones o doblaje en portugues con un coste de inferencia minimo.
- Investigacion sobre destilacion sintetica: caso practico de como un modelo de 26B puede generar datos para ajustar un modelo de 2B efectivos en una tarea cerrada.
- Despliegue offline en kioscos o dispositivos sin conectividad: el formato GGUF y la licencia Apache 2.0 facilitan la distribucion en ferias o instalaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa aproximadamente 3,4 GB, por lo que se requiere del orden de 3,5-4 GB de memoria para cargar los pesos, mas el margen del contexto.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090).
- Cabe en dispositivos moviles: es el objetivo declarado del autor; no se especifican modelos de telefono ni requisitos de RAM.
- GPU de datacenter (A100, H100, L40S): sobredimensionadas para este checkpoint, aunque validas para servir en lotes.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; tambien servidores Hugging Face con endpoints compatibles, segun los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robinsonbonilha/ilha-ia-gemma4-e2b | 4.647.450.147 (metadatos Hub) | no disponible | no disponible | Apache 2.0 | GGUF Q4_K_M en el Hub |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | Apache 2.0 | pesos base en el Hub |
| Gemma 4 26B (generador de datos) | no disponible | no disponible | no disponible | no disponible | citado por el autor como origen de los datos sinteticos |
| Alternativas de roleplay en portugues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados de benchmarks ni de contexto que permitan una comparacion cuantitativa; la comparacion se limita a licencia, formato y procedencia.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos generados por otro modelo abierto: el autor asume que los personajes pueden inventar detalles, por lo que no es fiable sin un verificador de salida.
- Riesgo de alucinacion elevado en el papel de personaje: el propio autor recomienda validar cada linea antes de mostrarla.
- Cobertura linguistica limitada al portugues; no hay evidencia de rendimiento en castellano u otros idiomas.
- Sin datos publicados de contexto, arquitectura interna ni evaluaciones; el uso en produccion requiere pruebas propias.
- El modelo esta ajustado para un unico registro y ambientacion; no es adecuado como asistente general.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue debe cumplir tambien las condiciones del modelo base `google/gemma-4-E2B-it`, que no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Etiqueta `endpoints_compatible` en el Hub: no se detalla la configuracion de prompt recomendada ni la plantilla de chat.

## Enlaces

- [robinsonbonilha/ilha-ia-gemma4-e2b en Hugging Face](https://huggingface.co/robinsonbonilha/ilha-ia-gemma4-e2b)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
