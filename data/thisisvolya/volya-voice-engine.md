# thisisvolya/volya-voice-engine

## Resumen

VOLYA voice engine es un paquete de modelos ONNX orientado a la conversion de voz (voice conversion) basada en RVC (Retrieval-based Voice Conversion), publicado por el usuario thisisvolya. No es un modelo generativo de lenguaje, sino un conjunto de dos componentes de inferencia: ContentVec, un extractor de caracteristicas de habla derivado de HuBERT, y SwiftF0, un detector de tono (F0). Ambos se exportan a ONNX con una entrada fija de 2,0 segundos a 16 kHz para ejecutarse mediante WebNN en Chrome y Edge, lo que permite procesar voz localmente en el navegador sin servidor.

El repo pesa 0,2 GB e incluye los pesos en fp16. Los modelos son redistribuciones sin modificaciones funcionales de proyectos originales bajo licencia MIT (auspicious3000/contentvec y lars76/swift-f0). Es relevante porque demuestra un patron de despliegue de voice conversion en cliente web usando aceleracion nativa del navegador, aunque el repo no contiene el modelo RVC completo ni el generador vocacional, solo los modulos de extraccion de caracteristicas y pitch.

Al tratarse de un repo recien creado (diciembre de 2026), con 0 descargas y 0 likes, la informacion disponible es escasa y procede unicamente de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ContentVec (HuBERT-like, transformer) + SwiftF0 (detector de pitch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 2,0 s a 16 kHz, 32000 muestras) |
| Tipos de cuantizacion | fp16 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16), ejecutable con WebNN |

## Arquitectura y entrenamiento

El paquete integra dos modelos independientes. `contentvec_32000_fp16.onnx` es un extractor de caracteristicas de habla basado en ContentVec, que a su vez deriva de la arquitectura HuBERT de transformers con cabeceras de prediccion, usado habitualmente como encoder de representaciones para tareas de conversion de voz. `swift.onnx` es SwiftF0, un detector de pitch (F0) ligero. Ambos se exportan a ONNX con forma de entrada fija `[1, 32000]`, correspondiente a 2,0 s a 16 kHz, requisito para la ejecucion con WebNN en Chrome y Edge.

No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO, porque no son modelos de lenguaje. Tampoco se detalla la arquitectura interna exacta de SwiftF0 ni el numero de capas o dimensiones de ContentVec en esta card. La innovacion tecnica destacable es el empaquetado para WebNN con entrada fija, que permite inferencia en navegador con aceleracion por GPU/NPU a traves de la API WebNN.

## Capacidades

- Extraccion de caracteristicas de habla (embeddings ContentVec) para pipelines de voice conversion.
- Deteccion de pitch (F0) mediante SwiftF0.
- Ejecucion en navegador con WebNN (Chrome y Edge) sobre ONNX.
- Inferencia local en cliente sin servidor, con entrada fija de 2,0 s a 16 kHz.
- No es un modelo de generacion de texto ni de dialogo.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni multilingues.
- No se documenta thinking mode ni razonamiento multi-paso.

## Casos de uso

- Voice conversion en navegador: integrar ContentVec y SwiftF0 en una app web (como VOLYA Studio) para extraer embeddings y pitch del audio del usuario y alimentar un modelo RVC que sintetice la voz objetivo, todo en cliente con WebNN.
- Edicion de voz en tiempo real en aplicaciones web: usar SwiftF0 para seguir el tono y ContentVec para preservar contenido linguistico, permitiendo cambiar el timbre de la voz sin servidor.
- Prototipado de pipelines RVC: emplear estos ONNX como modulos de preprocesado reutilizables en lugar de reentrenar extractores, agilizando experimentos de conversion de voz.
- Privacidad en procesamiento de audio: al ejecutarse en el navegador, el audio no sale del dispositivo, adecuado para aplicaciones donde no se permite enviar voz a la nube.
- Creacion de contenido (broadcast/podcast): cambiar la voz del locutor en una aplicacion web de emision usando los embeddings y el pitch extraidos localmente.
- Educacion e investigacion: servir como ejemplo reproducible de exportacion a ONNX con forma fija para WebNN, util para estudiar despliegue de modelos de audio en navegador.
- Integracion en demos de bajo coste: al ser modelos ligeros en fp16 y con licencia MIT, se pueden incluir en demos web sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo completo pesa 0,2 GB en fp16, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; al ejecutarse con WebNN, depende del backend disponible en el navegador (GPU/NPU del dispositivo).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna con soporte WebNN, aunque no se documentan modelos concretos.
- Opciones de despliegue: WebNN en Chrome y Edge; al ser ONNX, tambien podria ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOLYA voice engine (este repo) | ContentVec + SwiftF0 en ONNX para WebNN | Fija 2,0 s a 16 kHz | MIT | Hugging Face, 0 descargas |
| auspicious3000/contentvec | Extractor de caracteristicas de habla | Variable | MIT | GitHub |
| lars76/swift-f0 | Detector de pitch | Variable | MIT | GitHub |
| RVC (Retrieval-based Voice Conversion) | Pipeline completo de voice conversion | Variable | MIT (segun variante) | Multiples repos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible es muy escasa: no hay parametros, benchmarks ni detalles de entrenamiento.
- La entrada esta fija a 2,0 s a 16 kHz, lo que limita el procesamiento a fragmentos cortos y requiere troceado para audios largos.
- No incluye el modelo RVC generador ni el vocoder; solo los modulos de extraccion de caracteristicas y pitch, por lo que no realiza conversion de voz por si solo.
- Depende de WebNN, con soporte limitado a navegadores compatibles (Chrome y Edge) y a los backends disponibles en cada dispositivo.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un modelo generativo de texto) ni limitaciones de idioma.
- Licencia MIT: permite uso comercial, pero los derechos de autor de ContentVec y SwiftF0 permanecen en sus autores originales.
- Repo con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/thisisvolya/volya-voice-engine
- App VOLYA Studio (mencionada en la card): https://app.volya.world/broadcast
- ContentVec (origen): https://github.com/auspicious3000/contentvec
- SwiftF0 (origen): https://github.com/lars76/swift-f0
