# zachreichert2000/Open-Skydive-Reflex-4B-v3

## Resumen

Open-Skydive-Reflex-4B-v3 es un modelo de vision-lenguaje especializado en "computer use" y control de interfaz grafica, desarrollado por el usuario zachreichert2000 y publicado en Hugging Face bajo licencia Apache-2.0. Se construye como un fine-tuning de Qwen/Qwen3-VL-4B-Instruct, con 4.437.815.808 parametros y un repositorio de 8,9 GB en formato safetensors. Su proposito es actuar como un "reflejo" de baja latencia que observa la pantalla en streaming y decide donde hacer clic y, sobre todo, cuando no hacerlo.

El modelo sigue una arquitectura de dos roles: un planificador de alto nivel ("navegador") decide que hay que hacer y este modelo pequeno actua como "conductor" local que ejecuta la coordinacion ojo-mano a velocidad de video. La model card reporta unos 62 ms por fotograma en modo streaming a 2 FPS y unos 271 ms en modo de precision sobre resolucion 1920x1088. Su relevancia actual radica en que permite agentes de escritorio 100% locales sin costes de nube, con una reduccion declarada del 93% en clics accidentales frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (qwen3_vl), fine-tuning de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card describe una ventana deslizante de KV cache de 4 a 8 turnos recientes, equivalentes a 2-4 segundos a 2 FPS) |
| Tipos de cuantizacion | no disponible de forma explicita; la model card indica que cabe en menos de 5 GB cuantizado, sin detallar formatos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal de tipo vision-lenguaje, y se especializa mediante fine-tuning supervisado sobre datos de interaccion con interfaz grafica. La model card cita cuatro datasets: ServiceNow/VideoCUA, vyokky/GUI-360, Fhrozen/GroundCUA y xlangai/Jedi. Ademas, indica que v2 y v3 se entrenaron con cerca de 19.000 rollouts reales de autorrecuperacion (10.246 de v1 y 8.538 de v2) en los que el modelo observa lo que ocurre en pantalla despues de sus propias acciones. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es el mecanismo de "rolling KV": en modo streaming el modelo mantiene en su cache de atencion una ventana deslizante de 4 a 8 turnos recientes, cada uno compuesto por un fotograma de video y la accion previa del propio modelo, y recorta limpiamente hasta los 4 turnos mas nuevos. Esto le permite detectar si un clic surtio efecto, si la interfaz sigue cargando (y emitir WAIT) o si debe reintentar. La model card senala que las etiquetas explicitas de resultado VERIFIED / NO_CHANGE / BLOCKED estan planificadas para una version v4 y no estan presentes en v3.

## Capacidades

- Generacion de acciones de raton y teclado a partir de capturas de pantalla: clic izquierdo, clic derecho y doble clic, con coordenadas de destino.
- Emision de la accion WAIT para abstenerse de actuar mientras la interfaz carga o anima, y de DONE al finalizar la tarea.
- Modo de video en streaming a 2 FPS con memoria deslizante de 2-4 segundos y autorrecuperacion tras clics fallidos.
- Modo de precision a resolucion 1920x1088 para localizar iconos pequenos, menus y texto en aplicaciones densas.
- Entrada image-text-to-text conversacional; pipeline declarado: image-text-to-text.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de alto nivel; ese rol corresponde al planificador externo.

## Casos de uso

- Automatizacion de escritorio local con DeskDive: el modelo se integra como capa de ejecucion de un agente de escritorio open source, recibiendo instrucciones del planificador y traduciendolas en clics y pulsaciones sobre Windows, macOS o Linux.
- Control de aplicaciones ofimaticas densas: con una precision declarada del 66,5% en la categoria Office de ScreenSpot-Pro, es adecuado para tareas repetitivas en Excel, Word o visores de documentos donde hay que localizar celdas, menus y botones pequenos.
- Asistencia en herramientas de desarrollo: la categoria Dev alcanza el 46,2% en ScreenSpot-Pro, lo que permite automatizar acciones en VS Code o terminales graficas dentro de flujos de trabajo locales.
- Navegacion web supervisada en tiempo real: el modo streaming con WAIT reduce los clics accidentales durante cargas de pagina, util para rellenar formularios o recorrer interfaces que tardan en renderizar.
- Agentes de accesibilidad: un planificador puede dictar objetivos en lenguaje natural y el modelo ejecuta la interaccion fisica con iconos y controles, sirviendo de puente para usuarios con movilidad reducida.
- Prototipado de agentes de computer use sin coste de nube: al caber en una GPU de consumo de 12 GB (o menos de 5 GB cuantizado), permite iterar en local sobre pipelines de video-a-accion sin suscripciones ni latencia de red.
- Automatizacion de tareas en aplicaciones creativas y CAD: aunque con precision mas baja (38,1% en Creative y 28,7% en CAD), puede usarse en tareas acotadas y bien definidas dentro de Blender o Illustrator con supervision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de evaluacion no vistos durante el entrenamiento.

