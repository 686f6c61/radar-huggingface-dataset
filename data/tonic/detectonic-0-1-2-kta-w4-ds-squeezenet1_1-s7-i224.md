# Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s7-i224

## Resumen

Detectonic 0.1.2 es un modelo de clasificacion de audio orientado a la deteccion acustica de drones y a la activacion por palabra clave (acoustic wake) en entornos de sistemas anti-dron (C-UAS). Lo desarrolla el usuario Tonic y se distribuye en Hugging Face bajo acceso restringido (gated), con licencia Apache 2.0. No es un modelo de lenguaje: es un clasificador compacto derivado de SqueezeNet 1.1 adaptado a espectrogramas de audio, pensado para ejecutarse en microcontroladores y dispositivos de borde como el ESP32.

La version 0.1.2 parte del modelo 0.1.1-KTA-w3-squeezenet1_1-s7 y aplica una cuantizacion de pesos a 4 bits (w4) sobre el pipeline de deteccion. Se exporta a ONNX y TFLite para su despliegue con onnxruntime, lo que lo hace adecuado para inferencia de baja potencia en hardware embebido. El repositorio ocupa 0.0 GB, lo que confirma su caracter extremadamente ligero.

Su relevancia actual radica en la combinacion de deteccion acustica de drones con un mecanismo de wake gated: el modelo permanece inactivo hasta que se detecta una senal de activacion, reduciendo el consumo energetico en despliegues de vigilancia continua. Los resultados declarados por el autor en validacion alcanzan un F1 de 0.9835 en la tarea unificada de deteccion de wake y clasificacion de sonido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 adaptada a clasificacion de audio (entrada tipo espectrograma i224) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de ventanas de audio de 5 s) |
| Tipos de cuantizacion | pesos a 4 bits (w4); el modelo base usa w3 |
| Idiomas soportados | no disponible (clasificacion de audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en SqueezeNet 1.1, una CNN compacta con modulos fire (convoluciones 1x1 seguidas de expansion 1x1 y 3x3) disenada originalmente para vision. Aqui se reutiliza como extractor sobre representaciones de audio con entrada de 224x224 (sufijo i224), procesando ventanas de 5 segundos. La variante w4 indica cuantizacion de pesos a 4 bits, y el sufijo ds sugiere un esquema de destilacion o downsampling adicional respecto al modelo base 0.1.1-KTA-w3.

El entrenamiento emplea el dataset Tonic/unified-drone-acoustic-cuas, una coleccion unificada de audio para deteccion de drones en escenarios C-UAS. El modelo incorpora un mecanismo de wake gated: solo ejecuta la clasificacion completa cuando se supera un umbral de activacion, lo que reduce el ciclo de trabajo (wake duty cycle) y el consumo en dispositivos de borde. No se dispone de informacion sobre el numero de tokens o muestras de audio, composicion exacta del dataset ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de presencia de drones a partir de senales acusticas.
- Deteccion de palabra clave acustica (acoustic wake) con activacion condicionada por umbral.
- Inferencia en microcontroladores y dispositivos de borde (ESP32) gracias a la cuantizacion w4 y a los formatos ONNX/TFLite.
- Bajo consumo energetico mediante el esquema gated de activacion.
- Procesamiento de ventanas de audio de 5 segundos.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No dispone de capacidades multilingues en el sentido de NLP; opera sobre senales de audio.

## Casos de uso

- Vigilancia de perimetro anti-dron: el modelo se ejecuta de forma continua en nodos de bajo consumo y solo activa la clasificacion completa cuando detecta una firma acustica compatible con dron, reduciendo el gasto energetico en despliegues de campo.
- Sensores acusticos en ESP32 para defensa C-UAS: la cuantizacion w4 y el formato TFLite permiten desplegar el modelo en microcontroladores con memoria limitada, habilitando redes de sensores distribuidos de bajo coste.
- Activacion por palabra clave en dispositivos empotrados: el mecanismo de wake gated sirve como etapa previa que despierta un sistema mayor (por ejemplo, un modulo de comunicacion) solo ante eventos acusticos relevantes.
- Monitorizacion de ruido en entornos urbanos: clasificacion de eventos sonoros especificos con latencia declarada de 2196,3 ms en ESP32 S3, adecuada para alertas no criticas en tiempo casi real.
- Investigacion en deteccion acustica: el modelo sirve como linea base reproducible y ligera para comparar tecnicas de cuantizacion y destilacion en tareas de audio.
- Integracion en pipelines de onnxruntime: al exportarse a ONNX, puede insertarse en servicios de inferencia en servidores de borde o en herramientas de validacion automatizada de senales de audio.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 (windows_5s validation) | 0.9835 |
| wake_duty_cycle | 0.6673 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 2196,3 ms |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor heldout_wake_F1 de 0 indica un fallo de generalizacion en el conjunto de validacion de wake retenido, lo que debe tenerse en cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica para el caso de uso objetivo; para validacion en servidor puede ejecutarse en CPU con onnxruntime.
- Cabe en GPU de consumo: si, aunque su despliegue natural es en dispositivos de borde (ESP32) y CPU.
- Opciones de despliegue: onnxruntime (ONNX) y TFLite; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 2196,3 ms declarados en ESP32 S3 (sufijo s31), segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de deteccion acustica de drones con cuantizacion w4 para ESP32.

## Limitaciones y advertencias

- El valor heldout_wake_F1 es 0 segun el autor, lo que sugiere que el modelo no generaliza a datos de wake no vistos; riesgo alto de falsos negativos en produccion.
- Los benchmarks declarados no estan verificados (verified: false) y proceden unicamente del autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso automatizado.
- El modelo es especifico de dominio (audio de drones y wake acustico); no es util para tareas generales de NLP, vision o generacion.
- La latencia de 2196,3 ms en ESP32 S3 puede ser excesiva para aplicaciones de respuesta en tiempo real estricto.
- No se documentan sesgos especificos ni composicion del dataset, lo que dificulta evaluar su robustez ante ruido ambiental o tipos de dron no representados.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated anade una capa de condiciones adicionales que deben revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s7-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web proporcionada.
