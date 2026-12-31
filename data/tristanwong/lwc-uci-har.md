# TristanWong/lwc-uci-har

## Resumen

lwc-uci-har es un conjunto de checkpoints de PyTorch publicados por TristanWong (Han Wang y colaboradores) como parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823). No es un modelo de lenguaje: es una familia de clasificadores de actividad humana (Human Activity Recognition, HAR) que operan sobre senales inerciales de seis ejes (dos sensores inerciales de tres ejes) muestreadas en ventanas de 128 pasos temporales, y que predicen seis clases de actividad junto con salidas de pose.

El repositorio agrupa 42 modelos de dos variantes de arquitectura (tilt y yaw) y dos metodos de entrenamiento (ADD y CFE), con tres semillas por cada uno de los siete folds del benchmark UCI HAR. Cada checkpoint incluye los parametros de normalizacion de su fold de entrenamiento. El modelo resuelve el problema de reconocimiento de actividad sin reloj, es decir, sin depender de marcas temporales absolutas, mediante eventos libres de reloj y haces de eventos.

Es relevante ahora porque propone una formulacion de "learning without clocks" con invarianza a empates y analisis del coste de estado del orden de eventos, aplicada a un benchmark estandar (UCI HAR) con resultados reportados de 95,69% (ADD) y 95,62% (CFE) en precision de ensamblado de siete folds. El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (variantes tilt y yaw; metodos ADD y CFE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana de 128 pasos temporales x 6 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card declara `en` como idioma) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) con manifiesto `CHECKPOINT_MANIFEST.json` y verificacion SHA-256 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que existen dos familias de modelos, tilt y yaw, y dos metodos de entrenamiento, ADD y directed CFE. El titulo del paper ("Tie Invariance and the State Cost of Event Order") sugiere que el trabajo aborda la invarianza frente a empates en el orden de eventos y el coste de estado asociado al orden de eventos, pero la model card no describe capas, dimensiones ni mecanismos concretos. No se indica el numero de parametros ni la composicion del dataset de entrenamiento.

Si se indica que cada checkpoint incorpora los parametros de normalizacion de su fold de entrenamiento correspondiente, que hay tres semillas por variante y metodo para cada uno de los siete folds, y que el repositorio contiene 42 checkpoints en total. La evaluacion se realiza con un ensamblado de siete folds. No se menciona RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un modelo discriminativo de clasificacion y no generativo.

## Capacidades

- Clasificacion de actividad humana en seis clases a partir de dos senales inerciales de tres ejes.
- Entrada en forma de tensor `[batch, 128, 6]` con los dos sensores en el orden de canales del benchmark.
- Salida doble: seis puntuaciones de actividad y salidas de pose.
- Funcionamiento sin reloj: no requiere marcas temporales absolutas, solo la secuencia de eventos.
- Variantes tilt y yaw, y metodos ADD y directed CFE, seleccionables por checkpoint.
- Normalizacion incluida por fold de entrenamiento.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.
- No dispone de modo de razonamiento ni de procesamiento de vision o audio.

## Casos de uso

- Monitorizacion de actividad con wearables: el modelo clasifica ventanas de 128 muestras de dos acelerometros o giroscopios de tres ejes, adecuado para dispositivos con sensores inerciales de bajo consumo que no disponen de reloj sincronizado.
- Investigacion en reconocimiento de actividad: uso de los 42 checkpoints y del protocolo de siete folds para reproducir y comparar los metodos ADD y CFE frente a lineas base en UCI HAR.
- Validacion de tecnicas de aprendizaje sin reloj: el modelo sirve como referencia empirica para estudiar invarianza a empates y coste de estado del orden de eventos en series de eventos.
- Clasificacion en entornos con muestreo irregular: al no depender de marcas temporales absolutas, es aplicable a sensores que emiten eventos con intervalos variables.
- Integracion en pipelines de analisis de movimiento: la salida de pose permite combinarse con etapas posteriores de estimacion de orientacion o seguimiento.
- Prototipado en CPU: la model card incluye un ejemplo que ejecuta una inferencia sintetica en CPU con un solo fold y semilla, util para verificar la interfaz antes de desplegar.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del ensamblado de siete folds sobre el conjunto de evaluacion de UCI HAR:

| Metodo | Ventanas correctas | Ventanas totales | Precision |
|---|---|---|---|
| ADD | 2.820 | 2.947 | 95,69% |
| CFE | 2.818 | 2.947 | 95,62% |

No se han publicado en la informacion disponible resultados por clase, matrices de confusion ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo de la model card se ejecuta en CPU con un tensor sintetico de forma `[1, 128, 6]`.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se especifica, pero el ejemplo oficial funciona en CPU, lo que sugiere requisitos muy bajos.
- Opciones de despliegue: PyTorch con el paquete `lwc` del repositorio de GitHub y `huggingface_hub` para la descarga; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reconocimiento de actividad humana ni con lineas base de UCI HAR.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial no puede evaluarse.
- El repositorio no incluye grabaciones originales ni etiquetas individuales de evaluacion, de modo que la reproduccion de resultados requiere el dataset UCI HAR y el protocolo de evaluacion originales.
- El ejemplo de la model card usa un solo fold y una sola semilla; no representa el rendimiento del ensamblado completo.
- El orden de canales de entrada debe respetarse segun el benchmark; un orden incorrecto invalida las predicciones.
- Cada checkpoint requiere los parametros de normalizacion de su fold de entrenamiento; mezclar checkpoints y normalizaciones produce resultados incorrectos.
- Riesgo de sesgo: no se documenta la composicion demografica del dataset UCI HAR ni posibles sesgos por sujeto o dispositivo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea fuera de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el repositorio es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-uci-har
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
