# ThyaTechnology/magictouch

## Resumen

MagicTouch es un modelo de segmentación interactiva de imágenes desarrollado originalmente por Google y redistribuido por ThyaTechnology como parte de su demo móvil "Thya Mobile". El modelo permite seleccionar objetos en una imagen estática mediante puntos positivos (para incluir regiones) y puntos negativos (para excluir áreas no deseadas), generando una máscara de segmentación que puede exportarse como PNG con transparencia.

Técnicamente se trata de un bundle de MediaPipe (formato `.task`) que empaqueta un encoder y un decoder de 768 × 768 con cuantización INT8, diseñado para ejecución on-device sin necesidad de subir imágenes a un servidor. La redistribución de ThyaTechnology es una copia sin modificar del bundle LiteRT Community MagicTouch, con un tamaño de fichero de 30.525.312 bytes.

Su relevancia radica en que ofrece segmentación interactiva en dispositivo con un runtime ligero (MediaPipe Tasks Vision 1.4.0), lo que lo hace adecuado para aplicaciones móviles y web donde la privacidad y la latencia importan. No es un modelo de lenguaje ni un modelo fundacional: es una herramienta de visión por computador especializada y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de segmentación interactiva (MediaPipe Interactive Segmenter, MagicTouch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle MediaPipe `.task` (`interactive_segmentation.task`) |
| Resolucion de entrada | 768 × 768 |
| Tamano del fichero | 30.525.312 bytes |
| SHA-256 | `38431bc66b883404e8397f74c3579404315b9b52b04a46c6346fe906a7309b03` |
| Runtime | MediaPipe Tasks Vision 1.4.0 |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo sigue el esquema de segmentación interactiva basado en prompts: un encoder procesa la imagen de entrada a 768 × 768 y un decoder combina las características de la imagen con los puntos de interacción del usuario (positivos y negativos) para producir una máscara de segmentación. El bundle `.task` empaqueta ambos componentes (encoder y decoder) en un único fichero con cuantización INT8, optimizado para inferencia on-device.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes utilizadas, ni sobre si se aplicaron técnicas de ajuste fino con refuerzo o preferencias. La model card indica explícitamente que se trata de una copia sin modificar del bundle LiteRT Community MagicTouch y que todo el crédito corresponde a los autores originales de Google. No se documentan innovaciones técnicas adicionales más allá del propio esquema de segmentación interactiva con puntos positivos y negativos.

## Capacidades

- Segmentación interactiva de imágenes estáticas mediante puntos positivos (incluir objeto) y negativos (excluir regiones).
- Generación de máscaras de segmentación exportables como PNG con transparencia.
- Ejecución on-device sin subida de imágenes a servidor (privacidad y latencia reducida).
- Integración con el runtime MediaPipe Tasks Vision 1.4.0, compartido con otras tareas MediaPipe del mismo ecosistema.
- Procesamiento de imágenes a resolución 768 × 768 con cuantización INT8.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para segmentación.

## Casos de uso

- Edición de fotos en móvil: el usuario toca un objeto para seleccionarlo y añade puntos negativos para refinar el borde; el modelo devuelve una máscara que se exporta como PNG transparente para recortes o composiciones.
- Eliminación de fondos en aplicaciones de comercio electrónico: segmentar el producto en una foto de catálogo para generar una imagen con fondo transparente sin subir la imagen a un servidor.
- Herramientas de accesibilidad: permitir a usuarios con dificultades motoras seleccionar objetos con un solo toque en lugar de trazar contornos manualmente.
- Anotación rápida de datasets: generar máscaras iniciales para etiquetado de imágenes en pipelines de visión por computador, que luego se revisan y corrigen manualmente.
- Aplicaciones de realidad aumentada: aislar objetos en una escena capturada para superponer elementos virtuales sobre ellos en el dispositivo.
- Privacidad en aplicaciones médicas o sensibles: segmentar regiones de interés en imágenes sin enviar datos a la nube, gracias a la ejecución on-device con MediaPipe.
- Prototipado web/móvil: integrar la segmentación interactiva en demos o MVPs usando el runtime MediaPipe Tasks Vision sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el bundle ocupa 30,5 MB en disco con cuantización INT8, lo que sugiere un consumo de memoria muy reducido, apto para dispositivos móviles.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución on-device con MediaPipe, por lo que funciona en CPU y aceleradores móviles (GPU/NPU del dispositivo) sin requerir GPU de servidor.
- Cabe en GPU consumer: sí, por su tamaño reducido (30,5 MB) y cuantización INT8, aunque su destino principal son dispositivos móviles y navegadores.
- Opciones de despliegue: MediaPipe Tasks Vision 1.4.0 (runtime oficial), integración en apps Android/iOS y web mediante el ecosistema MediaPipe; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagicTouch (ThyaTechnology) | Segmentación interactiva MediaPipe | 768 × 768 | INT8 | Apache 2.0 | Hugging Face (bundle `.task`) |
| MediaPipe-InteractiveSegmenter-MagicTouch (litert-community) | Segmentación interactiva MediaPipe | 768 × 768 | INT8 | Apache 2.0 | Hugging Face (origen del bundle) |
| SAM (Segment Anything Model) | Segmentación interactiva con prompts | Variable | FP16/INT8 segun variante | Apache 2.0 (variantes) | Repositorios publicos |

La comparativa se limita a los datos disponibles: el modelo de ThyaTechnology es una copia sin modificar del bundle de litert-community, por lo que sus prestaciones son idénticas a las de este último. Frente a SAM, MagicTouch está optimizado para ejecución on-device con MediaPipe y un tamaño de 30,5 MB, mientras que SAM suele requerir más recursos y no está empaquetado como bundle MediaPipe. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo puede fusionar objetos cercanos en una sola máscara o perder detalles finos en los bordes, según advierte la propia model card.
- Es una copia sin modificar del bundle original de Google/litert-community; no hay mejoras ni ajustes por parte de ThyaTechnology.
- No es un modelo de lenguaje: no soporta texto, razonamiento, código ni capacidades multilingües.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo de segmentación, los errores se manifiestan como máscaras imprecisas en bordes y objetos pequeños.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del bundle original de litert-community y del runtime MediaPipe.
- La model card recomienda revisar los bordes antes de exportar el PNG transparente, lo que implica supervisión humana en flujos de producción.
- No se dispone de información sobre el dataset de entrenamiento ni sobre el rendimiento en dominios específicos (médico, satelital, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/magictouch
- Bundle original LiteRT Community MagicTouch: https://huggingface.co/litert-community/MediaPipe-InteractiveSegmenter-MagicTouch/tree/61de3ef0dcf18e1ad21636bb206439dff5cf516d
- Demo móvil de Thya: https://demo.thya-technology.com/mobile/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
