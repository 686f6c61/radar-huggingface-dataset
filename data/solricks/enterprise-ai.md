# SOLRICKS/enterprise-ai

## Resumen

SOLRICKS/enterprise-ai no es un modelo de lenguaje, sino un repositorio de código fuente de una aplicación de espacio de trabajo de IA orientada a despliegue local y on-premises. El proyecto, desarrollado por SOLRICKS, distribuye la versión v0.5.0 de la aplicación en un archivo ZIP y no incluye pesos de modelo: los modelos se instalan de forma independiente mediante un endpoint compatible, como Ollama. El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

La aplicación propone una interfaz de asistente de IA local con historial de conversación, streaming y selección de modelo, procesamiento de documentos, revisión de seguridad, espacios de trabajo con recuperación de conocimiento y agentes con herramientas vinculadas. Por su enfoque "model-agnostic", las capacidades reales dependen por completo del modelo que el usuario conecte y del hardware local, y no existe un endpoint de inferencia alojado.

Su relevancia actual es limitada y debe valorarse con cautela: se trata de una vista previa de desarrollo local (v0.5.0), no de un producto certificado de seguridad empresarial ni de un antivirus, y el propio autor advierte de que no está listo para producción ni para despliegue directo expuesto a internet. Requiere Python 3.12, un endpoint de modelo compatible y ClamAV para el escáner de archivos integrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos de modelo; es una aplicación) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (código de la aplicación); fuentes DejaVu incluidas con su propia licencia; activos de marca SOLRICKS separados |
| Formato de pesos | No disponible (distribuye código fuente, no pesos; archivo ZIP de la aplicación) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de modelo neuronal ni datos de entrenamiento, ya que no es un modelo entrenado sino una aplicación de software. Su diseño es "model-agnostic": se conecta a un endpoint de inferencia compatible (por ejemplo, Ollama) y la carga del modelo, la cuantización y el contexto dependen de la instancia instalada por el usuario.

La aplicación incorpora componentes de infraestructura local como backend FastAPI, integración con Ollama, escaneo de archivos mediante ClamAV, extracción de texto de documentos y adjuntos, y flujos de agentes con herramientas. No se ha documentado ningún tipo de entrenamiento, ajuste fino, RLHF ni técnica de decodificación especulativa o atención lineal. La descripción de la interfaz en la model card se presenta explícitamente como una vista previa ilustrativa con una conversación ficticia, no como un benchmark de inferencia en vivo.

## Capacidades

- Asistente de IA local con historial de conversación, streaming y selección de modelo.
- Adjuntos de documentos, código y medios, con extracción de texto y análisis visual dependiente del modelo elegido.
- Creación de archivos Excel, Word, PDF y código fuente.
- Traducción y conversión de documentos compatibles.
- Espacios de trabajo con recuperación de conocimiento, escaneo de archivos y control de acceso basado en roles.
- Agentes de IA con herramientas vinculadas y flujos de automatización.
- Revisión de seguridad y procesamiento de documentos en entorno on-premises.
- El soporte de tool calling, agentes multietapa y capacidades multilingües depende del modelo subyacente conectado, no está garantizado por la aplicación.

## Casos de uso

- Atención al cliente automatizada en entorno local: la aplicación gestiona conversaciones multi-turno con historial y streaming, conectada a un modelo servido en la infraestructura propia del cliente; la ventana de contexto efectiva dependerá del modelo configurado.
- Generación y conversión de documentos ofimáticos: creación de archivos Excel, Word y PDF junto con traducción y conversión de documentos compatibles, útil en tareas administrativas internas.
- Revisión de seguridad de archivos: la integración con ClamAV permite escanear archivos adjuntos antes de su procesamiento, adecuada para entornos con requisitos de control documental.
- Gestión de conocimiento empresarial: los espacios de trabajo con recuperación de conocimiento y control de acceso por roles permiten consultar documentación interna sin enviar datos a servicios en la nube.
- Agentes de automatización interna: agentes con herramientas vinculadas y flujos repetibles para tareas operativas, siempre que el modelo conectado soporte function calling.
- Procesamiento de adjuntos multimedia: extracción de texto de documentos y análisis visual según el modelo elegido, aplicable a clasificación preliminar de expedientes o material técnico.
- Asistente de desarrollo en local: adjuntos de código y generación de archivos fuente para prototipado en estaciones de trabajo con un endpoint Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la imagen de la interfaz es una vista previa ilustrativa y no una medición de inferencia en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo subyacente que se conecte, ya que el repositorio no incluye pesos.
- GPU recomendadas: no disponible; la aplicación no fija requisitos de GPU propias.
- Ejecución en GPU de consumo: posible únicamente si el modelo elegido entra en la GPU disponible; no hay datos específicos en la información facilitada.
- Software requerido: Python 3.12, un endpoint de modelo compatible (por ejemplo, Ollama) y ClamAV para el escáner de archivos integrado.
- Opciones de despliegue: aplicación local en Windows o Linux mediante el ZIP v0.5.0; inferencia delegada a Ollama u otro endpoint compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo de lenguaje con pesos publicados, por lo que no puede compararse en parámetros, contexto o benchmarks con otros modelos. Como referente de la misma categoría (interfaz local de IA con documentos y agentes), la alternativa más cercana sería un frontend como Open WebUI conectado a Ollama; la información disponible no permite comparación técnica cuantitativa.

| Proyecto | Tipo | Pesos incluidos | Licencia | Estado |
|---|---|---|---|---|
| SOLRICKS/enterprise-ai | Aplicación de IA local on-premises | No | MIT (código) | Vista previa v0.5.0 |
| Open WebUI | Interfaz de IA local | No | No disponible en esta ficha | No disponible |
| Ollama | Runtime de servido de modelos | No (descarga aparte) | No disponible en esta ficha | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no incluir modelo, los sesgos serán los del modelo que se conecte.
- Riesgo de alucinación: no evaluado; depende íntegramente del modelo subyacente y no se han publicado métricas.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo configurado.
- Licencia: el código de la aplicación es MIT, pero las fuentes DejaVu incluidas mantienen su propia licencia y los activos de marca SOLRICKS quedan fuera de la licencia del código. Los modelos de terceros conservan sus licencias respectivas.
- No es un producto certificado de seguridad empresarial ni un sustituto de antivirus.
- El propio autor indica que v0.5.0 no está lista para producción ni para despliegue directo expuesto a internet; requiere revisar documentación, permisos y supuestos de seguridad.
- No existe endpoint de inferencia alojado: todas las capacidades dependen de modelos instalados localmente y del hardware disponible.
- Requiere ClamAV para el escáner de archivos integrado, así que su ausencia limita esa función.
- La imagen de la interfaz es una vista previa ilustrativa con una conversación ficticia, no un benchmark ni una captura de inferencia real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SOLRICKS/enterprise-ai
- Repositorio en GitHub: https://github.com/SOLRICKS/enterprise-ai
- Sitio del autor: https://solricks.com/en
- Descarga de la aplicación v0.5.0 (ZIP): https://huggingface.co/SOLRICKS/enterprise-ai/resolve/main/enterprise-ai-v0.5.0.zip?download=true
