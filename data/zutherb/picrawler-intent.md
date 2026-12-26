# zutherb/picrawler-intent

## Resumen

PiCrawler intent classifier es un clasificador de intenciones para los comandos de voz de un robot cuadrúpedo SunFounder PiCrawler, desarrollado por Bernd Zuther (usuario `zutherb` en Hugging Face). Convierte textos cortos en alemán o inglés en una de 34 clases accionables (movimiento, acciones del cuerpo, navegación, misiones, utilidades y `none`), sin generar texto libre. El modelo pesa unos 2 MB en disco y se distribuye como un fichero `.npz` con pesos en `float16`, sin objetos serializados con pickle.

Su relevancia es de nicho pero muy concreta: la Raspberry Pi 4 no puede ejecutar el modelo principal del proyecto, `picrawler-functiongemma`, porque LiteRT-LM requiere instrucciones ARMv8 AES ausentes en esa placa. Este clasificador lineal resuelve el hueco con una dependencia única, NumPy, y un coste medido de 0,4 ms por petición y 0,6 s de carga en una Raspberry Pi 4.

No es un modelo generativo ni un LLM: es una regresión logística multinomial sobre características hasheadas. El autor recomienda usarlo junto a reglas externas para extraer valores libres (número de pasos, objeto, habitación), dividir secuencias y rechazar negaciones, y aplicar un umbral de probabilidad de 0,6 para ejecutar acciones, con una palabra de activación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial (scikit-learn, C = 10) sobre características hasheadas con CRC32 en 65 536 cubetas: palabras, pares de palabras y fragmentos de 2 a 5 caracteres, con recuentos normalizados por longitud |
| Parámetros totales | No disponible en número exacto; la matriz de pesos es de 65 536 x 34 en float16 más el vector de sesgo, con un tamaño de modelo de aproximadamente 2 MB |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; está diseñado para textos cortos de comandos de voz (sin ventana de contexto formal) |
| Tipos de cuantización | No aplica; los pesos se almacenan directamente en float16 dentro de `intent.npz` |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.npz` de NumPy (`weights`, `bias`, `classes`, `bits`), sin objetos serializados con pickle |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de 34 clases. Cada texto se tokeniza en palabras, en pares de palabras y en fragmentos de 2 a 5 caracteres de cada palabra; cada unidad se hace pasar por un hash CRC32 hacia 65 536 cubetas y se agrupan los recuentos normalizados por longitud. Sobre ese vector disperso se entrena una regresión logística multinomial con scikit-learn y regularización C = 10. El uso de fragmentos de caracteres aporta tolerancia a errores del reconocedor de voz (por ejemplo, transcripciones parcialmente incorrectas de Vosk). La inferencia se ejecuta en NumPy puro mediante una multiplicación de la matriz de pesos por el vector de características hasheadas.

Los datos de entrenamiento son 33 532 textos cortos (21 378 en alemán y 12 154 en inglés), todos sintéticos: plantillas, formulaciones escritas por Claude, transcripciones de voces sintéticas y unas 200 frases cotidianas redactadas a mano etiquetadas como `none`. No hay grabaciones de personas reales. Los datos no se incluyen en el repositorio de Hugging Face, pero sus generadores están en el proyecto de GitHub del autor (`spikes/intent`). No se documenta RLHF, DPO ni ningún ajuste por preferencias, algo coherente con un clasificador supervisado.

## Capacidades

- Clasificación de comandos de voz cortos en alemán e inglés en 34 clases, con probabilidades por clase.
- Clases de movimiento: `walk_forward`, `walk_backward`, `turn_left`, `turn_right`, `stop`.
- Clases de acción corporal: `sit`, `stand`, `wave`, `dance`, `push up`, `look left`, `look right`, `look up`, `look down`.
- Clases de percepción y navegación: `look`, `distance`, `search`, `search_object`, `follow`, `come_here`, `scan_surroundings`, `patrol`, `explore_room`, `explore_home`, `go_to_room`, `name_room`, `list_rooms`, `calibrate_step`, `cancel_mission`.
- Clases de utilidad: `calculate`, `time_time`, `time_date`, `weather`.
- Clase `none` para todo lo que no sea un comando del robot.
- Robustez parcial frente a errores de transcripción ASR gracias a las características de caracteres.
- No incluye extracción de valores libres (número de pasos, objeto, habitación): esa parte la resuelven reglas en `services/agent/intent.py`, que también gestionan secuencias con conectores y rechazan comandos negados.
- No soporta tool calling, agentes, razonamiento multi-paso ni conversación; únicamente nombra la intención.

## Casos de uso

- Control por voz de un robot SunFounder PiCrawler en Raspberry Pi 4: el clasificador se integra tras el reconocedor de voz (Vosk) y decide qué comando ejecutar en 0,4 ms por petición, sin necesidad de GPU ni de instrucciones ARMv8 AES que la Pi 4 no tiene.
- Ejecución con umbral de confianza en un robot real: aplicar un corte de probabilidad de 0,6 y comprobar antes una palabra de activación para evitar que la charla ambiental provoque movimientos erróneos, dado que 36 de los 42 movimientos erróneos del conjunto de evaluación provienen de conversación no dirigida al robot.
- Procesamiento de comandos con valores en una capa de reglas: el modelo identifica la clase (`go_to_room`, `walk_forward`, `search_object`) y las reglas del proyecto extraen el número de pasos, la habitación o el objeto, y dividen secuencias del tipo «… und dann …» en varias acciones.
- Prácticas educativas de robótica y PLN en centros de secundaria o talleres: el modelo cabe en 2 MB, carga en 0,6 s y solo necesita NumPy, lo que permite mostrar el ciclo completo de datos sintéticos, entrenamiento de regresión logística y despliegue en hardware limitado.
- Prototipado de interfaces de voz para robots de bajo coste: sirve como punto de partida para quien quiera adaptar el enfoque de hashing de n-gramas a otros conjuntos de comandos, sustituyendo las listas de clases y regenerando los datos con las plantillas del repositorio.
- Evaluación comparativa de clasificadores ligeros frente a reglas de palabras clave: el propio autor documenta la comparación (100/312 aciertos con reglas frente a 258/312 con el modelo), útil como referencia metodológica para equipos que quieran medir el salto de un enfoque basado en reglas a uno aprendido.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a las reglas de palabras clave anteriores del robot, sobre frases de test formuladas de manera distinta a los datos de entrenamiento. Un acierto exige el comando correcto con los valores correctos, aplicando las reglas de extracción del proyecto.

| Conjunto | Reglas de palabras clave | Este modelo |
|---|---|---|
| Alemán, texto escrito | 43/154 | 128/154 |
| Inglés, texto escrito | 45/131 | 104/131 |
| Alemán, un hablante real mediante Vosk | 12/27 | 26/27 |
| Total | 100/312 (32 %) | 258/312 (83 %) |
| Movimientos erróneos, todos los conjuntos | 114 | 42 |

Notas del autor: seis de las 312 frases son comandos claros que también generan los generadores («Tanz», «Was siehst du», «Stop!»), y cinco de ellos están en el conjunto hablado; sin esas cinco, el conjunto hablado queda en 21/22 frente a 10/22 de las reglas. No se publican datos de latencia o throughput más allá de 0,4 ms por petición y 0,6 s de carga en Raspberry Pi 4.

## Requisitos de hardware

- VRAM: no aplica; el modelo ocupa aproximadamente 2 MB y se ejecuta en CPU.
- CPU: cualquier CPU con Python y NumPy; medido en Raspberry Pi 4 con 0,4 ms por petición y 0,6 s de carga.
- GPU: no necesaria ni requerida.
- Cabe en cualquier dispositivo con Python y NumPy, incluidos microordenadores de gama baja; no requiere instrucciones ARMv8 AES (a diferencia del modelo principal del proyecto, `picrawler-functiongemma`, que se recomienda en Raspberry Pi 5).
- Opciones de despliegue: directa mediante Python y NumPy con el script `intent_model.py` incluido; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI, y no tendría sentido dado que no es un modelo generativo.
- Latencia: 0,4 ms por petición en Raspberry Pi 4; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros clasificadores de intenciones de propósito general. La única comparación documentada por el autor es frente a las reglas de palabras clave previas del mismo robot, recogida en la sección de benchmarks. Como referencia cualitativa del proyecto:

| Modelo | Tipo | Tamaño | Idiomas | Licencia |
|---|---|---|---|---|
| `zutherb/picrawler-intent` | Regresión logística sobre características hasheadas | ~2 MB | de, en | GPL-3.0 |
| `zutherb/picrawler-functiongemma` | Modelo de lenguaje ajustado con LiteRT-LM (requiere ARMv8 AES) | No disponible | No disponible | No disponible |

No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Ámbito cerrado: solo conoce los 34 comandos de este robot concreto y no mantiene conversaciones ni responde preguntas fuera del dominio.
- Falsos positivos por conversación ambiental: 36 de los 42 movimientos erróneos provienen de habla cotidiana no dirigida al robot; el autor recomienda una palabra de activación previa.
- Evidencia de voz real limitada: el conjunto hablado consiste en un único hablante y 27 comandos, por lo que el resultado de 26/27 debe tomarse como indicio, no como prueba.
- Comandos ausentes: las acciones posteriores del robot `nod`, `shake head` y `excited` no están incluidas.
- Dependencia de reglas externas: los valores libres, la división de secuencias y el rechazo de negaciones los resuelve `services/agent/intent.py`; usar el modelo aislado sin esas reglas no reproduce los resultados publicados.
- Umbral obligatorio: el autor indica actuar solo con una probabilidad de 0,6 o superior y comprobar una palabra de parada antes que el modelo.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas distribuidas; conviene revisar la compatibilidad antes de integrarlo en productos propietarios.
- Datos de entrenamiento sintéticos: no hay grabaciones humanas reales aparte de las pruebas con un hablante, por lo que el rendimiento con otros micrófonos, acentos o entornos ruidosos no está medido.
- No hay datos de sesgo, calibración probabilística ni evaluación por clase más allá de los agregados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zutherb/picrawler-intent
- Proyecto (código del robot, entrenamiento y evaluación): https://github.com/zutherb/picrawler
- Entrenamiento del clasificador: https://github.com/zutherb/picrawler/tree/master/spikes/intent
- Reglas de extracción de valores y negaciones: https://github.com/zutherb/picrawler/blob/master/services/agent/intent.py
- Web del autor: https://bernd-zuther.de
- Modelo principal del proyecto en Raspberry Pi 5: https://huggingface.co/zutherb/picrawler-functiongemma
