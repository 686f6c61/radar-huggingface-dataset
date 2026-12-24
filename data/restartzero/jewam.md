# RestartZero/JEWAM

## Resumen

JEWAM (*Learning to Drive from the Future, Planning Trajectories in One Forward Pass*) es un modelo conjunto mundo-accion de tipo feed-forward para conduccion autonoma, desarrollado por el grupo WU-CVGL (autores Chengrui Dong, Qi Xu y Peidong Liu) y presentado en ICLR 2027. Su propuesta es unificar la prediccion del futuro en el espacio latente con la planificacion de la trayectoria del ego, de modo que el modelo predice una trayectoria futura de 8 pasos (4 segundos) en un unico forward pass y con inferencia solo de accion.

Se construye sobre un encoder de video V-JEPA 2.1 ViT-G/16 con causalidad de fotogramas y un predictor de mezcla de transformers denominado `wam_ff`, unidos mediante una mascara de atencion asimetrica. El modelo se entrena de forma conjunta para predecir latentes futuros y planificar la trayectoria, lo que evita las tuberias de dos etapas habituales en planificacion basada en mundo y reduce la latencia.

Es relevante porque publicado como pesos abiertos bajo licencia MIT, con checkpoints completos (9,55 GB en FP32 para NAVSIM y 4,77 GB en BF16 para Bench2Drive) que no requieren ficheros externos del encoder. El repositorio ocupa 14,3 GB y las cifras reportadas en el articulo son competitivas (PDMS 92,08 en NAVSIM v1 y EPDMS 90,98 en NAVSIM v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de video V-JEPA 2.1 ViT-G/16 con causalidad de fotogramas + predictor de mezcla de transformers (`wam_ff`) con mascara de atencion asimetrica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si `wam_ff` es un MoE con activacion dispersa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints publicados estan en FP32 y BF16) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.pt`) + ficheros de configuracion YAML (`navsim/config.yaml`, `b2d/config.yaml`) |
| Tamano del repositorio | 14,3 GB |
| Modalidad de entrada | Video (frames) para vision; salida de trayectoria del ego |
| Horizonte de prediccion | 8 pasos (4 segundos) |

## Arquitectura y entrenamiento

JEWAM combina un backbone de vision auto-supervisado del linaje V-JEPA 2.1 (ViT-G/16, 16x16 patches, con mascara causal para que cada fotograma solo atienda a los anteriores) con un predictor `wam_ff` de mezcla de transformers. La atencion asimetrica entre ambos modulos permite que la rama de accion consulte los latentes de vision sin contaminar la prediccion del futuro con la trayectoria planificada, una eleccion que evita el leakage de informacion entre tareas. El resultado es un modelo unico que predice latentes futuros y trayectoria del ego en paralelo y despues realiza la inferencia en modo action-only en un solo paso.

El entrenamiento es conjunto: la perdida combina prediccion de latentes futuros (objetivo auto-supervisado heredado de V-JEPA) y regresion de trayectoria. No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si haya fases de RLHF o DPO; para un modelo de conduccion autonoma esos mecanismos no aplicarian de forma directa. Si se da el numero de clases de comandos: 4 clases en el checkpoint de NAVSIM y 7 clases en el de Bench2Drive, lo que indica que el conditioning por comandos de navegacion se adapta por conjunto de datos.

## Capacidades

- Prediccion de trayectoria futura del ego a 8 pasos (4 segundos) en un unico forward pass.
- Prediccion de latentes futuros de video en el espacio del V-JEPA (world-modeling).
- Inferencia action-only: una vez entrenado, se puede prescindir del futuro latente y planificar la accion directamente.
- Conditioning por comandos de navegacion: soporta 4 clases (NAVSIM) o 7 clases (Bench2Drive) segun el checkpoint.
- Integracion multimodal: el modelo consume visuales (frames) y comandos; no hay modalidades de audio, texto generativo ni vision-lenguaje.
- No se reportan capacidades de tool calling, function calling, agentes multi-turno ni generacion de texto.

## Casos de uso

- **Planificacion de trayectorias en simulacion Bucles cerrados en NAVSIM**: cargar el checkpoint `navsim/steps_20000_pytorch_model.pt` y evaluar sobre `navtest` reproduce las cifras del articulo (PDMS 92,08); la inferencia action-only (sin rama de futuro latente) reduce el coste por paso.
- **Evaluacion de conduccion autonoma en Bench2Drive**: usar el checkpoint `b2d/final_model/pytorch_model.pt` con los 7 comandos de navegacion para rutas de conduccion con un Driving Score de 77,95 reportado.
- **Destilacion hacia controladores de menor coste**: al estar disponible como un modelo feed-forward sin iteracion, sus trayectorias pueden usarse como profesor para entrenar policy nets ligeras o politicas ROS2 de menor coste.
- **Aprendizaje de world models como objetivo auxiliar**: los latentes futuros predichos permiten entrenar policies con bonus de coherencia temporal o para regularizacion en tareas de planificacion donde no esta disponible la trayectoria real a 4 segundos.
- **Investigacion en planificadores joint world-action**: la mascara asimetrica y el esquema `wam_ff` sirven como base para comparar frente a pipelines de dos etapas en planificacion basada en mundo.
- **Representaciones auto-supervisadas de video para eV-TRC**: el backbone V-JEPA 2.1 ViT-G/16 causal puede reutilizarse para clasificacion de escenas, deteccion de riesgos o prediccion de errores en pipelines de datos de conduccion.
- **Prototipado rapido bajo licencia MIT**: el repositorio se descarga en 14,3 GB y funciona sin ficheros externos de encoder, lo que facilita replicar los experimentos en una unica maquina con GPU adecuada.

## Benchmarks y rendimiento

| Benchmark | Split | Metrica | Resultado |
|---|---|---:|---:|
| NAVSIM v1 | `navtest` | PDMS | 92,08 |
| NAVSIM v2 | `navtest` | EPDMS | 90,98 |
| NAVSIM v2 | `navhard_two_stage` | EPDMS | 39,86 |
| Bench2Drive | 220 rutas | Driving Score | 77,95 |
| Bench2Drive | 220 rutas | Success Rate | 49,55 % |
| Bench2Drive | 220 rutas | Route Completion | 92,86 % |
| Bench2Drive | 220 rutas | Ability Mean | 54,91 % |

Las cifras corresponden al articulo (ICLR 2027) en modo de inferencia action-only en un unico paso. La model card no publica comparativas tabulares frente a otros metodos, por lo que no se incluyen aquifilas estas.

## Requisitos de hardware

- VRAM estimada en FP32: ~9,55 GB solo de pesos mas activaciones de atencion sobre la secuencia de fotogramas de video; no se publican requerimientos oficiales.
- Blockchain BF16 del checkpoint de Bench2Drive: 4,77 GB de pesos, lo que facilita despliegue en GPUs con >=16 GB (por ejemplo, RTX 4080/4090, A10, L4) antes de activaciones.
- Para el checkpoint NAVSIM completo en FP32 se requiere al menos 16 GB (RTX 4090, A100 40 GB, H100) y probablemente mas dependiendo del numero de frames por inferencia.
- Guess consumer GPU: con bf16 y conversion a media precision es posible afinar en tarjetas consumer de 16-24 GB, aunque no hay tiempos oficiales.
- Despliegue: al ser un checkpoint `.pt` de PyTorch con configuracion YAML, se ejecuta via PyTorch/imm/simple, no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de conduccion).
- Latencia y throughput: no disponibles. La ventaja declarada es que el forward pass unico y action-only proporciona una latencia determinista, sin iteraciones.

## Comparativa con modelos similares

No disponible. La model card no proporciona una tabla comparativa frente a otros world models o planners de conduccion, y no se dispone de datos de terceros modelos en la informacion arbitraria comprobada. Para referencia minimo se podria mencionar el linaje V-JEPA 2.1 como backbone reutilizable, pero no se dispone de resultados comparables publicados en el repositorio.

## Limitaciones y advertencias

- **Naturaleza de dominio cerrado**: el modelo solo genera trayectorias del ego y latentes de video para conduccion; no es un modelo de proposito general y no responde a texto libre.
- **Dependencia de comandos**: el checkpoint NAVSIM asume 4 clases de comando y el de Bench2Drive 7; usar el checkpoint incorrecto o con etiquetas distintas degrada el rendimiento sin aviso.
- **Sesgos y dominio de entrenamiento**: no se publica en la model card el dataset, la composicion geografica ni la longitud de entrenamiento, por lo que no se puede evaluar sesgo de dominio ni la generalizacion a escenarios no vistos.
- **Riesgo de alucinacion en el mundo latente**: la prediccion de latentes futuros (world-modeling) puede divergir respecto a la realidad cuando el horizonte excede cambios de vialidad no vistos; no es un sensor de seguridad.
- **Licencia MIT**: uso comercial permitido, pero se debe conservar el aviso de copyright; al no publicarse codigo de documentacion adicional en la card, la atribucion completa recae en la cita BibTeX.
- **Datos faltantes en la card**: se echo en falta el enlace al articulo (`TODO: add paper / arXiv link`), la ficha de parametros exactos, el contexto y las especificaciones de cuantizacion; no se puede deducir el coste exacto de despliegue.
- **Evaluacion simulada**: todos los resultados son en simuladores NAVSIM y Bench2Drive; no hay datos en vehiculo real ni validacion de seguridad funcional.
- **Advertencia de produccion**: el propio autor marca el modelo como de investigacion (ICLR) y su repositorio no indica procesos de revision de seguridad funcional; no debe usarse en sistemas de conduccion real sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RestartZero/JEWAM
- Mirror en ModelScope: https://www.modelscope.cn/models/ReZero0/JEWAM
- Codigo en GitHub: https://github.com/WU-CVGL/JEWAM
- Pagina de proyecto: https://forgetable233.github.io/JEWAM/
- Articulo: no disponible aun (`TODO: add paper / arXiv link` en la model card)
- Cita BibTeX (ICLR 2027): `@inproceedings{dong2027jewam, title = {Learning to Drive from the Future, Planning Trajectories in One Forward Pass}, author = {Dong, Chengrui and Xu, Qi and Liu, Peidong}, booktitle = {International Conference on Learning Representations (ICLR)}, year = {2027}}`
