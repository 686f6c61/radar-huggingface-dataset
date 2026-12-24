# pinaltech/sift-categories

## Resumen

Sift Categories es un modelo de clasificación de correo electrónico desarrollado por pinaltech para la aplicación de escritorio Picacho. Su función es asignar cada mensaje entrante a una de 15 categorías de bandeja de entrada (Primary, Transactions, Travel, Finance, Security, Events, Developer, Jobs, Health, Support, Updates, Newsletters, Promotions, Social y Forums) a partir de metadatos ligeros: nombre y dirección del remitente, asunto, vista previa y cabeceras de lista.

El modelo no sustituye al sistema de reglas de Picacho (`src/manage/categories.rs`), sino que actúa como segunda opinión cuando las reglas no son concluyentes. Su predicción solo prevalece si supera umbrales de confianza definidos: 70% entre categorías distintas, 80% para mover un correo a Primary y 90% para sacarlo de Primary, de modo que el correo personal permanezca allí.

Con 8,39 millones de parámetros y un formato de pesos propio (`categories-v2.bin`, runtime `NativeTagger`), está diseñado para ejecutarse localmente en el equipo del usuario, sin depender de servicios en la nube. Soporta 38 idiomas, se distribuye con licencia MIT y se publica en Hugging Face con verificación de tamaño y SHA-256 en la descarga.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward sobre características dispersas con hash: proyección a 128 unidades ocultas y softmax sobre 15 categorías |
| Parametros totales | 8,39 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación, no generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 38 códigos: entre ellos inglés, español, alemán, francés, portugués, italiano, neerlandés, sueco, danés, noruego, catalán, polaco, ruso, ucraniano, checo, eslovaco, croata, búlgaro, rumano, húngaro, finés, griego, turco, árabe, persa, hebreo, hindi, bengalí, indonesio, malayo, vietnamita, tailandés, japonés, chino simplificado y tradicional, coreano, tagalo y suajili |
| Licencia | MIT |
| Formato de pesos | `categories-v2.bin` (formato binario propio de Picacho, runtime `NativeTagger`) |

## Arquitectura y entrenamiento

El modelo opera sobre un pipeline de extracción de características lingüísticas y estructurales que se proyecta en un único espacio con hash de 65.536 posiciones (`1 << 16`). Las características incluyen: palabras del asunto, prefijos de 4 caracteres (`SP:`), primera palabra del asunto sin prefijo (`SC:`) y pares de palabras; palabras y prefijos de la vista previa (`PP:`) en sus primeros 400 caracteres; indicios del nombre y rol del remitente (`NR:news`, `NR:bank`, `NR:travel`, `NR:carrier`, `NR:shop`, `NR:support`); partes de la dirección, dominio registrable (con tratamiento de SLD de país como `.co.uk`, `.co.jp`, `.com.br`), subdominios y clases de subdominio (`sub:promo`, `sub:alert`, `sub:news`) y TLD; 58 conceptos léxicos multilingües (`lexicon.json`) depurados de colisiones entre idiomas; clases de remitente (`senders.json`: ESP de marketing, partes locales automatizadas, proveedores de correo personal, plataformas de newsletter, hosts de listas, hosts sociales); cabeceras `List-Unsubscribe`, `List-Id` y `List-Post`; indicios estructurales (porcentajes, importes con moneda, números `#123`, emoji promocionales y de viaje, prefijos de respuesta y reenvío, etiquetas `[grupo]` frente a `[owner/repo]`, asuntos entrecomillados, terminaciones de digest `"and more"`, separadores estructurados, `?`/`!`, palabras en mayúsculas, cuentas de dígitos, partículas de nombres como *de* o *van*, correspondencia con dominio de marca, marcadores de cita, indicador de vista previa vacía y rangos de longitud de asunto y vista previa); y características de interacción explícitas bulk/human/social × concepto (`X:`). La tokenización sigue la del modelo de códigos OTP (`../otp/features.py`): secuencias de letras, marcas y dígitos en minúsculas, con división en pares de caracteres para escrituras sin espacios.

La red suma las características en 128 unidades ocultas y aplica una softmax sobre las 15 categorías. El modelo admite aprendizaje local en el equipo: al mover un remitente a otra categoría, una pequeña capa lineal sobre las mismas características (`Learned` en `src/manage/local_ai/categories.rs`) recibe unos pasos de gradiente hacia la nueva categoría y se suma a las puntuaciones del modelo, sin modificar los pesos originales. Lo aprendido se conserva como preferencia local (`local_ai_categories_learned`, hasta 6.000 características), sobrevive al apagado y encendido de la función y se borra con **Forget** en Settings → Local AI. No se han publicado detalles sobre el volumen de datos de entrenamiento, su composición exacta ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de correo en 15 categorías: Primary, Transactions, Travel, Finance, Security, Events, Developer, Jobs, Health, Support, Updates, Newsletters, Promotions, Social y Forums.
- Reglas de visibilidad por pestaña: Travel aparece en Transactions; Finance, Security, Events, Developer, Jobs, Health, Support y Newsletters aparecen en Updates salvo que tengan pestaña propia.
- Umbrales de confianza calibrados por dirección de cambio de categoría (70%, 80%, 90%).
- Procesamiento multilingüe en 38 idiomas, con características léxicas por concepto y tratamiento de escrituras sin espacios (árabe, persa, hebreo, tailandés, japonés, chino, coreano).
- Análisis de cabeceras de lista (`List-Unsubscribe`, `List-Id`, `List-Post`) y de estructura del mensaje.
- Aprendizaje incremental local por remitente mediante capa lineal añadida, con persistencia y borrado desde ajustes.
- Integración en Picacho como modelo de apoyo al sistema de reglas, no como clasificador único.
- Ejecución local sin servicios externos, con descarga verificada por tamaño y SHA-256.

