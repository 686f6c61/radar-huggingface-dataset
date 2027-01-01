# obuntu-os/obuntu-screen-vision-v1

## Resumen

OSmund Screen Vision v1 es un conjunto de dos modelos ONNX de vision por computador desarrollados por obuntu-os (proyecto OSmund, anteriormente Obuntu) para su ejecucion en CPU. Su funcion es doble: un detector de objetos (CenterNet-style, 6,2 MB en fp32) que localiza controles de interfaz en capturas de pantalla (botones, campos de texto, interruptores, pestanas, enlaces, iconos, texto, imagenes), y un lector de texto (CRNN + CTC, 3,2 MB en int8, 1,44 M de parametros) que transcribe el contenido de esos controles.

El modelo esta pensado para pipelines de computer use y automatizacion de escritorio: permite que un agente identifique elementos interactivos y lea su texto sin enviar datos a la nube ("Nothing leaves the computer"). Se distribuye bajo licencia MIT, solo soporta ingles y esta en estado experimental.

Es relevante por su reducido tamano y bajo coste de computo: el detector procesa una pantalla en 73 ms con 4 hilos (121 ms con 1 hilo) y el lector tarda unos 5 ms por recorte, lo que hace viable la inferencia local en portatiles sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: CenterNet-style con activacion ReLU y cabeza depthwise-separable compartida. Lector: CRNN + CTC (1,44 M de parametros) |
| Parametros totales | Detector: no disponible (6,2 MB en fp32). Lector: 1,44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | Detector: fp32. Lector: int8 |
| Idiomas soportados | Ingles (trained on English desktop screenshots; el lector cubre ASCII imprimible, simbolos comunes y algunas letras acentuadas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`obuntu-screen-det-v1.onnx`, `obuntu-ocr-rec-v1.onnx`) |

## Arquitectura y entrenamiento

El detector sigue un diseno CenterNet-style con funciones de activacion ReLU y una cabeza depthwise-separable compartida, optimizado para inferencia en CPU. Localiza diez categorias de elementos de interfaz: button, text field, toggle, list item, tab, link, icon, text, image y other. El lector de texto es una red CRNN con decodificacion CTC de 1,44 M de parametros, cuantizada a int8, que transcribe ASCII imprimible, simbolos comunes y algunas letras acentuadas.

Los datos de entrenamiento proceden exclusivamente de capturas de escritorio en ingles: GroundCUA y la parte Linux de OS-Atlas. No se indica el numero de tokens ni volumen de imagenes de entrenamiento, ni si se emplearon tecnicas como RLHF o DPO (no aplicables a modelos de vision de este tipo). El lector int8 pierde aproximadamente 0,4 puntos de precision de palabra en CPUs x86 sin VNNI; el rendimiento en arm64 no ha sido medido.

## Capacidades

- Deteccion de objetos de interfaz en capturas de pantalla: botones, campos de texto, interruptores, elementos de lista, pestanas, enlaces, iconos, texto, imagenes y categoria "other".
- Reconocimiento optico de caracteres (OCR) de tipo escena: ASCII imprimible, simbolos comunes y algunas letras acentuadas.
- Ejecucion local en CPU sin GPU ni conexion a red; soporte de computer use (identificar y leer controles para automatizacion de escritorio).
- Integracion con el ecosistema OSmund: instalacion con `obuntu-model-fetch vision` y verificacion con `obuntu-computer vision status`.
- Sin soporte de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multimodales mas alla de la vision de pantalla.

## Casos de uso

- Automatizacion de escritorio con agentes: el detector localiza los controles interactivos y el lector extrae su etiqueta, de modo que un agente puede decidir sobre que elemento hacer clic sin depender de la nube; el coste de 73 ms por pantalla permite iterar en tiempo real.
- Grabacion de macros y reproductores de tareas: identificar botones y campos en cada fotograma para construir scripts reproducibles sobre aplicaciones GUI.
- Accesibilidad y lectura de pantalla: extraer el texto de los controles de una aplicacion para generar descripciones o audiolibro de la interfaz en maquinas sin lector de pantalla nativo.
- Pruebas de regresion de interfaces: verificar mediante deteccion y OCR que los controles esperados aparecen en sus posiciones y con el texto correcto tras un cambio de version.
- Clasificacion de capturas para soporte tecnico: distinguir el tipo de cada elemento (button, toggle, text field) para enrutar incidencias de usuarios automaticamente.
- Extraccion local de texto sensible: ejecutar OCR sobre capturas de aplicaciones internas sin enviar imagenes a servicios externos, cumpliendo requisitos de privacidad.
- Indexacion de manuales y documentacion en capturas: procesar lotes de imagenes de interfaz y almacenar texto y etiquetas asociadas para busqueda posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos con modelos similares (tipo MMLU, HumanEval, etc., no aplicables a este modelo). Los unicos datos de calidad disponibles en la model card son:

