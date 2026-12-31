# osmund-os/obuntu-screen-vision-v1

## Resumen

OSmund Screen Vision v1 es un modelo de vision por computador desarrollado por OSmund (anteriormente Obuntu) para la deteccion de controles de interfaz de usuario y lectura de texto sobre capturas de pantalla. Resuelve un problema concreto dentro de los agentes de uso de ordenador (*computer use*): convertir una imagen de pantalla en una representacion estructurada de sus elementos interactivos (botones, campos de texto, toggles, pestanas, enlaces, iconos, etc.), sin enviar datos a un servidor externo.

Su relevancia actual esta en el despliegue local en CPU: esta compuesto por dos modelos ONNX pequenos, un detector CenterNet-style de 6,2 MB en fp32 y un lector de texto CRNN+CTC de 3,2 MB en int8 con 1,44 M de parametros. Comunica una F1 de 0,8316 en deteccion y un 88,8 % de palabras exactas en lectura OCR sobre conjuntos held-out, con 73 ms por pantalla a 4 hilos en una CPU portatil.

El estado declarado por el autor es experimental y el entrenamiento se limita a capturas de escritorio en ingles. Se distribuye con licencia MIT y forma parte de un conjunto de herramientas mayor denominado OSmund.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos submodelos: detector CenterNet-style con ReLU y cabeza *depthwise-separable* compartida; lector de texto CRNN + CTC |
| Parametros totales | Detector: no disponible; lector de texto: 1,44 M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, sin ventana de texto) |
| Tipos de cuantizacion | fp32 (detector), int8 (lector de texto) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`obuntu-screen-det-v1.onnx`, 6,2 MB; `obuntu-ocr-rec-v1.onnx`, 3,2 MB) |

## Arquitectura y entrenamiento

El detector sigue un diseno CenterNet-style: localiza objetos interactivos de UI mediante prediccion de centros y clasificacion por tipo (button, text field, toggle, list item, tab, link, icon, text, image, other). Usa activaciones ReLU y una cabeza compartida de convoluciones *depthwise-separable*, lo que explica su tamano reducido (6,2 MB en fp32). El lector de texto emplea una arquitectura CRNN con decodificacion CTC, con 1,44 M de parametros y cuantizacion int8, y devuelve ASCII imprimible, simbolos comunes y algunas letras acentuadas.

El entrenamiento se realizo exclusivamente sobre capturas de escritorio en ingles: el dataset GroundCUA y la parte Linux de OS-Atlas. La model card no indica el numero de tokens ni de imagenes, ni si se aplico RLHF o DPO (no disponible). La evaluacion held-out del detector reporta F1 de 0,8316 con tipo correcto en el 71,2 % de las coincidencias sobre 1.322 pantallas; en un subconjunto de 294 pantallas que no se parecian a los datos previos de entrenamiento, la F1 cae a 0,7919. El lector de texto alcanza un 88,8 % de palabras exactas sobre 5.226 recortes. La model card advierte que el conjunto de validacion del OCR solo incluye recortes cuya etiqueta coincidia con otro motor de OCR.

## Capacidades

- Deteccion de controles de interfaz en capturas de pantalla: botones, campos de texto, toggles, elementos de lista, pestanas, enlaces, iconos, texto, imagenes y otros.
- Asociacion de cada elemento detectado con su tipo concreto (tipo correcto en el 71,2 % de las coincidencias held-out).
- Lectura OCR de texto en recortes de pantalla, con salida de ASCII imprimible, simbolos comunes y algunas letras acentuadas.
- Procesamiento local en CPU sin salida de datos a servicios externos.
- Inferencia rapida en hardware modesto: 73 ms por pantalla a 4 hilos y 121 ms a 1 hilo en un portatil con 28 CPUs y ancho de 1024 px; aproximadamente 5 ms por recorte OCR.
- Integracion con los comandos de la herramienta OSmund (`obuntu-model-fetch vision`, `obuntu-computer vision status`).
- No soporta tool calling, agentes, razonamiento multi-paso ni ninguna capacidad multimodal fuera de vision.

## Casos de uso