## Casos de uso

- Clasificación de bandeja de entrada en escritorio: Picacho ejecuta el modelo tras las reglas de alta certeza (remitentes ordenados por el usuario, correo propio y respondido, recibos y paquetes, códigos de inicio de sesión, clasificación nativa de Gmail y Outlook, contactos) y solo aplica su categoría cuando supera el umbral correspondiente. Es adecuado porque el modelo está entrenado sobre las mismas señales que el sistema de reglas y está calibrado para no desplazar correo personal fuera de Primary.
- Filtrado de correo transaccional frente a promocional: los conceptos léxicos de dinero, ofertas y viajes, junto con las cabeceras de lista y las clases de remitente (ESP de marketing, partes locales automatizadas), permiten separar recibos de boletines sin depender de reglas específicas por remitente.
- Correo multilingüe en equipos internacionales: al cubrir 38 idiomas con 58 conceptos léxicos y tratamiento de escrituras sin espacios, el modelo clasifica mensajes en árabe, japonés, hindi o tailandés con la misma tubería de características que en inglés.
- Personalización por remitente sin reentrenamiento: cuando el usuario mueve un remitente a otra categoría, la capa `Learned` ajusta las puntuaciones para los mensajes de ese remitente (hasta 12 recientes) y generaliza a remitentes similares, lo que resulta práctico en flujos de trabajo donde el criterio del usuario cambia con el tiempo.
- Detección de correo de soporte y seguridad: las categorías Support y Security, con indicios de remitente (`NR:support`, `NR:bank`) y conceptos asociados, permiten priorizar mensajes que requieren atención inmediata dentro de la bandeja.
- Clasificación de listas y foros técnicos: las etiquetas `[owner/repo]`, `List-Id` y `List-Post` junto con las clases de host de listas diferencian correo de repositorios y grupos de discusión del correo personal.
- Despliegue en equipos sin GPU: con 8,39 M de parámetros y un runtime nativo, el modelo se ejecuta en CPU en el propio escritorio, lo que lo hace adecuado para aplicaciones de correo locales con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 8,39 M de parámetros y no se publican requisitos de memoria. Por su tamaño, es viable en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; el runtime `NativeTagger` no especifica aceleración por GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del modelo sugiere que no requiere GPU.
- Opciones de despliegue: runtime propio de Picacho (`NativeTagger` en `src/manage/local_ai/runtime.rs`) y descarga directa desde Hugging Face con verificación de tamaño y SHA-256 (`CATEGORIES` en `src/manage/local_ai/mod.rs`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sift Categories (pinaltech) | 8,39 M | No disponible | Clasificación de correo en 15 categorías, 38 idiomas | MIT | Hugging Face, descarga verificada por SHA-256 |
| Modelo de códigos OTP de Picacho (`../otp/features.py`) | No disponible | No disponible | Clasificación de códigos de inicio de sesión | No disponible | Mencionado en la model card como origen de la tokenización |
| Modelo de respuestas de Picacho (reply model) | No disponible | No disponible | Generación de respuestas de correo en 38 idiomas | No disponible | Mencionado en la model card como origen de los datos de correo personal |

No se han identificado en la información disponible otros modelos comparables de clasificación de correo con las mismas características.

## Limitaciones y advertencias

- El modelo no es un clasificador autónomo: en Picacho solo se consulta cuando las reglas no son concluyentes y su predicción se descarta si no alcanza los umbrales de confianza (70%, 80% u 90% según el caso).
- No se han publicado datos sobre sesgos, composición del conjunto de entrenamiento ni evaluación de errores por idioma.
- El riesgo de alucinación es limitado por tratarse de una tarea de clasificación cerrada sobre 15 categorías, pero no se publican métricas de precisión o recall.
- Las categorías y su visibilidad por pestaña están definidas por la aplicación (Travel en Transactions; Finance, Security, Events, Developer, Jobs, Health, Support y Newsletters en Updates salvo pestaña propia), lo que condiciona el uso fuera de Picacho.
- El formato de pesos `categories-v2.bin` es propio de Picacho y no se indica compatibilidad con otros runtimes, lo que restringe su reutilización externa.
- El aprendizaje local (`Learned`) se limita a 6.000 características y a los 12 mensajes más recientes por remitente; no modifica los pesos del modelo y se pierde si el usuario usa **Forget**.
- La licencia MIT permite uso comercial, pero la información disponible no detalla condiciones adicionales sobre los datos de entrenamiento.
- La model card está orientada a desarrolladores de Picacho e incluye instrucciones internas de publicación (`hf upload`), no documentación de uso externo.

## Enlaces

- Hugging Face: https://huggingface.co/pinaltech/sift-categories
- Repositorio de Picacho y archivos citados en la model card: `src/manage/categories.rs`, `src/manage/local_ai/runtime.rs`, `src/manage/local_ai/mod.rs`, `src/manage/local_ai/categories.rs`, `../otp/features.py`, `features.py`, `lexicon.json`, `senders.json` (rutas internas del proyecto, sin URL pública en la información disponible)
