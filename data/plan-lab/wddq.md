# PLAN-Lab/WDDQ

## Resumen

WDDQ (World Diffusion Done Quick) es un modelo del mundo (world model) para Minecraft desarrollado por PLAN-Lab (Jerry Xiong, Ying Shen e Ismini Lourentzou). Dado un fotograma inicial de 640x360 y una secuencia de acciones de teclado, botones de raton y camara, el modelo genera de forma autorregresiva los fotogramas siguientes a 20 fps. Su propuesta central es una receta de entrenamiento que permite obtener un world model competitivo desde cero en menos de 50 horas de GPU en una sola GH200, sin destilar encoders preentrenados ni usar el estado interno del motor del juego.

El sistema se compone de dos piezas: un autoencoder de video de 138M parametros (fp32) que comprime cada bloque de cuatro fotogramas en un latente de 32 canales con un factor de compresion de 384x, y un world model de 696M parametros (fp32, pesos EMA) formado por un predictor causal y un difusor de 16 capas. El repositorio ocupa 3,3 GB y publica unicamente pesos en safetensors junto con los ficheros de configuracion.

Es relevante porque demuestra que un world model de difusion de video con control de acciones se puede entrenar de forma asequible y supera a alternativas de pesos abiertos como Open Oasis y MineWorld en calidad de video (FVD 63,4 frente a 365,1 y 104,9) y en controlabilidad de acciones, manteniendo un throughput cercano al de Oasis. La informacion disponible no detalla licencia ni idiomas soportados, y el modelo no es un LLM: no procesa lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de video (encoder convolucional + decoder de difusion de pixeles jerarquico) y world model con predictor causal (atencion espacial + bloques temporales Gated DeltaNet) y difusor de 16 capas con rectified flow |
| Parametros totales | 834M (138M autoencoder + 696M world model) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rollout autorregresivo; el ejemplo de inferencia genera 120 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32) + config.json |

## Arquitectura y entrenamiento

El autoencoder mapea cada bloque de cuatro fotogramas a un unico latente de 32 canales con downsampling temporal de 4x y espacial de 32x, lo que da una compresion global de 384x y latentes de 12x20 tokens. El decoder es un modelo de difusion de pixeles jerarquico que reconstruye fotograma a fotograma condicionado al latente y al fotograma anterior; en inferencia cada latente se regenera cuatro veces partiendo del mismo ruido inicial, lo que permite realimentacion de baja latencia tras cada accion.

El world model usa un predictor causal que transforma latentes y acciones pasadas en una prediccion del siguiente latente, entrenado con MSE. En lugar de atencion 3D completa, alterna atencion espacial dentro de cada fotograma con bloques temporales Gated DeltaNet en cada posicion espacial. Un difusor de 16 capas genera el siguiente latente con rectified flow, condicionado a la prediccion (detachada) concatenada por canales al latente ruidoso. Durante el entrenamiento se enmascara aleatoriamente la mitad de los tokens del predictor causal, reinsertando tokens de mascara aprendibles antes de sus cuatro ultimas capas; el difusor recibe la prediccion de siguiente fotograma, no el estado oculto del predictor, por lo que aprende a generar sobre predicciones imperfectas. El entrenamiento completo se realiza en menos de 50 horas de GPU en una GH200. No se detalla en la informacion disponible la composicion del dataset ni si hubo RLHF o DPO (no aplicable en sentido estricto a un modelo de video).

## Capacidades

- Generacion de video condicionada por acciones: produce fotogramas sucesivos a 20 fps a partir de un fotograma inicial de 640x360 y una secuencia de acciones de teclado, raton y camara.
- Rollout autorregresivo de varios cientos de fotogramas (el ejemplo de la model card genera 120).
- Control de acciones fino: la metrica de error L1 de raton (0,261) y el F1 de acciones (0,812) indican buena fidelidad al input del jugador.
- Codificacion y decodificacion de video: el autoencoder permite comprimir y reconstruir video 640x360 con compresion 384x.
- Compatibilidad con el formato de acciones del dataset VPT (actions.jsonl).
- No soporta tool calling, function calling, agentes linguisticos ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingues, de vision general, de audio ni modo thinking: es un world model especifico de Minecraft.

## Casos de uso

