# pinaltech/echo-replies

## Resumen

Echo Replies es un clasificador ligero de respuestas rápidas para correo electrónico desarrollado por pinaltech, pensado para alimentar la función "Sugerir respuestas" de la aplicación Picacho. En lugar de generar texto libre, el modelo selecciona entre 59 respuestas redactadas manualmente en 37 idiomas (38 códigos, con chino simplificado y tradicional) la más adecuada para el mensaje recibido. El resultado es una sugerencia breve y natural, como "That works for me" ante una convocatoria de reunión o "Das passt mir" en alemán.

Técnicamente no es un transformer generativo, sino una red neuronal de tipo bolsa de características (*feature hashing*): extrae palabras, prefijos, bigramas, conceptos de un léxico multilingüe de 41 conceptos y unas 4.985 raíces, marcadores de pregunta, etiquetas de asunto y metadatos de mensaje, los proyecta en 131.072 cubos y los agrega en 64 unidades ocultas antes de aplicar un softmax sobre las 59 respuestas más la clase "none". Con 8.392.572 parámetros y un archivo de 8,93 MB, el modelo puede ejecutarse localmente en el dispositivo cada vez que se abre un correo, sin enviar contenido a servidores externos.

Su relevancia actual reside en el enfoque: demuestra que muchas tareas de asistencia en correo no requieren LLM, y que un modelo minúsculo, entrenado con datos sintéticos y verificado por SHA-256 en la descarga, ofrece privacidad, latencia mínima y comportamiento auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de bolsa de características con hashing (feature hashing), 131.072 cubos, 64 unidades ocultas y softmax sobre 60 clases (59 respuestas + "none") |
| Parametros totales | 8.392.572 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de tokens: trunca el cuerpo a 4.000 caracteres, procesa las primeras 160 palabras y primeras 80 raíces de prefijo del cuerpo, más hasta cuatro líneas de pregunta |
| Tipos de cuantizacion | Embedding almacenado en enteros de 8 bits con una escala por fila (formato PICAWHN1); fichero de 8,93 MB |
| Idiomas soportados | 37 idiomas (38 códigos): inglés, español, alemán, francés, portugués, italiano, neerlandés, sueco, danés, noruego, polaco, ruso, ucraniano, checo, eslovaco, croata, búlgaro, rumano, húngaro, finés, griego, turco, árabe, persa, hebreo, hindi, bengalí, indonesio, malayo, vietnamita, tailandés, japonés, chino simplificado y tradicional, coreano, tagalo, suajili y catalán |
| Licencia | MIT |
| Formato de pesos | Binario propio (`replies-v2.bin`, formato PICAWHN1) |

## Arquitectura y entrenamiento

El modelo se organiza en cinco etapas. Primero, una fase de limpieza del cuerpo del correo que recorta la firma del remitente, los pies móviles tipo "Sent from my iPhone" y el original reenviado o citado (separadores como `-----` o `_____`, fórmulas como "On ... wrote:", "Am ... schrieb:", "Le ... a écrit:" o "El ... escribió:"), elimina las líneas citadas con `>` y limita el texto a 4.000 caracteres. Segundo, la tokenización reutiliza el modelo de códigos de inicio de sesión de Picacho: secuencias de letras, marcas diacríticas y dígitos en minúscula, con los sistemas de escritura sin espacios divididos en pares de caracteres. Tercero, se extraen características del asunto (palabras, prefijos de 4 caracteres `SP:` y bigramas `SB:`) y del cuerpo (palabras, primeras 160; prefijos `BP:`, primeros 80; bigramas `BB:`), además de palabras, prefijos y conceptos de hasta cuatro líneas de pregunta (marcadas por `?`, `？`, `؟`, `¿`, `;` y el signo griego `;`), palabras y conceptos de la última línea sustantiva de cierre (`LW:`, `LC:`), conceptos del léxico `lexicon.json` (41 conceptos, unas 4.985 raíces en los 38 idiomas), contadores de preguntas, marcas de interrogación en el asunto, exclamaciones, longitud del cuerpo, etiquetas de asunto (`re`, `fwd`, `repotag`, `tag`), marcas de hilo citado, horas, URL, importes, porcentajes, números `#123`, códigos numéricos aislados, palabras en mayúsculas del asunto y grupos de emojis. Todo se aplica con hash a 131.072 cubos (`1 << 17`). Cuarto, las características se suman en 64 unidades ocultas y una softmax produce la distribución sobre las 59 respuestas más "none". Quinto, la lógica de sugerencia descarta "none", toma como máximo cuatro respuestas con probabilidad mínima del 3 %, detecta el idioma por el alfabeto, las palabras funcionales (`stopwords.json`) y letras distintivas (ñ, ø, ő, ș), y recurre al idioma del sistema o al inglés si no puede determinarlo.

