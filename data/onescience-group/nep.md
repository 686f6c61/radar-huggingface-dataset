# OneScience-Group/NEP

## Resumen

NEP (Neural Evolution Potential) es un ejemplo de entrenamiento de potenciales interatómicos basados en redes neuronales, construido sobre el framework MatPL de OneScience-Group. No es un modelo de lenguaje: es una plantilla reproducible para entrenar potenciales de machine learning (MLP) capaces de predecir energías, fuerzas y tensores de virial a partir de estructuras atómicas, orientada a simulación de materiales y dinámica molecular.

El repositorio incluye configuraciones de entrenamiento listas para dos sistemas concretos (cobre puro y LiSiC) y el andamiaje necesario para lanzar trabajos en clúster mediante SLURM. Resuelve el problema de disponer de un punto de partida verificado para entrenar potenciales neuronales con datos en formato MatPL (por ejemplo, `pwmat/movement`), evitando al usuario la tarea de montar el pipeline desde cero.

Es relevante para el ecosistema de AI4S (IA para la ciencia) porque el repositorio no incluye pesos entrenados: su valor está en el procedimiento de entrenamiento, la integración con aceleradores DCU (DTK 25.04.2 o superior) y GPU, y la posibilidad de migrar datos propios. La licencia GPL-3.0 y el carácter de ejemplo lo sitúan como material de partida más que como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Potencial interatómico de red neuronal (NEP, Neural Evolution Potential) sobre el framework MatPL; detalles de capas y descriptores no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | no incluidos en el repositorio; el usuario debe generarlos mediante entrenamiento (formato de salida no especificado) |

## Arquitectura y entrenamiento

NEP se presenta como un potencial de red neuronal que aprende interacciones atómicas a partir de estructuras de materiales, prediciendo tres magnitudes: energía del sistema, fuerzas sobre cada átomo y tensor de virial. La implementación se apoya en MatPL, el framework de machine-learning potentials de OneScience, y se ejecuta sobre PyTorch. La model card no detalla el número de capas, el tipo de descriptor atómico ni el tamaño del modelo, por lo que estos datos deben considerarse no disponibles.

El repositorio proporciona configuraciones de entrenamiento para dos sistemas: Cu (archivo `demo/nep_Cu/Cu_nep_train.json`) y LiSiC (`demo/nep_LiSiC/LiSiC_nep_train.json`). Los datos de entrenamiento no se incluyen; se obtienen del dataset `OneScience-Group/MatPL` en Hugging Face y se espera que residan en `data/MatPL/`. Se admite la conversión de datos propios a formatos soportados por MatPL, como `pwmat/movement`. El entrenamiento puede lanzarse en una sola GPU con el comando `MatPL train <config>.json` o enviarse a un clúster mediante SLURM (`submit.sh`). No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de potencial interatómico.

## Capacidades

