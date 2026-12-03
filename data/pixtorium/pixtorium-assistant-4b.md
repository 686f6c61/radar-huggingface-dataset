# pixtorium/pixtorium-assistant-4b

## Resumen

Pixtorium Assistant 4B es un modelo multimodal de tipo image-text-to-text desarrollado por pixtorium como asistente integrado y local para Pixtorium, un editor de imágenes nativo de IA. Se trata de un ajuste fino (LoRA, fusionado) del modelo base Qwen/Qwen3.5-4B, entrenado sobre aproximadamente 15.000 diálogos de edición en nueve idiomas y cuantizado a Q4_K_M para su uso con llama.cpp. Su función es interpretar instrucciones en lenguaje natural sobre una fotografía ("¿está demasiado oscura?", "corrige lo que esté mal", "haz el vestido rojo") y traducirlas en llamadas a las herramientas del editor, ejecutándose íntegramente en local sin cuenta ni nube.

El modelo no analiza la imagen por sí mismo: el editor mide la fotografía y le comunica al modelo los hallazgos en cada petición (por ejemplo, subexposición o dominante de color), de modo que la tarea del modelo es decidir la acción adecuada, invocar la herramienta correspondiente y explicar en palabras el resultado real de la edición. Esta arquitectura de colaboración editor-modelo es la innovación central del sistema.

Con 4.205.751.296 parámetros totales, licencia Apache 2.0 y un tamaño de repositorio de 3,1 GB, el modelo está pensado para ejecutarse en una GPU de 8 GB, en Apple Silicon o incluso solo con CPU. Es relevante ahora porque demuestra que un modelo pequeño ajustado y acoplado a herramientas específicas puede igualar a modelos frontera en tareas acotadas: en su conjunto de evaluación alcanza un 90,7 % de tareas superadas, frente al 90,6 % de DeepSeek en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), ajuste fino LoRA fusionado sobre Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de llama-server con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, es, ru, fr, de, it, ar, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal que combina un codificador de imagen con un modelo de lenguaje. El ajuste se realizó mediante LoRA sobre aproximadamente 15.000 diálogos de edición en nueve idiomas, y los pesos resultantes se fusionaron en el modelo base. El codificador de imagen (`mmproj-pixtorium-assistant-4b.gguf`, 0,37 GB) es el del modelo base, sin modificar; solo se ajustó la parte lingüística encargada de razonar sobre las mediciones del editor y de emitir llamadas a herramientas.

La innovación técnica clave no reside en la arquitectura sino en el protocolo de interacción: el editor mide la imagen y le inyecta al modelo un informe estructurado de hallazgos (por ejemplo, "encontrado: demasiado oscuro (subexpuesta): light {"exposure":0.9}. No encontrado: dominante de color, sobreexpuesta, grano"). El modelo debe entonces responder en palabras sin tocar la imagen, invocar la herramienta nombrada por el editor, ejecutar el cambio solicitado o corregirse ante un "más", "menos" o "eso no". Tras cada cambio, el editor vuelve a medir y reporta qué se arregló o se rompió, de modo que el modelo informa del resultado real. No se dispone de datos sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Edición de imágenes guiada por lenguaje natural: interpreta instrucciones como "corrige lo que esté mal" o "haz el vestido rojo" y las traduce en llamadas a las herramientas del editor.
- Respuesta a preguntas sobre la imagen sin modificarla (modo consejo): puede describir problemas detectados y sugerir cambios sin aplicarlos.
- Tool calling y function calling: emite llamadas estructuradas a las herramientas de Pixtorium.
- Corrección iterativa: entiende matices como "un poco más", "menos" o "eso no es lo que quería" y ajusta la acción.
- Informe honesto del resultado: tras la edición, comunica qué se arregló y qué no, basándose en la nueva medición del editor.
- Multilingüe: nueve idiomas (inglés, español, ruso, francés, alemán, italiano, árabe, chino y japonés).
- Ejecución en dispositivo: funciona en local con llama.cpp, sin nube ni cuenta.
- Modo conversacional con etiquetas think desactivables mediante `enable_thinking: false`.

## Casos de uso