El entrenamiento utiliza datos exclusivamente sintéticos generados por scripts (`languages.py`, `phrases_a.py`–`phrases_d.py`, `phrases_extra_en.py`, `phrases_extra_west.py`, `phrases_extra_east.py`, `phrases_extra_global.py`, `data_auto.py`, `data_hard.py` y `data.py`); no hay correo real en el conjunto. Los datos humanos cubren 33 situaciones en los 38 idiomas, con 8.844 plantillas de situación (18 por situación en inglés y 6–8 por situación en los otros 37 idiomas), incluyendo correo formal de negocio, entre compañeros, de amistad y familia, móvil telegráfico, preguntas implícitas sin `?`, preámbulos de contexto, pares compuestos, asuntos específicos por situación, colas de respuesta citadas y casos difíciles con vocabulario transaccional. Los datos automáticos (`none`) cubren 14 categorías de correo no respondible en inglés: pedidos, envíos, reembolsos, recibos, códigos OTP/2FA y seguridad, boletines, promociones y carritos, notificaciones de GitHub/Jira/calendario, alertas sociales, respuestas automáticas de ausencia, tickets de soporte y rebotes. No se documenta el uso de RLHF o DPO; el ajuste de preferencias se realiza en el cliente mediante refuerzo local: cada elección del usuario multiplica la probabilidad de esa respuesta hasta tres veces y las respuestas rechazadas con "No sugerir esto" dejan de ofrecerse.

## Capacidades

- Sugerencia de respuestas cortas de correo, entre una y cuatro por mensaje, en el idioma detectado del mensaje entrante.
- Detección de correos que no requieren respuesta ("none"): pedidos, envíos, reembolsos, recibos, códigos OTP/2FA, boletines, promociones, notificaciones de repositorios y calendario, alertas sociales, respuestas de ausencia, tickets y rebotes.
- Filtros adicionales del cliente: descarta direcciones tipo `no-reply@`, listas de correo con cabecera `List-Unsubscribe`, códigos de inicio de sesión, recibos, actualizaciones de paquetes, borradores y correo enviado.
- Detección de idioma por alfabeto, palabras funcionales y letras distintivas, con reserva al idioma del sistema o al inglés.
- Extracción de conceptos multilingües (41 conceptos, unas 4.985 raíces) sobre asunto, cuerpo, líneas de pregunta y línea de cierre.
- Reconocimiento de metadatos: horas, URL, importes monetarios, porcentajes, números `#123`, códigos numéricos, etiquetas de asunto `re`/`fwd`, marcas de hilo citado y grupos de emojis.
- Personalización local por retroalimentación implícita (elección) y explícita (descarte), almacenada en el dispositivo y borrable desde ajustes.
- Ejecución 100 % en local dentro de la aplicación Picacho mediante el runtime propio `NativeTagger` (`src/manage/local_ai/runtime.rs`), con verificación de tamaño y SHA-256 tras la descarga.
- No incluye generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Sugerencia integrada en clientes de correo: al abrir un mensaje, el modelo propone hasta cuatro respuestas en el idioma del remitente y elegir una inicia un borrador con la frase ya escrita; el coste de cómputo es despreciable porque el fichero pesa 8,93 MB y la inferencia es una suma de características.
- Clasificación de correo no accionable: el cliente descarta automáticamente correos transaccionales (pedidos, recibos, OTP) antes de mostrar sugerencias, reduciendo distracciones en bandejas saturadas.
- Escritorios de atención al cliente multilingües: un agente que recibe consultas en alemán, hindi o polaco obtiene propuestas en la misma lengua sin revisar manualmente el catálogo, útil en equipos con cobertura lingüística parcial.
- Aplicaciones de correo con privacidad estricta: el procesamiento completo ocurre en el dispositivo y el historial de preferencias no sale de él, lo que encaja en despliegues orientados al RGPD o a entornos sin conexión.
- Correo móvil con respuestas rápidas: el modelo cabe en cualquier terminal y la inferencia se ejecuta al abrir el mensaje, sin latencia de red, con la ventana acotada a 4.000 caracteres de cuerpo y las primeras 160 palabras.
- Automatización de filtros para equipos de desarrollo: las etiquetas `re`, `fwd`, marcas de hilo citado, URL y números `#123` permiten discriminar notificaciones de repositorio o tickets de correo humano y elegir el tratamiento adecuado.
- Evaluación comparativa de modelos ligeros frente a LLM: sirve como caso de estudio de un clasificador de 8,4 millones de parámetros que sustituye a un generador en una tarea acotada, con un catálogo de salidas humanas y auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB. El fichero de pesos ocupa 8,93 MB y los pesos están almacenados en 8 bits con escala por fila; la memoria de trabajo se limita a las estructuras de 131.072 cubos y 64 unidades ocultas, cuya huella exacta no está documentada.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU dentro de la aplicación de correo. No hay recomendaciones de A100, H100 ni RTX 4090 documentadas.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU dedicada, dado su tamaño.
- Opciones de despliegue: runtime propio de Picacho (`NativeTagger` en `src/manage/local_ai/runtime.rs`) con los artefactos binarios `replies-v2.bin`, `catalog.json`, `lexicon.json` y `stopwords.json`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card indica que el modelo es lo bastante pequeño y rápido para ejecutarse cada vez que se abre un mensaje, pero no ofrece cifras.

