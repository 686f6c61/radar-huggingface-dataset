# PerceptronAI/Isaac-0.5-YAM

## Resumen

Isaac-0.5-YAM es un checkpoint de politica robotica (vision-language-action, VLA) obtenido al afinar el modelo base Isaac 0.5 de PerceptronAI sobre demostraciones de manipulacion bimanual con el robot YAM. El modelo consume tres vistas RGB (camara superior y dos camaras de muneca), una instruccion en lenguaje natural y el estado articular de ambos brazos, y predice objetivos absolutos de articulaciones y pinzas para las dos extremidades. Se distribuye como policy de LeRobot con pesos en safetensors y esta pensado para control de robots reales, no para generacion de texto.

El checkpoint corresponde al paso 200.000 de un afinamiento ejecutado en 32 GPUs con batch global de 256 secuencias y longitud de secuencia de 2.048 tokens. Los datos de entrenamiento provienen de los conjuntos xDoF ABC-130k y MolmoAct2 Bimanual YAM Dataset. El repositorio ocupa 142,9 GB y acumula 61 descargas y 5 likes en el momento de la consulta, lo que indica un modelo de nicho orientado a investigacion en robotica.

Su relevancia actual radica en que empaqueta un VLA de gran escala en un pipeline reproducible de LeRobot, con scripts de inferencia y de afinamiento listos para usar. No obstante, la informacion publica disponible es escasa: no se detallan parametros, licencia ni resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) sobre el modelo base Isaac 0.5; policy LeRobot `PerceptronIsaacPolicy` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | secuencia de entrenamiento de 2.048 tokens (no se especifica contexto de inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de inferencia usa float32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo LeRobot, 142,9 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Isaac 0.5; solo indica que se trata de una policy de robotica integrada en LeRobot bajo la clase `PerceptronIsaacPolicy`. La interfaz de entrada combina tres imagenes RGB (vista superior, muneca izquierda y muneca derecha), el vector de estado de ambos brazos y una instruccion textual. La salida es un chunk de acciones de 60 x 14, es decir, 60 pasos temporales con 14 dimensiones de accion por paso (articulaciones y pinzas de los dos brazos).

El afinamiento se realizo sobre demostraciones bimanuales de los datasets xDoF ABC-130k y MolmoAct2 Bimanual YAM Dataset, durante 200.000 pasos en 32 GPUs con batch global de 256 secuencias y longitud de 2.048 tokens. El repositorio incluye un script de afinamiento (`scripts/finetune.py`) compatible con entrenamiento distribuido, precision mixta bf16, FSDP con offload a CPU y `dp_shard`. No se documentan en la informacion disponible detalles sobre RLHF, DPO, composicion exacta del dataset ni innovaciones de atencion o decodificacion.

## Capacidades

- Control bimanual de robot: predice objetivos absolutos de articulaciones y pinzas para los dos brazos a partir de observaciones visuales y de estado.
- Percepcion multivista: procesa simultaneamente camara superior y dos camaras de muneca.
- Seguimiento de instrucciones en lenguaje natural: la tarea se pasa como cadena de texto en la observacion (`observation["task"]`).
- Generacion de chunks de accion: devuelve 60 x 14 acciones por observacion, lo que permite ejecutar politicas a mayor frecuencia que la inferencia del modelo.
- Afinamiento sobre nuevos datasets LeRobot: el repositorio incluye pipeline de fine-tuning con FSDP y precision mixta.
- Integracion con el ecosistema LeRobot: clases de preprocesado y postprocesado (`make_pre_post_processors`) y carga via `from_pretrained`.
- Capacidades de texto general, razonamiento, codigo o vision fuera del ambito robotico: no disponible en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponible.

## Casos de uso

- Manipulacion bimanual en laboratorio: el modelo ejecuta tareas de ensamblaje o recogida de objetos con dos brazos YAM, usando las tres camaras para localizar piezas y el estado articular para coordinar ambas extremidades.
- Investigacion en VLA: sirve como checkpoint de referencia para comparar tecnicas de imitacion bimanual sobre el mismo hardware y los mismos datasets publicos (xDoF ABC-130k y MolmoAct2).
- Afinamiento sobre tareas propias: partiendo de este checkpoint, un equipo puede reentrenar con `scripts/finetune.py` sobre su propio dataset LeRobot y adaptar la politica a una celda de trabajo concreta.
- Evaluacion de robustez ante instrucciones: al aceptar una tarea en texto, permite medir como varian las trayectorias generadas al reformular la instruccion, util para estudiar sesgos linguisticos en politicas VLA.
- Prototipado de pipelines de robotica con LeRobot: la integracion con `PerceptronIsaacPolicy` y los pre/postprocesadores facilita montar un bucle de inferencia completo en pocas lineas.
- Benchmark interno de hardware: con 142,9 GB de pesos, sirve para medir latencia y throughput de inferencia de un VLA de gran escala en distintas configuraciones de GPU.
- Docencia y demostraciones: el ejemplo incluido con imagenes de bloques que deletrean "ISAAC" permite reproducir una demo de manipulacion sin preparar datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 142,9 GB y el ejemplo de inferencia carga las imagenes en float32, lo que sugiere requisitos de memoria elevados.
- GPU recomendadas: el afinamiento se realizo en 32 GPUs (modelo no especificado); para inferencia se recomienda hardware de centro de datos tipo A100 o H100 dada la magnitud del checkpoint.
- GPU de consumo: no hay confirmacion de que quepa en RTX 4090 u otras GPU consumer; el tamano del repositorio hace improbable su ejecucion completa en una sola GPU de 24 GB sin cuantizacion, y no se documentan cuantizaciones.
- Opciones de despliegue: LeRobot con `PerceptronIsaacPolicy` (via `from_pretrained`), entorno Python 3.12 con PyTorch cu128; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Afinamiento: soporta `torchrun` multi-GPU con FSDP, `cpu_offload` y precision mixta bf16; el ejemplo de la model card usa 2 GPUs con offload a CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isaac-0.5-YAM | no disponible | secuencia de entrenamiento de 2.048 tokens | VLA bimanual sobre robot YAM | no disponible | Hugging Face (LeRobot) |
| Isaac 0.5 (base) | no disponible | no disponible | VLA base de PerceptronAI | no disponible | Hugging Face |
| MolmoAct2 (dataset asociado) | no aplica (dataset) | no aplica | Datos de demostracion bimanual YAM | no disponible | Hugging Face Datasets |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es un riesgo directo para produccion.
- Idiomas: solo se declara ingles (`en`), lo que limita las instrucciones en castellano u otros idiomas.
- Ambito restringido: es una policy de robotica para el robot bimanual YAM; no es un modelo de proposito general y no debe usarse para generacion de texto.
- Hardware especifico: las acciones predichas son objetivos absolutos de articulaciones para los brazos YAM; trasladarlas a otro robot requiere reentrenamiento o conversion cinematica.
- Sesgos: no documentados en la informacion disponible; al entrenarse con demostraciones de laboratorio, es probable que herede las condiciones de iluminacion, objetos y disposicion fisica de los datasets.
- Alucinacion y fallos de politica: no se reportan tasas de exito ni metricas de robustez; en robotica real, una accion erronea puede causar danos fisicos, por lo que se recomienda supervision y limites de par.
- Contexto: la longitud de secuencia de 2.048 tokens corresponde al entrenamiento; no se especifica el contexto maximo en inferencia.
- Reproducibilidad: el checkpoint es el paso 200.000 de un entrenamiento concreto; no se detallan semillas, versiones exactas de datos ni recetas completas.
- Tamano del repositorio (142,9 GB): dificulta el despliegue en entornos con almacenamiento o ancho de banda limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PerceptronAI/Isaac-0.5-YAM
- Modelo base Isaac 0.5: https://huggingface.co/PerceptronAI/Isaac-0.5
- Paper (arXiv 2612.07098): https://arxiv.org/abs/2612.07098
- Dataset xDoF ABC-130k: https://huggingface.co/datasets/XDOF/ABC-130k
- Dataset MolmoAct2 Bimanual YAM: https://huggingface.co/datasets/allenai/MolmoAct2-BimanualYAM-Dataset
- Codigo en GitHub: https://github.com/perceptron-ai-inc/isaac
- Blog de presentacion: https://www.perceptron.inc/blog/introducing-isaac-0-5
