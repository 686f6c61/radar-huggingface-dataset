# TristanWong/lwc-mit-stag

## Resumen

`TristanWong/lwc-mit-stag` es un conjunto de seis modelos de grafos neuronales (GNN) entrenados como "teachers" de matriz completa para clasificar objetos a partir de las 548 senales tactiles del guante MIT STAG. Forma parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823), de Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie, y se publica bajo el proyecto Learning Without Clocks.

Cada checkpoint procesa una lectura preparada de las 548 posiciones del guante (tensor `[batch, 548]`) y devuelve puntuaciones para 27 clases de objeto. Se incluyen tres semillas por cada direccion del holdout (forward y reverse). Los modelos "student" dispersos (128 y 256 sitios) no forman parte de esta release.

Es relevante porque muestra una aproximacion event-driven ("sin reloj") a la percepcion tactil con grafos, y publica los pesos de los teachers completos para reproducir y comparar con variantes dispersas. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network (GNN) sobre grafo de 548 sitios tactiles (full-array teacher) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 548 sitios) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` y verificacion SHA-256 |

## Arquitectura y entrenamiento

Se trata de modelos de grafos neuronales (GNN) que operan sobre la geometria completa de los 548 sensores del guante tactil MIT STAG. La entrada es una lectura preparada por sitio, ordenada segun la geometria almacenada de los sensores, con forma `[batch, 548]`; la salida son puntuaciones para 27 clases. El proyecto se enmarca en el paradigma "learning without clocks" (eventos sin reloj, tie invariance y coste de estado del orden de eventos), segun los tags `learning-without-clocks`, `clock-free-events` y `graph-neural-networks`.

El entrenamiento se realizo en el marco del paper arXiv:2610.37823. Se proporcionan tres semillas por cada direccion del holdout (forward y reverse), lo que sugiere un protocolo de evaluacion con particiones direccionales. No se dispone de informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones concretas de entrenamiento mas alla de lo indicado en la model card.

## Capacidades

- Clasificacion de objetos a partir de lecturas tactiles del guante MIT STAG (27 clases).
- Procesamiento de matriz completa de 548 sitios tactiles (full-array teacher).
- Inferencia sobre CPU con `torch.inference_mode()`.
- Verificacion de integridad de pesos mediante SHA-256 a traves del loader del proyecto.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes.
- No dispone de modo "thinking", vision ni audio.
- Soporte multilingue: no aplica (etiqueta `en` del repo, sin capacidades linguisticas).

## Casos de uso

- Clasificacion de objetos en robotica tactil: el modelo recibe las 548 lecturas del guante MIT STAG y devuelve 27 puntuaciones de clase, util para reconocimiento de objetos en manipulacion robotica.
- Reproduccion de resultados del paper: los seis checkpoints (tres semillas x dos direcciones de holdout) permiten replicar las cifras de accuracy reportadas con el protocolo original.
- Baseline para modelos dispersos: los teachers de matriz completa sirven como referencia para destilar o comparar variantes con 128 y 256 sitios tactiles.
- Investigacion en percepcion event-driven: el modelo ejemplifica el enfoque "learning without clocks" para estudiar invariancia a empates y coste de estado del orden de eventos.
- Validacion de pipelines de datos tactiles: el ejemplo de la model card verifica la interfaz de entrada `[batch, 548]` y la salida `(1, 27)` sobre entradas sinteticas en CPU.
- Estudio de robustez por semilla: al incluir tres semillas por direccion, permite analizar varianza entre inicializaciones en tareas de clasificacion tactil.
- Integracion en benchmarks de guantes tactiles: el proyecto incluye `DATA_PREPARATION.md` y `smoke_pretrained.py` para estandarizar la preparacion de entradas y las convenciones de llamada.

## Benchmarks y rendimiento

Datos reportados en la model card para los teachers de matriz completa:

| Metrica | Valor |
|---|---|
| Accuracy en holdout forward | 30.41% (1.050 de 3.453) |
| Accuracy en holdout reverse | 17.74% (1.011 de 5.700) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este tipo de modelo. Los resultados dispersos a 128 y 256 sitios corresponden a modelos separados fuera de esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo de la model card ejecuta en CPU con una entrada sintetica de forma `[1, 548]`.
- GPU recomendadas: no disponible; por el tipo de modelo (GNN sobre 548 nodos) es previsible que quepa en cualquier GPU consumer, pero no se especifica.
- Cabe en GPU consumer: previsiblemente si, sin datos confirmados.
- Opciones de despliegue: PyTorch nativo mediante el paquete `lwc` del repositorio de GitHub (`pip install -e .`) y `huggingface_hub` para descarga; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un GNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (GNN para guante tactil MIT STAG) ni datos de rendimiento de alternativas. Las unicas variantes mencionadas son los modelos dispersos a 128 y 256 sitios del mismo proyecto, que no forman parte de esta release y cuyos resultados no se detallan.

## Limitaciones y advertencias

- Accuracy baja: 30.41% en forward y 17.74% en reverse sobre 27 clases, muy por encima del azar pero lejos de un clasificador fiable para produccion.
- La model card indica explicitamente que reproducir los resultados reportados requiere los datos originales y el protocolo de evaluacion; no se incluyen grabaciones crudas ni etiquetas individuales de evaluacion.
- Los modelos dispersos (128 y 256 sitios) no estan incluidos; solo se publican los teachers de matriz completa.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repo tiene 0 descargas y 0 likes, y el tamano es de 0.0 GB, lo que sugiere una release muy reciente o sin difusion.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo, razonamiento ni tareas linguisticas.
- Dependencia de la geometria de sensores: la entrada debe estar ordenada segun la geometria almacenada de los 548 sitios; un orden incorrecto invalida la inferencia.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las puntuaciones de clase pueden ser poco calibradas dado el bajo accuracy.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-mit-stag
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
