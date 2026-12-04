# Tonic/detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s7

## Resumen

Detectonic 0.1.1 KTA w3 es un clasificador acústico de audio, no un modelo de lenguaje. Lo desarrolla el usuario Tonic y se publica bajo el identificador `detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s7`. Su funcion es detectar la presencia de drones (deteccion de "wake" acustico) y clasificar sonidos en el marco de sistemas contra-UAS (c-UAS, counter-unmanned aerial systems) en el borde (edge AI). El modelo parte de la version 0.1.0 de la familia KTA y se distribuye como artefacto ONNX para ejecucion con onnxruntime.

La arquitectura se basa en ShuffleNet V2 x0.5, una red convolucional ligera pensada para dispositivos con recursos limitados, adaptada a la clasificacion de espectrogramas o ventanas de audio de 5 segundos. La nomenclatura "w3" y "s7" sugiere variantes de configuracion (probablemente ventana y stride o version de pipeline), aunque la model card no lo detalla. El modelo esta gateado en Hugging Face: requiere aceptar condiciones antes de descargarlo.

Es relevante para quienes construyen sistemas de vigilancia acustica de bajo consumo, donde un detector convolucional pequeno embebido en un pipeline ONNX permite filtrar audio en tiempo real antes de activar etapas mas costosas. No es un modelo generativo ni de proposito general: es un componente especializado de un sistema mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShuffleNet V2 x0.5 (red convolucional ligera) para clasificacion de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 5 s (segun nombre del dataset de validacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral ShuffleNet V2 con factor de ancho 0.5, una CNN disenada para eficiencia computacional mediante convoluciones con canales agrupados y operaciones de "shuffle" entre canales. Se aplica a clasificacion de audio, presumiblemente sobre representaciones tiempo-frecuencia (espectrogramas) de ventanas de 5 segundos. El sufijo "w3" y "s7" no se explica en la informacion disponible; podria corresponder a variantes de ventana, stride o de una version del pipeline KTA.

El entrenamiento se realizo sobre el dataset `Tonic/unified-drone-acoustic-cuas`, un conjunto unificado de audio acustico para c-UAS. No se dispone de datos sobre numero de horas de audio, composicion del dataset, tecnicas de aumento de datos ni si hubo destilacion desde el modelo base `Tonic/detectonic-0.1.0-KTA` (la etiqueta `base_model:quantized` sugiere una derivacion por cuantizacion o compresion del modelo 0.1.0). No se documenta uso de RLHF ni de tecnicas de alineacion, lo cual es esperable en un clasificador de audio.

## Capacidades

- Deteccion de "wake" acustico: identifica la presencia de dron en una ventana de audio (tarea binaria de activacion).
- Clasificacion de sonido asociada al pipeline c-UAS (categorias concretas no detalladas en la informacion disponible).
- Ejecucion en el borde: formato ONNX con onnxruntime, orientado a dispositivos de bajos recursos.
- Inferencia de baja latencia sobre ventanas de 5 s.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo "thinking", vision ni audio generativo; es exclusivamente un clasificador de audio.

## Casos de uso

- Vigilancia acustica perimetral: desplegar el modelo en sensores de bajo consumo que escuchan continuamente y activan una alerta cuando detectan firma acustica de dron, usando la ventana de 5 s como unidad de decision.
- Filtrado previo en pipelines c-UAS: usar el detector como primera etapa que descarta audio sin dron antes de pasar a clasificadores mas costosos o a confirmacion humana, reduciendo carga computacional.
- Dispositivos embebidos y edge: integrar el ONNX en Raspberry Pi, Jetson Nano o microcontroladores con acelerador para monitorizacion en campo sin conexion a la nube.
- Monitorizacion de infraestructuras criticas: aeropuertos, plantas industriales o recintos donde se quiera alertar de intrusion de drones por su firma sonora.
- Analisis forense de grabaciones: procesar lotes de audio grabado para localizar segmentos con posible actividad de dron y priorizar la revision.
- Investigacion en c-UAS: servir como baseline reproducible y ligero para comparar tecnicas de deteccion acustica sobre el dataset unificado.
- Sistemas de bajo consumo energetico: al ser una CNN x0.5, permite inferencia continua en dispositivos alimentados por bateria o energia solar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre la validacion `windows_5s` del dataset `Tonic/unified-drone-acoustic-cuas` (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| unified_val_F1 | 0.9982 |
| wake_duty_cycle | 0.772 |
| heldout_wake_F1 | 0 |

El valor de `heldout_wake_F1` igual a 0 indica que el modelo no generaliza a la particion de validacion reservada para la tarea de wake, lo que es una senal de alarma importante pese al alto F1 en la validacion unificada. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al ser una ShuffleNet V2 x0.5 en ONNX, cabe holgadamente en cualquier GPU consumer y en muchos aceleradores embebidos. No se dispone de cifra exacta.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para despliegue en servidor, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU y en aceleradores tipo Coral, Jetson o NPU integradas.
- Opciones de despliegue: onnxruntime (CPU/CUDA/TensorRT), ONNX Runtime Web, integracion en pipelines de Python. No aplica vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles; por el tamano de la red se espera latencia de milisegundos por ventana de 5 s en CPU moderna, pero no hay dato publicado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia de categoria, los detectores acusticos de dron suelen basarse en CNN ligeras (MobileNet, ShuffleNet, YAMNet) o en modelos de audio preentrenados (PANNs, AST, YAMNet); sin embargo, no se aportan datos de rendimiento de alternativas para una comparacion rigurosa.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| detectonic-0.1.1-KTA-w3 | no disponible | 5 s | Apache 2.0 | gated en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El F1 en la particion held-out de wake es 0, lo que sugiere sobreajuste al conjunto de validacion unificado o una discrepancia de distribucion entre particiones. No debe asumirse generalizacion a entornos reales.
- Los resultados de la model card estan marcados como no verificados; deben tratarse con cautela.
- El modelo esta gateado: requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- No hay documentacion sobre sesgos acusticos, ruido de fondo, condiciones meteorologicas ni tipos de dron cubiertos; el rendimiento en campo puede degradarse notablemente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del gate y del dataset de origen.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.
- No se documentan tipos de cuantizacion ni requisitos exactos de memoria, lo que dificulta el dimensionado de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web proporcionada (los resultados de busqueda corresponden a entidades no relacionadas con el modelo).
