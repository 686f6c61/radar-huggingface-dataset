# wite-tech/clarvia-phonemizer

## Resumen

clarvia-phonemizer es un fonemizador (grafemizador a fonemas, G2P) para turco que integra normalización de texto en el propio proceso. Lo desarrolla wite-tech y actúa como front-end de clarvia-tts-tiny, un modelo de síntesis de voz turca de 4,5 millones de parámetros. Su función es convertir texto escrito en la secuencia de fonemas turcos con marcas de acentuación que el modelo TTS necesita para sintetizar voz, resolviendo de paso la lectura de números, fechas, importes, unidades, direcciones, códigos y abreviaturas tal como los pronunciaría una persona.

A diferencia de otros fonemizadores que delegan la normalización a una cadena de pasadas previas, este aplica un único recorrido de reglas sobre el texto donde, en cada posición, se prueban todas las reglas candidatas y gana la coincidencia más larga. Eso permite tratar expresiones compuestas como un precio unitario (`TL/kWh`) o un número de teléfono completo sin depender del orden de ejecución de las pasadas.

La implementación es Python puro sin dependencias externas, por lo que funciona en cualquier entorno con Python 3.10, incluido Pyodide en el navegador. La relevancia práctica está en que cubre el preprocesado lingüístico completo de un pipeline TTS para turco (normalización, fonemización y acentuación) en un único paquete ligero, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en reglas (no neuronal): recorrido único de reglas de texto, G2P y acentuación en Python puro |
| Parametros totales | no disponible (no es un modelo con pesos entrenados; el modelo TTS asociado, clarvia-tts-tiny, tiene 4,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por reglas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; se distribuye como paquete Python instalable desde el repositorio de Hugging Face |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: el sistema es un motor determinista de reglas organizado en tres módulos. `rules.py` realiza una única pasada sobre el texto en la que, en cada posición, se intentan todas las reglas que pueden comenzar ahí y se aplica la de coincidencia más larga; esto evita cadenas de pasadas con orden crítico. Los sufijos escritos tras un número, unidad o código (`4'ü`, `2025'te`, `TL'yi`) se reconstruyen sobre la palabra que realmente se pronuncia aplicando armonía vocálica, consonantes de enlace, alternancia d/t y la transformación dört → dördü, implementado en `turkish.py`.

`g2p.py` convierte letras a fonemas: la k y la g palatales y la l clara y oscura siguen a la vocal más cercana; la ğ alarga la vocal precedente o pasa a [j]; el circunflejo marca consonante palatal o vocal larga; la n ante k y g se realiza como [ŋ]. `stress.py` asigna el acento: última sílaba por defecto, sílaba anterior a un sufijo átono (GEL-me-di, ge-Lİ-yor), regla de Sezer para topónimos que se mantiene bajo sufijos (AN-ka-ra-da), lista de excepciones para adverbios, préstamos y marcas, y clíticos átonos. La salida emplea un alfabeto de 56 símbolos: 24 consonantes, 15 vocales (8 breves, 7 largas), 12 signos de puntuación y 5 tokens especiales, expuestos en `clarvia_phonemizer.SYMBOLS`; la función `identity()` genera una huella de reglas y datos para evitar mezclar tokens entre versiones.

## Capacidades

- Normalización de texto turco integrada: números de cuenta, abonado e instalación; códigos de registro y ticket; números de identidad turcos de 11 dígitos; códigos de verificación; teléfonos nacionales (formato 3-3-2-2) e internacionales.
- Lectura de direcciones en estilo registro (mahalle, sokak, numara, kat, daire, distrito/provincia) y de abreviaturas de calle según contexto (Sk. → sokak o Sokağı).
- Fechas ISO con hora, fechas con sufijos, rangos horarios, importes en lira y kuruş, precios unitarios, otras divisas, escalas (millones), porcentajes y unidades físicas (kWh, km/sa, °C).
- Nombres de modelos y productos (RTX 4090, Galaxy S24, 5G, 4K), versiones de software (Python 3.12), matrículas y direcciones de correo y web.
- Sufijos tras números con armonía vocálica, ordinales, numerales romanos, distributivos, decimales y signos matemáticos.
- Siglas deletreadas o leídas como palabra según el caso (KDV, NATO, ODTÜ, USB) y expansión de nombres de instituciones (EPDK, PTT, A.Ş.).
- Normalización de texto en mayúsculas y descarte de emoji, Markdown y etiquetas HTML.
- Fonemización con acento y salida en tres formatos: lista de símbolos, identificadores de token para el modelo TTS y vector de acentuación.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es una utilidad lingüística determinista.

## Casos de uso

- Preprocesado de pipelines TTS en turco: se coloca delante de clarvia-tts-tiny para convertir texto libre en fonemas con acento, de modo que el modelo de síntesis reciba una entrada consistente y no tenga que aprender a leer números o fechas.
- Sistemas de atención al cliente con locución automática: lee números de abonado, códigos de verificación e importes tal como se dictan por teléfono, lo que permite generar avisos de deuda o confirmaciones de identidad sin errores de lectura.
- Avisos de incidencias y cortes de suministro: normaliza rangos horarios, fechas y direcciones en estilo registro, adecuado para mensajes operativos de utilities (energía, agua, telecomunicaciones).
- Accesibilidad y lectura de pantalla: al ser Python puro sin dependencias, puede ejecutarse en el navegador vía Pyodide para leer en voz alta contenido web en turco dentro de una aplicación cliente.
- Locución de facturas y extractos: interpreta importes en lira y kuruş, precios unitarios por kWh, porcentajes y escalas, útil en sistemas de facturación que generan resúmenes hablados.
- Asistentes de voz para dominios técnicos: resuelve nombres de modelos de hardware, versiones de software, matrículas y siglas institucionales, lo que facilita la integración en asistentes de soporte técnico o trámites administrativos.
- Generación de datasets de voz sintética: la función `identity()` permite etiquetar los tokens con la versión de reglas y datos, de forma que se evita mezclar fonemas de versiones distintas al construir corpus de entrenamiento o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es Python puro sin dependencias, ejecutable en cualquier entorno con Python 3.10 o superior.
- VRAM estimada: no aplica. El consumo es de CPU y memoria del intérprete; el modelo TTS asociado (clarvia-tts-tiny, 4,5 M de parámetros) sí requeriría GPU o CPU según el despliegue, pero no se detallan cifras en la información disponible.
- GPU recomendadas: no aplica para el fonemizador. Para el TTS asociado, no disponible.
- Cabe en cualquier equipo, incluidos entornos de bajos recursos y navegador mediante Pyodide.
- Opciones de despliegue: instalación vía `pip install git+https://huggingface.co/wite-tech/clarvia-phonemizer`; uso como biblioteca Python (`normalize`, `phonemize`) o como comando de línea de comandos (`clarvia-phonemizer "texto"`).
- Latencia y throughput: no disponibles; al ser un motor de reglas determinista, el coste depende de la longitud del texto y de la complejidad de las reglas aplicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| clarvia-phonemizer | Fonemizador con normalización integrada | Turco | Apache 2.0 | Reglas en Python puro, pasada única | Hugging Face (wite-tech) |
| dizione | Fonemizador (interfaz de referencia) | Inglés | no disponible | Reglas, interfaz adoptada por clarvia | GitHub (n4ze3m) |
| clarvia-tts-tiny | TTS | Turco | no disponible | 4,5 M de parámetros; consume la salida de clarvia-phonemizer | Hugging Face (wite-tech) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo cubre turco; no admite otros idiomas ni texto mixto en la información disponible.
- Al ser un sistema de reglas, los casos ambiguos dependen de listas de excepciones (`exceptions.txt`, `places.txt`); palabras fuera de esas listas pueden recibir una lectura o acentuación incorrecta.
- La desambiguación contextual de abreviaturas (por ejemplo, Sk. como sokak o Sokağı) se resuelve por reglas, por lo que contextos atípicos pueden producir lecturas erróneas.
- No hay validación publicada de calidad ni benchmarks; conviene evaluar la salida sobre el dominio concreto antes de usarla en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- La versión de reglas y datos puede cambiar entre releases; usar `identity()` para no mezclar tokens de versiones distintas en pipelines o datasets.
- No incorpora capacidades de razonamiento, tool calling ni agentes; su alcance es estrictamente el preprocesado lingüístico para TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wite-tech/clarvia-phonemizer
- Modelo TTS asociado: https://huggingface.co/wite-tech/clarvia-tts-tiny
- Repositorio de referencia dizione: https://github.com/n4ze3m/dizione
- Repositorio de referencia tiny-voca: https://github.com/n4ze3m/tiny-voca
