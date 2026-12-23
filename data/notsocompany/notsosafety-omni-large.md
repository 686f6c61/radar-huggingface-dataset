# NotSoCompany/notsosafety-omni-large

## Resumen

NotSoSafety Omni Large es un paquete de modelos de moderación de contenido multimodal distribuido por NotSoCompany bajo el nombre `notsosafety-omni-large`. No es un único modelo de lenguaje, sino un bundle que combina tres componentes especializados: un clasificador visual de 384 píxeles con 30 etiquetas por imagen o fotograma de vídeo, un modelo de texto con 19 etiquetas y un modelo de audio con 8 etiquetas de eventos. El SDK permite escanear localmente imágenes, fotogramas muestreados de vídeo, mensajes, pies de foto y eventos de audio.

El repositorio de Hugging Face no contiene los pesos directamente, sino datos de configuración y políticas (`config.json`, `thresholds.json`); el SDK descarga los pesos desde los repositorios de componentes enlazados, con revisión, tamaño y digest SHA-256 fijados. Los tres componentes en CPU suman 1749,9 MB en total (sin contar el paquete Python, herramientas opcionales ni modelos OCR). La licencia es Apache 2.0.

Su relevancia radica en que ofrece moderación multimodal local y reproducible en CPU, sin depender de servicios en la nube, con umbrales configurables por componente y etiqueta (`standard`, `relaxed`, `strict`) y exportaciones ONNX ya calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificadores multimodales exportados a ONNX; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (Vision Large y Text Base en CPU), FP32 (Audio Base); exportaciones FP16 alternativas mencionadas en el catalogo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (pesos alojados en repositorios de componentes; este repo contiene configuracion y politicas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de los componentes (tipo de red, capas, mecanismo de atencion) ni sobre el proceso de entrenamiento, el volumen de datos o el uso de tecnicas como RLHF o DPO. La model card remite a los repositorios de componentes enlazados para consultar datos de entrenamiento, evaluacion y atribucion.

Lo que si se detalla es la composicion del bundle y su despliegue: Vision Large procesa imagenes a 384 píxeles y emite 30 etiquetas visuales por imagen o fotograma muestreado (467,1 MB en INT8); Text Base emite 19 etiquetas (938,6 MB en INT8); Audio Base emite 8 etiquetas de eventos de audio (344,2 MB en FP32). Los grafos ONNX devuelven probabilidades calibradas y el SDK aplica ademas reglas de contexto y seguridad, de modo que una puntuacion individual no explica por si sola una decision. Cada entrada de `config.json` fija revision, tamano de fichero y digest SHA-256 para garantizar reproducibilidad.

## Capacidades

- Clasificacion visual de contenido: 30 etiquetas por imagen o fotograma de video muestreado, con resolucion de entrada de 384 píxeles.
- Clasificacion de texto: 19 etiquetas sobre mensajes y pies de foto.
- Deteccion de eventos de audio: 8 etiquetas sobre clips de audio (sin transcripcion).
- Escaneo multimodal combinado: el metodo `scanner.scan("photo.jpg", text="...")` analiza imagen y texto de forma conjunta.
- Decisiones con cobertura explicita: cada resultado incluye `decision` y estado de cobertura por modalidad (`result.coverage.text.status`).
- Umbrales configurables por componente y etiqueta: perfiles `standard`, `relaxed` y `strict`.
- Ejecucion local en CPU y modo offline mediante `scanner.prefetch()` y `local_files_only=True`.
- Inspeccion previa de modelos seleccionados con `scanner.plan()`.
- Descarga bajo demanda por componente: un escaneo solo de texto requiere unicamente el componente Text.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Moderacion de imagenes subidas por usuarios: el componente Vision Large clasifica cada imagen en 30 etiquetas y devuelve una decision con cobertura, adecuado para filtrar contenido en plataformas con requisitos de privacidad que impiden enviar imagenes a la nube.
- Moderacion de comentarios y mensajes: Text Base evalua 19 etiquetas sobre texto; al ser el componente mas pesado (938,6 MB), puede desplegarse de forma aislada si solo se moderan mensajes.
- Revision de pies de foto junto a la imagen: `scanner.scan("photo.jpg", text="...")` combina ambas modalidades, util para detectar contextos donde el texto agrava o matiza el riesgo de la imagen.
- Moderacion de video por fotogramas muestreados: el SDK procesa fotogramas muestreados con las mismas 30 etiquetas visuales; apto para pre-filtrado de contenido en pipelines de subida, teniendo en cuenta que los eventos cortos pueden escaparse.
- Deteccion de eventos de audio en clips: Audio Base emite 8 etiquetas de eventos, util para senalizar audio problematico en llamadas o grabaciones sin necesidad de transcripcion.
- Despliegue offline en entornos aislados: con `scanner.prefetch()` y `local_files_only=True` el escaneo funciona sin conexion, adecuado para instalaciones on-premise con datos sensibles.
- Ajuste de sensibilidad por caso de uso: los perfiles `relaxed` y `strict` permiten calibrar falsos positivos frente a falsos negativos segun el dominio, por ejemplo moderacion infantil (strict) frente a foros tecnicos (relaxed).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los componentes estan disenados para ejecucion en CPU en INT8/FP32.
- Huella en disco: 1749,9 MB para los tres componentes en CPU (467,1 MB Vision Large, 938,6 MB Text Base, 344,2 MB Audio Base), sin contar el paquete Python, herramientas opcionales ni modelos OCR.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU (`device="cpu"`).
- Cabe en cualquier equipo con ~1,8 GB de espacio libre y CPU; no se requieren GPU de consumo.
- Opciones de despliegue: SDK Python `notsosafety[standard]` con backend ONNX; el catalogo menciona exportaciones FP16 alternativas y tamanos de modelo seleccionables con `vision=`, `text=` y `audio_events=`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de moderacion de contenido.

## Limitaciones y advertencias

- Los fotogramas de video muestreados pueden pasar por alto eventos breves.
- Las puntuaciones de audio en clips con relleno (padding) pueden diferir de las usadas para fijar los umbrales.
- Las puntuaciones de eventos de audio no proporcionan transcripcion.
- Una puntuacion individual no explica por si sola una decision: el SDK aplica reglas de contexto y seguridad adicionales.
- Se recomienda revisar la cobertura junto a cada decision y probar la configuracion elegida con medios representativos de la aplicacion.
- Los resultados inciertos deben revisarse manualmente.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar avisos de licencia y atribucion.
- El repositorio no contiene los pesos: requiere acceso a los repositorios de componentes enlazados y verificacion de digests para reproducibilidad.
- No se documentan sesgos conocidos ni tasas de alucinacion (el modelo no genera texto).

## Enlaces

- Repositorio principal: https://huggingface.co/NotSoCompany/notsosafety-omni-large
- Vision Large: https://huggingface.co/NotSoCompany/notsosafety-vision-large/tree/5f6281b8a7bd7fef1bbf2c232a2cfacf7f188372
- Text Base: https://huggingface.co/NotSoCompany/notsosafety-text-base/tree/66b3b2af743c1a792fc1991328b712ba2b80750c
- Audio Base: https://huggingface.co/NotSoCompany/notsosafety-audio-base/tree/494524e6926aa48a57ba6bc66ab063dae1df2163
- Configuracion: https://huggingface.co/NotSoCompany/notsosafety-omni-large/blob/main/config.json
- Umbrales: https://huggingface.co/NotSoCompany/notsosafety-omni-large/blob/main/thresholds.json
- Licencia: https://huggingface.co/NotSoCompany/notsosafety-omni-large/blob/main/LICENSE
