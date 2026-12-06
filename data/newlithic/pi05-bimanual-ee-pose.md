# Newlithic/pi05-bimanual-ee-pose

## Resumen

pi05-bimanual-ee-pose es un modelo de vision-lenguaje-accion (VLA) desarrollado por Newlithic, obtenido mediante ajuste fino del modelo base lerobot/pi05_base de Hugging Face. Esta especializado en control bimanual de robots manipuladores a partir de posiciones de efector final (end-effector pose), es decir, el modelo recibe observaciones visuales e instrucciones en lenguaje natural y genera comandos de accion expresados como poses cartesianas de ambas manos roboticas. Emplea la libreria LeRobot como marco de entrenamiento e inferencia y la arquitectura pi05, un transformer que combina un codificador visual, un modelo de lenguaje preentrenado y una cabeza de acciones de flujo (flow matching) para la generacion de trayectorias.

El modelo resuelve el problema de la imitacion bimanual aprendida a partir de demostraciones: en lugar de programar cinematicas complejas, el operador demuestra tareas y el modelo aprende a reproducirlas condicionado por instrucciones textuales. Con 3.616.757.520 parametros (aproximadamente 3,6 mil millones) y un repositorio de 7,5 GB, se situa en el rango de VLA de tamano medio, lo que permite inferencia en GPU de gama alta consumer con cuantizacion o en GPU de datacenter sin ella.

Su relevancia actual radica en la creciente demanda de politicas de robot learning reutilizables y ajustables: al partir de pi05_base, hereda el conocimiento visual y linguistico del modelo fundacional y solo requiere un dataset especifico de la tarea para especializarse. La licencia Gemma y el acceso restringido (gated) en Hugging Face condicionan su uso comercial y su distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi05 (transformer con codificador visual, LLM y cabeza de acciones por flow matching) |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede aplicar cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (el modelo base pi05 esta entrenado principalmente en ingles) |
| Licencia | Gemma (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Libreria / framework | LeRobot |
| Modelo base | lerobot/pi05_base |
| Pipeline | robotics |
| Tamano del repositorio | 7,5 GB |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05, una politica VLA que fusiona un backbone de vision-lenguaje con un decodificador de acciones. La entrada combina imagenes de camaras (tipicamente vistas de muneca y vista global) con una instruccion textual; el backbone procesa ambas modalidades y la cabeza de acciones genera secuencias de poses de efector final para ambos brazos mediante flow matching, una tecnica de modelado generativo que aprende un campo de velocidad continuo entre ruido y trayectoria real. Esta formulacion permite producir acciones continuas multimodales sin discretizacion, algo critico en control bimanual donde las trayectorias validas son multiples.

El entrenamiento es de imitacion supervisada sobre un dataset propio de Newlithic de demostraciones bimanuales con etiquetas de pose de efector final, partiendo de los pesos de lerobot/pi05_base. No se dispone de informacion publica sobre el numero de episodios, horas de demostracion, composicion del dataset, ni sobre si se aplicaron etapas de RLHF o DPO (no habituales en VLA de imitacion). Tampoco se documentan innovaciones adicionales mas alla del propio esquema pi05 y el uso de poses de efector final como espacio de accion, que simplifica la cinematica inversa al delegar el control articular en el controlador del robot.

## Capacidades

- Generacion de acciones bimanuales en espacio de pose de efector final (posicion y orientacion de ambas manos).
- Percepcion visual multi-camara integrada en la politica (observaciones de imagenes como entrada).
- Condicionamiento por instrucciones en lenguaje natural para especificar la tarea.
- Aprendizaje por imitacion: reproduce tareas demostradas con generalizacion limitada a variaciones vistas en el dataset.
- Ejecucion de politicas en bucle cerrado a partir de observaciones en tiempo real.
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito; es un modelo de accion, no un asistente conversacional.
- Capacidades multilingues: no disponibles; el condicionamiento linguistico depende del modelo base.

## Casos de uso

- Manipulacion bimanual de laboratorio: el modelo permite que un robot de dos brazos ejecute tareas demostradas como plegar ropa o ensamblar piezas, usando las poses de efector final como interfaz de control directamente interpretable por el controlador.
- Investigacion en robot learning: sirve como punto de partida ajustable para comparar algoritmos de imitacion bimanual sobre una base VLA comun (pi05_base), reduciendo el coste de entrenar desde cero.
- Automatizacion de tareas de pick-and-place con dos brazos: con instrucciones textuales y camaras de muneca, el modelo genera trayectorias coordinadas para recoger objetos grandes o transferirlos entre manos.
- Prototipado rapido de aplicaciones roboticas: al integrarse en LeRobot, un equipo puede desplegar la politica en un entorno simulado o real y evaluar el exito de la tarea antes de invertir en datos propios.
- Benchmark interno de politicas VLA: sirve como referencia de rendimiento para medir la mejora de nuevos datasets o variantes arquitectonicas en tareas bimanuales.
- Formacion y demostracion en entornos educativos: permite ilustrar el ciclo completo demostracion-entrenamiento-despliegue en cursos de robotica con hardware de dos brazos.
- Control de robots colaborativos en entornos controlados: la salida en pose de efector final se traduce facilmente a comandos de alto nivel en controladores industriales, aunque requiere validacion de seguridad previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 7,2 GB solo para pesos, mas memoria para activaciones y buffers de imagenes; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: alrededor de 3,6 GB de pesos; a 4 bits, alrededor de 1,8 GB, con perdida de precision en las acciones no cuantificada.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o L40S para inferencia en fp16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) y potencialmente en RTX 4080 (16 GB) con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva y posible degradacion.
- Opciones de despliegue: LeRobot como framework nativo; exportacion a ONNX o TensorRT posible pero no documentada; vLLM y llama.cpp no son aplicables a este tipo de politica VLA.
- Latencia y throughput: no disponibles; dependen del hardware, del numero de camaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de accion | Licencia | Acceso |
|---|---|---|---|---|---|
| Newlithic/pi05-bimanual-ee-pose | 3,6 B | no disponible | Pose de efector final bimanual | Gemma | Restringido |
| lerobot/pi05_base | no disponible | no disponible | Acciones del modelo base | no disponible | Publico |
| OpenVLA | 7 B | no disponible | Acciones discretizadas | Apache 2.0 | Publico |
| pi0 (Physical Intelligence) | no disponible | no disponible | Acciones continuas | no disponible | Restringido |

La comparacion con OpenVLA es la mas directa en tamano y proposito, aunque OpenVLA no esta especializado en bimanual ni en poses de efector final. Frente a pi05_base, este modelo anade la especializacion bimanual y el espacio de accion de efector final. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Modelo de imitacion: generaliza mal fuera de la distribucion de demostraciones; cambios de iluminacion, objetos o disposicion pueden degradar el exito de la tarea.
- Riesgo de alucinacion de acciones: puede generar trayectorias plausibles pero fisicamente invalidas; requiere limites de seguridad y parada de emergencia en el robot.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue productivo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y disponer de token de autenticacion para descargar los pesos.
- Sin informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento; no se puede evaluar su robustez demografica o linguistica.
- No apto para uso como asistente conversacional ni para tareas de texto generales.
- La seguridad fisica recae en el integrador: el modelo no incorpora capas de validacion cinematica ni de colision.
- Sin benchmarks publicados: no es posible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Newlithic/pi05-bimanual-ee-pose
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Libreria LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot
- Licencia Gemma: https://ai.google.dev/gemma/terms
