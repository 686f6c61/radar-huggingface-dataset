# prs-eth/ForPT

## Resumen

ForPT es un backbone preentrenado de forma auto-supervisada para nubes de puntos de entornos forestales, desarrollado por el grupo PRS-ETH junto con autores del Instituto Noruego de Bioeconomia y la Universidad de Copenhague. El modelo parte de la arquitectura LitePT, un transformer de atencion local para nubes de puntos, y se entrena sobre un corpus de escaneos laser sin etiquetar procedentes de sensores aerotransportados (ALS), UAV (ULS) y moviles (MLS).

El objetivo es servir de modelo fundacional para tareas forestales: segmentacion semantica, segmentacion de instancias, clasificacion de especies de arbol y regresion de la edad de los arboles. Segun los autores, el preentrenamiento auto-supervisado acelera la convergencia, mejora el rendimiento cuando hay pocas anotaciones y transfiere mejor que el preentrenamiento supervisado especifico de tarea.

Con tan solo 12,4 millones de parametros, ForPT es un modelo ligero y facil de desplegar en GPU de consumo, lo que lo hace relevante para investigacion forestal y aplicaciones de inventario forestal con presupuestos computacionales reducidos. El repositorio incluye tanto el backbone preentrenado como los checkpoints de las cuatro tareas aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de nubes de puntos (LitePT, atencion local) |
| Parametros totales | 12,4 M (variante LitePT-S) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modalidad de nube de puntos, sin texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth / state dict) |

## Arquitectura y entrenamiento

ForPT emplea un backbone LitePT (variante configuracion S, LitePT-S) con 12,4 millones de parametros. LitePT es una arquitectura transformer disenada especificamente para nubes de puntos, con atencion de alcance local para reducir el coste cuadratico frente a la atencion global. El preentrenamiento es auto-supervisado y se lleva a cabo sobre un corpus de escaneos laser sin etiquetar que cubre diversos ecosistemas forestales, combinando datos ALS, ULS y MLS. El checkpoint liberado corresponde al epoch 30 del proceso de preentrenamiento.

El repositorio publica, ademas del backbone, los modelos de las cuatro tareas aguas abajo con el 100 % de las etiquetas (LitePT-scratch, linear probing, decoder probing y fine-tuning en los casos en que esta variante existe). De este modo se puede comparar directamente el efecto del preentrenamiento frente al entrenamiento desde cero. No se detalla en la informacion disponible el numero exacto de tokens o de puntos procesados, la composicion detallada del corpus ni si se empleo RLHF/DPO (no aplicable en esta modalidad). Los resultados indicados por los autores son que el preentrenamiento acelera la convergencia, mejora el rendimiento en regimen de baja anotacion y transfiere mejor que el preentrenamiento supervisado especifico de tarea.

## Capacidades

- Extraccion de caracteristicas de nubes de puntos 3D de entornos forestales mediante el backbone preentrenado.
- Segmentacion semantica de nubes de puntos (benchmark FOR-instanceV2).
- Segmentacion de instancias de arboles (benchmark FOR-instanceV2).
- Clasificacion de especies de arboles (benchmark FOR-species20K).
- Regresion de la edad de los arboles (benchmark FORage).
- Adaptacion eficiente con pocas etiquetas: linear probing, decoder probing y fine-tuning completos.
- Entrada multimodal dentro de la misma modalidad: escaneos de sensores ALS (aerotransportados), ULS (drones) y MLS (moviles).
- No dispone de capacidades de generacion de texto, tool calling, agentes ni procesamiento de lenguaje natural, al tratarse de un modelo de vision 3D.

## Casos de uso

- Inventario forestal automatizado: el backbone extrae caracteristicas de escaneos ALS/ULS y permite segmentar copas y troncos para estimar volumen y biomasa sin anotacion manual excesiva.
- Clasificacion de especies en inventarios de gran escala: con modelo preentrenado y linear probing se obtiene un clasificador de especies ajustando solo una cabeza sobre las caracteristicas de ForPT, util cuando hay pocas muestras etiquetadas.
- Estimacion de la edad de rodales: regresion de edad de arboles a partir de nubes de puntos ULS para seguimiento del crecimiento y planificacion de cortas.
- Monitorizacion con drones en paisajes forestales: los escaneos ULS pueden procesarse bit a bit con el backbone de 12,4 M de parametros, lo que permite inferencia en el campo o en estaciones de computo modestas.
- Segmentacion de instancias para conteo de arboles: ForPT-finetune o decoder probing sobre FOR-instanceV2 sirven para contar individuos y delimitar sus copas en parcelas de investigacion.
- Pipeline de investigacion con baja anotacion: ForPT permite reducir costes de etiquetado en nuevos dominios forestales, aplicando linear probing o fine-tuning sobre datos locales escasos.
- Integracion en sistemas de inventario forestal nacional: al ser MIT y ligeros, los pesos pueden incorporarse en herramientas de escritorio o servicios en la nube para procesar grandes volumene de escaneos ALS historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite al articulo arXiv 2609.24787 y a la pagina del proyecto para los resultados de experimentacion de las cuatro tareas (segmentacion semantica, segmentacion de instancias, clasificacion de especies y regresion de edad) frente a LitePT-scratch, linear probing, decoder probing y fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; con 12,4 M de parametros, un checkpoint en precision completa ocupa aproximadamente 50 MB, por lo que el modelo cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU compatible con PyTorch (RTX 3090/4090, A100, H100); el cuello de botella dependerade del tamano de la nube de puntos y del numero de puntos procesados, no de los parametros del modelo.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; en tarjetas con poca memoria, util ica lotes pequenos de nubes de puntos.
- Opciones de despliegue: PyTorch (checkpoints .pth) con el codebase oficial de ForPT; no se han publicado conversiones a ONNX, GGUF ni integraciones con vLLM/Ollama/TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen otros backbones de nubes de puntos con los que realizar una comparativa tabulada; la comparacion presentada en el articulo es con LitePT entrenado desde cero y con el preentrenamiento supervisado especifico de tarea.

## Limitaciones y advertencias

- Modelo especifico de nubes de puntos forestales; no es un modelo de lenguaje y no debe usarse para tareas de texto, generacion o razonamiento simbolico.
- Sesgos potenciales: el corpus de preentrenamiento cubre ecosistemas forestales concretos y sensores ALS, ULS y MLS; puede degradar en otros tipos de vegetacion, entornos urbanos o configuraciones de sensor no representadas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero los modelos de segmentacion pueden etiquetar erroneamente puntos ambiguos o copas solapadas, especialmente con anotacion escasa.
- Restricciones de licencia: MIT, lo que permite uso comercial, aunque se recomienda revisar las licencias de los datasets de evaluacion (FOR-instanceV2, FOR-species20K, FORage) que pueden tener condiciones propias.
- Caveats de produccion: requiere el codebase oficial para cargar los checkpoints y seguir el layout de directorios esperado por las configs; no se han publicado pesos en formatos alternativos (ONNX, TorchScript) ni cuantizaciones.
- No se han publicado metricas de latencia, throughput ni requisitos minimos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/prs-eth/ForPT
- Articulo arXiv: https://arxiv.org/abs/2609.24787
- Pagina del proyecto: https://prs-eth.github.io/ForPT
- Repositorio de codigo: https://github.com/prs-eth/ForPT
- Repositorio LitePT: https://github.com/prs-eth/LitePT
