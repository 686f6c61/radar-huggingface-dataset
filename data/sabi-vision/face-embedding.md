# sabi-vision/face-embedding

## Resumen

SabiVision face-embedding (MOD-05-embed) es un modelo de extracción de embeddings faciales desarrollado por sabi-vision como parte del sistema SabiVision, una aplicación de visión asistiva para personas ciegas o con discapacidad visual construida con Flutter y modelos de ML en dispositivo. El modelo se distribuye en formato TFLite y está pensado para ejecutarse localmente en Android, sin depender de servicios en la nube.

La arquitectura declarada es MobileFaceNet, una red neuronal convolucional ligera diseñada para reconocimiento facial en dispositivos móviles. El modelo ha sido sometido a destilación de conocimiento y cuantización, según las etiquetas de la model card, para reducir su huella computacional y de memoria. La versión publicada es la 1.0.0, con un checksum SHA-256 verificado para el archivo TFLite.

Su relevancia radica en el contexto de aplicación: un componente embebido de baja latencia y tamaño reducido para tareas de identificación de personas en un asistente de accesibilidad, con licencia Apache 2.0 que permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | cuantización aplicada según tags de la model card; nivel exacto no disponible |
| Idiomas soportados | en (etiqueta de la model card; no aplica a un modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite |
| Dimension de embedding | no disponible |
| Version | 1.0.0 |
| Checksum SHA-256 | be4bc7cfc53f7bc336d0f28b1ab92535f618c913a422b683210750f6b5354854 |

## Arquitectura y entrenamiento

El modelo emplea MobileFaceNet, una variante compacta de red convolucional para reconocimiento facial orientada a dispositivos móviles. La model card indica que se ha aplicado destilación de conocimiento y cuantización, técnicas habituales para comprimir modelos de visión manteniendo la calidad de los embeddings. No se especifican el número de parámetros, la resolución de entrada, la dimensión del vector de embedding ni el conjunto de datos de entrenamiento.

No se proporciona información sobre el proceso de entrenamiento: ni número de tokens o imágenes, ni composición del dataset, ni si se emplearon técnicas de aumento de datos o pérdidas específicas (por ejemplo, ArcFace o CosFace). Tampoco se detalla el pipeline de destilación ni el esquema de cuantización (entero de 8 bits, float16, etc.).

## Capacidades

- Extracción de embeddings faciales a partir de imágenes, para tareas de verificación e identificación de personas.
- Ejecución en dispositivo en Android mediante TFLite y el paquete tflite_flutter.
- Integración en aplicaciones Flutter con verificación de integridad mediante checksum SHA-256 antes de cargar o sustituir el modelo.
- Diseñado para visión asistiva: reconocimiento de personas en un sistema de accesibilidad para usuarios ciegos o con discapacidad visual.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de audio.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.

## Casos de uso

- Reconocimiento de personas en aplicaciones de accesibilidad: el modelo genera un embedding del rostro capturado por la cámara y lo compara con una base de embeddings almacenada localmente para anunciar al usuario quién está delante, sin enviar imágenes a servidores externos.
- Verificación de identidad en dispositivo: en escenarios de control de acceso o confirmación de identidad en Android, el embedding permite comparar dos capturas mediante similitud coseno con latencia baja y sin conexión.
- Aplicaciones Flutter con modelos hot-swappable: el checksum SHA-256 publicado permite validar la integridad del archivo TFLite antes de activarlo o reemplazarlo, lo que facilita actualizaciones seguras del modelo en producción.
- Asistente de memoria social para usuarios con discapacidad visual: almacenar embeddings de familiares y conocidos para que la aplicación recuerde y nombre a las personas reconocidas en encuentros posteriores.
- Prototipado de sistemas de visión asistiva en investigación: al ser un modelo TFLite ligero con licencia Apache 2.0, sirve como componente base para experimentar con pipelines de reconocimiento facial en móvil.
- Integración en pipelines de CI/CD de aplicaciones Android: el checksum y la versión declarados permiten automatizar pruebas de integridad y regresión del modelo dentro del ciclo de publicación de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo TFLite para móvil, se ejecuta en CPU/GPU/NPU del dispositivo Android con un consumo de memoria reducido, pero no se publican cifras.
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en dispositivo Android); no se documentan requisitos para GPU de escritorio o servidor.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: TFLite en Android mediante tflite_flutter (Flutter); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabiVision face-embedding | MobileFaceNet | no disponible | TFLite | Apache 2.0 | Hugging Face (sabi-vision/face-embedding) |
| MobileFaceNet (referencia original) | MobileFaceNet | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Alternativas de reconocimiento facial en movil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero los modelos de reconocimiento facial son sensibles a sesgos de género, edad y etnia según los datos de entrenamiento, que aquí no se detallan.
- Riesgo de alucinación no aplica en el sentido habitual (no es un modelo generativo), pero sí existe riesgo de falsos positivos y falsos negativos en la comparación de embeddings.
- No se especifican limitaciones de contexto ni de idioma; la etiqueta "en" de la model card no describe el comportamiento de un modelo de visión.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveat para producción: la model card no documenta la dimensión del embedding, el umbral de similitud recomendado, la resolución de entrada ni el rendimiento en condiciones reales; estos datos deben validarse antes de desplegar el modelo.
- El modelo está orientado exclusivamente a Android/Flutter con TFLite; no se documenta soporte para otras plataformas.
- La fecha de publicación indicada (2026) y el bajo número de descargas (66) sugieren un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sabi-vision/face-embedding
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
