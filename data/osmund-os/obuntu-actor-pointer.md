# osmund-os/obuntu-actor-pointer

## Resumen
osmund-os/obuntu-actor-pointer es un modelo de red neuronal pequeno desarrollado por osmund-os (antes Obuntu, ahora OSmund) que actua como "pointer network" para seleccionar objetivos en arboles de accesibilidad web/danm, pensado para entornos de escritorio sin GPU. Se trata de un modelo entrenado completamente desde cero, en formato ONNX INT8 de 17,2 MB, con inferencia exclusiva en CPU y un objetivo especifico: apuntar elementos de una jerarquia de accesibilidad (accesibility tree) en tareas de computer-use.

El modelo esta orientado a un unico rol dentro de agentes de computer-use: dado un arbol de accesibilidad y el estado de la tarea, elegir el elemento objetivo. Su relevancia radica en que permite ejecutar componentes de agentes de escritorio en entornos CPU-only, con latencia baja (35,1 ms p50) y sin requerir VRAM, lo que facilita el despliegue en portatiles, contenedores o escritorios tradicionales.

No se dispone de informacion sobre arquitectura interna detallada, parametros exactos ni proceso de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de pointer sobre arboles de accesibilidad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card indica unicamente que se trata de un modelo entrenado "100% from scratch" (desde cero) con licencia MIT, empaquetado como ONNX INT8 de 17,2 MB. No se detalla el tipo de arquitectura interna (transformer, encoder, red de pointer clasica, etc.), ni el numero de parametros, ni los datos de entrenamiento, ni si se aplico RLHF/DPO u otra tecnica. El modelo esta especializado en un dominio concreto: la seleccion de elementos dentro de un accessibility tree.

El codigo de entrenamiento esta disponible en el repositorio osmund-os/obuntu-ai, pero no se aportan cifras sobre tokens, composicion del dataset ni innovaciones tecnicas en la model card.

## Capacidades
- Seleccion de elementos objetivo en arboles de accesibilidad (accessibility tree) para tareas de computer-use.
- Apuntado (pointing) sobre jerarquias de elementos, devolviendo el elemento objetivo dentro de la estructura proporcionada.
- Inferencia en CPU exclusivamente, sin necesidad de GPU ni VRAM.
- Modelo pequeno (17,2 MB INT8) adecuado para entornos con recursos limitados.
- Idioma de trabajo: ingles.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso fuera del rol de apuntado.

## Casos de uso
- Agentes de computer-use en escritorios sin GPU: el modelo recibe el accessibility tree y selecciona el elemento objetivo en ~35 ms, permitiendo ejecutar agentes en portatiles, VDI o contenedores sin acelerador.
- Automatizacion de interfaces de escritorio accesibles: se emplea como subcomponente de un agente mayor que delega la eleccion de objetivo al pointer.
- Pruebas de accesibilidad automatizadas: localizar controles concretos dentro del arbol de accesibilidad para validar flujos de navegacion.
- RPA ligero con requisitos de coste minimo: al no consumir VRAM ni GPU, encaja en entornos con presupuesto de hardware reducido.
- Integracion en pipelines CI/CD: el modelo puede empaquetarse en pruebas de extremo a extremo que simulan interacciones con aplicaciones accesibles.
- Inferencia en el borde (edge) y en sandboxing de escritorio: el tamanio de 17,2 MB y la latencia baja permiten ejecutarlo en entornos aislados sin acceso a red.

## Benchmarks y rendimiento
Segun la model card:

| Benchmark | Resultado |
|---|---|
| Elementos publicos de accessibility tree (n=84) | 100,0% top-1 accuracy |
| Elementos publicos de accessibility tree (n=84) | 100,0% top-3 accuracy |
| Latencia p50 (CPU) | 35,1 ms |
| Latencia p95 (CPU) | 98,3 ms |
| VRAM | 0 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El conjunto evaluado es pequeno (n=84), por lo que los resultados deben interpretarse con cautela.

## Requisitos de hardware
- VRAM: 0 MB (inferencia CPU-only).
- GPU recomendadas: no requerida; el modelo esta disenado para CPU.
- Cabe en cualquier CPU moderna; no depende de GPU consumer.
- Opciones de despliegue: runtime ONNX (por ejemplo ONNX Runtime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 35,1 ms p50 y 98,3 ms p95 en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados en la informacion proporcionada (pointer networks para accessibility trees no tienen un catalogo claro de referencia en este contexto). Indicar: no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osmund-os/obuntu-actor-pointer | no disponible (ONNX INT8, 17,2 MB) | no disponible | 100% top-1 en n=84 (accesibility tree) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Evaluacion sobre un conjunto pequeno (n=84): los resultados de 100% top-1 no garantizan el rendimiento en produccion.
- Diponibilidad del modelo limitada: 0 descargas y 0 likes en Hugging Face en el momento de redactar la ficha.
- Idioma: solo ingles; el comportamiento en interfaces en castellano u otros idiomas no esta documentado.
- Arquitectura y datos de entrenamiento no detallados: no se puede evaluar robustez, sesgos ni riesgos de alucinacion en terminos cuantitativos.
- Riesgo de sesgo derivado de los datasets de accesibilidad usados durante el entrenamiento (no disponibles en la model card).
- Uso comercial permitido por licencia MIT, pero sin garantias explicitas de idoneidad para produccion.
- El modelo solo realiza apuntado; no genera texto ni ejecuta acciones por si mismo, por lo que debe integrarse en un agente supervisor.
- Nombres de archivo y del modelo mantienen la denominacion antigua "obuntu" aunque el proyecto pasa a llamarse OSmund; posibles confusiones en integraciones.

## Enlaces
- Hugging Face: https://huggingface.co/osmund-os/obuntu-actor-pointer
- Proyecto OSmund: https://osmund.uk
- Codigo de entrenamiento: https://github.com/osmund-os/obuntu-ai
