# SchoolOfFreelancing/School-Of-Freelancing

## Resumen

La entrada `SchoolOfFreelancing/School-Of-Freelancing` de Hugging Face no contiene un modelo de inteligencia artificial: es un repositorio estático (sdk: static) que aloja la base de conocimiento y el catálogo de servicios de SOF (School Of Freelancing), un instituto de formación online fundado el 2 de febrero de 2015 por Karim (Masum) que imparte cursos en directo 1 a 1 sobre Linux, VoIP, DevOps e IA aplicada al freelancing, además de servicios de soporte de infraestructura a precio fijo.

El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que confirma que no incluye pesos, tokenizador ni código de inferencia. Su contenido es una model card con enlaces a la web oficial, el catálogo de 21 cursos y 24 servicios de soporte, y datos de contacto.

Es relevante únicamente como caso de uso de Hugging Face como plataforma de publicación de sitios estáticos, no como recurso para evaluar capacidades de un modelo. Cualquier ficha técnica de arquitectura, parámetros o rendimiento no aplica en este caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es un sitio estático) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio se publica con el SDK `static` de Hugging Face Spaces, es decir, sirve contenido HTML y recursos estáticos. La model card describe la actividad de SOF: formación online en directo 1 a 1 mediante compartición de pantalla sobre servidores Linux en la nube, con un catálogo de 21 cursos (Linux, Docker, GitLab, GitHub, FusionPBX, GOautodial, Jasmin SMS Gateway, Twilio, Telnyx, LocalAI, OpenAI, Claude, Hermes Agent, OpenClaw, ZeroClaw, entre otros) y 24 servicios de soporte de proyectos a precio fijo con SLA propio por servicio.

No se documenta ningún conjunto de datos, técnica de alineación (RLHF, DPO) ni innovación técnica de inferencia, porque el artefacto no es un modelo.

## Capacidades

- No ofrece capacidades de generación de texto, razonamiento, código, matemáticas ni visión: no hay pesos ni pipeline de inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües evaluables.
- Su función real es servir como base de conocimiento y catálogo enlazado de la web de SOF: páginas de cursos, servicios, sedes por país (20), centro de recursos (9) y sección legal y de cumplimiento (5).
- Incluye datos de contacto y soporte: correo `support@schooloffreelancing.com`, WhatsApp `+8801748973769` y atención 24/7 de lunes a domingo.
- La model card declara una valoración de 5,0 sobre 5,0 en 36 reseñas de Google, dato aportado por el autor y no verificado de forma independiente.

## Casos de uso

- Publicación de un sitio estático en Hugging Face Spaces: el repositorio puede desplegarse con el SDK `static` para servir el catálogo de cursos y servicios sin backend ni GPU.
- Catálogo enlazado para formación: un desarrollador que quiera localizar formación 1 a 1 sobre Linux, Docker o gateways VoIP puede usar la model card como índice de los 21 cursos disponibles.
- Directorio de servicios de soporte de infraestructura: las 24 entradas de soporte a precio fijo (Linux Server Support, Docker, GitLab, FusionPBX, Jasmin SMS Gateway, LocalAI, etc.) sirven como referencia para contratar asistencia con SLA declarado.
- Punto de entrada para soporte 24/7: los datos de contacto permiten derivar consultas a correo o WhatsApp sin intermediación técnica.
- Material de referencia para evaluar proveedores de formación: la sección legal y de cumplimiento (5 páginas) y la verificación de credenciales del mentor permiten comprobar la identidad del instructor.
- Ejemplo didáctico de estructura de model card: el README ilustra el uso de front matter YAML (`title`, `emoji`, `sdk`, `license`) para configurar un Space estático, útil como plantilla para otros repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no existen métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni pipeline de ejecución.
- GPU recomendadas: no aplica; el Space es estático y no requiere acelerador.
- Ejecución en GPU de consumo: no aplica.
- Despliegue: Hugging Face Spaces con SDK `static`; también puede servirse como sitio HTML en cualquier servidor web estático.
- Latencia y throughput: no disponibles; no hay inferencia que medir.
- Almacenamiento: el tamaño del repositorio es de 0,0 GB, por lo que el requisito de disco es despreciable.

## Comparativa con modelos similares

No disponible. No existe un modelo comparable porque el artefacto no es un modelo de lenguaje, sino un sitio estático con fines de catálogo y formación. Compararlo con modelos de la misma categoría (LLM de tamaño similar) no tendría sentido técnico.

## Limitaciones y advertencias

- No es un modelo de IA: no debe etiquetarse ni evaluarse como tal en pipelines de selección de modelos.
- La licencia GPL-3.0 es copyleft y puede imponer obligaciones de distribución de código fuente si se reutiliza contenido del repositorio en obras derivadas; conviene revisar su compatibilidad antes de un uso comercial.
- Los datos de la model card (fundación en 2015, valoración 5,0/5,0 con 36 reseñas, catálogo de 21 cursos y 24 servicios) proceden del propio autor y no están verificados de forma independiente.
- El repositorio registra 0 descargas y 1 like, lo que indica una adopción mínima y ausencia de validación por parte de la comunidad.
- No hay información sobre idiomas soportados ni sobre el contenido efectivo de las páginas enlazadas.
- Riesgo de alucinación: no aplica al no haber generación de texto; el riesgo se traslada a la exactitud de los precios y SLA enlazados, que la model card indica que varían por servicio y deben consultarse en cada página.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SchoolOfFreelancing/School-Of-Freelancing
- Web oficial: https://schooloffreelancing.com/
- Cursos de formación (21): https://schooloffreelancing.com/freelancing-training
- Servicios de soporte de proyectos (24): https://schooloffreelancing.com/project-support
- Sedes por país (20): https://schooloffreelancing.com/locations
- Centro de recursos (9): https://schooloffreelancing.com/resource-center
- Sobre nosotros: https://schooloffreelancing.com/about-us
- Contacto: https://schooloffreelancing.com/contact-us
- Legal y cumplimiento (5): https://schooloffreelancing.com/legal
- Verificación de credenciales del mentor: https://schooloffreelancing.com/legal/credential-verification
- Testimonios y reseñas: https://schooloffreelancing.com/resource-center/testimonials
