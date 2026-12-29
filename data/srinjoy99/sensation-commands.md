# Srinjoy99/sensation-commands

## Resumen

SENSATION Commands es un clasificador de intenciones (intent classification) extremadamente ligero desarrollado por Srinjoy99 para el proyecto SENSATION, un asistente de voz gratuito orientado a personas ciegas o con discapacidad visual. Su función es determinar, a partir de una frase dictada en inglés o alemán, cuál de las 55 comandos disponibles quiere ejecutar el usuario, sin depender de ninguna librería de inteligencia artificial ni de conexión a internet.

El modelo no es una red neuronal ni un transformer: se trata de un modelo lineal entrenado sobre representaciones dispersas de palabras, pares de palabras vecinas y grupos de 3 a 5 letras (ngramas de caracteres). El fichero `compact.bin` ocupa 0,46 MB y el `standard.bin` 1,6 MB, con pesos cuantizados a 8 bits y una inferencia de aproximadamente 10 microsegundos por frase en CPU.

Es relevante porque demuestra que un asistente de voz accesible puede funcionar completamente offline en un teléfono o un ordenador modesto, con latencia despreciable y sin coste de infraestructura. Su diseño tienen en cuenta el error peligroso: penaliza con un factor de 2,5 la confusión en comandos irreversibles como `shutdown`, `restart`, `signout`, `quit` o `end`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal sobre features dispersas (palabras, pares de palabras y ngramas de caracteres de 3 a 5; 3 a 4 en compact) |
| Parametros totales | No disponible en numero de parametros; el fichero `standard.bin` ocupa 1,6 MB y `compact.bin` 0,46 MB, con pesos a 8 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo autoregresivo; procesa una frase completa por inferencia. No disponible en tokens |
| Tipos de cuantizacion | Cuantizacion a 8 bits por feature, con escala individual por cada parte |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | `standard.bin` y `compact.bin` (formato binario propio, documentado en `commands.py`), mas el script `commands.py` |

## Arquitectura y entrenamiento

El modelo es lineal y no contiene red neuronal. El pipeline tiene cuatro pasos: normalizacion de la frase a minusculas y sin puntuacion; descomposicion en palabras, pares de palabras vecinas y grupos de 3 a 5 letras (3 a 4 en el modelo compact); suma ponderada de los pesos asociados a cada parte para cada uno de los 55 comandos, con pesos de 2,4 para palabras, 1,9 para pares y 0,72 para ngramas de letras, dividido por la longitud total de las partes; y seleccion del comando con mayor suma, con softmax para estimar la confianza. Los ngramas de caracteres permiten tolerar erratas, terminaciones y palabras transcritas de forma incorrecta.

El entrenamiento utilizo 10.308 frases de entrenamiento, 1.628 de validacion y 1.622 de test, con la restriccion de que las frases que solo difieren en un nombre, un numero o el idioma se agruparon siempre en el mismo conjunto para evitar fugas de datos. Se entrenaron 12 rondas en `standard` y 11 en `compact` con AdamW (tasa de aprendizaje 0,048, weight decay 0,025, lotes de 384 frases), con un coste de 9 segundos y 4 segundos respectivamente en un PC. Se anadio una penalizacion de 2,5 veces la probabilidad asignada cuando el modelo confunde un comando peligroso (`shutdown`, `restart`, `signout`, `quit`, `end`) que resulto ser incorrecto.

## Capacidades