- Predicción de energía total de sistemas atómicos a partir de estructuras de entrada.
- Predicción de fuerzas atómicas, necesarias para dinámica molecular.
- Predicción del tensor de virial, relevante para simulaciones bajo presión.
- Entrenamiento de potenciales interatómicos para sistemas metálicos (Cu) y multicomponente (LiSiC).
- Ejecución de dinámica molecular sobre los potenciales entrenados, según indica la model card.
- Soporte de entrenamiento en GPU y en aceleradores DCU (requiere DTK 25.04.2 o superior).
- Envío de trabajos a clúster mediante SLURM.
- Migración de datos propios a formatos MatPL (`pwmat/movement`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de un potencial de cobre: usar `demo/nep_Cu/Cu_nep_train.json` con el dataset MatPL para obtener un potencial de Cu que reproduzca energías y fuerzas de configuraciones de referencia, útil como base para simulaciones de difusión y defectos en Cu.
- Entrenamiento de un potencial para LiSiC: emplear `demo/nep_LiSiC/LiSiC_nep_train.json` para modelar un sistema multicomponente con aplicaciones potenciales en materiales de baterías o cerámicas, aprovechando que la configuración ya está validada.
- Simulación de dinámica molecular de materiales: una vez entrenado el potencial, ejecutar MD para estudiar propiedades térmicas y estructurales sin recurrir a cálculos DFT en cada paso, con el consiguiente ahorro computacional.
- Cálculo de propiedades bajo presión: la predicción del virial permite integrar el potencial en simulaciones NPT y estimar ecuaciones de estado de forma aproximada.
- Entrenamiento en clúster HPC: lanzar `submit.sh` en un entorno SLURM para escalar el entrenamiento a varios nodos o GPUs, adecuado para datasets grandes de estructuras atómicas.
- Migración de datos propios: convertir trayectorias en formato `pwmat/movement` y sustituir la ruta de entrenamiento para adaptar el pipeline a un nuevo material sin reescribir la configuración.
- Docencia y prototipado en AI4S: usar el ejemplo como plantilla didáctica para introducir machine-learning potentials en un curso o grupo de investigación, dado que el flujo completo (instalación, datos, entrenamiento, SLURM) está documentado.
- Validación en CPU: ejecutar comprobaciones de importación y pruebas de conectividad con configuraciones pequeñas en CPU antes de escalar a GPU o DCU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error (MAE de energía o fuerzas), comparaciones con DFT ni curvas de aprendizaje para los sistemas Cu o LiSiC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del potencial entrenado y del número de átomos por configuración.
- GPU recomendadas: no se especifican modelos concretos; la documentación recomienda GPU o DCU para el entrenamiento y advierte de que la CPU solo es adecuada para comprobaciones de importación y pruebas de conectividad.
- Aceleradores DCU: requieren DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster en uso).
- Entorno de software: Python 3.11, PyTorch, paquete `onescience[matchem-gpu]` o `onescience[matchem-dcu]`, e instalación de MatPL mediante `matpl_install.sh`.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el flujo es entrenamiento con MatPL y ejecución de dinámica molecular con las herramientas del propio framework.
- Latencia y throughput: no disponibles.
- Almacenamiento: el dataset MatPL debe descargarse aparte y ubicarse en `data/MatPL/`; el espacio requerido no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEP (OneScience-Group) | Potencial interatómico neuronal (MatPL) | no disponible | no aplica | GPL-3.0 | Repositorio de ejemplo; sin pesos entrenados |
| No disponible | - | - | - | - | - |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han incluido alternativas para no inventar datos.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados: cualquier uso requiere ejecutar el entrenamiento completo con datos propios o con el dataset MatPL.
- La licencia GPL-3.0 impone obligaciones de copyleft; conviene revisar su compatibilidad antes de integrar el código en productos propietarios o de distribución cerrada.
- El alcance está limitado a los sistemas documentados (Cu y LiSiC); el rendimiento en otros materiales no está validado en la información disponible.
- Riesgo de extrapolación: como todo potencial de machine learning, su fiabilidad fuera del dominio de configuración cubierto por los datos de entrenamiento (temperaturas, presiones o defectos no representados) no está garantizada; no se aportan métricas de error que permitan acotar este riesgo.
- Dependencia de la calidad y el formato de los datos: la conversión a `pwmat/movement` u otros formatos MatPL debe realizarse correctamente o el entrenamiento producirá resultados inválidos.
- Requiere DTK 25.04.2 o superior en DCU; versiones anteriores pueden no funcionar.
- La documentación está mayoritariamente en inglés y chino; la model card en chino aparece truncada en el material proporcionado.
- No es un modelo de lenguaje: no debe evaluarse con MMLU, HumanEval ni métricas similares, y no ofrece generación de texto, razonamiento simbólico ni capacidades multilingües.
- Sesgos conocidos: no documentados; en potenciales interatómicos el sesgo relevante es la cobertura del espacio de configuraciones del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/NEP
- Dataset MatPL: https://huggingface.co/datasets/OneScience-Group/MatPL
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
