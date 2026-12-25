# obuntu-os/obuntu-screen-vision-v1

## Resumen

Obuntu Screen Vision v1 es un conjunto de dos modelos ONNX de pequeno tamano orientados a la percepcion de pantallas en local, desarrollado por obuntu-os. El primero es un detector de objetos de tipo CenterNet que localiza controles de interfaz (botones, campos de texto, toggles, elementos de lista, pestanas, enlaces, iconos, texto, imagenes) y el segundo es un lector de texto basado en CRNN + CTC que transcribe el contenido de cada recorte. Juntos permiten construir agentes de "computer use" que interpretan una captura de pantalla sin enviar datos a la nube.

Los modelos estan disenados para ejecutarse en CPU: el detector ocupa 6,2 MB en fp32 y tarda 73 ms por pantalla con 4 hilos (121 ms con 1 hilo en un portatil de 28 nucleos), mientras que el lector ocupa 3,2 MB en int8 con 1,44 M de parametros y aproximadamente 5 ms por recorte. Segun la model card, el detector alcanza F1 0.8316 en un conjunto held-out de 1.322 pantallas y el lector acierta el 88,8 % de palabras exactas en 5.226 recortes.

El modelo es experimental y esta pensado para integrarse en el ecosistema Obuntu (comandos `obuntu-model-fetch vision` y `obuntu-computer vision status`). Su relevancia practica radica en ofrecer percepcion visual de interfaces totalmente local y con huella minima de memoria, lo que abre la puerta a automatizacion de escritorio en entornos con CPU unicamente o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector CenterNet-style con ReLU y cabeza depthwise-separable compartida; lector CRNN + CTC |
| Parametros totales | Detector: no disponible; lector: 1,44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Detector en fp32; lector en int8 |
| Idiomas soportados | Ingles (etiquetas y texto en pantallas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`obuntu-screen-det-v1.onnx`, `obuntu-ocr-rec-v1.onnx`) |

## Arquitectura y entrenamiento

El componente detector sigue un diseno tipo CenterNet con activaciones ReLU y una cabeza depthwise-separable compartida, pensado para detectar y clasificar 10 tipos de elementos de interfaz simultaneamente. El lector de texto es un CRNN con decodificacion CTC que reconoce ASCII imprimible, simbolos comunes y algunas letras acentuadas. Ambos modelos son independientes y se ejecutan en cadena: primero se detectan los controles y los recortes de texto, despues se transcribe el texto de cada recorte.

El entrenamiento se realizo exclusivamente con pantallas de escritorio en ingles, procedentes de GroundCUA y de la parte Linux de OS-Atlas. La model card no detalla el volumen total de tokens ni la composicion completa del dataset, ni indica uso de RLHF o DPO (no aplica a modelos de vision). Se reporta que el detector obtiene F1 0.8316 sobre 1.322 pantallas held-out, con el tipo de elemento correcto en el 71,2 % de los aciertos, y que en las 294 pantallas que no se parecian a los datos de entrenamiento del detector anterior el F1 baja a 0.7919, un indicador claro de la sensibilidad a la distribucion.

## Capacidades

- Deteccion de 10 clases de elementos de interfaz: button, text field, toggle, list item, tab, link, icon, text, image y other.
- Reconocimiento de texto sobre recortes: ASCII imprimible, simbolos comunes y algunas letras acentuadas.
- Ejecucion integra en CPU (ONNX) sin dependencia de GPU ni de servicios externos ("nothing leaves the computer").
- Orientado a pipelines de computer-use: la salida combinada permite reconstruir un mapa semantico de la pantalla.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no disponible como capacidad del modelo, ya que el razonamiento de agente debe residir en un componente que consuma sus salidas.
- Capacidades multilingues: no, entrenado unicamente con pantallas en ingles.
- Capacidades especiales: tamano extremadamente reducido (6,2 MB + 3,2 MB), apto para distribucion embebida; no dispone de modo de pensamiento, vision generativa ni audio.

## Casos de uso

