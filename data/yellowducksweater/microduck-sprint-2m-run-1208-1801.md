# YellowDuckSweater/microduck-sprint-2m-run-1208-1801

## Resumen

microduck-sprint-2m-run-1208-1801 es una politica de control entrenada mediante aprendizaje por refuerzo para el robot cuadrupedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un artefacto de inferencia que mapea observaciones del robot (61 dimensiones) a comandos de actuacion (14 acciones) a una frecuencia de control de 50 Hz. El autor lo publica bajo el identificador YellowDuckSweater y lo describe como un intento de conseguir una marcha mas rapida ("tried to be faster").

El modelo se distribuye en formato ONNX con un normalizador de observaciones embebido en el propio grafo, de modo que el consumidor puede alimentar observaciones en crudo sin preprocesado adicional. Se enmarca en el ecosistema microduck, que define un formato de manifiesto de politica (schema 2) y un comando `robotctl` para cargar politicas en slots del demonio de control.

Su relevancia es acotada: es una politica perpetua especifica de tarea, entrenada con el framework mjlab-microduck sobre el task_id `Mjlab-Sprint2m-MicroDuck`, sin datos publicos de rendimiento, sin licencia declarada y sin metricas de evaluacion en la model card. Resulta util como referencia reproducible de un pipeline de RL para robotica de bajo coste, no como componente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada con RL (red neuronal, topologia no detallada) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica reactiva, 61-D de observacion por paso) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; se desconoce si admite cuantizacion adicional) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto microduck) |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red (numero de capas, anchura, funcion de activacion ni tipo de politica, p. ej. MLP o red recurrente). Lo que si se especifica es la interfaz: 61 dimensiones de observacion de entrada, 14 acciones de salida y una frecuencia de control de 50 Hz, con un normalizador de observaciones integrado en el grafo ONNX. La politica es de tipo "perpetuo": se ejecuta de forma continua hasta que se le indique lo contrario, sin condicion de terminacion por episodio.

El entrenamiento se realizo con mjlab-microduck 0.1.0 (commit base `1efd853be`) sobre el repositorio `StephenForte/microduck-challenges` (commit `5eaf9ca30`), task_id `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos paralelos, semilla 67 y checkpoint 4000. El autor advierte explicitamente que el proceso no es bit-reproducible entre maquinas: repetir el entrenamiento con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, no identica. No se documentan volumen de datos, composicion del dataset ni uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Locomocion cuadrupeda: genera una marcha de tipo sprint para el robot microduck a partir de observaciones propioceptivas (61 dimensiones).
- Control reactivo a 50 Hz: produce 14 comandos de actuacion por paso de control.
- Politica perpetua: mantiene la marcha indefinidamente sin reinicio ni condicion de parada interna.
- Inferencia ONNX autocontenida: el normalizador de observaciones esta embebido, por lo que acepta observaciones en crudo.
- Despliegue integrado: compatible con el comando `robotctl policy load <slot>` del demonio microduck.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en locomotion RL: servir como politica de referencia reproducible para comparar variantes de recompensa o hiperparametros en el task `Mjlab-Sprint2m-MicroDuck`, gracias a la receta de entrenamiento documentada (semilla, commit, comando).
- Benchmark de velocidad de marcha: al ser un intento explicito de "ser mas rapido", permite medir velocidad alcanzada frente a otras politicas del mismo autor o del ecosistema microduck.
- Validacion de pipelines de despliegue: probar el flujo `robotctl policy load` y el manifiesto schema 2 en un robot real o simulador antes de integrar politicas propias.
- Docencia en robotica de bajo coste: usar el microduck y esta politica como ejemplo completo de entrenamiento con 4096 entornos paralelos y exportacion a ONNX.
- Base para fine-tuning o destilacion: punto de partida para entrenar variantes con restricciones de energia, estabilidad o terreno especifico.
- Pruebas de robustez en simulacion: evaluar la politica bajo perturbaciones (empujes, friccion variable) para caracterizar su margen de estabilidad antes de usarla en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0.0 GB) y la naturaleza del artefacto (politica ONNX de un cuadrupedo de bajo coste), es previsible que quepa en CPU o en cualquier GPU de consumo, pero no hay cifras publicadas.
- GPU recomendadas para entrenamiento: no especificadas; el comando de reproduccion usa 4096 entornos paralelos, lo que sugiere una GPU de datacenter (A100/H100) o equivalente, sin confirmacion.
- GPU de consumo: presumiblemente compatible con RTX 4090 o inferiores para inferencia, sin datos verificados.
- Opciones de despliegue: ONNX Runtime (formato nativo) y el demonio microduck via `robotctl policy load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el unico dato es la frecuencia de control objetivo de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sprint-2m-run-1208-1801 | Politica RL para microduck | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras politicas del ecosistema microduck | Politica RL para microduck | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |
| Politicas de locomotion para cuadrupedos genericos (p. ej. familias publicas de RL locomotion) | Politica RL | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso de uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Sin metricas de evaluacion: la model card no incluye velocidad alcanzada, tasa de caidas ni robustez ante perturbaciones, por lo que el rendimiento real es desconocido.
- Entrenamiento no bit-reproducible: el autor advierte que repetir el proceso genera pesos distintos, lo que complica la auditoria exacta.
- Especificidad de hardware: la politica esta entrenada para el microduck concreto (61-D de observacion, 14 acciones); no es transferible a otros robots sin reentrenamiento.
- Sin soporte de lenguaje: no debe evaluarse con criterios de LLM (alucinacion, sesgos linguisticos, contexto); esos riesgos no aplican, pero tampoco ofrece ninguna capacidad de texto.
- Riesgo de sobreajuste a simulacion: al no haber datos de sim-to-real publicados, el comportamiento en hardware fisico puede degradarse.
- Repositorio vacio en cuanto a tamano declarado (0.0 GB): conviene verificar que los artefactos (`policy.onnx`, `manifest.json`) estan efectivamente disponibles antes de integrarlo.
- Trazabilidad limitada: sin paper, blog ni demo asociados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YellowDuckSweater/microduck-sprint-2m-run-1208-1801
- Repositorio de retos y entrenamiento: https://github.com/StephenForte/microduck-challenges
- Repositorio del robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
