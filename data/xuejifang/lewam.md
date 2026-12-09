# XuejiFang/LeWAM

## Resumen

LeWAM (Latent Evolving World Action Model) es un modelo de accion y mundo para manipulacion robotica desarrollado conjuntamente por la Universidad de Zhejiang, la Universidad de Westlake y Baidu. A diferencia de los enfoques dominantes que emplean un backbone de difusion de video preentrenado, LeWAM aprende acciones y dinamica visual directamente en el espacio de embeddings de JEPA, lo que reduce drasticamente el numero de parametros entrenables: aproximadamente 0,4B frente a los 3-6B de las alternativas.

El modelo combina un Transformer unico que aprende simultaneamente la generacion de acciones y la prediccion de embeddings futuros condicionados por accion, con dos innovaciones tecnicas: AdaFuse, que pondera canales de las capas congeladas de I-JEPA para construir la representacion visual actual, y DemoDPO, un refinamiento offline por preferencias derivadas de demostraciones. El encoder visual I-JEPA-Huge permanece congelado durante todo el entrenamiento.

Su relevancia actual radica en que alcanza un 92,28 % de exito medio en el benchmark RoboTwin 2.0 sin preentrenamiento robotico adicional, superando a modelos con hasta 15 veces mas parametros entrenables. El repositorio ocupa 4,1 GB y se distribuye en formato diffusers/safetensors con pipeline propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer unico con enmascaramiento de atencion estructurado; encoder visual I-JEPA-H/14 congelado; world-action model en espacio latente JEPA |
| Parametros totales | no disponible (el repo indica ~0,4B entrenables, excluyendo el encoder congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |
| Dimension de accion | 14 (configuracion RoboTwin publicada) |
| Horizonte de prediccion | 32 acciones por llamada de inferencia |
| Pasos de inferencia por defecto | 10 |
| Scheduler | FlowMatchEulerDiscreteScheduler |
| Modelo base | facebook/ijepa_vith14_22k |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

LeWAM se construye sobre un Transformer unico que realiza dos tareas de forma conjunta: generacion de acciones y prediccion de embeddings futuros condicionados por accion. Una mascara de atencion estructurada impide que las acciones demostradas se filtren en la generacion de acciones, de modo que en inferencia el modelo solo produce acciones. La representacion visual actual se forma mediante AdaFuse, que aprende pesos por canal para combinar caracteristicas de distintas capas del encoder I-JEPA congelado.

El entrenamiento parte del encoder I-JEPA-Huge preentrenado en ImageNet-22K, que no se actualiza. La politica se entrena exclusivamente con demostraciones de RoboTwin, sin datos de preentrenamiento robotico adicionales. Sobre esa base se aplica DemoDPO: las propias demostraciones actuan como ranking de preferencias sobre candidatos de accion generados por una politica de referencia congelada, lo que permite un refinamiento offline sin interaccion con el entorno, sin senal de recompensa y sin etiquetas humanas. Las ablaciones publicadas muestran que el modelado de mundo eleva el exito medio de 86,17 % a 87,02 %, AdaFuse lo lleva a 90,69 % y DemoDPO lo situa en 92,28 %.

## Capacidades

- Generacion de acciones de manipulacion robotica en espacio continuo de 14 dimensiones.
- Prediccion de dinamica visual futura en espacio latente JEPA (world modeling).
- Planificacion de horizonte corto: 32 acciones por llamada de inferencia.
- Refinamiento por preferencias offline mediante DemoDPO, sin entorno interactivo.
- Inferencia con scheduler FlowMatchEulerDiscreteScheduler en 10 pasos por defecto.
- Integracion con el ecosistema diffusers mediante el pipeline LeWAMPipeline.
- Evaluacion en configuraciones clean y randomized de RoboTwin 2.0.
- No dispone de tool calling, capacidades de agente basadas en lenguaje, vision general, audio ni generacion de texto.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo genera secuencias de 32 acciones a partir de la representacion visual actual, adecuado para tareas de pick-and-place y ensamblaje evaluadas en RoboTwin 2.0.
- Investigacion en world-action models: su naturaleza ligera (0,4B entrenables) permite iterar sobre variantes de atencion, fusion de caracteristicas y objetivos de preferencia sin clústeres de gran escala.
- Despliegue en hardware robotico con recursos limitados: al no requerir un backbone de difusion de video de 3-6B, el coste de inferencia y memoria es sustancialmente menor que el de pi0, Motus o LingBot-VA.
- Aprendizaje por imitacion con refinamiento offline: DemoDPO permite mejorar una politica a partir de demostraciones existentes sin recolectar nuevas trayectorias ni definir recompensas, util en entornos dificiles de resetear.
- Benchmarking reproducible de politicas roboticas: el runner de evaluacion de RoboTwin y el pipeline diffusers facilitan comparaciones controladas entre encoders visuales y variantes arquitectonicas.
- Transferencia a nuevas plataformas de robot: la dimension de accion es configurable (14 en la version publicada), lo que permite adaptar la cabeza de accion a otras morfologias con fine-tuning.
- Estudio de encoders visuales congelados: el paper compara sistematicamente encoders congelados y concluye que I-JEPA-Huge es el mas eficaz para generacion de acciones, un resultado reutilizable en otros pipelines.

## Benchmarks y rendimiento

Resultados en RoboTwin 2.0 (porcentaje de exito, tabla 2 del paper):

| Modelo | Encoder visual | Parametros entrenables | Preentrenamiento robotico | Clean | Randomized | Media |
|---|---|---:|---:|---:|---:|---:|
| pi0 | SigLIP | 3B | Si | 65,92 | 58,40 | 62,16 |
| pi0.5 | SigLIP | 3B | Si | 82,74 | 76,76 | 79,75 |
| Motus sin preentrenamiento | Wan2.2-VAE | 6B | No | 77,56 | 77,00 | 77,28 |
| LingBot-VA sin preentrenamiento | Wan2.2-VAE | 5B | No | 80,60 | no disponible | 80,60 |
| GigaWorld-Policy | Wan2.2-VAE | 5B | Si | 86,36 | 85,04 | 85,70 |
| Motus | Wan2.2-VAE | 6B | Si | 88,66 | 87,02 | 87,84 |
| Fast-WAM | Wan2.2-VAE | 6B | No | 91,88 | 91,78 | 91,83 |
| LingBot-VA | Wan2.2-VAE | 5B | Si | 92,90 | 91,50 | 92,20 |
| LaWAM | DINOv3-B/16 | 1,7B | Si | 92,64 | 89,80 | 91,22 |
| LeWAM | I-JEPA-H/14 | 0,4B | No | 93,14 | 91,42 | 92,28 |

Ablaciones de componentes (mismo encoder I-JEPA-H/14 congelado, 0,4B entrenables, sin preentrenamiento robotico):

| Variante | Clean | Randomized | Media |
|---|---:|---:|---:|
| Solo accion | 88,42 | 83,92 | 86,17 |
| + WM (flow matching) | 88,18 | 84,24 | 86,21 |
| + WM | 88,86 | 85,18 | 87,02 |
| + WM + AdaFuse | 91,32 | 90,06 | 90,69 |
| LeWAM (+ DemoDPO) | 93,14 | 91,42 | 92,28 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,1 GB en safetensors, lo que sugiere un consumo en fp16 del orden de 4-6 GB para los pesos entrenables mas el encoder I-JEPA congelado.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 son suficientes; una GPU consumer de 8-12 GB podria bastar si el pipeline completo cabe en memoria.
- Cabe en GPU consumer: probablemente si, dado el reducido numero de parametros entrenables, aunque no hay confirmacion oficial.
- Opciones de despliegue: pipeline diffusers LeWAMPipeline; el runner de evaluacion de RoboTwin del repositorio de codigo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia usa 10 pasos del scheduler FlowMatchEulerDiscreteScheduler y genera 32 acciones por llamada.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Encoder | Preentrenamiento robotico | Media RoboTwin 2.0 | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| LeWAM | 0,4B | I-JEPA-H/14 | No | 92,28 | no disponible | Pesos en HF, codigo en GitHub |
| pi0.5 | 3B | SigLIP | Si | 79,75 | no disponible | Referencia en el paper |
| Motus | 6B | Wan2.2-VAE | Si | 87,84 | no disponible | Referencia en el paper |
| LaWAM | 1,7B | DINOv3-B/16 | Si | 91,22 | no disponible | Referencia en el paper |

LeWAM obtiene la mejor media con el menor numero de parametros entrenables y sin preentrenamiento robotico adicional, lo que constituye su principal ventaja comparativa.

## Limitaciones y advertencias

- Solo se evalua en manipulacion robotica; no es un modelo de lenguaje ni de vision general y no debe usarse para tareas fuera de ese dominio.
- Los resultados se limitan a RoboTwin 2.0 en configuraciones clean y randomized; el comportamiento en robots reales solo se menciona en el paper y no se cuantifica en la model card.
- El horizonte de accion es de 32 pasos por inferencia, lo que puede ser insuficiente para tareas de horizonte largo sin replanificacion.
- La dimension de accion publicada es 14; otras morfologias requieren adaptacion y reentrenamiento de la cabeza de accion.
- La licencia no esta declarada, lo que impide confirmar el uso comercial; debe consultarse con los autores antes de cualquier despliegue productivo.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion en el benchmark; el riesgo principal es la degradacion ante escenas o tareas distintas de las demostraciones de RoboTwin.
- Depende de un encoder I-JEPA congelado preentrenado en ImageNet-22K, por lo que hereda sus sesgos visuales.
- El repositorio tiene pocas descargas (29) y un solo like en el momento de la consulta, lo que indica validacion externa limitada.
- La model card consultada aparece truncada en la seccion de contenidos del checkpoint, por lo que pueden existir archivos no documentados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XuejiFang/LeWAM
- Paper en arXiv: https://arxiv.org/abs/2609.27455
- Codigo en GitHub: https://github.com/XuejiFang/LeWAM
- Encoder base I-JEPA: https://huggingface.co/facebook/ijepa_vith14_22k
- Pagina del autor principal: https://xuejifang.github.io/
- Perfil de Boqiang Duan: https://scholar.google.com/citations?hl=zh-CN&user=tw3XyJ4AAAAJ
- Pagina de Hua Wu: https://wuhuanlp.github.io/
- Pagina de Jingdong Wang: https://jingdongwang2017.github.io/
- Pagina de Guo-Jun Qi: https://en.westlake.edu.cn/faculty/guojun-qi.html
