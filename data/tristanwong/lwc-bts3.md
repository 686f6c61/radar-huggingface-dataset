# TristanWong/lwc-bts3

## Resumen

`TristanWong/lwc-bts3` es un modelo de clasificacion para robotica tactil que predice la estabilidad de un agarre (grasp stability) a partir de las lecturas de tres sensores tactiles y un descriptor de carga de siete caracteristicas. Lo publica TristanWong como artefacto asociado al articulo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823), firmado por Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie.

No es un modelo de lenguaje: es una red neuronal pequena de proposito especifico, con un codificador compartido que procesa cada dedo por separado y un clasificador que combina las caracteristicas resultantes con el descriptor de carga para emitir dos logits (agarre estable o inestable). El repositorio de Hugging Face ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero clara para quien trabaje en manipulacion robotica: proporciona pesos preentrenados verificables por SHA-256, un manifiesto de checkpoints y un protocolo de evaluacion reproducible, con un 88,26 % de acierto en clasificacion de agarres sobre cuatro objetos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con codificador compartido por dedo y clasificador que fusiona caracteristicas con un descriptor de carga; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de `[batch, 3, 31]` mas 7 caracteristicas de carga) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`load__BTS3__model.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` y verificacion SHA-256 mediante el cargador del proyecto |
| Entrada | Tensor float `[batch, 3, 31]` (tres sensores tactiles, 31 valores cada uno) y 7 caracteristicas de carga por agarre |
| Salida | Dos logits por muestra (`[batch, 2]`) |
| Modos de interaccion | Argumento booleano que selecciona el modo; el ejemplo usa el ajuste independent-finger |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

La model card describe un diseno de tipo "static comparison model": un codificador compartido procesa la lectura de cada uno de los tres dedos, y un clasificador combina las caracteristicas resultantes con un descriptor de carga de siete valores. El mismo juego de pesos sirve para los dos ajustes de interaccion evaluados (modelo de carga e independent-finger), seleccionados mediante un argumento booleano en la llamada.

El entrenamiento se enmarca en el trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order", que aborda la invariancia ante empates y el coste de estado del orden de eventos en datos de sensores tactiles. No se proporcionan en la informacion disponible el numero de tokens, el volumen del dataset, la composicion de los datos de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de estabilidad de agarre a partir de senales tactiles de tres dedos y un descriptor de carga.
- Operacion en dos modos de interaccion seleccionables por argumento booleano (modelo de carga e independent-finger), compartiendo los mismos pesos.
- Inferencia en CPU con `torch.inference_mode()`, adecuada para bucles de control de baja latencia.
- Verificacion de integridad de pesos mediante SHA-256 a traves del cargador del proyecto.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; el modelo no procesa lenguaje natural.

## Casos de uso

- Control de agarre en manipulacion robotica: el modelo recibe las lecturas de tres sensores tactiles y las siete caracteristicas de carga y devuelve dos logits que permiten decidir si el agarre es estable antes de elevar o transportar el objeto, con inferencia en CPU.
- Filtrado previo de agarres en un pipeline de recogida: en una linea de pick-and-place, cada intento de agarre puede puntuarse y descartarse si el logit de inestabilidad supera un umbral, evitando caidas posteriores.
- Entrenamiento de politicas por refuerzo: el clasificador actua como funcion de recompensa o de terminacion para un agente que aprende a agarrar, ya que la senal de estabilidad es densa y barata de obtener.
- Deteccion de deslizamiento en prototipos de mano robotica: integrado en un bucle de control, el modelo puede reevaluar la estabilidad tras cada perturbacion de carga usando el descriptor de siete caracteristicas.
- Evaluacion comparativa de sensores tactiles: al ser un modelo fijo con protocolo reproducible, sirve como linea base para comparar configuraciones de sensores o de montaje en el mismo banco de pruebas.
- Investigacion en aprendizaje sin reloj: el checkpoint permite reproducir los experimentos de invariancia ante empates y coste de estado del orden de eventos descritos en el articulo, con datos propios y el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion con cuatro objetos excluidos del entrenamiento:

| Configuracion | Aciertos | Total | Precision |
|---|---|---|---|
| Modelo de carga | 812 | 920 | 88,26 % |
| Independent-finger (control) | 809 | 920 | 87,93 % |

Ambos ajustes emplean los mismos pesos. La model card advierte de que el ejemplo de codigo solo comprueba la interfaz del modelo y que reproducir estos resultados exige los datos originales y el protocolo de evaluacion; no se incluyen grabaciones en bruto ni etiquetas individuales de evaluacion. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el ejemplo de la model card se ejecuta en CPU con un tensor sintetico de `[1, 3, 31]`, lo que sugiere un modelo de tamano muy reducido.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer, dado que la inferencia de referencia se realiza en CPU.
- Opciones de despliegue: PyTorch con el paquete Python del repositorio `learning-without-clocks`, cargando los pesos mediante `huggingface_hub.hf_hub_download` y `lwc.pretrained.loader.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion de estabilidad de agarre con sensores tactiles), por lo que no se puede establecer una comparativa con parametros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en produccion.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si existe riesgo de clasificacion erronea: la precision reportada es del 88,26 % sobre cuatro objetos no vistos, lo que implica aproximadamente un 12 % de errores en esa configuracion.
- La evaluacion se limita a cuatro objetos excluidos del entrenamiento; no hay datos de generalizacion a otras manos, sensores, materiales u objetos.
- El modelo asume una entrada fija de tres sensores de 31 valores y siete caracteristicas de carga; no admite variaciones en el numero de dedos ni en la longitud de las senales sin reentrenar.
- No se publican grabaciones en bruto ni etiquetas de evaluacion, lo que dificulta la reproduccion independiente de los resultados.
- El repositorio no registra descargas ni likes y el tamano es 0.0 GB, senal de un artefacto de investigacion sin validacion externa conocida.
- Solo se declara el idioma ingles en los metadatos; el modelo no procesa texto, por lo que la etiqueta es meramente descriptiva.
- El ejemplo de la model card solo verifica la interfaz con datos sinteticos; no constituye una prueba de rendimiento en condiciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TristanWong/lwc-bts3
- Articulo: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo (loader): https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada para todas las variantes: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
- Indice de checkpoints (relativo al repo de Hugging Face): ./INDEX.csv
