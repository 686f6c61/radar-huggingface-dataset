# Superstar111/pi05-yam-sharpa-pickscoop-chain-c2-6k

## Resumen

π0.5 es un modelo de vision-language-action (VLA) desarrollado originalmente por Physical Intelligence, disenado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imagenes de camaras. Este repositorio concreto, publicado por el usuario Superstar111, contiene un fine-tune de π0.5 sobre un brazo YAM equipado con una mano Sharpa Wave de 22 articulaciones, entrenado con la libreria openpi para una tarea simulada de coger una cuchara y recoger garbanzos.

El checkpoint es un artefacto de investigacion marcado explicitamente como superado por su autor: el controlador que genero sus datos de entrenamiento fue posteriormente considerado inaceptable para el robot real (el pulgar permanece abierto y la mano se apoya sobre la cuchara). Se trata del guardado final de su ejecucion, en el paso 5.999 de 6.000, entrenado el 21 de noviembre de 2026. No se ha ejecutado en un robot fisico; todo el entrenamiento y la evaluacion son en simulacion.

La relevancia de esta ficha es documental: ilustra el flujo de trabajo de openpi para adaptar π0.5 a una morfologia concreta (28 articulaciones: 6 de brazo y 22 de mano), con horizonte de accion de 10 pasos a 10 Hz y un esquema de dos comandos encadenados. Su interes practico es limitado dado que el propio autor lo retira, pero sirve como referencia de formato de checkpoint y de protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) sobre openpi, con entrada de estado discreto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (prompts en ingles en la model card) |
| Licencia | no disponible (sujeta a los terminos de openpi y de `pi05_base`) |
| Formato de pesos | parametros openpi (`checkpoint/params/`, pesos EMA) con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de Physical Intelligence y se ajusta mediante openpi (commit `d197906`, una version modificada que anade las configuraciones de este experimento, no incluida en el repositorio), con la configuracion `pi05_..._2skill_hcw_nojit`. La entrada de estado es discreta; la salida es un horizonte de accion de 10 pasos a 10 Hz sobre 28 articulaciones, donde las 6 del brazo se expresan como offsets respecto al comando anterior y las 22 de la mano en valores absolutos. El ajuste es completo (full fine-tune), no un adaptador.

El entrenamiento consistio en 6.000 pasos desde el modelo base, con batch de 32, semilla 43 y las estadisticas de normalizacion del propio dataset, ejecutado en una unica NVIDIA RTX PRO 6000 Blackwell. Los datos son 300 trayectorias simuladas (las mismas del conjunto C1 de un solo comando, grabadas el 20 de noviembre de 2026 con un controlador intermedio escrito por una sesion de agente de codificacion), divididas en dos habilidades en el primer paso en que la cuchara queda sujeta. Tras el filtro de inactividad del empaquetador resultan 36.600 filas para "pick up the spoon" y 58.800 para "scoop the beans", 95.400 en total, con imagenes de 3 camaras simuladas (cabeza, muneca, cam1) a 284 x 160. No se documenta RLHF, DPO ni ningun otro ajuste por preferencias.

## Capacidades

- Generacion de acciones de control para un brazo YAM con mano Sharpa Wave de 22 articulaciones (28 articulaciones en total).
- Seguimiento de instrucciones en lenguaje natural con dos comandos encadenados: "pick up the spoon" y "scoop the beans", con conmutacion del prompt cuando se considera completada la recogida.
- Percepcion visual multimodal a partir de tres camaras simultaneas (cabeza, muneca, cam1) a 284 x 160.
- Razonamiento visomotor de corto horizonte: prediccion de 10 pasos de accion a 10 Hz por consulta.
- Ejecucion en bucle cerrado en simulacion, con reconsultas cada 2, 5 o 7 filas predichas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos especiales de razonamiento.

## Casos de uso