- Edición fotográfica asistida en local: un usuario pregunta "¿está demasiado oscura esta foto?" y el modelo responde en palabras; si pide "corrígela", invoca la herramienta de exposición adecuada. Es adecuado porque el editor aporta las mediciones y el modelo solo decide la acción.
- Corrección automática de problemas comunes: el editor detecta subexposición, dominante de color o grano, y el modelo aplica la herramienta correspondiente con los parámetros indicados, informando después de lo que se arregló.
- Ajustes iterativos conversacionales: tras un primer cambio, el usuario pide "un poco más" o "menos" y el modelo recalibra la acción gracias a su entrenamiento específico en diálogos de edición.
- Asistente integrado en aplicaciones de escritorio: al ejecutarse en CPU o en una GPU de 8 GB, puede embeberse en un editor sin depender de servicios en la nube ni de conexión a internet.
- Soporte multilingüe en herramientas de edición: un usuario hispanohablante, arabohablante o japonés puede interactuar en su idioma sin cambiar de modelo.
- Automatización de flujos de retoque por lotes: integrado en un pipeline que mida cada imagen y consulte al modelo qué herramienta aplicar, puede estandarizar correcciones de exposición o color en colecciones grandes.
- Educación y demostración de agentes con herramientas: sirve como ejemplo de acoplamiento editor-modelo donde el modelo razona sobre informes estructurados y emite llamadas a funciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 327 tareas de edición reservadas (imágenes y formulaciones no vistas en el ajuste), cada una ejecutada tres veces en nueve idiomas:

| Modelo | Tareas superadas | Ediciones | Preguntas de ayuda | Consejo (responder sin cambiar) |
|---|---|---|---|---|
| Pixtorium Assistant 4B (en dispositivo) | 90,7 % | 87,5 % | 92,0 % | 100 % |
| DeepSeek (frontera, nube, razonamiento activado) | 90,6 % | 87,5 % | 95,8 % | 93,2 % |
| Qwen3.5-4B sin ajustar, mismo prompt | 67,6 % | no disponible | no disponible | no disponible |

Nota de la model card: la comparación con Qwen3.5-4B sin ajustar se realizó sobre las 186 tareas que comparten ambas ejecuciones, donde el modelo ajustado obtiene un 87,5 %. En fotografías realistas con problemas introducidos artificialmente: preguntas respondidas correctamente en el 87 % de los casos, imagen sin modificar en todas las preguntas y problemas corregidos en el 77 %.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 2,7 GB y el codificador de imagen 0,37 GB; con overhead de contexto (16.384 tokens) cabe holgadamente en 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más; funciona también en Apple Silicon y solo con CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y en Apple Silicon.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`; también a través de la propia aplicación Pixtorium, que descarga el modelo en el primer uso.
- Latencia y throughput: la model card menciona una ejecución real en CPU con cuatro hilos, pero no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixtorium Assistant 4B | 4,2 B | 16.384 tokens | Asistente de edición de imágenes acoplado a herramientas | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4 B | no disponible | Modelo multimodal generalista | no disponible | Hugging Face |
| DeepSeek (frontera, nube) | no disponible | no disponible | Modelo de razonamiento en la nube | no disponible | API en la nube |

La comparación con DeepSeek es la única ofrecida por el autor y se limita a las tareas de edición evaluadas; no cubre capacidades generales. Frente a su modelo base, el ajuste mejora de forma notable en la tarea específica (67,6 % a 87,5 % en el subconjunto compartido), pero fuera de Pixtorium el modelo se comporta como un modelo pequeño ordinario.

## Limitaciones y advertencias

- Inclinación de horizontes: el editor aún no dispone de comprobación de rectitud, por lo que el modelo adivina y a menudo se equivoca con horizontes torcidos.
- Dependencia del entorno: está ajustado para las herramientas y el prompt de Pixtorium; fuera de ese contexto es un modelo pequeño convencional.
- Problemas de prueba artificiales: los fallos evaluados son introducidos (fotos oscurecidas, tintadas o con ruido); las fotografías naturales están pendientes de evaluar.
- Riesgo de alucinación: al no analizar la imagen por sí mismo, depende de las mediciones del editor; si estas faltan o son incompletas, sus respuestas pueden ser inexactas.
- Licencia: Apache 2.0 permite uso comercial, pero Pixtorium como producto es propietario y separado, de Igor Plotnikov; el uso del modelo fuera de la aplicación requiere aportar las herramientas y el prompt del sistema.
- Idiomas: aunque soporta nueve idiomas, el rendimiento puede variar entre ellos; no se publican métricas desglosadas por idioma.
- Advertencia de producción: la ventana de contexto de 16.384 tokens y el modo de pensamiento desactivado son la configuración recomendada; cambiarla puede alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pixtorium/pixtorium-assistant-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicación Pixtorium: https://pixtorium.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Autor: https://igorplotnikov.com