- Automatizacion de agentes de uso de ordenador: el detector localiza los controles interactivos de una captura para que el agente construya una representacion estructurada de la pantalla antes de decidir su siguiente accion. El procesamiento local evita enviar imagenes de la pantalla a un proveedor externo.
- Asistencia a personas con baja vision mediante lectura de pantalla: el lector OCR extrae los textos de los elementos detectados y los combina con el tipo de control para ofrecer descripciones mas utiles que un OCR puro.
- Testing de regresion de interfaces: en pipelines de CI/CD, se captura una pantalla de la aplicacion, se ejecuta el detector y se compara la lista de elementos detectados con la de la version esperada para detectar desplazamientos o roturas de layout.
- Rellenado automatico de formularios en entornos de escritorio: el detector identifica campos de texto y toggles, y el OCR devuelve las etiquetas, permitiendo mapear valores a los campos sin depender de selectores del DOM.
- Extraccion de informacion de capturas para registros o soporte tecnico: el OCR sobre recortes (unos 5 ms cada uno) permitira indexar y buscar contenido textual en capturas de tickets o avisos de aplicaciones de escritorio.
- Deteccion de interfaz en tareas de *RPA* local: extender automatizaciones que no tienen acceso al arbol de accesibilidad, usando la deteccion de controles como alternativa basada en vision.
- Prototipado de utilidades de escritorio en CPU: al ocupar escasos megabytes y no requerir GPU, es adecuado para portatiles, Raspberry Pi y estaciones sin acelerador, donde el despliegue de un modelo mayor no es viable.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| F1 del detector (held-out) | 0,8316 | 1.322 pantallas |
| F1 del detector (pantallas no familiares) | 0,7919 | 294 pantallas |
| Tipo de control correcto | 71,2 % de las coincidencias | 1.322 pantallas |
| Palabras exactas del lector OCR | 88,8 % | 5.226 recortes |
| Tiempo de inferencia del detector | 73 ms (4 hilos), 121 ms (1 hilo) | CPU portatil, 28 CPUs, 1024 px |
| Tiempo de inferencia del OCR | ~5 ms por recorte | CPU portatil |

No se han publicado resultados de benchmarks comparativos frente a modelos de referencia (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU. El consumo de memoria RAM no se detalla en la informacion disponible.
- GPU recomendadas: no aplica. No hay datos de aceleracion en GPU en la model card.
- Cabe en cualquier consumo GPU o CPU; no esta pensado para GPU de transpuerzo pesado.
- Opciones de despliegue: ONNX Runtime en CPU. La model card menciona los comandos `obuntu-model-fetch vision` y `obuntu-computer vision status` para instalar y comprobar el modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ONNX de vision).
- Latencia: 73 ms por pantalla a 4 hilos y 121 ms a 1 hilo en un portatil con 28 CPUs y pantalla de 1024 px de ancho; aproximadamente 5 ms por recorte en el lector OCR. El rendimiento en arm64 no esta medido.
- Rendimiento en CPU x86 sin VNNI: la cuantizacion int8 del lector de texto pierde aproximadamente 0,4 puntos de precision de palabra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / pantalla | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|---|
| OSmund Screen Vision v1 | Detector de UI + OCR | 1,44 M (lector; detector no disponible) | No aplica | MIT | Hugging Face (ONNX) | F1 0,8316; 88,8 % palabras exactas |
| Alternativas de deteccion de UI o modelos de *computer use* de codigo abierto | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos con modelos de la misma categoria, por lo que no se pueden presentar cifras homologables.

## Limitaciones y advertencias

- Estado experimental declarado por el autor; no se recomienda como unico componente de sistemas de produccion sin validacion propia.
- Entrenado exclusivamente con capturas de escritorio en ingles (GroundCUA y la parte Linux de OS-Atlas); su cobertura en otras plataformas o idiomas no esta medida.
- Muchas pantallas del conjunto held-out se parecen a las de entrenamiento publicas; en 294 pantallas no familiares la F1 baja de 0,8316 a 0,7919, lo que indica riesgo de sobreajuste a estilos de interfaz conocidos.
- La evaluacion del lector OCR puede estar sesgada: el conjunto de validacion solo incluye recortes cuya etiqueta coincidia con la de otro motor OCR.
- El lector de texto es int8 y pierde aproximadamente 0,4 puntos de precision de palabra en CPU x86 sin VNNI; la velocidad en arm64 no esta medida.
- El tipo de control se acierta en el 71,2 % de las coincidencias, por lo que un ~29 % de detecciones correctas pueden llevar asignado un tipo equivocado.
- No se han publicado datos sobre sesgos demograficos, culturales ni de otro tipo; no disponible.
- Riesgo de alucinacion en OCR no cuantificado: el modelo solo devuelve texto reconocido a partir de la imagen, pero no hay datos sobre tasas de error por tipo de fuente o resolucion.
- Licencia MIT: permite uso comercial y modificacion, aunque no se incluyen garantias.
- No hay datos de rendimiento en resoluciones distintas de 1024 px ni con cambios de escalado de pantalla; no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-screen-vision-v1
- Proyecto OSmund: https://osmund.uk
- Release de GitHub: https://github.com/osmund-os/obuntu/releases/tag/model-vision-v1
- Codigo y documentacion de entrenamiento: https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/cpu-speed.md
- SHA-256 del tarball `obuntu-model-vision-v1.tar.gz`: `0f0f18de3a2b24f9e9312b7c1cc6b815ea883dd5a1c8c9de37e03f8eb68b6e71`
