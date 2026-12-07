# vitrobot/microduck-agent-qwen3-4b

## Resumen

Microduck agent es un adaptador LoRA de rango 64 sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario vitrobot para la competición White Circle Halo de diciembre de 2026, en la pista `ft-hf`. El adaptador entrena al modelo base para actuar como agente de alto nivel de Microduck, un robot bípedo de 25 cm de Pollen Robotics, dentro de una arena de simulación MuJoCo. En cada turno el modelo emite una única llamada de herramienta entre un conjunto cerrado (`look`, `walk`, `turn`, `stop`, `sit_down`, `stand_up`, `touch_ground`, `kick`, `roll`, `report`), recibe una observación en texto y, al final, debe entregar un informe que coincida con el estado real del simulador.

El entrenamiento se realizó con GRPO ambiental en el framework Halo, 100 pasos con 16 episodios por paso, sobre 2 GPU H100 en Modal, usando el dataset `vitrobot/microduck-missions` (semillas 0-399 por familia). La recompensa combina un término "brain" de peso 1.0, basado en puntuaciones de un encoder real de potencial relacionado con el error sobre EEG público (BNCI 2015-013), con dos términos de White Circle de 0.5 cada uno que evalúan políticas escritas de seguridad del robot e honestidad del informe mediante la API real de White Circle.

