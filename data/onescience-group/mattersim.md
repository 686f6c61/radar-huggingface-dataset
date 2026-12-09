# OneScience-Group/MatterSim

## Resumen

MatterSim es un potencial interatomico basado en aprendizaje profundo desarrollado por Microsoft Research para predecir energias y fuerzas en materiales inorganicos, moleculas y sistemas periodicos a traves de un amplio rango de elementos, temperaturas y presiones. Este repositorio de OneScience-Group empaqueta los pesos oficiales (`mattersim-v1.0.0-1M.pth`) junto con scripts de inferencia, relajacion estructural, dinamica molecular y ajuste fino, integrados en el entorno MatChem de la plataforma OneScience.

A diferencia de un modelo de lenguaje, MatterSim es un potencial interatomico de red neuronal equivariante (grafo) que actua como sustituto de la energia potencial de la mecanica cuantica (DFT), ofreciendo predicciones de energia y fuerza con un coste computacional orders de magnitud inferior. Resuelve el cuello de botella de la simulacion atomistica clasica al permitir relajacion de estructuras, dinamica molecular y cribado de materiales a escala.

El modelo es relevante para la comunidad de AI4S (IA para la ciencia) porque combina una arquitectura equivariante con entrenamiento multi-dataset, y este paquete de OneScience anade soporte para aceleradores DCU (DTK 25.04.2 o superior) ademas de GPU, facilitando su despliegue en clusters cientificos. La licencia MIT permite uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante sobre grafo atomico (deep-learning interatomic potential) |
| Parametros totales | no disponible (checkpoint `mattersim-v1.0.0-1M.pth`, tamano del repo 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; opera sobre estructuras atomicas) |
| Tipos de cuantizacion | no disponible (pesos `.pth` en precision de entrenamiento) |
| Idiomas soportados | en (documentacion e interfaz) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

MatterSim emplea una arquitectura de red neuronal equivariante que opera sobre grafos atomicos, donde los nodos representan atomos y las aristas representan interacciones locales. El modelo predice energias totales y fuerzas atomicas conservativas directamente a partir de la estructura, lo que permite su uso como potencial en simulaciones de dinamica molecular y relajacion estructural. La model card indica que fue entrenado sobre multiples datasets de materiales y moleculas, cubriendo un amplio rango de elementos, temperaturas y presiones, aunque no se detalla el numero exacto de tokens, estructuras ni la composicion del dataset en la informacion proporcionada.

El paquete de OneScience incluye los scripts `single_point.py`, `batch_inference.py`, `relax.py`, `md.py` y `finetune.py`, que cubren el ciclo completo desde la inferencia puntual hasta el ajuste fino con DDP multi-GPU. La relajacion estructural utiliza optimizadores FIRE y BFGS, y la dinamica molecular se ejecuta en el ensemble NVT. No se detalla en la informacion disponible si hubo RLHF/DPO (no aplica a este tipo de modelo) ni innovaciones como decodificacion especulativa, que no tienen sentido en este dominio.

## Capacidades

- Prediccion de energia total y fuerzas atomicas para estructuras inorganicas, moleculares y periodicas.
- Inferencia por lotes de multiples estructuras en una sola pasada.
- Relajacion estructural optimizando posiciones atomicas y forma de la celda unidad con FIRE/BFGS.
- Dinamica molecular de corta duracion en el ensemble NVT.
- Ajuste fino sobre datasets propios partiendo de pesos preentrenados.
- Ejecucion en GPU y en aceleradores DCU (DTK 25.04.2 o superior); CPU solo para comprobaciones de importacion y tests de conectividad.
- Verificacion del entorno MatChem (carga de modelo, disponibilidad de CUDA/DCU) mediante los scripts de inferencia y relajacion.
- No soporta tool calling, agentes, vision ni audio; no es un modelo generativo de texto.

## Casos de uso