ScreenSpot-Pro (1.581 tareas a 1920x1088):

| Modelo | Precision global | Iconos pequenos (604) | Etiquetas de texto (977) | Windows (927) | macOS (604) | Linux (50) | Velocidad p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-4B base | 39,78% (629) | 16,9% (102) | 53,9% (527) | 35,4% (328) | 47,0% (284) | 34,0% (17) | 284,9 ms |
| Open-Skydive-Reflex-4B v3 | 45,22% (715) | 25,8% (156) | 57,2% (559) | 39,5% (366) | 53,8% (325) | 48,0% (24) | 270,9 ms |

Por categoria de software (v3 frente a base): Office 66,5% vs 61,3%; Scientific 51,6% vs 50,0%; Dev 46,2% vs 38,1%; OS 44,9% vs 34,2%; Creative 38,1% vs 37,2%; CAD 28,7% vs 20,3%.

Tipo de accion (holdout de Windows, 180 tareas):

| Modelo | Precision tipo de accion | Clic derecho | Doble clic | Clic normal | Acierto exacto (@5%) |
|---|---:|---:|---:|---:|---:|
| Reflex-4B v2 | 30,6% | 0,0% | 0,0% | 91,7% | 14,4% |
| Reflex-4B v3 | 67,2% | 63,3% | 51,7% | 86,7% | 34,4% |

Video de escritorio en vivo (10 aplicaciones nunca vistas a 2 FPS, reproduccion autorregresiva cerrada): la model card solo muestra la fila del modelo base (101,2 acciones accidentales por minuto, con la columna de F1 truncada en el texto disponible); los valores completos de v3 no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 8,9 GB en safetensors, por lo que la inferencia en precision completa requiere aproximadamente 9-10 GB de VRAM; la model card indica que cabe en una GPU de consumo de 12 GB y que en version cuantizada ocupa menos de 5 GB.
- GPU recomendadas: cualquier GPU de consumo con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores en precision completa y en tarjetas de 8 GB o menos con cuantizacion.
- Opciones de despliegue: no se detalla en la model card; por el formato safetensors y la arquitectura qwen3_vl, es compatible con servidores de inferencia que soporten modelos vision-lenguaje de Hugging Face, y la cuantizacion permitiria usar llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta explicitamente.
- Latencia y throughput estimados: aproximadamente 62 ms por fotograma en modo streaming a 2 FPS y 270,9 ms de mediana en modo de precision a 1920x1088, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B v3 | 4,44 B | no disponible (ventana deslizante de 4-8 turnos) | ScreenSpot-Pro 45,22%; tipo de accion 67,2% | Apache-2.0 | Hugging Face (22 descargas) |
| Qwen3-VL-4B-Instruct (base) | 4 B | no disponible | ScreenSpot-Pro 39,78%; tipo de accion no disponible | Apache-2.0 | Hugging Face |
| Reflex-4B v2 (version anterior) | no disponible | no disponible | Tipo de accion 30,6%; acierto exacto 14,4% | Apache-2.0 (presumible, misma familia) | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de computer use de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se limita a datos en ingles y a interfaces de escritorio, lo que puede degradar el rendimiento en aplicaciones o idiomas no representados.
- Riesgo de alucinacion: como modelo de accion sobre pantalla, puede emitir clics en coordenadas incorrectas o sobre elementos inexistentes; la model card reporta un 45,22% de precision global en ScreenSpot-Pro, lo que implica que mas de la mitad de las tareas fallan en ese benchmark.
- Limitaciones de contexto e idioma: solo ingles; la memoria de streaming se limita a 4-8 turnos recientes (2-4 segundos a 2 FPS), por lo que no mantiene historial de tareas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las licencias de los datasets de entrenamiento citados (VideoCUA, GUI-360, GroundCUA, Jedi) por si imponen condiciones adicionales.
- Caveats para produccion: la model card advierte de que las etiquetas explicitas de verificacion de resultado no estan en v3 y que la comprobacion posterior al clic es implicita o debe delegarse en una capa externa como DeskDive; ademas, la evaluacion de video en vivo de v3 no aparece completa en la informacion disponible, y el cohorte de evaluacion cambio entre versiones (40 videos para base/v1/v2 frente a 80 para v3), lo que dificulta la comparacion directa.
- El modelo tiene un numero muy bajo de descargas (22) y cero likes, por lo que su madurez y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- DeskDive (agente de escritorio open source citado): https://github.com/lymvista/DeskDive
- Datasets citados: ServiceNow/VideoCUA, vyokky/GUI-360, Fhrozen/GroundCUA, xlangai/Jedi (disponibles en Hugging Face)