- Clasificacion de intenciones en 55 comandos agrupados en: navegacion (`look`, `ahead`, `around`, `where`, `photo`, `readphoto`, `guideon`, `guideoff`), control de voz (`repeat`, `more`, `stop`, `faster`, `slower`, `english`, `german`, `help`, `quit`), tiempo (`time`, `date`, `alarm`, `timer`, `alarms`, `noalarm`), sonido (`louder`, `quieter`, `volume`, `volumesay`, `mute`, `unmute`, `playpause`, `next`, `previous`), equipo (`open`, `close`, `switch`, `windows`, `maximise`, `minimise`, `desktop`, `focus`, `screen`, `readwindow`, `readselection`, `readclipboard`, `type`, `press`, `busy`, `end`, `battery`, `lock`, `sleep`, `restart`, `shutdown`, `signout`) y una clase `none` para frases sin comando reconocido.
- Comprension bilingue ingles-aleman en el mismo clasificador.
- Extraccion de argumentos almacenados en 3.699 frases (por ejemplo, `10 minute timer` → `timer`, `10m`), consultables mediante `understand.stored`.
- Puntuacion de confianza mediante softmax, util para decidir si preguntar de nuevo al usuario (umbral operativo recomendado: 0,8).
- Ejecucion en CPU con unos 10 microsegundos por frase y sin dependencias de librerias de IA (solo Python y `huggingface_hub` para la descarga).
- Conjunto de reglas complementario en la aplicacion SENSATION: 249 frases cotidianas, vocabulario de lugares y preguntas de confirmacion antes de acciones irreversibles.
- No incluye generacion de texto, razonamiento, codigo ni vision; esas tareas las cubren los modelos hermanos `sensation-distance`, `sensation-detector-nano` y `sensation-detector-small`.

## Casos de uso

- Asistente de voz para personas ciegas: integrado en SENSATION, convierte el dictado en un comando ejecutable en el propio dispositivo (telefono u ordenador) y funciona sin internet, lo que es critico para usuarios con dependencia de accesibilidad.
- Control de volumen y reproduccion por voz: frases como "Mach bitte etwas lauter" o "I can hardly hear you" se clasifican como `louder`, permitiendo ajustar el sistema de audio con un umbral de confianza que evita falsos comandos.
- Gestion de tiempo y alarmas: identifica `alarm`, `timer`, `alarms` y `noalarm` a partir de frases libres; la aplicacion recupera los argumentos (hora, duracion) de las 3.699 frases almacenadas o mediante un parseo adicional.
- Automatizacion de tareas del escritorio: comandos como `open`, `close`, `switch`, `maximise`, `minimise`, `focus`, `readwindow`, `readclipboard`, `type` o `press` permiten operar ventanas y portapapeles dictando con terminologia natural.
- Seguridad de acciones irreversibles: gracias a la penalizacion de comandas peligrosas (`shutdown`, `restart`, `signout`, `quit`, `end`) y a las preguntas de confirmacion de la aplicacion, un error de clasificacion no provoca el apagado accidentado del equipo.
- Filtro de peticiones fuera de dominio: la clase `none` alcanzo un 86,5% en 5.299 frases ajenas al asistente (con un 13,5% que se confundio con otro comando), lo que permite descartar entradas irrelevantes antes de invocar acciones.
- Integracion en dispositivos embebidos y sin conexion: el modelo compacto de 0,46 MB cabe en memoria muy limitada y se ejecuta en CPU, lo que habilita asistentes locales o de bajo consume sobre Raspberry Pi y similares.
- Evaluacion de intenciones en investigacion de accesibilidad: el rendimiento sobre CLINC150 (79,6% con el motor completo), VizWiz (71,1%) y MASSIVE aleman (55,3%) sirve como referencia para sistemas de voz orientados a personas con discapacidad visual.

## Benchmarks y rendimiento

Evaluacion del clasificador sobre 1.622 frases de test retenidas, junto con la precision por idioma:

| Fichero | Tamano | Partes conocidas | Acierto total | Ingles | Aleman |
|---|---:|---:|---:|---:|---:|
| `standard.bin` | 1,6 MB | 20.000 | 82,7% | 85,0% | 79,7% |
| `compact.bin` | 0,46 MB | 4.096 | 79,1% | 81,7% | 75,8% |

Calibracion de la confianza: cuando el modelo declara al menos un 80% de seguridad, acierta en el 94% de los casos con `standard` (sobre 1.103 de las 1.622 frases) y en el 93% con `compact` (973 frases). En el resto conviene volver a preguntar al usuario.

Rendimiento del motor completo de SENSATION (modelo mas reglas y confirmaciones) en conjuntos externos:

