# saostad/dorna-g2p

## Resumen

Dorna G2P 3 es un clasificador contextual de homógrafos para persa (farsi) desarrollado por el usuario saostad, concebido como componente del motor de voz "Smart Voices". Su función es elegir la lectura fonética correcta de 286 grafías ambiguas en función del contexto de la frase, tarea en la que el persa presenta una dificultad notable porque la escritura omite las vocales cortas y una misma secuencia de letras puede pronunciarse de varias maneras.

El modelo no es un motor de síntesis de voz ni un conversor grafema-fonema completo: resuelve únicamente la desambiguación de homógrafos y cede las palabras ordinarias y las lecturas de baja confianza al motor G2P base del proyecto. Se entrenó sobre el conjunto HomoRich-G2P-Persian con 357.377 frases fuente retenidas más 51 ejemplos ponderados de habla coloquial, cantantes y términos ambiguos, y alcanza un 95,96 % de acierto en selección de lectura sobre 93.570 casos de test elegibles, con un 99,42 % (72.081 de 72.498) en el margen de despliegue.

Su relevancia actual es de nicho pero técnica: demuestra un enfoque ligero (regresión logística por grafía sobre características de contexto, entrenado en local y con correcciones personales que permanecen en el dispositivo) para un problema fonético difícil, integrado en una aplicación de escritorio, radio y Android con actualizaciones compartidas de diccionario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de regresión logística por grafía sobre características de contexto (no es un modelo neuronal de secuencia ni un transformer) |
| Parámetros totales | No disponible (pesos en `context.json`, sin recuento publicado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; las características incluyen palabras cercanas, vecinos inmediatos, pares de palabras adyacentes y límites de frase |
| Tipos de cuantización | No aplica / no disponible (artefacto JSON de pesos, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | Persa (farsi), código `fa` |
| Licencia | No disponible |
| Formato de pesos | JSON (`assets/persian/context.json` en el repositorio Smart Voices); diccionarios auxiliares en TSV y `speech.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador estadístico, no una red neuronal profunda. Para cada una de las 286 grafías ambiguas se entrena una regresión logística que puntúa características de contexto: palabras cercanas, vecinos inmediatos, pares de palabras adyacentes y límites de frase. El entrenador aplica un descuento a las palabras de contexto individuales compartidas por varias características solapadas. La inferencia la realiza una implementación en Rust (`src/persian.rs`) que puntúa los pesos aprendidos y resuelve además correcciones del usuario, metadatos de artista, frases y vocales cortas explícitas.

El entrenamiento parte del conjunto HomoRich-G2P-Persian con su partición recomendada de entrenamiento y test, con revisión fijada y digests SHA-256 en `config.json`. El entrenador conserva un objetivo solo cuando aparece una vez, elimina frases duplicadas de entrenamiento y excluye del entrenamiento las frases tokenizadas de test. El conjunto final suma 357.377 frases fuente retenidas más 51 ejemplos ponderados que cubren habla coloquial, cantantes y términos ambiguos. Los pesos se seleccionaron sobre un subconjunto de validación del split de entrenamiento (primer byte SHA-256 de los tokens en UTF-8 unidos por espacios inferior a 26) y después se reentrenaron sobre todo el split de entrenamiento. Existe además la opción de reentrenar en privado añadiendo `--corrections /path/to/persian-pronunciations.toml`.

## Capacidades

- Desambiguación de homógrafos en persa para 286 grafías ambiguas, seleccionando la lectura fonética correcta según el contexto.
- Salida en notación de teléfonos Pocket v2; un `1` final opcional indica ezafe.
- Integración con el motor G2P base de Smart Voices, que aporta las palabras ordinarias y las lecturas de baja confianza.
- Resolución de correcciones personales por perfil (por ejemplo, `radio`), metadatos de artista, frases y vocales cortas explícitas.
- API de control local con `GET` y `PUT /v1/persian` (lista de entradas) y `GET /v1/persian/revision`; `PUT` reemplaza toda la lista tras validación.
- Soporte de perfiles y artista en las peticiones de síntesis (`persianProfile`, `persianArtist`).
- Diccionario compartido versionado (`speech.json`) con actualizaciones para Smart Voices y Readly, con versiones numéricas con puntos.
- Trazado silencioso mediante el ejemplo `persian_phones` con artista y frase separados por tabuladores en la entrada estándar.
- No es un modelo de chat ni de generación de texto; no hay capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Síntesis de voz en persa en aplicaciones de escritorio: Smart Voices usa el clasificador para decidir la lectura de palabras ambiguas antes de enviar el texto al motor G2P y al modelo acústico (Pocket v2 o Tiny Ava), separando así la decisión fonética de la acústica.
- Radio local automatizada: Dorna Radio regenera los fragmentos en persa cuando cambia la revisión de pronunciaciones, recalculando anuncios antes de cambiar el catálogo, gracias a la comprobación de revisión vía API.
- Asistentes de lectura en Android: la biblioteca Readly de `persian-core` compila las mismas fuentes Pocket, Tiny Ava, G2P, entonación, reducción de ruido y mastering, y produce `dorna.json` y la variante `dorna-android-arm` para replicar la desambiguación en el dispositivo.
- Corrección personalizada de pronunciaciones: el usuario puede añadir entradas TOML en Settings → Persian Pronunciations para palabras concretas (por ejemplo, nombres propios o de artistas) y aplicarlas solo a su perfil o globalmente.
- Diccionarios compartidos entre aplicaciones: mediante `speech.json` se publican lecturas aprobadas y tomas de audio PCM de hasta un segundo a 24 kHz, que ambos clientes validan y cachean localmente.
- Reentrenamiento privado con datos del usuario: añadiendo `--corrections` al entrenador se incorporan ejemplos propios opt-in como evidencia global; el entrenador solo genera entradas clasificadoras para palabras con suficientes ejemplos de lecturas en competencia.
- Trazado de depuración fonética: el ejemplo `persian_phones` permite obtener una traza silenciosa de la decisión del modelo para un artista y una frase dados, útil para auditar errores de lectura.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Casos de test elegibles y deduplicados | 93.595 |
| Casos con entrada del modelo | 93.570 |
| Línea base: lectura más frecuente en entrenamiento | 53.511 correctos |
| Clasificador contextual (clasificador anterior) | 87.516 correctos |
| Clasificador contextual (versión actual) | 89.789 correctos (95,96 %) |
| Margen de despliegue | 72.498 casos, 72.081 correctos (99,42 %) |

La precisión se refiere únicamente a la selección de lectura sobre estos objetivos; el resto de casos se delega al motor G2P existente. No se ha medido calidad acústica ni similitud de hablante.

## Requisitos de hardware

- VRAM: no disponible. El artefacto es un JSON de pesos de regresión logística y se ejecuta en CPU; no requiere GPU.
- GPU recomendadas: no aplica; el modelo de desambiguación no usa aceleración por GPU. La síntesis acústica se realiza con Pocket v2 o Tiny Ava, cuyos requisitos no se detallan en la información disponible.
- GPU de consumo: no aplica para este componente.
- Opciones de despliegue: integración nativa en Smart Voices y Readly (Rust vía `persian-core`, con ABI C para reproducción y cancelación en plataformas), compilación de la aplicación para incrustar el modelo como `assets/persian/context.json`, y API HTTP local (`/v1/persian`).
- Latencia y throughput: no disponibles. El cálculo se describe como puntuación de pesos aprendidos en Rust, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Ámbito | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dorna G2P 3 | Clasificador de homógrafos por grafía (regresión logística) | Persa, 286 grafías ambiguas | No disponible | Hugging Face e integrado en Smart Voices / Readly |
| Motor G2P base de Smart Voices | Conversor grafema-fonema | Persa, vocabulario general | No disponible | Incluido en el proyecto |
| Pocket v2 / Tiny Ava | Modelos acústicos de síntesis | Persa hablado | No disponible | Parte de Smart Voices / Readly |

No se dispone de datos públicos de otros clasificadores de homógrafos en persa con los que comparar parámetros, contexto o precisión.

## Limitaciones y advertencias

- La precisión publicada mide solo selección de lectura sobre los 93.570 casos con entrada del modelo; no cubre calidad acústica ni similitud de hablante.
- El alcance se limita a 286 grafías ambiguas; cualquier otra palabra depende del motor G2P base.
- Los diccionarios de artistas y frases son puntos de partida curados y pueden requerir ajustes regionales o personales.
- Los pesos entrenados en privado contienen características con palabras individuales, por lo que el autor recomienda mantenerlos en local.
- Las correcciones personales permanecen locales; las ediciones inválidas deben corregirse antes de reanudar la síntesis en persa.
- El archivo público `speech.json` debe contener solo lecturas y tomas aprobadas; las correcciones privadas, el texto de lectura y los ejemplos de entrenamiento no deben salir del dispositivo.
- El dato URL en vivo sigue la rama `main`, por lo que conviene probar antes de hacer push.
- La licencia no está disponible, de modo que no puede confirmarse el uso comercial sin consultar al autor.
- No hay información sobre sesgos, riesgo de alucinación en el sentido habitual (el modelo no genera texto libre) ni sobre cobertura de variedades dialectales del persa.

## Enlaces

- Hugging Face: https://huggingface.co/saostad/dorna-g2p
- Dataset HomoRich-G2P-Persian: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
- Repositorio Smart Voices: https://github.com/saostad/smart-voices
