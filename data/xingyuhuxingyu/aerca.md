# xingyuHuxingyu/AERCA

## Resumen

AERCA es un método de aprendizaje por refuerzo para agentes de texto que combina recuperación adaptativa de experiencias con asignación de crédito consciente de la memoria. El repositorio `xingyuHuxingyu/AERCA`, publicado por el autor xingyuHuxingyu, proporciona políticas entrenadas para el entorno ScienceWorld junto con sus tokenizadores y las librerías de experiencias utilizadas durante la evaluacion.

El autor aclara que los pesos originales del articulo no se conservaron, por lo que cada metodo se volvio a entrenar y se guardo el checkpoint del paso 100. Con esos archivos se pueden ejecutar los agentes y reproducir las evaluaciones publicadas sobre las mismas 259 instancias de ScienceWorld.

El repositorio pesa 122,1 GB e incluye cuatro variantes entrenadas (AERCA, GRPO, GiGPO y MiGPO, estas tres ultimas con memoria compartida), lo que lo convierte en un material de comparacion experimental entre metodos de RL para agentes, mas que en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica `AutoModelForCausalLM` de Transformers; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de Transformers; el repo tambien incluye tokenizadores y librerias de experiencias en JSON) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: solo indica que las politicas se cargan con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers y que el pipeline declarado es `reinforcement-learning`. No se especifican numero de parametros, tipo de transformer, datos de preentrenamiento ni composicion del dataset.

El entrenamiento reportado es de aprendizaje por refuerzo sobre ScienceWorld, un entorno de tareas cientificas en texto. El metodo propuesto, AERCA, combina recuperacion adaptativa de experiencias con asignacion de credito consciente de la memoria; se compara contra GRPO, GiGPO y MiGPO con memoria compartida. Cada metodo se reentreno y se guardo el checkpoint del paso 100, junto con su libreria de experiencias (`memory_state.json`) y el estado de evaluacion (`evaluation_state.json`). El repositorio tambien conserva evaluaciones intermedias de AERCA en los pasos 20, 40, 60 y 80 dentro de `aerca/training_history/`, y registros historicos de experimentos en ScienceWorld y WebShop.

## Capacidades

- Control de politica para tareas de agentes en entornos textuales (ScienceWorld), con acciones y observaciones en lenguaje natural.
- Recuperacion adaptativa de experiencias previas mediante un controlador de recuperacion y su fichero `memory_state.json`.
- Asignacion de credito consciente de la memoria durante el entrenamiento por refuerzo.
- Evaluacion reproducible sobre un conjunto fijo de 259 instancias de ScienceWorld.
- Comparacion entre metodos de RL (AERCA, GRPO, GiGPO, MiGPO) usando los checkpoints incluidos.
- Carga estandar con Transformers (`AutoModelForCausalLM`, `AutoTokenizer`) y compatible con endpoints.
- No se documentan capacidades de tool calling, agentes multi-paso fuera del entorno, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de resultados de investigacion: descargar `aerca/checkpoint-100` y ejecutar la evaluacion sobre las 259 instancias de ScienceWorld para verificar la tasa de exito del 46,72% y la puntuacion media de 30,24.
- Comparativa de metodos de RL para agentes: ejecutar los cuatro checkpoints (AERCA, GRPO, GiGPO, MiGPO) bajo el mismo protocolo y comparar tasas de exito y puntuaciones medias.
- Estudio de curvas de aprendizaje: analizar las evaluaciones de AERCA en los pasos 20, 40, 60 y 80 almacenadas en `aerca/training_history/` para medir la evolucion durante el entrenamiento.
- Analisis de recuperacion de memoria: inspeccionar `memory_state.json` y las librerias de experiencias para estudiar como la recuperacion adaptativa afecta al comportamiento del agente.
- Reutilizacion como politica base en entornos textuales similares: cargar el checkpoint con Transformers e integrarlo como politica en un bucle de agente propio.
- Verificacion de protocolos de evaluacion: usar `evaluation_state.json` y los registros historicos de ScienceWorld y WebShop para auditar el entorno, la instantanea y el protocolo de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint del paso 100 sobre las mismas 259 instancias de ScienceWorld:

| Checkpoint | Exitos de ejemplo | Tasa de exito | Puntuacion media de tarea |
|---|---:|---:|---:|
| AERCA | 121/259 | 46,72% | 30,24 |
| GiGPO con memoria compartida | 111/259 | 42,86% | 27,91 |
| MiGPO con memoria compartida | 107/259 | 41,31% | 24,36 |
| GRPO con memoria compartida | 96/259 | 37,07% | 21,28 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no indica numero de parametros ni precision, y el repositorio completo pesa 122,1 GB por incluir cuatro checkpoints y librerias de experiencias.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante Transformers (`AutoModelForCausalLM.from_pretrained` con `torch_dtype="auto"` y `device_map="auto"`); el modelo esta marcado como compatible con endpoints. No hay instrucciones para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Dentro del propio repositorio se comparan metodos de RL sobre ScienceWorld en el paso 100:

| Metodo | Exitos | Tasa de exito | Puntuacion media | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AERCA | 121/259 | 46,72% | 30,24 | no disponible | incluido en el repo |
| GiGPO con memoria compartida | 111/259 | 42,86% | 27,91 | no disponible | incluido en el repo |
| MiGPO con memoria compartida | 107/259 | 41,31% | 24,36 | no disponible | incluido en el repo |
| GRPO con memoria compartida | 96/259 | 37,07% | 21,28 | no disponible | incluido en el repo |

No se dispone de comparaciones con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial, por lo que debe consultarse al autor antes de cualquier despliegue productivo.
- Los pesos corresponden a una nueva ejecucion del entrenamiento (paso 100), no a los del articulo original, que no se conservaron; los resultados pueden diferir de los reportados en el paper.
- El alcance es un entorno de investigacion concreto (ScienceWorld) y no se documentan capacidades generales de generacion, razonamiento ni codigo.
- No se proporcionan datos sobre sesgos, idiomas ni riesgo de alucinacion.
- Para replicar la evaluacion es necesario restaurar el `memory_state.json` correcto en el controlador de recuperacion y mantener las librerias de experiencias en modo solo lectura; de lo contrario, los resultados no sera comparables.
- El checkpoint `evaluation_state.json` identifica el entorno y la instantanea usados; Transformers solo carga la politica y el tokenizador.
- El tamano del repositorio (122,1 GB) obliga a descargar selectivamente un unico checkpoint con el patron `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/xingyuHuxingyu/AERCA
- Registros y verificacion de ScienceWorld: https://huggingface.co/xingyuHuxingyu/AERCA/blob/main/historical-logs/scienceworld/README.md
- Contextos de entrenamiento y librerias de experiencias de ScienceWorld: https://huggingface.co/xingyuHuxingyu/AERCA/tree/main/historical_records/scienceworld
- Resultados de WebShop y protocolo de evaluacion: https://huggingface.co/xingyuHuxingyu/AERCA/blob/main/historical-logs/webshop/README.md
