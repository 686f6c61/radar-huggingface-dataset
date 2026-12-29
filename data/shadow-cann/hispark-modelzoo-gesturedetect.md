# shadow-cann/hispark-modelzoo-gesturedetect

## Resumen

GestureDetect es un modelo de vision por computador orientado a la deteccion de manos y clasificacion de gestos, desarrollado en el ecosistema HiSpark de HiSilicon y distribuido a traves de un espejo del portal de desarrolladores en Hugging Face (`shadow-cann/hispark-modelzoo-gesturedetect`). Resuelve una tarea concreta: localizar las manos en una imagen y clasificarlas en 19 categorias de gesto (pulgar arriba, pulgar abajo, puno cerrado, palma abierta, OK, entre otros), devolviendo posicion del objetivo, clase de gesto y confianza.

El modelo es muy compacto (2,343 M de parametros y 1,085 GFLOPs) y esta disenado para ejecutarse en el acelerador NPU del SoC Hi3516CV610, con soporte para Linux y OpenHarmony. La entrada es una imagen de 192x320 y el artefacto principal del repositorio es un modelo compilado en formato `.om` con cuantizacion A8W8, pensado para despliegue en placa.

Su relevancia es limitada fuera del ambito embebido: el propio autor indica que el modelo es unicamente para aprendizaje ("该模型仅供学习"), el repositorio no declara licencia y no tiene descargas ni likes en el momento de la consulta. Para desarrolladores que trabajan con HiSpark/OpenHarmony y NPU HiSilicon, es un ejemplo practico de pipeline de deteccion cuantizado para perifericos de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de deteccion y clasificacion de imagenes; la model card solo indica framework PyTorch) |
| Parametros totales | 2,343 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 192x320) |
| Tipos de cuantizacion | A8W8 (activaciones 8 bits, pesos 8 bits) en el artefacto compilado `.om` |
| Idiomas soportados | zh (segun metadatos; el modelo no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); no se publican pesos PyTorch en el repositorio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, el numero de tokens o imagenes de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo). La informacion disponible indica unicamente que el modelo se desarrollo con PyTorch y que se distribuye compilado para el NPU del Hi3516CV610 en formato `.om` con cuantizacion A8W8.

Los unicos datos cuantitativos publicados son el tamano de entrada (192x320), el numero de parametros (2,343 M) y el coste computacional (1,085 GFLOPs), coherentes con un detector ligero de una sola etapa optimizado para inferencia en tiempo real en hardware embebido. No se dispone de informacion sobre el dataset de entrenamiento, la composicion de las 19 clases de gesto ni el procedimiento de anotacion.

## Capacidades

- Deteccion de manos en imagenes: localiza la posicion del objetivo en la imagen de entrada.
- Clasificacion de gestos en 19 categorias: incluye pulgar arriba, pulgar abajo, puno cerrado, palma abierta y OK, entre otros.
- Salida estructurada por deteccion: posicion del objetivo, clase de gesto y puntuacion de confianza.
- Procesamiento de imagen de 192x320 pixeles como entrada fija.
- Ejecucion en NPU HiSilicon Hi3516CV610 con cuantizacion A8W8.
- Compatibilidad declarada con Linux y OpenHarmony.
- No soporta generacion de texto, codigo, tool calling, agentes, razonamiento multi-paso ni capacidades de audio o lenguaje natural.

## Casos de uso

- Control por gestos en dispositivos OpenHarmony: el modelo permite reconocer gestos basicos (pulgar arriba, OK, palma abierta) a partir de la camara del dispositivo para activar acciones sin pantalla tactil, aprovechando su bajo coste de 1,085 GFLOPs.
- Interfaces sin contacto en paneles de control: en entornos donde no se recomienda el contacto fisico, el detector puede mapear gestos a comandos de un panel embebido con NPU Hi3516CV610.
- Automatizacion de accesos o confirmaciones: la salida con clase y confianza permite validar gestos concretos (por ejemplo, palma abierta) como senal de confirmacion en flujos de acceso fisico.
- Prototipado educativo en vision por computador: al estar marcado como material de aprendizaje, sirve para estudiar el flujo completo de entrenamiento en PyTorch, compilacion a `.om` y despliegue en NPU HiSilicon.
- Analisis de interaccion en quioscos o terminales: el modelo puede registrar que gestos realiza un usuario frente a una camara y generar metricas de uso en un dispositivo de bajo consumo.
- Pruebas de integracion de pipelines de deteccion cuantizados: sirve como referencia para validar la cadena de conversion A8W8 y la inferencia en Linux/OpenHarmony antes de portar modelos propios al NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: NPU del SoC HiSilicon Hi3516CV610.
- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de 2,343 M de parametros cuantizado a A8W8, el peso ocuparia del orden de unos pocos MB, pero no se publica la cifra exacta.
- GPUs recomendadas: no disponible; el artefacto distribuido esta compilado para NPU HiSilicon, no para GPU.
- Compatibilidad con GPU de consumo: no disponible; el repositorio solo incluye el modelo compilado `.om`.
- Opciones de despliegue: inferencia en NPU Hi3516CV610 sobre Linux u OpenHarmony con el runtime correspondiente al formato `.om`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GestureDetect (HiSpark) | 2,343 M | 192x320 | A8W8 | No disponible | Repositorio espejo en Hugging Face, formato `.om` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos alternativos de deteccion de gestos incluidos en la documentacion proporcionada.

## Limitaciones y advertencias

- Uso restringido: la model card indica explicitamente que el modelo es solo para aprendizaje ("该模型仅供学习"), lo que limita su uso en produccion.
- Licencia no declarada: no hay licencia publicada en el repositorio, por lo que no se puede asumir permiso de uso comercial.
- Dependencia de hardware: el unico artefacto publicado es un `.om` compilado para el NPU Hi3516CV610; no se ofrecen pesos PyTorch ni otros formatos para ejecutar en GPU o CPU.
- Entrada fija de 192x320: no se documenta el comportamiento con otras resoluciones ni la precision del detector en condiciones de iluminacion, oclusion o angulos adversos.
- Sin datos de entrenamiento ni evaluacion: no hay informacion sobre el dataset, el reparto de clases ni metricas de precision o recall, lo que impide estimar su fiabilidad real.
- Idioma: los metadatos indican `zh`, pero el modelo no procesa lenguaje natural; la etiqueta refleja el idioma de la documentacion.
- Riesgo de falsos positivos y negativos no cuantificado: al no publicarse benchmarks, no es posible valorar el riesgo de detecciones erroneas en produccion.
- Repositorio espejo: el contenido procede de un espejo del portal de desarrolladores de HiSilicon y la propiedad de los ficheros sigue el mapeo del portal, no el nombre del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-gesturedetect
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lo9sp3hd2000
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/blob/master/samples/built-in/detection/GestureDetect/README.md
- Referencia de licencia: https://modelscope.cn/models/IoT-Edge/Gesture_Detect/summary
