# tianlezeng/LeadVLA

## Resumen

LeadVLA T1 es un modelo de vision-language-action (VLA) orientado a robotica, concretamente a tareas de guiado de personas (human-robot-interaction). Desarrollado por tianlezeng, se presenta como el checkpoint T1 asociado al articulo arXiv 2611.30149 (ICLR 2027). El modelo toma como entrada historial RGB frontal y trasero, una instruccion en lenguaje natural y una ruta de referencia, y predice cuanto avanzar y como ajustar la trayectoria local, emitiendo 24 poses en coordenadas locales del robot a intervalos de 0,2 segundos.

Esta construido como un finetune del modelo base Qwen/Qwen3-VL-2B-Instruct, por lo que hereda la arquitectura vision-language de Qwen3-VL con aproximadamente 2.000 millones de parametros. El repositorio ocupa 5,0 GB e incluye el checkpoint y su configuracion; la inferencia se realiza mediante un loader especifico (`leadvla`) que combina el modelo base Qwen con el procesador correspondiente.

Su relevancia radica en que aborda un problema poco cubierto en la literatura VLA: el guiado activo de una persona designada a lo largo de una ruta planificada, con prediccion de trayectoria multimodal (poses, ritmo y perfil de velocidad) y soporte de evaluacion mediante el benchmark LeadBench y el runtime LeadInfra. Es un checkpoint de investigacion, sin licencia declarada y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3-VL-2B-Instruct (transformer multimodal) |
| Parametros totales | Aproximadamente 2.000 millones (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica BF16 para inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 5,0 GB con checkpoint y configuracion; el loader verifica el checkpoint antes de enlazarlo desde la cache de Hugging Face) |

## Arquitectura y entrenamiento

LeadVLA T1 parte de Qwen/Qwen3-VL-2B-Instruct, un modelo vision-language de ~2B parametros, y se finetunea para una tarea de control robotico: predecir una trayectoria local de 24 poses a intervalos de 0,2 segundos (equivalente a 4,8 segundos de horizonte) a partir de historial RGB frontal y trasero, una instruccion y una ruta de referencia. La salida incluye trayectoria, ritmo (pace), perfil de ritmo y predicciones de seis seguidores (follower predictions), lo que sugiere una cabeza de prediccion multimodal sobre el backbone VLM.