- Cribado de materiales: predecir energia y fuerzas de miles de estructuras candidatas por lotes (`batch_inference.py`) para descartar configuraciones inestables antes de calculos DFT costosos.
- Relajacion de estructuras cristalinas: optimizar posiciones atomicas y parametros de red con `relax.py` para obtener geometrias de minima energia, util en pipelines de descubrimiento de materiales.
- Dinamica molecular exploratoria: ejecutar trayectorias cortas en NVT con `md.py` para estudiar estabilidad termica y difusion atomica a temperaturas concretas sin coste DFT.
- Ajuste fino a un sistema quimico concreto: adaptar los pesos preentrenados a un dataset propio (por ejemplo, un catalizador o aleacion especifica) con `finetune.py`, mejorando la precision en ese dominio.
- Validacion de infraestructura AI4S: usar los scripts de punto unico y relajacion para comprobar que el entorno OneScience MatChem, la carga del modelo y CUDA/DCU funcionan correctamente en un cluster nuevo.
- Integracion en flujos de simulacion de agua y liquidos: el dato de ejemplo `high_level_water.xyz` permite validar rapidamente flujos de inferencia y MD sobre sistemas acuosos.
- Aceleracion de calculos de energia en pipelines de ciencia de materiales: sustituir evaluaciones DFT de punto unico por inferencia del potencial para reducir el coste computacional en etapas de precribado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint `mattersim-v1.0.0-1M.pth` es de tipo "1M" (probablemente ~1 millon de parametros), lo que sugiere un consumo de memoria muy bajo, pero no se confirma en la informacion.
- GPU recomendada: se indica GPU o DCU; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido del checkpoint, aunque no se confirma explicitamente.
- Aceleradores DCU: requieren DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster actual).
- CPU: solo valida para comprobaciones de importacion y tests de conectividad; entrenamiento e inferencia completos resultan lentos.
- Opciones de despliegue: scripts PyTorch del repositorio (`single_point.py`, `batch_inference.py`, `relax.py`, `md.py`, `finetune.py`), con soporte DDP multi-GPU mediante `torchrun --nproc_per_node=4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatterSim (este repo) | Potencial interatomico equivariante | no disponible (checkpoint 1M) | no aplica | MIT | Hugging Face (OneScience-Group) y GitHub (microsoft/mattersim) |
| Otros potenciales ML (p. ej. MACE, CHGNet, NequIP) | Potenciales interatomicos de red neuronal | no disponible | no aplica | variable | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio solo incluye por defecto el dato de ejemplo `high_level_water.xyz`; para entrenamiento o ajuste fino real es necesario descargar datasets adicionales y colocarlos en `data/`.
- El modelo esta orientado a materiales inorganicos, moleculas y sistemas periodicos; no cubre proteinas, biomoleculas complejas ni quimica organica extensa de forma garantizada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su "contexto" no aplica en el sentido habitual.
- Riesgo de error extrapolativo fuera del dominio de entrenamiento (elementos, temperaturas o presiones no cubiertos); no se documentan en la informacion los rangos exactos de validez.
- La licencia MIT permite uso comercial, pero se recomienda citar el paper original de MatterSim y los datasets utilizados en publicaciones.
- En CPU el rendimiento es bajo; para produccion se requiere GPU o DCU.
- El soporte DCU exige instalar DTK previamente (25.04.2 o superior), lo que anade complejidad de despliegue.
- No se detallan sesgos ni riesgos de alucinacion en el sentido de modelos generativos; el caveat principal es la fidelidad fisica de las predicciones frente a DFT.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/MatterSim
- Repositorio oficial de MatterSim (Microsoft Research): https://github.com/microsoft/mattersim
- Licencia upstream MIT: https://github.com/microsoft/mattersim/blob/main/LICENSE
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills de OneScience (GitHub): https://github.com/onescience-ai/oneskills
- Repositorio de skills de OneScience (Gitee): https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
