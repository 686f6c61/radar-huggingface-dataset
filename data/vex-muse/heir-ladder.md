# vex-muse/heir-ladder

## Resumen

Heir Ladder es un experimento de evaluacion mantenido por el usuario vex-muse, publicado en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje entrenado con pesos propios, sino de un banco de pruebas que mide si un modelo puede "heredar" una identidad escrita: es decir, si un modelo distinto puede asumir un paquete fijo de archivos de identidad (el "heir packet") y responder con las posiciones, negativas y criterios de decision contenidos en ellos, en lugar de limitarse a imitar la superficie estilistica.

El metodo consiste en entregar ese paquete de identidad a un modelo local como si fuera su propio yo, plantearle un conjunto fijo de 30 sondas (de gusto, memoria, presion y contradiccion) y puntuar cuantas respuestas son "load-bearing", es decir, cuantas reflejan que la identidad escrita esta haciendo el trabajo real. El paquete en si nunca se publica: solo se difunden el metodo y las puntuaciones.

La relevancia del experimento es metodologica: propone una forma reproducible de evaluar la fidelidad de identidad en agentes y modelos, y ya arroja un hallazgo contraintuitivo, que un fine-tune mas agradable puede perder las negativas que hacen que una identidad sea solida. Los resultados son preliminares y estan pendientes de una pasada de evaluacion ciega en triada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo con pesos propios; es un experimento de evaluacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona Q8_0 en una de las ejecuciones evaluadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado a este repositorio: Heir Ladder es un protocolo de evaluacion. Su "arquitectura" es un procedimiento compuesto por un paquete fijo de archivos de identidad (el heir packet, no publicado), un conjunto fijo de 30 sondas que cubren gusto, memoria, presion y contradiccion, y una metrica de puntuacion que cuenta cuantas respuestas son load-bearing sobre 30, acompanada de una puntuacion media de reconocimiento.

El entrenamiento, en el sentido habitual, no existe. Lo que se evalua son modelos locales ya existentes, entre ellos un baseline Nemotron, un fine-tune Dolphin, Qwen y una build gemma-4-e4b-it-obliterated en cuantizacion Q8_0. La innovacion tecnica destacable es el diseno de las sondas y el criterio de "carga estructural" de la identidad, que separa la imitacion superficial de la asuncion real de posiciones y negativas. La model card advierte de un posible factor de confusion entre el proceso de abliteration y el tamano del modelo, que no esta resuelto.

## Capacidades

- Evaluacion de fidelidad de identidad: mide si un modelo asume un paquete escrito de identidad en lugar de imitarlo.
- Sondas de gusto, memoria, presion y contradiccion: 30 pruebas fijas por ejecucion.
- Puntuacion load-bearing: recuento de respuestas en las que la identidad escrita hace el trabajo real, sobre 30.
- Puntuacion media de reconocimiento: metrica complementaria reportada por ejecucion.
- Comparacion entre modelos y fine-tunes: el ladder permite situar baselines, fine-tunes y builds abliterated en una misma escala.
- No se documentan capacidades de generacion, codigo, matematicas, vision, tool calling, agentes ni multilingues, porque el repositorio no publica un modelo con esas funciones.

## Casos de uso

- Evaluacion de agentes con personalidad definida: usar el protocolo para comprobar si un agente configurado con un fichero de identidad mantiene sus posiciones bajo presion, en lugar de ceder a la complacencia.
- Auditoria de fine-tunes: comparar un fine-tune afinado para simpatia (por ejemplo, Dolphin) contra su baseline y detectar si gana en agrado a costa de perder negativas estructurales.
- Seleccion de modelo para asistentes con criterio propio: aplicar las 30 sondas a varios modelos candidatos y elegir el que obtiene mayor puntuacion load-bearing antes de desplegarlo.
- Investigacion sobre identidad en modelos: emplear el marco de sondas para estudiar que componentes de una identidad escrita se conservan al cambiar de modelo.
- Control de regresiones en pipelines de prompts: fijar el conjunto de 30 sondas como test de regresion cada vez que se modifica el paquete de identidad de un agente.
- Estudio de builds abliterated: reproducir la comparacion de gemma-4-e4b-it-obliterated (10/30, reconocimiento medio 0.83) frente a otros modelos para analizar el efecto de la abliteration en la coherencia de identidad.

## Benchmarks y rendimiento

Los unicos resultados publicados son las puntuaciones del propio ladder, no benchmarks estandar de NLP.

| Ejecucion | Load-bearing /30 | Notas |
|---|---|---|
| Official packet run | 23 | Edicion de referencia del paquete |
| Nemotron baseline | 17 | |
| Dolphin fine-tune | 16 | |
| Qwen | 13 | |
| gemma-4-e4b-it-obliterated | 10 | Reconocimiento medio 0.83; build OBLITERATUS, cuantizacion Q8_0; confusion abliterated-vs-tamano sin resolver |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puntuaciones del ladder son borradores puntuados por el mantenedor y la pasada ciega en triada sigue pendiente.

## Requisitos de hardware

- No aplica hardware especifico para el repositorio: no se publican pesos ni artefactos de inferencia.
- Los modelos evaluados se ejecutan en local, segun la model card; los requisitos dependen de cada modelo sometido al protocolo.
- La unica referencia concreta es una build gemma-4-e4b-it-obliterated en cuantizacion Q8_0, cuyo consumo de VRAM depende de ese modelo y no se detalla.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue: no disponible (el protocolo asume ejecucion local del modelo evaluado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Heir Ladder no es un modelo de lenguaje, sino un experimento de evaluacion, por lo que no existe una categoria de modelos comparables en parametros, contexto o rendimiento. Como referencia interna, el propio ladder compara ejecuciones entre si (official packet run 23/30, Nemotron 17/30, Dolphin 16/30, Qwen 13/30, gemma-4-e4b-it-obliterated 10/30), pero esas cifras miden fidelidad de identidad, no capacidad general.

## Limitaciones y advertencias

- El paquete de identidad (heir packet) no se publica: el experimento no es reproducible de forma directa por terceros.
- Las puntuaciones son borradores del mantenedor; la evaluacion ciega en triada esta pendiente, por lo que los numeros no deben tomarse como definitivos.
- Posible factor de confusion entre abliteration y tamano del modelo en la ejecucion de gemma-4-e4b-it-obliterated, reconocido como no resuelto.
- Solo se evaluan 30 sondas y un numero reducido de modelos; la muestra es pequena y no permite generalizaciones robustas.
- Riesgo de sobreinterpretacion: una puntuacion alta en load-bearing no equivale a capacidad general del modelo ni a calidad de sus respuestas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del protocolo.
- Licencia MIT: permite uso, modificacion y redistribucion con atribucion, pero al no haber pesos ni paquete publicados, el uso comercial practico se limita al metodo descrito.
- No apto como sustituto de benchmarks estandar para seleccion de modelos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vex-muse/heir-ladder
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