El pipeline de inferencia se apoya en el framework StarVLA y en un modulo `leadvla` que carga el checkpoint T1 junto con el modelo base Qwen y su procesador. La evaluacion se realiza con LeadBench (108 escenarios) sobre el runtime LeadInfra, disponible como dataset en Hugging Face. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si se emplearon tecnicas de RLHF o DPO; la model card indica explicitamente que el corpus de entrenamiento original esta excluido del repositorio. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de trayectoria robotica local: 24 poses en coordenadas locales del robot a intervalos de 0,2 segundos.
- Prediccion de ritmo y perfil de velocidad (pace y pace profile) para el avance del robot.
- Prediccion de comportamiento de seguidores: seis follower predictions por observacion.
- Entrada multimodal: historial RGB frontal y trasero, instruccion en lenguaje natural y ruta de referencia.
- Guiado de una persona designada a lo largo de una ruta planificada (human-robot-interaction).
- Inferencia por linea de comandos mediante `python -m leadvla.infer` con observaciones en formato `.npz` y salida en JSON.
- Evaluacion reproducible en LeadBench (108 escenarios) mediante `leadbench.tools.run_suite`.
- Soporte de entrenamiento con demostraciones propias segun la guia de entrenamiento del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Guiado de personas en entornos controlados: el modelo recibe la ruta de referencia y el historial RGB frontal y trasero, y predice cuanto avanzar y como ajustar la trayectoria local para conducir a la persona designada, lo que lo hace adecuado para robots de acompanamiento en pasillos, museos o instalaciones cerradas.
- Robotica de servicio en interiores: integrado en un robot movil con camaras frontal y trasera, el modelo genera trayectorias locales de 4,8 segundos que el planificador de bajo nivel puede ejecutar, gracias a la salida estructurada de poses a 0,2 segundos.
- Investigacion en human-robot-interaction: el checkpoint permite reproducir experimentos de guiado activo y comparar politicas sobre los 108 escenarios de LeadBench con el runtime LeadInfra.
- Prediccion de comportamiento de acompanantes: las seis follower predictions permiten anticipar la posicion de personas que siguen al robot, util en simulacion de multitudes o en validacion de politicas de navegacion social.
- Desarrollo de politicas de navegacion con instrucciones en lenguaje natural: la combinacion de instruccion textual, ruta de referencia e historial visual permite prototipar interfaces donde un operador describe el destino y el modelo ajusta la ruta.
- Entrenamiento con demostraciones propias: el repositorio incluye una guia de entrenamiento para adaptar el checkpoint T1 a nuevos entornos o rutas usando datos de teleoperacion propios.
- Validacion en simulacion antes de despliegue fisico: el flujo de evaluacion con LeadBench y LeadInfra permite ejecutar episodios de prueba y comprobar la instalacion antes de llevar el modelo a un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (~2B parametros) y el uso de BF16, se estima un rango de 5 a 8 GB en BF16, aunque la cifra no esta confirmada en la model card.
- GPU recomendadas: la model card exige una GPU CUDA con soporte BF16; no se enumeran modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el requisito declarado es CUDA con BF16 y Linux x86-64 con Python 3.10.
- Opciones de despliegue: el flujo oficial es el loader `leadvla` sobre PyTorch y StarVLA, con descarga del modelo base Qwen/Qwen3-VL-2B-Instruct y del checkpoint T1 desde Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-VL-2B-Instruct (~2B parametros, vision-language) y se especializa en guiado robotico; no se identifican en la informacion disponible alternativas VLA comparables con datos verificables.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeadVLA T1 | ~2B (base Qwen3-VL-2B) | No disponible | Vision-language-action para guiado de personas | No disponible | Hugging Face (tianlezeng/LeadVLA) |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | No disponible | Vision-language general | No disponible en esta ficha | Hugging Face |
| Alternativas VLA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que debe usarse en un entorno controlado y que hay que validar el comportamiento del sistema robotico completo antes de un despliegue fisico.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial queda sin marco claro y requiere consulta al autor.
- Idiomas no disponibles: no se especifican los idiomas soportados para las instrucciones en lenguaje natural.
- Corpus de entrenamiento excluido: el repositorio no incluye los datos originales de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinacion en la prediccion de trayectorias: al ser un modelo generativo de poses, no se documentan mecanismos de seguridad ni cotas de error en la informacion disponible.
- Dependencia del modelo base: el loader requiere descargar Qwen/Qwen3-VL-2B-Instruct y verificar el checkpoint T1, lo que anade pasos de configuracion y un entorno Linux x86-64 con Python 3.10 y CUDA BF16.
- Sin benchmarks publicados: no hay cifras de rendimiento verificables en la informacion disponible, lo que impide evaluar su calidad frente a alternativas.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/tianlezeng/LeadVLA
- Paper (arXiv): https://arxiv.org/abs/2611.30149
- Proyecto: https://louiszengcn.github.io/LeadVLA_PAGE/
- Codigo: https://github.com/louiszengCN/LeadVLA_CODE
- Guia para agentes: https://github.com/louiszengCN/LeadVLA_CODE/blob/main/AGENTS.md
- Quickstart: https://github.com/louiszengCN/LeadVLA_CODE/blob/main/QUICKSTART.md
- Guia de entrenamiento: https://github.com/louiszengCN/LeadVLA_CODE/blob/main/TRAINING.md
- Runtime LeadInfra (dataset): https://huggingface.co/datasets/tianlezeng/LeadInfra
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