## Comparativa con modelos similares

No se conocen modelos públicos directamente comparables en la información disponible: se trata de un clasificador de respuestas de correo con catálogo cerrado, empaquetado como artefacto binario específico de una aplicación. Frente a alternativas genéricas:

| Modelo | Parámetros | Contexto | Licencia | Ejecución local | Enfoque |
|---|---|---|---|---|---|
| pinaltech/echo-replies | 8,39 M | 4.000 caracteres de cuerpo | MIT | Sí, runtime propio (NativeTagger) | Clasificación sobre 59 respuestas en 37 idiomas |
| Modelos generativos orientados a correo (p. ej. ajustes de instruct de 7B o más) | Miles de millones | Decenas de miles de tokens | Variable según familia | Sí, con runtime estándar (vLLM, llama.cpp, Ollama) | Generación de texto libre; latencia y huella mucho mayores |
| Sugerencias de respuesta basadas en reglas | No aplica | No aplica | Propia | Sí | Plantillas por palabras clave; menor robustez ante variación lingüística |

No se dispone de datos de rendimiento que permitan comparar tasas de acierto entre estas opciones.

## Limitaciones y advertencias

- No genera texto libre: todas las sugerencias provienen de un catálogo cerrado de 59 frases, por lo que no puede redactar respuestas específicas fuera de esas plantillas.
- Las traducciones del catálogo no han sido revisadas por hablantes nativos, según advierte la model card; en lenguas que marcan el género del hablante en el verbo (hebreo, hindi, polaco, ruso, entre otras) la mayoría evita marcarlo, pero algunas frases en hindi son masculinas ("मैं इसे देखता हूँ", "मैं जाँच करके बताता हूँ"). Conviene revisarlas antes de depender de ellas.
- Los datos de entrenamiento son exclusivamente sintéticos; el comportamiento ante correos reales con estilos, jerga o formatos no previstos no está medido y no hay benchmarks publicados.
- El límite de 4.000 caracteres y las primeras 160 palabras del cuerpo pueden perder contexto relevante en mensajes largos; la extracción se apoya en las primeras líneas de pregunta y en la línea de cierre.
- La detección de idioma puede fallar cuando comparten alfabeto varias lenguas y no aparecen palabras funcionales distintivas; en ese caso se usa el idioma del sistema o el inglés, lo que puede producir sugerencias en lengua incorrecta.
- Las respuestas se almacenan como preferencias en el dispositivo y amplifican hasta tres veces la probabilidad de lo que el usuario elige; si no se borra el historial desde ajustes, el comportamiento se desplaza hacia las preferencias acumuladas.
- Licencia MIT, sin restricción para uso comercial; el archivo de pesos y el formato PICAWHN1 son específicos de Picacho y no están documentados para reutilización en otros runtimes.
- El repositorio figura con 0 descargas y 0 me gusta y sin pipeline definido; el tamaño de repo se muestra como 0,0 GB, coherente con un peso de 8,93 MB, pero no hay verificación independiente de la integridad más allá del SHA-256 en el cliente.
- No ofrece máxima de seguridad ni tool calling: no debe usarse como capa de decisión para respuestas con contenido sensible o transaccional sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/pinaltech/echo-replies
