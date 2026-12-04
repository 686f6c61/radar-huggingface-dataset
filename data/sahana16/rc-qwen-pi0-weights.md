# Sahana16/rc-qwen-pi0-weights

## Resumen

El repositorio `Sahana16/rc-qwen-pi0-weights` es un paquete de pesos combinados publicado por el usuario Sahana16 en el contexto del Reality Check Hackathon. No se trata de un modelo entrenado desde cero, sino de un bundle que agrupa tres componentes: los pesos de `Qwen/Qwen2.5-VL-3B-Instruct` (bajo licencia Apache-2.0), los pesos de `lerobot/pi0_base` (modelo de robotica derivado de PaliGemma/Gemma) y el tokenizer de `google/paligemma-3b-pt-224` con sus ficheros de licencia y aviso.

El objetivo del bundle es proporcionar un sistema dual (vision-lenguaje + politica de accion robotica) listo para usarse offline en el hackathon, mediante la variable de entorno `RC_WEIGHTS_DIR=/weights`. La parte Qwen2.5-VL aporta comprension multimodal y razonamiento en lenguaje natural, mientras que pi0 aporta la generacion de acciones motoras para control robotico. El repositorio ocupa 70,9 GB y esta etiquetado con la libreria `lerobot` y el pipeline `robotics`.

Es relevante para desarrolladores de robotica que quieran reproducir el stack del hackathon sin depender de descargas online, pero conviene senalar que no es un modelo original: es una agregacion de artefactos de terceros con licencias heterogeneas (Apache-2.0 y Gemma Terms of Use), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dual: VLM (Qwen2.5-VL, transformer multimodal) + politica de accion robotica pi0 (derivada de PaliGemma) |
| Parametros totales | No disponible de forma agregada; Qwen2.5-VL-3B-Instruct tiene 3B; pi0_base no especificado en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio (Qwen2.5-VL-3B-Instruct soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el campo de idiomas del repo esta vacio) |
| Licencia | Gemma Terms of Use (componentes pi0 y tokenizer); Qwen2.5-VL bajo Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 70,9 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El bundle no documenta entrenamiento propio. Se compone de tres artefactos: (1) `qwen/`, correspondiente a `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer multimodal de 3B parametros orientado a instrucciones con capacidad de vision-lenguaje; (2) `pi0/`, correspondiente a `lerobot/pi0_base`, una politica de accion para robotica derivada de PaliGemma/Gemma que mapea observaciones visuales y consignas a acciones motoras; y (3) `paligemma_tokenizer/`, con el tokenizer y los ficheros de licencia/aviso de `google/paligemma-3b-pt-224`.

La innovacion del paquete es de integracion, no de modelado: empaqueta en un unico directorio los pesos necesarios para un sistema dual (percepcion/razonamiento + accion) y los expone mediante `RC_WEIGHTS_DIR=/weights` para su uso offline. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal para ninguno de los componentes en la informacion disponible.

## Capacidades

- Comprension de imagenes y texto mediante Qwen2.5-VL-3B-Instruct (vision-lenguaje).
- Razonamiento en lenguaje natural y seguimiento de instrucciones del componente Qwen.
- Generacion de acciones roboticas mediante la politica pi0_base de LeRobot.
- Integracion dual: el VLM puede interpretar escenas y consignas, y pi0 traducirlas a control motor.
- Despliegue offline mediante la variable de entorno `RC_WEIGHTS_DIR`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales (thinking mode, audio): no disponibles en la informacion.

## Casos de uso

- Reproduccion del stack del Reality Check Hackathon: el bundle permite montar el entorno completo sin descargas externas usando `RC_WEIGHTS_DIR=/weights`, lo que facilita la evaluacion offline y la reproducibilidad entre participantes.
- Manipulacion robotica guiada por lenguaje: pi0_base recibe consignas y observaciones visuales, y Qwen2.5-VL puede asistir en la interpretacion de la escena para descomponer la tarea en instrucciones mas simples.
- Prototipado rapido de politicas de accion: al incluir `lerobot/pi0_base`, se puede partir de una politica preentrenada y ajustarla con datos propios en tareas de picking, colocacion o ensamblaje.
- Investigacion en sistemas duales: util para comparar el rendimiento de un VLM de 3B como modulo de percepcion frente a alternativas, manteniendo fija la politica de accion.
- Demos de robotica en entornos sin conectividad: el empaquetado offline es adecuado para ferias, laboratorios aislados o entornos industriales sin acceso a Internet.
- Evaluacion de licencias en pipelines mixtos: sirve como caso practico para estudiar la combinacion de componentes Apache-2.0 (Qwen) con componentes bajo Gemma Terms of Use (pi0, tokenizer) en un mismo despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 70,9 GB, por lo que se necesita espacio en disco de al menos esa cifra para descargarlo completo.
- VRAM estimada: no disponible en la informacion. Como referencia orientativa no confirmada, un VLM de 3B en precision completa requiere del orden de 6-8 GB solo para pesos, y pi0_base anade requisitos adicionales no especificados.
- GPU recomendadas: no disponibles en la informacion.
- Viabilidad en GPU de consumo: no confirmada; depende del componente pi0 y de la precision de carga, no documentados.
- Opciones de despliegue: LeRobot (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rc-qwen-pi0-weights (este bundle) | Qwen2.5-VL-3B + pi0_base (no agregado) | No disponible | Gemma Terms of Use + Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct | 3B | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| lerobot/pi0_base | No disponible | No disponible | Derivada de Gemma | Hugging Face (LeRobot) |
| google/paligemma-3b-pt-224 | 3B | No disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo original ni un entrenamiento nuevo: es una agregacion de pesos de terceros, por lo que hereda todas las limitaciones de Qwen2.5-VL-3B-Instruct y de pi0_base.
- Licencia mixta: los componentes pi0 y el tokenizer estan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, lo que impone restricciones adicionales al uso comercial respecto a la parte Apache-2.0 de Qwen.
- El repositorio no declara idiomas soportados, contexto, cuantizaciones ni requisitos de hardware; cualquier despliegue en produccion requiere verificacion adicional.
- Riesgo de alucinacion: inherente al componente VLM Qwen2.5-VL-3B-Instruct, no evaluado en esta ficha.
- Sesgos conocidos: no documentados en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia de uso real y validacion por la comunidad.
- El uso offline depende de configurar correctamente `RC_WEIGHTS_DIR=/weights`; una ruta incorrecta impide la carga del sistema dual.
- No se documentan resultados de benchmarks ni latencias, por lo que no se puede garantizar un rendimiento concreto en tareas roboticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sahana16/rc-qwen-pi0-weights
- Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- LeRobot pi0_base: https://huggingface.co/lerobot/pi0_base
- PaliGemma 3B pt 224: https://huggingface.co/google/paligemma-3b-pt-224
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
