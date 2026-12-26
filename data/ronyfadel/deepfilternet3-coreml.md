# ronyfadel/deepfilternet3-coreml

## Resumen

DeepFilterNet3 es un modelo de mejora de voz y supresion de ruido desarrollado originalmente por Hendrik Schröter et al. (proyecto DeepFilterNet). Esta ficha cubre la conversion realizada por el usuario ronyfadel a Core ML, empaquetada como un unico grafo en streaming compilado (`.mlmodelc`) para iOS 16 y macOS 13 o posteriores, en precision float16, pero con una precision efectiva de float16 sobre los tensores, con un peso de 4,3 MB.

El modelo opera a 48 kHz en modo streaming y procesa tramas de 960 muestras con hop de 480, aplicando una ventana Vorbis y recibiendo como entrada el espectro (`spec`, forma [1,1,481,2]) junto con un estado recurrente (`state_in`, 29124 elementos) que se realimenta trama a trama. La salida es el espectro mejorado (`spec_e`) y el nuevo estado (`state_out`), con un retardo de red de 30 ms.

Es relevante ahora porque permite ejecutar un supresor de ruido de calidad de red neuronal directamente en el dispositivo en ecosistemas Apple, sin depender de un servidor ni de un entorno Python, con un coste de almacenamiento de unos pocos megabytes. La conversion se distribuye bajo Apache-2.0, en los mismos terminos que el modelo original (MIT o Apache-2.0 a eleccion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en streaming (DeepFilterNet, modelo de mejora de voz; arquitectura interna detallada no disponible) |
| Parametros totales | no disponible (el repo indica un artefacto compilado de 4,3 MB en float16) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica (modelo en streaming con estado recurrente `state_in` de 29124 elementos) |
| Tipos de cuantizacion | float16 (unica precision indicada en la conversion) |
| Idiomas soportados | no disponibles (procesamiento de senal de audio, independiente del idioma) |
| Licencia | Apache-2.0 (el modelo original admite MIT o Apache-2.0) |
| Formato de pesos | Core ML compilado (`.mlmodelc`) |

## Arquitectura y entrenamiento

Se trata de una conversion a Core ML del modelo DeepFilterNet3 de Hendrik Schröter et al. La red se ha fusionado en un unico grafo en streaming para Core ML, destinado a iOS 16 y macOS 13 o posteriores, en precision float16 con un tamano de 4,3 MB. La interfaz es explicita: entrada de espectro `spec` con forma [1,1,481,2] correspondiente a una trama de 960 muestras con ventana Vorbis y hop de 480 a 48 kHz, y un vector de estado `state_in` de 29124 elementos; las salidas son el espectro mejorado `spec_e` y `state_out`, que se reinyecta como `state_in` en la trama siguiente. El retardo de red declarado es de 30 ms.

La informacion proporcionada no detalla la arquitectura interna de DeepFilterNet3 (capas, tipo de atencion o composicion del bloque de filtrado), el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se indica si el pipeline de conversion aplico optimizaciones adicionales sobre el grafo original mas alla de la compilacion y el paso a float16. Cualquier dato de entrenamiento del modelo base debe consultarse en el repositorio DeepFilterNet.

## Capacidades

- Supresion de ruido y mejora de voz en tiempo real en modo streaming a 48 kHz.
- Procesamiento trama a trama con realimentacion de estado, adecuado para audio continuo de baja latencia (retardo de red de 30 ms).
- Entrada y salida en dominio frecuencial (espectro con forma [1,1,481,2]), lo que exige al integrador aplicar previamente el enventanado Vorbis y la transformada correspondiente.
- Ejecucion local en dispositivos Apple mediante Core ML compilado (`.mlmodelc`) para iOS 16 / macOS 13 o posteriores.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingue: es un modelo especificamente de senal de audio.
- No se indica soporte de modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Videollamadas en iOS y macOS: integrar el `.mlmodelc` en una app de llamadas para limpiar la senal del microfono antes de codificarla, aprovechando el procesamiento en dispositivo y el retardo de 30 ms, compatible con conversacion en tiempo real.
- Grabacion de voz en movil: sustituir o complementar el supresor nativo en apps de notas de voz y podcasting, procesando a 48 kHz con un unico grafo y sin enviar audio a la nube.
- Reconocimiento automatico del habla (ASR) en el borde: preprocesar el audio del microfono antes de pasarlo a un motor de transcripcion local, reduciendo falsos positivos por ruido de fondo en entornos como coches u oficinas.
- Asistentes de voz y wake-word: limpiar la senal previa al detector de palabra de activacion para disminuir la tasa de activaciones falsas en ambientes ruidosos.
- Audifonos y auriculares con procesado en dispositivo: aplicar la mejora de voz en el flujo de captura del microfono para llamadas en entornos con ruido estacionario.
- Herramientas de accesibilidad: mejorar la inteligibilidad de la voz del interlocutor en apps de transcripcion en directo o de apoyo a personas con dificultades auditivas, con coste de almacenamiento minimo (4,3 MB) y sin dependencia de red.
- Prototipado rapido en Swift: al estar empaquetado como Core ML compilado, se puede integrar en un proyecto Xcode sin infraestructura Python, util para validar la calidad de la mejora de voz en un dispositivo real antes de adoptar la version completa del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El artefacto compilado ocupa 4,3 MB en float16; al ser un modelo pequeno de audio, la huella de memoria de inferencia es reducida, pero no se proporcionan cifras de memoria en ejecucion.
- GPU recomendadas: no disponible. El destino declarado es Core ML en iOS 16 / macOS 13 o posteriores, por lo que se ejecuta en el hardware Apple (ANE, GPU o CPU) segun la politica de ejecucion que elija el integrador.
- GPU de consumo: no aplica en el sentido habitual; el modelo esta empaquetado para el ecosistema Apple y no se distribuye en formatos para GPU NVIDIA/AMD.
- Opciones de despliegue: Core ML (`.mlmodelc`) en apps iOS y macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: se declara un retardo de red de 30 ms; no se especifica throughput ni latencia extremo a extremo por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepFilterNet3 Core ML (esta ficha) | no disponible (artefacto de 4,3 MB, float16) | Streaming, 48 kHz, estado de 29124 elementos | Apache-2.0 | `.mlmodelc` para iOS 16 / macOS 13+ |
| DeepFilterNet3 original | no disponible | Streaming, 48 kHz | MIT o Apache-2.0 | Repositorio GitHub y pesos originales (formato distinto de Core ML) |
| Otros supresores de ruido neuronales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al operar sobre audio, la calidad puede degradarse en ruidos no vistos durante el entrenamiento del modelo base.
- Riesgo de artefactos o distorsion de la voz en condiciones de ruido extremo o de senal debil; no se publican metricas (PESQ, STOI) en la informacion disponible.
- La interfaz exige respetar exactamente el enventanado Vorbis, la forma [1,1,481,2] y la gestion del estado `state_in`/`state_out`; un uso incorrecto del estado entre tramas produce artefactos.
- Compatibilidad restringida a iOS 16 / macOS 13 o posteriores y a formatos Core ML; no hay versiones para Linux, Android ni servidores.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribucion del modelo original, que admite MIT o Apache-2.0 a eleccion.
- No hay idiomas declarados porque el modelo procesa senal de audio y no texto; no debe interpretarse como soporte multilingue de otro tipo.
- El repositorio figura con 0 descargas y 0 likes y un tamano reportado de 0.0 GB, lo que sugiere una publicacion reciente y sin validacion comunitaria; conviene verificar el contenido real antes de integrarlo en produccion.
- No hay informacion sobre el pipeline de evaluacion, el dataset de validacion ni la equivalencia numerica respecto al modelo original en float32.

## Enlaces

- Hugging Face: https://huggingface.co/ronyfadel/deepfilternet3-coreml
- Repositorio DeepFilterNet: https://github.com/Rikorose/DeepFilterNet
- Model card del autor: https://huggingface.co/ronyfadel/deepfilternet3-coreml/raw/main/README.md
- Documentacion de Core ML: no disponible en la informacion proporcionada
- Paper de DeepFilterNet: no disponible en la informacion proporcionada
