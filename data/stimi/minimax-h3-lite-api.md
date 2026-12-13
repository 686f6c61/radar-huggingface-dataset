# stimi/minimax-h3-lite-api

## Resumen

MiniMax H3 Lite (API) es una ficha de acceso gestionado al modelo de generación de vídeo MiniMax H3, publicada por el usuario `stimi` en Hugging Face. El repositorio no contiene pesos: es una model card que documenta cómo invocar el modelo a través de la API de apimodels.app bajo el identificador `minimax-h3-lite`, disponible desde agosto de 2026. El modelo subyacente es MiniMaxAI/MiniMax-H3, un modelo de pesos abiertos desarrollado por MiniMax que genera vídeo a partir de texto, imágenes de referencia y audio.

La propuesta de valor es la generación de vídeo con control fino sobre la identidad y la escena: acepta hasta 9 imágenes de referencia (personaje, vestuario, producto, localización), hasta 3 clips de audio (voz para lip-sync o música) y anclajes de primer y último fotograma. No admite vídeos de referencia, a diferencia de otras variantes de la familia, y el tiempo de generación es de minutos por clip.

Es relevante para equipos que necesitan integrar generación de vídeo con consistencia de personaje sin desplegar infraestructura propia, aunque con un coste por clip y una latencia que lo alejan de casos interactivos. La información técnica sobre arquitectura, parámetros y entrenamiento del modelo base no está disponible en esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio API, sin pesos locales) |
| Idiomas soportados | en |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base MiniMax-H3 en la información proporcionada: no se detalla si es un transformer de difusión, un modelo híbrido ni su configuración de atención. Tampoco se especifican el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica relevante es funcional: el modelo acepta entradas multimodales (texto, imágenes de referencia y audio de referencia) y produce vídeo con audio nativo, incluyendo sincronización labial cuando se proporciona una pista de voz. La variante servida por apimodels.app se distingue de otras de la familia por no aceptar vídeos de referencia y por un tiempo de generación de minutos por clip.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts descriptivos de planos, duración y estilo.
- Generación de vídeo guiada por imágenes de referencia (reference-to-video): hasta 9 imágenes para fijar identidad de personaje, vestuario, localización o producto, referenciadas en el prompt como "Picture 1", "Picture 2", etc.
- Generación de vídeo a partir de una imagen inicial (image-to-video) y anclaje de primer y último fotograma para controlar el arranque y el cierre del plano.
- Audio de referencia: hasta 3 clips, usados para lip-sync de una línea de voz o para que el sujeto se mueva al ritmo de una música, referenciados como "Audio 1", etc.
- Audio nativo generado junto al vídeo (ambiente, efectos), según se describe en los ejemplos de la model card.
- Salida en resolución 768p, relación de aspecto 16:9 y duraciones de 12 a 15 segundos en los ejemplos publicados.
- Soporte de prompts largos y estructurados con desglose temporal por segundos, indicaciones de cámara, foco y actuación.
- No soporta vídeos de referencia en esta variante.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes, por tratarse de un modelo generativo de vídeo.

## Casos de uso

- Prototipado de anuncios con personaje consistente: usar 3-4 imágenes de referencia (rostro, vestuario, producto, localización) para generar un plano de 12 segundos que mantenga la identidad del personaje entre tomas, útil para pruebas de concepto antes de una producción real.
- Doblaje y lip-sync de línea de voz: proporcionar una imagen de rostro, una imagen de escena y un clip de audio con la locución para obtener un plano hablado sincronizado, aplicable a localización de contenido o a avatares de marca.
- Previsualización de guion gráfico (animatic): convertir descripciones por segundos en clips de 12-15 segundos para validar ritmo, encuadre y actuación antes de rodar.
- Generación de contenido para redes sociales: clips cortos en 16:9 con audio ambiente nativo a un coste por clip documentado (0,24 USD por 12 s con cuatro referencias; 0,30 USD por 15 s con audio), adecuado para volúmenes moderados.
- Creación de escenas de producto: fijar el producto con una imagen de referencia y describir cámara y luz para obtener planos publicitarios con el objeto consistente.
- Integración en pipelines de contenido vía API: llamar al endpoint desde un backend para encolar generaciones por lotes, dado que la latencia es de minutos y el flujo es asíncrono por naturaleza.
- Exploración artística con control de primer y último fotograma: anclar dos imágenes para crear transiciones o bucles entre estados de una escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia local: no aplicable. El repositorio no contiene pesos y el acceso es exclusivamente mediante la API de apimodels.app.
- VRAM estimada: no disponible, al no poder ejecutarse localmente con la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llamada HTTP a la API de apimodels.app con clave de API; también ejecutable desde el navegador mediante la integración en Replicate indicada en la model card.
- Latencia: de minutos por clip según la propia documentación.
- Throughput: no disponible.
- Coste documentado: 0,24 USD por un clip de 12 s a 768p en 16:9 con 4 imágenes de referencia; 0,30 USD por un clip de 15 s con 2 imágenes y 1 clip de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 Lite (esta API) | no disponible | no disponible | texto, hasta 9 imágenes, hasta 3 audios, primer/último fotograma; sin vídeo de referencia | minimax-h3-community-license-agreement | API de apimodels.app |
| MiniMax H3 (pesos abiertos, modelo base) | no disponible | no disponible | no detallado en la información disponible | minimax-h3-community-license-agreement | pesos abiertos en Hugging Face |
| MiniMax H3 Lite oficial de MiniMax | no disponible | no disponible | no detallado | no disponible | producto separado de MiniMax |

No se dispone de datos de benchmarks ni de especificaciones técnicas de los modelos comparados en la información proporcionada, por lo que la comparación se limita a entradas admitidas, licencia y canal de disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una model card de un servicio API; no es posible inspeccionar, modificar ni ejecutar el modelo localmente a partir de este repositorio.
- No es el H3 Lite oficial de MiniMax: la model card advierte explícitamente de que se trata de una línea servida por apimodels.app, con diferencias funcionales (no acepta vídeos de referencia).
- Idiomas: solo se declara inglés (`en`), lo que limita prompts y audio en castellano.
- Latencia de minutos por clip: incompatible con casos de uso interactivos o de tiempo real.
- Coste por clip: el precio escala con la duración y el número de referencias; conviene presupuestar antes de integrar en producción.
- Duración limitada: los ejemplos publicados son de 12 y 15 segundos; no se documentan duraciones máximas.
- Riesgo de inconsistencia de identidad y de artefactos en planos largos o con muchas referencias; la propia model card enfatiza el bloqueo de identidad mediante referencias, lo que sugiere que sin ellas la consistencia no está garantizada.
- Riesgo de alucinación visual y de desviación del prompt en indicaciones temporales complejas (desglose por segundos, cambios de foco).
- Contenido generado sintético: los personajes de los ejemplos son ficticios y generados por IA; en producción conviene etiquetar el contenido como sintético.
- Licencia: `minimax-h3-community-license-agreement`; deben revisarse las condiciones del acuerdo comunitario antes de cualquier uso comercial, incluidos los términos de atribución y las restricciones de uso aceptable.
- Sesgos: no se documentan sesgos conocidos en la información disponible; cabe esperar los sesgos propios de los datos de entrenamiento del modelo base, no detallados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stimi/minimax-h3-lite-api
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Página del modelo en apimodels.app: https://apimodels.app/models/minimax-h3-lite
- Referencia de la API: https://apimodels.app/docs/minimax-h3-lite
- Obtención de clave de API: https://apimodels.app/console/api-keys
- Ejecución en navegador (Replicate): https://replicate.com/stimqq/minimax-h3-lite
