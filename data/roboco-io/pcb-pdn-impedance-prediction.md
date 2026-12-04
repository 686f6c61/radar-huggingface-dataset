# roboco-io/pcb-pdn-impedance-prediction

## Resumen

PCB PDN impedance prediction es un modelo desarrollado por roboco-io que predice la impedancia compleja de punto de conduccion (driving-point impedance) en ohmios de una red de distribucion de potencia (PDN) de placas de circuito impreso. El modelo devuelve la impedancia en 64 frecuencias entre 10 kHz y 100 MHz a partir de la descripcion de la topologia del circuito, lo que permite evaluar rapidamente el comportamiento en frecuencia de una PDN sin resolver el circuito completo.

El modelo se ha entrenado desde cero, sin pesos preentrenados, sobre barridos sinteticos de impedancia de PDN generados mediante analisis nodal complejo. No se trata de un transformer de lenguaje: la model card no especifica una arquitectura de red neuronal concreta (no disponible), y el artefacto se distribuye como un fichero `model.json` con pesos que se procesan mediante un barrido complejo. La interfaz de uso es una funcion `predict` que recibe casos de circuito y devuelve los valores de impedancia por frecuencia.

Su relevancia radica en el nicho: la evaluacion de integridad de potencia en diseno de PCB suele requerir simulaciones electromagneticas o de circuito costosas. Un modelo que aproxime la impedancia con un error medio absoluto complejo de decenas de miliohmios sobre topologias sinteticas puede servir como filtro previo en exploraciones de diseno, siempre validando despues con un solver completo. La licencia Apache-2.0 facilita su integracion en herramientas de diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo entrenado desde cero, sin pesos preentrenados; inferencia sobre fichero `model.json`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: descripcion de topologia de circuito; salida: 64 frecuencias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`model.json`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de red (no disponible). El modelo se entrena desde cero, sin inicializacion a partir de pesos preentrenados. La entrada es una descripcion de circuito construida con funciones auxiliares (`circuit`, `topology`) y la salida es la impedancia compleja en 64 frecuencias fijas entre 10 kHz y 100 MHz. Los pesos se cargan desde `model.json` y se procesan con una rutina de barrido complejo (`complex_sweep`) antes de invocar `predict`.

Los datos de entrenamiento son barridos sinteticos de impedancia de PDN generados por analisis nodal complejo, publicados en el repositorio `silicon-model-factory` bajo licencia Apache-2.0. No se especifica el numero de muestras de entrenamiento ni la composicion exacta del dataset (no disponible). No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con la naturaleza numerica de la tarea.

## Capacidades

- Prediccion de impedancia compleja de punto de conduccion en 64 frecuencias entre 10 kHz y 100 MHz.
- Entrada basada en descripcion de topologia de circuito (funciones `circuit` y `topology`).
- Salida de valores complejos en ohmios por frecuencia.
- Inferencia sobre redes pasivas RLC sinteticas con un punto de suministro y un puerto de carga.
- Ejecucion local con NumPy, sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Exploracion temprana de diseno de PDN: dado un conjunto de topologias candidatas, el modelo aproxima la impedancia en 64 frecuencias para descartar configuraciones antes de lanzar un solver completo de circuito.
- Filtrado previo en optimizacion de desacoplo: evaluar rapidamente variantes de disposicion de condensadores y seleccionar las que presentan menor impedancia en las bandas de interes.
- Generacion de datasets aumentados: usar las predicciones como etiqueta aproximada para preentrenar o comparar heuristicas en pipelines internos de diseno.
- Docencia y prototipado: ilustrar el comportamiento en frecuencia de una PDN sintetica con un script NumPy ligero, sin necesidad de un simulador comercial.
- Integracion en scripts de CI de diseno electronico: validar que una topologia propuesta se mantiene dentro de umbrales aproximados de impedancia antes de la validacion formal.
- Investigacion en surrogate modeling: emplear el modelo y su baseline `two-node-rlc-v1` como referencia para desarrollar aproximaciones mas precisas sobre topologias sinteticas.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| synthetic-pcb-pdn-topology-heldout-v1 (60 barridos, 20 familias de topologia) | MAE complejo medio por familia | 32.646618 mΩ |
| Baseline two-node-rlc-v1 | MAE complejo medio por familia | 59.281527 mΩ |

Medicion realizada el 2026-12-04. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta con NumPy sobre CPU.
- GPU recomendadas: no aplica (inferencia en CPU suficiente segun la model card).
- Cabe en GPU consumer: si, aunque no es necesario; el cuello de botella es el calculo numerico, no la memoria.
- Opciones de despliegue: ejecucion directa de los scripts del repositorio con NumPy; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PCB PDN impedance prediction (roboco-io) | Surrogate numerico para impedancia de PDN | no disponible | no aplica (64 frecuencias) | MAE complejo 32.65 mΩ en heldout sintetico | Apache-2.0 | Hugging Face |
| two-node-rlc-v1 (baseline del autor) | Baseline analitico/simple | no disponible | no aplica | MAE complejo 59.28 mΩ en el mismo heldout | no disponible | Referenciado en la model card |
| Alternativas de surrogate modeling para PDN | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen otros modelos comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion cubre exclusivamente redes RLC pasivas sinteticas con un punto de suministro y un puerto de carga; la precision en placas reales no esta medida.
- La precision cerca de limites especificos de diseno no esta cuantificada.
- El autor recomienda validar las configuraciones seleccionadas con una resolucion completa de circuito antes de usarlas en produccion.
- No se especifican sesgos, pero al entrenar sobre datos sinteticos generados por analisis nodal, el modelo puede no generalizar a topologias fuera de la distribucion de entrenamiento.
- No se documenta el numero de muestras de entrenamiento ni la composicion del dataset, lo que dificulta estimar la cobertura de topologias.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias sobre precision en hardware real exige validacion independiente.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tool calling; la interfaz es programatica.

## Enlaces

- Hugging Face: https://huggingface.co/roboco-io/pcb-pdn-impedance-prediction
- Datos sinteticos de entrenamiento (repositorio): https://github.com/roboco-io/silicon-model-factory/blob/main/tasks/pcb-pdn-impedance-prediction/count_samples.py