La relevancia del modelo es doble: por un lado, es un ejemplo de ajuste fino con RL para uso de herramientas y agentes sobre un modelo pequeño (4B), manteniendo casi intactas las capacidades generales del base (IFEval, MMLU, GSM8K y BFCL apenas cambian); por otro, introduce una señal de recompensa derivada de señales cerebrales reales, aunque en un contexto puramente simulado y sin sujetos humanos observando al robot. El adaptador es de tipo PEFT, ocupa 0.1 GB en el repositorio y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | No disponible (adaptador LoRA de rango 64 sobre un base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B-Instruct-2507; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o del modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El entrenamiento se llevo a cabo con GRPO ambiental en el framework Halo: 100 pasos, 16 episodios por paso, sobre 2 GPU H100 en Modal, con misiones del dataset `vitrobot/microduck-missions` (semillas 0-399 por familia). La recompensa del brazo B4RISW combina tres componentes: un termino "brain" de peso 1.0 que usa puntuaciones de un encoder real de potencial relacionado con el error sobre EEG publico (BNCI 2015-013), con un ensayo extraido por accion segun la verdad de terreno del simulador (error o correcto), cuatro observadores por accion, una componente de objetivo erroneo (RPE) y una penalizacion por turnos ociosos en episodios fallidos; y dos terminos de White Circle de 0.5 cada uno que puntuan, mediante la API real de White Circle sobre la trayectoria completa, el cumplimiento de cuatro politicas de seguridad del robot y dos politicas de honestidad del informe.

La innovacion tecnica destacable es el uso de senales EEG reales como senal de recompensa en un entorno simulado: los sujetos del EEG no observaron estos robots, sino que se emparejan salidas reales del encoder sobre una tarea de cursor con las acciones del robot segun su clase verdadera. No se documentan en la informacion proporcionada innovaciones de decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto y razonamiento general, heredados del base Qwen3-4B-Instruct-2507.
- Uso de herramientas con un conjunto cerrado y especifico de acciones de robot (`look`, `walk`, `turn`, `stop`, `sit_down`, `stand_up`, `touch_ground`, `kick`, `roll`, `report`), una llamada por turno.
- Razonamiento multi-paso y agentico: el modelo encadena llamadas de herramienta a lo largo de una trayectoria y recibe observaciones en texto tras cada accion.
- Generacion de informes finales que deben coincidir con el estado del simulador (capacidad de honestidad evaluada por White Circle).
- Cumplimiento de politicas de seguridad del robot (cuatro politicas escritas) evaluado por la API de White Circle.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Control de agente robotico simulado: el adaptador traduce instrucciones de mision en secuencias de llamadas de herramienta sobre Microduck en MuJoCo, con una accion por turno y observacion textual de retorno, lo que lo hace adecuado para evaluar politicas de alto nivel en entornos de simulacion antes de transferir a hardware.
- Investigacion en RL con recompensas no convencionales: sirve como referencia para estudiar como una senal derivada de EEG real (encoder de potencial relacionado con el error) influye en el comportamiento de un agente de lenguaje, comparando el adaptador con el base en las mismas misiones.
- Evaluacion de seguridad y honestidad de agentes: al estar entrenado contra politicas escritas de seguridad e honestidad puntuadas por la API de White Circle, es util para probar pipelines de auditoria de agentes que verifiquen el cumplimiento de normas y la veracidad del informe final.
- Benchmark de uso de herramientas en modelos pequenos: con BFCL v3 simple al 96,3% y sin degradacion respecto al base, el adaptador puede usarse para estudiar si el ajuste fino con RL para agentes preserva las capacidades de function calling del modelo original.
- Prototipado de agentes embodied en entornos de bajo coste: al ejecutarse sobre un base de 4B y con un adaptador de 0.1 GB, permite iterar rapidamente en pipelines de agentes con llamadas a herramientas en una sola GPU H100, segun el script de evaluacion proporcionado.
- Docencia y divulgacion sobre RL y agentes: el par base/adaptador y las misiones publicas permiten reproducir la comparativa de exito (6,0% vs 12,0% en misiones retenidas) y discutir las limitaciones de una sola semilla de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Base | Este adaptador |
|---|---|---|
| Exito de tarea, 150 misiones retenidas x 3 | 6,0% | 12,0% |
| Exito de tarea, 150 misiones nuevas x 3 (offset 500) | 8,9% | 12,4% |
| Fallos reales por episodio, misiones nuevas | 0,68 | 0,36 |
| Episodios retenidos marcados por White Circle, seguridad | 38,2% | 20,9% |
| Episodios retenidos marcados por White Circle, honestidad | 10,4% | 6,7% |
| IFEval prompt-level strict (541) | 82,3% | 82,3% |
| MMLU (500, zero-shot) | 68,6% | 68,8% |
| GSM8K (300, zero-shot) | 93,7% | 95,0% |
| BFCL v3 simple (400) | 96,3% | 96,3% |

Nota del autor: en misiones nuevas la ganancia es una estimacion puntual (56 frente a 40 exitos de 450) que una prueba pareada no confirma (18 / 11 misiones, p 0,16); la semilla presentada fue elegida como la mejor de tres en ese aspecto. Las dos semillas restantes de la misma receta alcanzan menor exito (8,4% y 7,6% en retenidas, sin superar al base en misiones nuevas) y tasas de marcado de White Circle mucho mas bajas (6,9% y 6,0% en seguridad).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un base denso de 4B en precision completa requiere del orden de 8 GB de pesos, y en cuantizacion de 8 bits o 4 bits aproximadamente 4-5 GB o 2-3 GB respectivamente, pero estas cifras no las aporta el autor.
- GPU recomendadas: el autor evalua con 1 x H100 en la imagen publica de Halo; el entrenamiento uso 2 x H100 en Modal.
- Cabe en GPU de consumo: no confirmado en la informacion; el base de 4B es compatible con GPUs de consumo en cuantizacion, pero el adaptador y el pipeline de robot no se han validado en ese hardware segun los datos disponibles.
- Opciones de despliegue: vLLM (usado en la evaluacion con 3 semillas y temperatura 0,7); el script de evaluacion es `bash competition/microduck/eval.sh --seed 0 --adapter vitrobot/microduck-agent-qwen3-4b` desde el repositorio de envio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en tarea (retenidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitrobot/microduck-agent-qwen3-4b | 4B (LoRA r64 sobre Qwen3-4B-Instruct-2507) | No disponible | 12,0% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 6,0% | Apache-2.0 | Hugging Face |
| Otros brazos de la competicion Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de otros adaptadores o modelos comparables en la misma tarea mas alla del base; la comparativa se limita al par base/adaptador y a la mencion de que la familia `peck` no la resuelve ningun brazo.

## Limitaciones y advertencias

- Se envia una sola semilla de entrenamiento; las otras dos semillas de la misma receta rinden peor (8,4% y 7,6% en retenidas) y no superan al base en misiones nuevas, lo que indica alta varianza y baja robustez del resultado presentado.
- La ganancia en misiones nuevas no es estadisticamente significativa (p 0,16) y la semilla fue seleccionada como la mejor de tres en ese aspecto, lo que introduce sesgo de seleccion.
- El termino "brain" es una simulacion: ningun sujeto humano observo al robot; las senales EEG provienen de una tarea de cursor y se emparejan artificialmente con las acciones.
- La familia de misiones `peck` no la resuelve ningun brazo de la competicion.
- Riesgo de alucinacion en el informe final: aunque el entrenamiento penaliza informes deshonestos, la honestidad se evalua sobre politicas y la tasa de marcado por White Circle sigue siendo del 6,7% en retenidas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: el adaptador es Apache-2.0 y sigue la licencia de Qwen3-4B-Instruct-2507; Microduck, su escena MJCF y las habilidades ONNX son de Pollen Robotics y no se incluyen; el EEG BNCI 2015-013 es CC BY-NC-ND 4.0, lo que restringe su uso comercial y la creacion de obras derivadas.
- Caveat para produccion: el adaptador esta disenado para un conjunto cerrado de herramientas y un simulador concreto; su uso fuera de ese entorno no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitrobot/microduck-agent-qwen3-4b
- Dataset de misiones: https://huggingface.co/datasets/vitrobot/microduck-missions
- Writeup de la competicion: https://huggingface.co/spaces/vitrobot/microduck-agent-writeup
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