| Test | Frases | Acierto | Otro comando |
|---|---:|---:|---:|
| Peticiones de CLINC150, ingles | 284 | 79,6% | 1,4% |
| Preguntas de personas ciegas sobre sus fotos, VizWiz, ingles | 2.116 | 71,1% | 3,6% |
| Hora, alarmas y volumen de MASSIVE, aleman | 215 | 55,3% | 7,0% |
| Frases sobre otros temas, ingles | 5.299 | 86,5% | 13,5% |

Las respuestas restantes se contestaron con una pregunta de aclaracion o quedaron fuera.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU ni aceleradores; el coste por frase es de unos 10 microsegundos.
- Memoria: el fichero `standard.bin` ocupa 1,6 MB y el `compact.bin` 0,46 MB; el pico de memoria es minimo y compatible con telefonos, Raspberry Pi y equipos empotrados.
- Cabida en GPU consumer: no es necesario, pero puede ejecutarse en cualquier maquina con Python 3.x sin dependencias de IA.
- Despliegue: script `commands.py` con solo Python y `huggingface_hub` para la descarga (`hf download Srinjoy99/sensation-commands commands.py standard.bin`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo autoregresivo.
- Latencia y throughput: latencia de aproximadamente 10 microsegundos por frase; no hay datos de throughput publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Comentario |
|---|---|---|---|---|---|
| SENSATION Commands (`standard.bin`) | Clasificador lineal disperso | 1,6 MB | en, de | Apache 2.0 | Ejecucion en CPU, 55 clases, offline |
| SENSATION Commands (`compact.bin`) | Clasificador lineal disperso | 0,46 MB | en, de | Apache 2.0 | Version reducida, 4.096 features |
| `Srinjoy99/sensation-distance` | Modelo hermano del mismo autor | No disponible | No disponible | No disponible | Estima distancias de objetos en imagen |
| `Srinjoy99/sensation-detector-nano` | Detector de objetos del mismo autor | No disponible | No disponible | No disponible | Identifica objetos en imagen |
| `Srinjoy99/sensation-detector-small` | Detector de objetos del mismo autor | No disponible | No disponible | No disponible | Identifica objetos en imagen |

No se dispone de datos sobre alternativas externas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo nombra el comando; no extrae argumentos generales (hora en "wake me at seven", programa en "open the browser") salvo las 3.699 frases almacenadas con sus argumentos.
- No es un modelo generativo: no mantiene contexto conversacional ni razonamiento de varios pasos, y no admite preguntas abiertas.
- El rendimiento fuera de dominio es limitado en algunos conjuntos: 55,3% en aleman de MASSIVE y 71,1% en VizWiz ingles, con un 7,0% y un 3,6% de confusiones con otro comando.
- Riesgo de error en comandos irreversibles: aunque se penaliza la confusion en `shutdown`, `restart`, `signout`, `quit` y `end`, la aplicacion debe mantener preguntas de confirmacion antes de ejecutarlos.
- Cuando la confianza es inferior a 0,8, la probabilidad de acierto baja sensiblemente; conviene reconsultar al usuario en lugar de ejecutar la accion.
- Cobertura linguistica limitada a ingles y aleman; no hay soporte de castellano.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion con atribucion, sin restricciones adicionales conocidas.
- El modelo esta recien publicada (0 descargas, 0 likes en el momento de la consulta), por lo que la validacion externa es aun escasa.
- Su uso fuera de la aplicacion SENSATION pierde las 249 reglas cotidianas, el vocabulario de lugares y las confirmaciones que aportan buena parte del rendimiento medido en conjuntos externos.

## Enlaces

- Hugging Face: https://huggingface.co/Srinjoy99/sensation-commands
- Repositorio de la aplicacion SENSATION (codigo fuente y programa de entrenamiento): https://github.com/GhoshSrinjoy/SENSATION-Voice-assistant
- Modelo hermano `sensation-distance`: https://huggingface.co/Srinjoy99/sensation-distance
- Modelo hermano `sensation-detector-nano`: https://huggingface.co/Srinjoy99/sensation-detector-nano
- Modelo hermano `sensation-detector-small`: https://huggingface.co/Srinjoy99/sensation-detector-small
- Conjunto CLINC150: https://github.com/clinc/oos-eval
- Conjunto VizWiz: https://vizwiz.org
- Conjunto MASSIVE: https://github.com/alexa/massive
