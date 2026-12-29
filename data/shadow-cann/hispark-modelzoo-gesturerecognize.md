# shadow-cann/hispark-modelzoo-gesturerecognize

## Resumen

GestureRecognize es un modelo de reconocimiento de gestos de manos basado en YOLO26n, desarrollado por HiSilicon (HiSpark modelzoo) y distribuido a traves del portal de desarrolladores de HiSilicon en un repositorio espejo de Hugging Face (`shadow-cann/hispark-modelzoo-gesturerecognize`). El modelo combina localizacion de manos y clasificacion en 12 categorias de gestos (pulgar arriba, palma abierta, puno cerrado, OK, gestos numericos y senalado) en una unica salida con posicion, clase y confianza.

Se trata de un modelo extremadamente compacto: 2,377 millones de parametros y 10,240 GFLOPs con entrada de 800x800, disenado para ejecutarse en el NPU Hi3516CV610 de HiSilicon bajo Linux y OpenHarmony. Su relevancia actual es de nicho: ilustra el flujo de compilacion y despliegue de modelos PyTorch a formato NPU (`.om`, cuantizacion A8W8) en el ecosistema HiSpark/OpenHarmony, no la investigacion en vision por computador.

El modelo se publica con una finalidad explicita de aprendizaje ("仅供学习", solo para estudio) y sin licencia declarada en el repositorio. Esto restringe severamente su uso en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0,0 GB (los pesos no aparecen contabilizados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos tipo YOLO26n (familia YOLO, "nano"), una sola etapa, con rama de clasificacion de gestos |
| Parametros totales | 2,377 M (2.377 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | A8W8 (activa 8 bits, peso 8 bits) segun el artefacto compilado |
| Idiomas soportados | zh (etiquetas y documentacion en chino) |
| Licencia | no disponible |
| Formato de pesos | `.om` compilado (SVPNN, para NPU Hi3516CV610); PyTorch como framework de origen |
| Entrada | 800 x 800 (imagen) |
| Carga computacional | 10,240 GFLOPs |
| Plataforma dedicada | NPU Hi3516CV610 |
| Sistemas operativos | Linux, OpenHarmony |
| Tarea | Deteccion de gestos de mano (12 clases) |

## Arquitectura y entrenamiento

La model card solo indica que se trata de un modelo basado en YOLO26n con doble tarea: localizacion de la mano y clasificacion del gesto en 12 clases, emitiendo como salida la posicion del objetivo, la clase de gesto y la puntuacion de confianza. No se detalla la estructura interna (modulos, anclas, head de deteccion) ni las capas de fusion realizadas. El artefacto publicado es exclusivamente un `.om` compilado con cuantizacion A8W8, lo que sugiere un pipeline de despliegue PyTorch -> compilador del NPU Hi3516CV610 (formato SVPNN).

No hay informacion sobre el dataset de entrenamiento: no se indica numero de imagenes, composicion, procesos de aumento de datos, ni si hubo ajuste fino a partir de un checkpoint YOLO26n preentrenado. Tampoco se documenta el uso de tecnicas de optimizacion como destilacion, decodificacion especulativa o atencion lineal, nada de lo cual es habitual en un detector tipo YOLO. El autor no describe innovaciones tecnicas propias mas alla de la compilacion para NPU.

## Capacidades

- Localizacion de manos en imagen (caja delimitadora con confianza).
- Clasificacion de 12 gestos: pulgar arriba (like), palma abierta, puno cerrado, OK, gestos numericos y senalado.
- Salida conjunta por deteccion: posicion, clase y confianza.
- Inferencia sobre plataforma Hi3516CV610 (NPU con cuantizacion A8W8).
- Entrada de imagen de 800x800.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multivision generativas.
- Sin soporte de tool calling, agentes, multi-step reasoning ni modo thinking.
- Capacidad multilingue no aplicable; la unica lengua documentada es zh para etiquetas.
- Sin soporte de audio, video o vision generativa documentado.

## Casos de uso

- Control por gestos en dispositivos OpenHarmony: el modelo puede ejecutarse en el NPU Hi3516CV610 para traducir gestos de la mano (pulgar arriba, senalado, numeros) en comandos de entrada en wearables o paneles embebidos, aprovechando la cuantizacion A8W8 para mantener el consumo por debajo de los limites del SoC.
- Demostracion de flujo NPU (PyTorch -> `.om`): sirve como ejemplo de referencia para compilar y desplegar un detector cuantizado en el SoC Hi3516CV610, util en formacion tecnica y validacion de la cadena de herramientas.
- Pruebas de concepto de interfaces sin contacto: interacciones como aceptar/rechazar o seleccion de categorias mediante gestos en pantallas tactiles, con el modelo procesando el fotograma a 800x800 en local y sin nube.
- Prototipos educativos de vision por computador en placas HiSpark: el modelo declara explicitamente ser solo para aprendizaje, por lo que encaja en laboratorios y talleres sobre deteccion de objetos y cuantizacion.
- Validacion de capturas de camara en cadenas de vigilancia industrial: deteccion de gestos de operador (por ejemplo, "OK" o "puno") como senal de confirmacion en una estacion de trabajo, siempre que se asuma que el modelo no esta preparado para produccion.
- Integracion en demos de "smart home" con OpenHarmony: reconocimiento de gestos para activar escenas en paneles domoticos locales, sustituyendo pulsaciones por gestos con baja latencia por el procesamiento en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se facilitan metricas de mAP, precision/recall por clase, ni tablas comparativas con otros detectores o modelos de reconocimiento de gestos.

## Requisitos de hardware

- Plataforma objetivo: NPU Hi3516CV610 (HiSilicon/HiSpark), SoC de gama embebida.
- VRAM: no aplica; el despliegue previsto es en memoria del SoC con peso cuantizado A8W8 y 2,377 M de parametros, por lo que el modelo cabe en el presupuesto de memoria on-chip de un dispositivo embebido.
- GPU de escritorio: no se documenta ninguna GPU compatible; el artefacto publicado es un `.om` especifico para NPU, no un peso PyTorch (`.pt`) ni GGUF.
- Cabe en GPU de consumo: no hay informacion; no se publican pesos en formato utilizable con CUDA.
- Opciones de despliegue: compilador/ejecucion del NPU Hi3516CV610 en Linux u OpenHarmony; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GestureRecognize (HiSpark) | 2,377 M | 800x800 | 12 gestos + localizacion | no disponible (solo estudio segun la card) | `.om` para Hi3516CV610 |
| YOLO26n base | no disponible en esta ficha | no disponible | deteccion generica | no disponible en esta ficha | pesos PyTorch en el upstream YOLO26n |
| hand-gesture-yolo26n (`SuperSura/hand-gesture-yolo26n`) | no disponible en esta ficha | no disponible | gestos de mano con YOLO26n | no disponible en esta ficha | Hugging Face (referenciado como origen de licencia) |

## Limitaciones y advertencias

- Uso permitido limitado: la model card indica "solo para estudio" ("仅供学习"); el autor no concede licencia explicita en el repositorio y la referencia de licencia apunta a un tercero (`SuperSura/hand-gesture-yolo26n`). Antes de cualquier uso comercial debe verificarse la licencia upstream.
- Es un artefacto dependiente de hardware: solo se publica un `.om` para el NPU Hi3516CV610 con cuantizacion A8W8; sin GPU/CUDA ni pesos PyTorch, su portabilidad a otros entornos no esta garantizada.
- Riesgo de sesgos del dataset desconocido: no se documentan ni la composicion, ni la distribucion geografica, ni la variabilidad de iluminacion, tono de piel o angulos de las manos; el modelo puede fallar en gestos raros o condiciones fuera de dominio.
- Sensibilidad a la cuantizacion: al ser un detector muy pequeno cuantizado a 8 bits, es probable la perdida de precision en gestos finos (por ejemplo, numeros con dedos extendidos) frente a la version en coma flotante; no hay metricas que lo cuantifiquen.
- Riesgo de alucinacion de detecciones: los detectores de una etapa producen falsos positivos en fondos con textura; no se documenta umbral de confianza recomendado.
- Dependencia de idioma: la documentacion y etiquetas estan en chino; el modelo en si no maneja texto.
- Repositorio sin actividad: 0 descargas, 0 likes, tamano reportado 0,0 GB y un nombre de fichero que incluye caracteres chinos; los pesos pueden no estar disponibles o estar incompletos.
- Documentacion incompleta: faltan datos de licencia, entrenamiento, benchmarks y metricas; no debe tratarse como modelo listo para produccion.
- Etiquetas de razonamiento: no aplica; la model card no menciona etiquetas think.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-gesturerecognize
- Portal card (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lo9t61ekv000
- Repositorio upstream (GitCode HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/blob/master/samples/built-in/recognition/GestureRecognize/README.md
- Licencia de referencia upstream: https://huggingface.co/SuperSura/hand-gesture-yolo26n/blob/26cab531b83cdc9f09808a73c0dc485e35920c6b/README.md