| Metrica | Valor |
|---|---|
| F1 del detector (conjunto de validacion, 1.322 pantallas) | 0,8316 |
| Tipo correcto del detector en el 71,2 % de las coincidencias | 71,2 % |
| F1 del detector en 294 pantallas no parecidas a los datos de entrenamiento | 0,7919 |
| Precision del lector de texto (palabras exactas, 5.226 recortes) | 88,8 % |
| Tiempo del detector en CPU (4 hilos, 1.024 px de ancho) | 73 ms por pantalla |
| Tiempo del detector en CPU (1 hilo) | 121 ms por pantalla |
| Tiempo del lector en CPU | ~5 ms por recorte |

## Requisitos de hardware

- VRAM: 0 GB. Ambos modelos estan disenados para inferencia en CPU (`library_name: onnx`, tag `cpu`). No se requieren GPU para ejecutar el modelo.
- GPU recomendadas: no aplica; el modelo no se distribuye para aceleracion por GPU.
- Cabe en cualquier portatil consumer: el peso combinado de los dos archivos es de 9,4 MB (6,2 MB fp32 del detector y 3,2 MB int8 del lector).
- Latencia medida en un portatil con 28 CPUs: 73 ms por pantalla con 4 hilos, 121 ms con 1 hilo, y ~5 ms por recorte en el lector. El rendimiento en arm64 no ha sido medido.
- Opciones de despliegue: inferencia ONNX Runtime en CPU (`obuntu-model-fetch vision`, `obuntu-computer vision status`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos de vision.
- Caveat de hardware: en CPUs x86 sin VNNI, el lector int8 pierde aproximadamente 0,4 puntos de precision de palabra.

## Comparativa con modelos similares

No disponibles en la informacion proporcionada. La model card no incluye comparativas con otros modelos de deteccion de elementos de interfaz ni de OCR; no se citan alternativas como detectores de UI o motores OCR de referencia. Los unicos datos comparativos internos son los de robustez frente a datos no vistos (F1 0,7919 en 294 pantallas).

## Limitaciones y advertencias

- Entrenado exclusivamente con capturas de escritorio en ingles (GroundCUA y parte Linux de OS-Atlas); no hay soporte garantizado para otros idiomas ni para interfaces en castellano mas alla de letras acentuadas del lector.
- Muchas pantallas del conjunto de validacion se parecen mucho a las de entrenamiento; en las 294 pantallas no parecidas, el F1 baja a 0,7919.
- El conjunto de validacion del lector solo conserva recortes cuya etiqueta coincide con otro motor OCR, lo que puede inflar la precision reportada del 88,8 %.
- Modelo en estado experimental (status: experimental); se desaconseja su uso en produccion critica sin validacion adicional.
- El detector acierta el tipo de control solo en el 71,2 % de las coincidencias, por lo que la clasificacion de tipo no es fiable sin supervision.
- El lector int8 pierde ~0,4 puntos de precision de palabra en x86 sin VNNI; arm64 no ha sido evaluado en rendimiento.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y la licencia; no hay restriccion adicional conocida.
- Los nombres de fichero mantenienen `obuntu` y `-v1` por compatibilidad con despliegues existentes, lo que puede generar confusion sobre la version real.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-screen-vision-v1
- GitHub Release: https://github.com/osmund-os/obuntu/releases/tag/model-vision-v1
- Codigo y documentacion de entrenamiento: https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/cpu-speed.md
- Proyecto OSmund: https://osmund.uk
- SHA-256 del tarball (`obuntu-model-vision-v1.tar.gz`): `0f0f18de3a2b24f9e9312b7c1cc6b815ea883dd5a1c8c9de37e03f8eb68b6e71`
