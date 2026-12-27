# wajason/tabletop-cutlery-dp

## Resumen

`wajason/tabletop-cutlery-dp` es un checkpoint de Diffusion Policy, entrenado con la librería LeRobot, para la tarea de manipulación robótica `HCIS-CutleryArrangement-SingleArm-v0` (proyecto del curso TAICA Physical AI Course Project, grupo 1). La política controla un brazo Franka a partir de observaciones de cámara para colocar cubiertos sobre una mesa, y se distribuye en formato safetensors con licencia MIT.

El modelo se entrenó con 377 episodios de cámara procedentes del dataset `wajason/tabletop-cutlery-img` y reporta una evaluación pública de 243/256 episodios exitosos (94,9 %, intervalo de confianza de Wilson al 95 %: [91,5 %, 97,0 %]), ejecutada una sola vez con semilla 42. El repositorio pesa 0,3 GB y contiene 87.350.968 parámetros de pesos según los metadatos del Hub.

Es relevante para desarrolladores e investigadores en robótica que necesiten una línea base reproducible de imitación visual con Diffusion Policy en simulación Isaac Sim, con código de reproducción público en GitHub. No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código, tool calling ni multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para imitación visuomotora, condicionada por cámara) |
| Parametros totales | 87.350.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint implementa una Diffusion Policy basada en cámara: genera trayectorias de acción mediante un proceso de difusión condicionado por las observaciones visuales, dentro del entorno de simulación Isaac Sim y sobre un brazo Franka en el task `HCIS-CutleryArrangement-SingleArm-v0`. La librería de referencia es LeRobot y el formato de pesos es safetensors, con 87.350.968 parámetros de pesos.

El entrenamiento es por imitación (imitation learning) a partir de 377 episodios de cámara del dataset `wajason/tabletop-cutlery-img`. No se ha publicado en la model card información sobre el número de tokens, composición del dataset, uso de RLHF/DPO u otras innovaciones técnicas (por ejemplo, decodificación especulativa o atención lineal). La evaluación pública se realizó con semilla 42 sobre 256 episodios, en una única ejecución.

## Capacidades

- Control de un brazo robótico Franka en simulación Isaac Sim para la tarea de colocación de cubiertos sobre una mesa (`HCIS-CutleryArrangement-SingleArm-v0`).
- Política visuomotora condicionada por cámara: la observación visual es la entrada principal para predecir acciones.
- Aprendizaje por imitación con Diffusion Policy, reproducible mediante la librería LeRobot.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modos especiales (thinking, audio). No es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: usar el checkpoint para repetir la evaluación pública de 243/256 episodios exitosos en Isaac Sim con semilla 42 y validar la línea base del proyecto.
- Línea base para nuevas políticas visuomotoras: comparar arquitecturas alternativas (por ejemplo, ACT o transformers de políticas) frente a este checkpoint en la misma tarea de colocación de cubiertos.
- Investigación en imitación visual con cámara: emplear el checkpoint y los 377 episodios del dataset para estudiar sensibilidad a la calidad de las observaciones visuales y al número de episodios de entrenamiento.
- Pipeline de simulación y evaluación en CI: ejecutar la evaluación automática en Isaac Sim dentro de un pipeline de integración continua para detectar regresiones de la política.
- Transferencia sim-to-real como punto de partida: utilizar la política entrenada en simulación como inicialización para experimentos de ajuste fino sobre un brazo Franka real.
- Docencia y formación en robótica de manipulación: usar el repositorio de código y el checkpoint como material reproducible para prácticas de aprendizaje por imitación con LeRobot.
- Análisis de robustez: variar la semilla, el número de episodios o las condiciones de la escena y medir la tasa de éxito frente al 94,9 % reportado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en evaluacion publica | 243/256 (94,9 %) | Semilla 42, 256 episodios, ejecucion unica |
| Intervalo de confianza (Wilson 95 %) | [91,5 %, 97,0 %] | Sobre los 256 episodios evaluados |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,3 GB y los pesos son 87.350.968 parámetros en safetensors, por lo que el requisito de memoria seria reducido, aunque no se especifica la memoria necesaria del entorno de simulacion.
- GPU recomendadas: no disponible para el modelo en si; la evaluacion se realiza en Isaac Sim sobre un brazo Franka, cuyo entorno de simulacion suele requerir GPU, pero el autor no publica requisitos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (libreria declarada en la model card) y el codigo de reproduccion en `github.com/wajason/tabletop-policy-lab`; no se indican otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se proporcionan datos de modelos comparables de la misma categoria (Diffusion Policy o politicas visuomotoras para la tarea `HCIS-CutleryArrangement-SingleArm-v0`).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wajason/tabletop-cutlery-dp | 87.350.968 | no disponible | 243/256 (94,9 %) en evaluacion publica | MIT | Hugging Face (lerobot, safetensors) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el rendimiento esta ligado al dominio especifico de la tarea de colocacion de cubiertos en Isaac Sim con un brazo Franka.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la politica puede producir trayectorias erroneas fuera de la distribucion de entrenamiento; no se reporta analisis de fallos.
- Limitaciones de contexto o idioma: no hay contexto textual ni capacidades de idioma; el modelo solo procesa observaciones visuales del entorno de simulacion.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial declaradas en la model card.
- Caveats para produccion: la evaluacion publica se realizo una unica vez con semilla 42 y 256 episodios; no se reporta evaluacion en hardware real ni transferencia sim-to-real. El modelo puede no ser adecuado para uso en produccion fisica sin validacion adicional.
- No se especifican requisitos de hardware, latencia ni cuantizacion.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/wajason/tabletop-cutlery-dp
- Dataset: https://huggingface.co/datasets/wajason/tabletop-cutlery-img
- Codigo y reproduccion: https://github.com/wajason/tabletop-policy-lab
