# Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s7

## Resumen

Detectonic 0.1.1 KTA w3 cnn6_custom s7 es un modelo de clasificacion de audio publicado por Tonic en Hugging Face, disenado especificamente para la deteccion acustica de drones en entornos de sistemas anti-dron (C-UAS). No es un modelo de lenguaje: se trata de un clasificador de audio orientado a edge AI, exportado en formato ONNX para su ejecucion con onnxruntime y optimizado para operar con ventanas de audio de 5 segundos. Forma parte de la familia Detectonic, cuyo modelo base es Tonic/detectonic-0.1.0-KTA, sobre el que esta version aplica una variante concreta de configuracion (w3, cnn6, custom, s7).

El modelo aborda un problema muy concreto: identificar la firma acustica de un dron y clasificar el sonido del entorno, de modo que un sistema de vigilancia pueda activar una "wake" (alerta de presencia) y disparar el resto del pipeline de deteccion. Su relevancia radica en la combinacion de bajo coste computacional (pensado para dispositivos en el borde), licencia Apache 2.0 y un rendimiento declarado muy alto en validacion (F1 de 0,9976 sobre el split windows_5s del dataset Tonic/unified-drone-acoustic-cuas).

La informacion publica disponible es escasa: el repositorio aparece con 0 GB de tamano, 0 descargas y acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargar los pesos. No se documentan parametros, arquitectura interna detallada ni idiomas, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de audio (variante cnn6 segun el identificador del modelo); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 segundos (windows_5s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ejecucion con onnxruntime) |

## Arquitectura y entrenamiento

El identificador del modelo sugiere una red convolucional de seis capas (cnn6) con algun mecanismo de compuerta (gated, segun los tags) y una configuracion personalizada (custom) identificada como s7, sobre la base de la familia KTA de Detectonic. Se desconoce el detalle exacto de las capas, el numero de parametros y las funciones de activacion, ya que la model card no expone la arquitectura completa en la informacion disponible.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio acustico orientado a sistemas anti-dron. La evaluacion declarada se hace sobre el split de validacion windows_5s, es decir, fragmentos de audio de 5 segundos. No se documentan el volumen de datos, la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos, destilacion o ajuste fino especifico. El modelo base es Tonic/detectonic-0.1.0-KTA, del que esta version es una variante cuantizada o reentrenada (el tag base_model:quantized sugiere una derivacion por cuantizacion).

## Capacidades

- Clasificacion de audio para deteccion de drones (drone detection) en ventanas de 5 segundos.
- Deteccion de "wake" acustica: identificacion de la presencia de un dron que activa el pipeline de vigilancia.
- Clasificacion del sonido del entorno (sound classification) dentro del mismo modelo.
- Ejecucion en edge AI mediante ONNX Runtime, apta para dispositivos con recursos limitados.
- Orientado a sistemas C-UAS (counter-UAS), es decir, defensa contra drones no autorizados.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Vigilancia perimetral anti-dron: el modelo escucha continuamente fragmentos de 5 segundos y activa una alerta cuando detecta la firma acustica de un dron, disparando camaras o contramedidas en un sistema C-UAS.
- Sensores acusticos en infraestructuras criticas: despliegue en aeropuertos, plantas industriales o prisiones para detectar intrusiones de drones mediante microfonos de bajo coste y un dispositivo edge con ONNX Runtime.
- Monitorizacion de espacios protegidos: integracion en nodos IoT con alimentacion limitada, ya que el formato ONNX y la orientacion edge permiten ejecucion en hardware modesto sin GPU dedicada.
- Clasificacion de paisaje sonoro urbano: uso del componente de sound classification para etiquetar eventos acusticos del entorno y filtrar falsos positivos antes de la alerta de dron.
- Investigacion en acustica C-UAS: banco de pruebas reproducible sobre el dataset unified-drone-acoustic-cuas para comparar variantes de la familia Detectonic.
- Sistemas de seguridad distribuidos: combinacion de varios nodos Detectonic que reportan a un servidor central, usando la wake acustica como primer filtro para reducir el ancho de banda y el consumo energetico.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0,9976 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0,7778 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0 |

El F1 de validacion es muy alto, pero el F1 en el conjunto heldout de wake es 0, lo que indica una brecha clara entre validacion y generalizacion en la tarea de wake. El wake_duty_cycle de 0,7778 sugiere que el modelo mantiene la alerta activa durante aproximadamente el 78 % del tiempo en el que deberia. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX orientado a edge, es probable que quepa en CPU y en GPUs de gama baja, pero no se documentan cifras.
- GPU recomendadas: no disponibles. Por su orientacion edge, se espera ejecucion en CPU, NPU o GPU integrada, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el formato ONNX y el enfoque edge, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion acustica de drones en la busqueda proporcionada. La comparacion con alternativas de la misma categoria se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| detectonic-0.1.1-KTA-w3-cnn6_custom-s7 | no disponible | ventana de audio 5 s | F1 val 0,9976; heldout wake F1 0 | apache-2.0 | gated en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El F1 en el conjunto heldout de wake es 0, lo que indica que el modelo puede no generalizar a condiciones acusticas no vistas durante el entrenamiento; es un riesgo serio para produccion.
- El alto F1 de validacion (0,9976) puede reflejar sobreajuste al split windows_5s del dataset, dado el bajo rendimiento en heldout.
- No se documentan sesgos, pero al ser un modelo acustico puede verse afectado por el entorno (ruido urbano, viento, otros sonidos) de forma no caracterizada.
- Riesgo de falsos positivos y falsos negativos en la deteccion de drones; no se aportan tasas de error por clase.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita la reproducibilidad inmediata.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el rendimiento en dominios distintos al dataset de entrenamiento.
- No es un modelo de lenguaje: no debe evaluarse con metricas de texto ni usarse para tareas generativas.
- El repositorio figura con 0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar publicos o que el modelo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web proporcionada.
