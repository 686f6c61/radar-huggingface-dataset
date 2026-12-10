# OneScience-Group/eSEN

## Resumen

eSEN (equivariant Smooth Energy Network) es una red neuronal de grafos equivariante propuesta por FAIR Chemistry que actua como potencial interatomico de aprendizaje automatico (machine-learning potential, MLP) para materiales. Predice la energia total, las fuerzas atomicas y el tensor de tensiones de estructuras periodicas, y obtiene fuerzas conservativas como gradientes de la energia. Esta ficha documenta el repositorio de OneScience-Group, que empaqueta el codigo del modelo, scripts de inferencia, un ejemplo de fine-tuning sobre oxidos con etiquetado PBE y configuraciones de lanzamiento multi-dispositivo.

El modelo esta pensado para sustituir o acelerar calculos DFT en flujos de simulacion atomistica: calculos de punto unico, relajacion de estructuras con BFGS de ASE y dinamica molecular NVT con dinamica de Langevin. La variante publicada en este repositorio es de 30 millones de parametros y se distribuye en tres checkpoints preentrenados segun dominio (MPTrj, OMat24 y OAM), aunque los pesos restringidos no se redistribuyen en este repositorio y deben solicitarse a FAIR Chemistry.

Es relevante ahora porque el fine-tuning sobre dominios concretos (por ejemplo, oxidos con etiquetado PBE) permite adaptar un potencial preentrenado a sistemas quimicos especificos con supervision de energia y fuerzas, y porque el repositorio facilita el despliegue tanto en GPU como en aceleradores DCU, ademas de entrenamiento distribuido con DDP en Slurm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos equivariante (equivariant graph neural network) con superficie de energia suave |
| Parametros totales | 30 M (checkpoints `esen_30m_*`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: grafos de estructura atomica periodica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.pt` (PyTorch); fichero de base rotacional `Jd.pt` incluido en el repositorio |

## Arquitectura y entrenamiento

eSEN es una red neuronal de grafos equivariante que toma como entrada grafos de estructura atomica periodica y aprende una superficie de energia potencial suave mediante representaciones equivariantes a rotaciones. Las fuerzas conservativas se obtienen como gradientes de la energia predicha, lo que garantiza consistencia fisica entre energia y fuerzas. El modelo predice energia total, fuerzas atomicas y tensiones.

Los checkpoints preentrenados corresponden a distintos dominios de materiales: `esen_30m_mptrj.pt` (entrenado sobre MPTrj, recomendado para inferencia PBE/PBE+U en cristales inorganicos y fine-tuning en dominios de etiquetado similares), `esen_30m_omat.pt` (OMat24, orientado a estructuras inorganicas fuera del equilibrio) y `esen_30m_oam.pt` (OAM, punto de partida de preentrenamiento de proposito general). El repositorio no incluye el flujo completo de preentrenamiento desde inicializacion aleatoria: su entrada de entrenamiento esta pensada para fine-tuning desde checkpoint. El ejemplo de fine-tuning sobre oxidos utiliza supervision de energia y fuerzas (no de tensiones) sobre datos ya convertidos a formato ASE DB.

## Capacidades

- Prediccion de energia total, fuerzas atomicas y tensor de tensiones de estructuras periodicas (calculo de punto unico).
- Relajacion de estructuras: optimizacion de posiciones atomicas y, opcionalmente, de la celda unidad mediante BFGS de ASE.
- Dinamica molecular NVT con dinamica de Langevin de ASE.
- Fine-tuning sobre datos propios de materiales con etiquetas de energia y fuerzas.
- Entrenamiento distribuido: un solo nodo multi-dispositivo y multi-nodo con DDP sobre Slurm.
- Integracion con ASE mediante un calculator proporcionado por OneScience, con lectura de formatos CIF, POSCAR, XYZ y otros soportados por ASE.
- Soporte de ejecucion en GPU y en aceleradores DCU (requiere runtime DTK compatible con la build de PyTorch).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Cribado de materiales inorganicos: calcular energia y fuerzas de punto unico sobre grandes conjuntos de estructuras cristalinas para descartar candidatos antes de un calculo DFT costoso, usando el checkpoint MPTrj para sistemas con etiquetado PBE/PBE+U.
- Relajacion de estructuras previa a DFT: ejecutar `relax.py` con BFGS de ASE y un criterio de fuerza maxima (por ejemplo, `fmax 0.05`) para obtener geometrias optimizadas que sirvan como entrada a calculos de alta precision.
- Dinamica molecular de exploracion: lanzar trayectorias NVT con `md.py` a temperatura controlada (por ejemplo, 300 K y paso de 1.0 fs) para estudiar estabilidad termica y fluctuaciones estructurales de oxidos y otros solidos.
- Fine-tuning sobre un dominio quimico concreto: adaptar el checkpoint MPTrj a datos propios de oxidos con etiquetado PBE mediante el ejemplo incluido, usando supervision de energia y fuerzas y el dataset `OneScience-Group/oxides` en formato ASE DB.
- Estudio de estructuras fuera del equilibrio: emplear el checkpoint OMat24 para configuraciones inorganicas no relajadas, como defectos, superficies o fases metaestables.
- Punto de partida para potenciales de proposito general: usar el checkpoint OAM como inicializacion para fine-tuning en dominios amplios de materiales donde no se dispone de un checkpoint especifico.
- Entrenamiento a escala en cluster: ejecutar fine-tuning multi-nodo con DDP sobre Slurm para adaptar el potencial a datasets grandes de materiales.
- Despliegue en infraestructura DCU: aprovechar el soporte de aceleradores DCU para inferencia y fine-tuning en entornos con hardware no NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 30 M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo actual, aunque el consumo real depende del tamano del sistema atomico y del lote de grafos.
- GPU recomendadas: se recomienda GPU o DCU para inferencia y fine-tuning; la CPU solo se aconseja para comprobaciones de importacion y configuracion, no para produccion.
- GPU de consumo: si, el tamano del modelo (30 M de parametros) permite ejecutarlo en GPUs de consumo; no se especifican modelos concretos en la informacion disponible.
- Aceleradores DCU: soportados mediante el extra `onescience[matchem-dcu]`, con runtime DTK compatible con la build de PyTorch.
- Opciones de despliegue: scripts de inferencia del repositorio (`single_point.py`, `relax.py`, `md.py`) sobre ASE; fine-tuning con `demo/run.sh` y configuraciones YAML; DDP multi-dispositivo y multi-nodo con Slurm. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con otros potenciales interatomicos de aprendizaje automatico. La comparacion se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| eSEN (este repositorio) | 30 M | no aplica (grafos atomicos) | MIT (codigo); pesos restringidos via FAIR Chemistry | Codigo y scripts publicos; pesos bajo solicitud |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos preentrenados restringidos no se distribuyen en este repositorio: deben solicitarse a la pagina oficial de FAIR Chemistry. Sin ellos, el repositorio solo permite inspeccionar codigo y configuracion.
- El repositorio no proporciona un flujo completo de preentrenamiento desde inicializacion aleatoria; la entrada de entrenamiento esta pensada exclusivamente para fine-tuning desde checkpoint.
- El ejemplo de fine-tuning sobre oxidos usa solo supervision de energia y fuerzas, no de tensiones; esto puede limitar la calidad de las predicciones de tension en dominios adaptados.
- La eleccion del checkpoint debe alinearse con el dominio de elementos y el esquema de etiquetado DFT del caso de uso; un checkpoint inadecuado puede degradar la precision de energias y fuerzas.
- La inferencia en CPU no se recomienda para produccion; solo para comprobaciones de importacion y configuracion.
- El soporte DCU requiere un runtime DTK que coincida con la build de PyTorch; una version incompatible impide la ejecucion.
- Riesgo de extrapolacion: como todo potencial de aprendizaje automatico, su fiabilidad disminuye fuera de la distribucion de estructuras y composiciones vistas durante el preentrenamiento o el fine-tuning.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT para el codigo del repositorio; conviene verificar por separado las condiciones de acceso y uso de los pesos preentrenados de FAIR Chemistry antes de un uso comercial.
- El modelo solo procesa documentacion en ingles y no ofrece capacidades de lenguaje natural, por lo que no debe evaluarse como un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/eSEN
- Dataset de oxidos: https://huggingface.co/datasets/OneScience-Group/oxides
- Implementacion upstream de FAIR Chemistry: https://github.com/FAIR-Chem/fairchem
- Pagina de modelos de FAIR Chemistry: https://huggingface.co/fairchem
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