- Automatizacion RPA local: un agente que capture la pantalla, detecte botones y campos con el detector y lea etiquetas con el lector para decidir la siguiente accion sin enviar capturas a la nube; adecuado por su coste computacional minimo (73 ms por pantalla en 4 hilos).
- Accesibilidad por descripcion de interfaz: generar etiquetas legibles de los controles visibles en pantallas en ingles (botones, enlaces, elementos de lista) para lectores de pantalla o asistentes de navegacion.
- Pruebas de UI end-to-end: integrar el detector en un framework de testing para localizar controles en capturas y verificar que existen y que su tipo coincide con lo esperado (F1 0.8316 en pantallas held-out).
- Asistentes de escritorio en entornos aislados (air-gapped): al ejecutarse solo en CPU y no salir de la maquina, encaja en maquinas sin red o con requisitos estrictos de privacidad.
- Extraccion de texto de capturas: procesar capturas de pantalla para poblar indices o bases de conocimiento con el texto visible, usando el lector CRNN + CTC (~5 ms por recorte).
- Pipelines de computer use en servidores sin GPU: desplegar los dos ONNX en instancias CPU baratas para monitorizar sesiones o rellenar formularios en escritorio remoto, con latencia por debajo de los 100 ms por pantalla.
- Preprocesado previo a un LLM: usar las detecciones y transcripciones como contexto estructurado que un modelo de lenguaje pueda consumir, reduciendo el coste frente a pasar la imagen completa a un VLM.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| F1 del detector | 0.8316 | 1.322 pantallas held-out |
| Precision de tipo de elemento | 71,2 % de los aciertos con tipo correcto | Mismo conjunto |
| F1 del detector (fuera de distribucion) | 0.7919 | 294 pantallas distintas |
| Acierto exacto de palabras (lector) | 88,8 % | 5.226 recortes |
| Latencia detector, 4 hilos | 73 ms por pantalla | Portatil de 28 nucleos, 1024 px |
| Latencia detector, 1 hilo | 121 ms por pantalla | Portatil de 28 nucleos, 1024 px |
| Latencia lector | ~5 ms por recorte | Portatil cargado |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 MB; los modelos corren integramente en CPU.
- Memoria en disco: 6,2 MB (detector) + 3,2 MB (lector) en ONNX; el tarball de distribucion se llama `obuntu-model-vision-v1.tar.gz`.
- GPU recomendadas: no aplica; el autor disena explicitamente para CPU (`onnx` + `cpu`).
- Compatibilidad con GPU de consumo: no necesaria; cualquier CPU x86 moderna puede ejecutarlo.
- Opciones de despliegue: runtime ONNX (via `obuntu-model-fetch vision` y `obuntu-computer vision status`). No se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 73 ms por pantalla con 4 hilos y 121 ms con 1 hilo para el detector; ~5 ms por recorte para el lector. El rendimiento en arm64 no ha sido medido segun la model card.
- Advertencia de cuantizacion: el lector int8 pierde aproximadamente 0,4 puntos de exactitud de palabra en CPUs x86 sin VNNI.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Referencias habituales de deteccion de UI (OmniParser de Microsoft, modelos Sentinel de UI) no han sido consultadas en esta busqueda, por lo que no se ofrecen cifras comparativas.

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obuntu Screen Vision v1 | 6,2 MB fp32 + 1,44 M params int8 | No aplica | F1 0.8316; 88,8 % palabras | MIT | ONNX, via obuntu-model-fetch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: el propio autor etiqueta el modelo como "experimental" en la model card.
- Entrenado solo con pantallas en ingles (GroundCUA y OS-Atlas Linux); el rendimiento en interfaces en castellano u otros idiomas no esta garantizado y el lector puede fallar en acentos y caracteres no ASCII.
- Riesgo de sobreajuste a la distribucion de entrenamiento: la model card reconoce que muchas pantallas held-out se parecen a las de entrenamiento; en las 294 que no, el F1 cae de 0.8316 a 0.7919.
- La validacion del lector usa recortes cuyo etiquetado habia sido corroborado por otro motor OCR, por lo que el 88,8 % puede estar optimista respecto a datos reales sin filtrar.
- Perdida adicional de precision del lector int8 en CPUs x86 sin VNNI (~0,4 puntos de exactitud de palabra).
- Sin mediciones de rendimiento en arm64.
- Riesgo de alucinacion en la transcripcion OCR: el modelo puede producir texto plausible pero incorrecto sobre recortes borrosos o con fuentes no estandar; conviene validar con un umbral de confianza.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling ni agentes por si mismo; debe combinarse con un planificador para construir un agente completo.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantias (tal y como recoge la propia licencia).
- Tamano del repo reportado como 0.0 GB en Hugging Face; los pesos concretos se distribuyen a traves de la release de GitHub y del tarball con SHA-256 verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-screen-vision-v1
- GitHub Release (obuntu-os/obuntu@model-vision-v1): https://github.com/obuntu-os/obuntu/releases/tag/model-vision-v1
- Codigo y documentacion de entrenamiento (obuntu-os/obuntu-ai): https://github.com/obuntu-os/obuntu-ai/blob/master/docs/models/cpu-speed.md