- Investigacion en world models: servir como linea base reproducible y barata (menos de 50 horas de GPU) para estudiar difusion de video condicionada por acciones sin depender de encoders preentrenados.
- Simulacion de entornos para agentes de refuerzo: generar rollouts sinteticos de Minecraft que permitan entrenar o evaluar politicas sin ejecutar el juego real, gracias al control de acciones y a los 20 fps.
- Generacion de datos sinteticos de video: producir clips etiquetados con acciones para aumentar datasets de entrenamiento de modelos de vision o de imitacion.
- Prototipado de videojuegos y previsualizacion: explorar como responde un entorno simulado a distintas secuencias de acciones antes de implementar logica de juego.
- Evaluacion de controlabilidad: usar las metricas de accion (F1, error L1 de raton) como banco de pruebas para comparar metodos de condicionamiento por acciones.
- Demostraciones interactivas: la regeneracion de cada latente cuatro veces desde el mismo ruido permite realimentacion de baja latencia tras cada accion, util para demos en vivo.
- Estudio de arquitecturas hibridas: el diseno que combina atencion espacial con Gated DeltaNet temporal sirve como referencia para quien investigue alternativas a la atencion 3D completa en video.

## Benchmarks y rendimiento

Resultados sobre las mismas 500 secuencias de inicio y acciones reservadas, comparados con world models de Minecraft de pesos abiertos:

| Modelo | FVD (menor mejor) | Action F1 (mayor mejor) | Error L1 de raton (menor mejor) | Throughput (fps) |
|---|---|---|---|---|
| Open Oasis | 365,1 | 0,604 | 0,597 | 9,60 |
| MineWorld | 104,9 | 0,764 | 0,534 | 3,59 |
| WDDQ | 63,4 | 0,812 | 0,261 | 8,81 |

Las metricas de accion se obtienen con las etiquetas de un modelo de dinamica inversa VPT aplicado al video generado. No se han publicado en la informacion disponible resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman unos 834M parametros en fp32, aproximadamente 3,3 GB en disco; en memoria, con activaciones y buffers de difusion, se puede estimar un rango de 8 a 16 GB, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una GH200; para inferencia se espera que funcione en GPUs con al menos 16 GB, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: probablemente en tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090), si bien no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: el codigo oficial (`wddq`, instalable con `pip install -e .`) expone `python -m wddq.inference` y las funciones `load_autoencoder` y `load_world_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 8,81 fps medidos en el benchmark del autor, frente a 9,60 de Open Oasis y 3,59 de MineWorld; la generacion objetivo es de 20 fps, por lo que el throughput medido queda por debajo de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FVD | Action F1 | Error L1 raton | Throughput | Licencia |
|---|---|---|---|---|---|---|---|
| WDDQ | 834M (138M + 696M) | no disponible | 63,4 | 0,812 | 0,261 | 8,81 fps | no disponible |
| Open Oasis | no disponible | no disponible | 365,1 | 0,604 | 0,597 | 9,60 fps | no disponible |
| MineWorld | no disponible | no disponible | 104,9 | 0,764 | 0,534 | 3,59 fps | no disponible |

WDDQ obtiene el mejor FVD y la mejor controlabilidad de acciones de los tres, con un throughput intermedio-alto. Los datos de parametros, contexto y licencia de Open Oasis y MineWorld no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera video de Minecraft a 640x360 condicionado por acciones del formato VPT; no es un modelo de proposito general ni procesa lenguaje.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con los autores antes de integrarlo en produccion.
- Throughput por debajo de tiempo real: 8,81 fps frente a los 20 fps objetivo, lo que limita la interaccion en vivo sin optimizaciones adicionales.
- Riesgo de degradacion en rollouts largos: al ser autorregresivo sobre predicciones imperfectas, los errores pueden acumularse; la model card no reporta metricas de deriva a largo plazo.
- Dependencia de un formato de acciones concreto (actions.jsonl de VPT), lo que complica su uso con otras fuentes de control.
- No se detallan sesgos, composicion del dataset ni evaluaciones de robustez fuera de la distribucion de las 500 secuencias reservadas.
- Pesos en fp32 sin cuantizaciones publicadas: el despliegue eficiente requerira conversion manual.
- Alucinacion en sentido visual: el modelo puede generar contenido plausible pero fisicamente inconsistente con el estado real del juego, ya que no usa el estado del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PLAN-Lab/WDDQ
- Pagina del proyecto: https://plan-lab.github.io/projects/wddq/
- Codigo: https://github.com/PLAN-Lab/wddq
- Paper (arXiv): https://arxiv.org/abs/2612.06312