- Investigacion en manipulacion simulada: reproduce el protocolo de evaluacion en bucle cerrado sobre 25 arranques retenidos x 2 muestras para comparar variantes de controladores sin riesgo fisico.
- Referencia de formato de checkpoint openpi: sirve para verificar la estructura `checkpoint/params`, `norm_stats.json` y `SHA256SUMS` al preparar despliegues propios con la misma version de openpi.
- Estudio de encadenamiento de habilidades: ejemplifica como dividir una trayectoria en dos subtareas con conmutacion de prompt por condicion de exito o por limite de 150 pasos.
- Analisis de morfologias complejas: documenta el tratamiento de 28 articulaciones con mezcla de acciones relativas (brazo) y absolutas (mano), util para disenar esquemas de accion en robots con manos antropomorficas.
- Base para ablaciones de controladores: al estar superado por un controlador juzgado inaceptable, permite medir el impacto de la calidad de los datos de demostracion en el rendimiento final.
- Docencia y divulgacion: caso concreto de un pipeline completo de agente de codificacion que genera datos, entrena una politica VLA y evalua en simulacion, con cifras de exito por configuracion de ejecucion.

## Benchmarks y rendimiento

Resultados de evaluacion en simulacion en bucle cerrado sobre 25 arranques retenidos x 2 muestras (50 episodios de 329 pasos a 10 Hz), juzgados por el evaluador propio de la tarea (exito = al menos un garbanzo transportado, cuchara en la mano al final y limites del robot respetados):

| Configuracion (filas ejecutadas por consulta) | Exitos | Episodios |
|---|---|---|
| 2 filas | 14 | 46 |
| 5 filas | 40 | 50 |
| 7 filas | 32 | 50 |
| Controlador profesor (mismos arranques) | 25 | 25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, ya que se trata de un modelo de robotica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,4 GB, lo que da una cota inferior del orden de esa cifra para cargar los pesos en precision de entrenamiento.
- GPU de entrenamiento documentada: una NVIDIA RTX PRO 6000 Blackwell para 6.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles; por el tamano del checkpoint, se requiere una GPU profesional con al menos 16-24 GB de VRAM, aunque no se confirma.
- Cabeza en GPU de consumo: no confirmado; el tamano del checkpoint sugiere que podria requerir tarjetas de gama alta (RTX 4090 o superior), sin datos verificados.
- Opciones de despliegue: openpi (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la politica opera a 10 Hz con horizonte de 10 pasos, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 (este fine-tune, YAM + Sharpa Wave, 2 comandos) | no disponible | no disponible | 14/46, 40/50 y 32/50 segun filas ejecutadas | no disponible | Hugging Face, 0 descargas |
| π0.5 base (`pi05_base`, Physical Intelligence) | no disponible | no disponible | no disponible | terminos de openpi | via openpi |
| Conjunto C1 de un solo comando (mismo autor, 300 trayectorias) | no disponible | no disponible | no disponible en esta informacion | no disponible | no disponible en esta informacion |

No se dispone de datos comparativos adicionales con otras politicas VLA (RT-2, OpenVLA, Octo y similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint explicitamente superado: el controlador que genero sus datos de entrenamiento fue juzgado inaceptable para el robot real (pulgar abierto y mano apoyada sobre la cuchara), por lo que el modelo hereda ese sesgo de comportamiento.
- Entrenado y evaluado solo en simulacion; no se ha ejecutado en un robot fisico.
- Rendimiento limitado: 40 de 50 episodios en el mejor caso (5 filas por consulta), frente a 25 de 25 del controlador profesor.
- Dependencia de una version modificada de openpi (commit `d197906`) cuyas configuraciones no se incluyen en el repositorio, lo que complica la reproducibilidad.
- El registro de la ejecucion de entrenamiento no se incluye porque nombra maquinas del cluster.
- Dataset muy reducido (300 trayectorias simuladas) y especifico de una unica tarea y morfologia; no se espera generalizacion a otros objetos, brazos o manos.
- Licencia no disponible: deben consultarse los terminos de openpi y de `pi05_base` antes de cualquier uso, incluido el comercial.
- Sin datos publicados sobre sesgos, alucinacion en el sentido linguistico, cobertura de idiomas ni robustez ante variaciones de iluminacion o textura en el mundo real.
- Riesgo de sobreajuste a los 25 arranques retenidos del protocolo de evaluacion, que no se describen en detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-pickscoop-chain-c2-6k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
