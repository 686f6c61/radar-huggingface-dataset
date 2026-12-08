# OneScience-Group/MatRIS

## Resumen

MatRIS (Materials Representation and Interaction Simulation) es un modelo fundacional de representacion de materiales y simulacion de interacciones desarrollado por OneScience-Group. Su funcion principal es predecir la energia, las fuerzas, la tension (stress) y los momentos magneticos de estructuras cristalinas, ademas de soportar la relajacion estructural de las mismas. Se trata, por tanto, de un modelo de potencial interatomico aprendido (machine-learned interatomic potential, MLIP) orientado a simulacion de materiales, no de un modelo de lenguaje.

Tecnicamente, MatRIS emplea una arquitectura de red neuronal de grafos (graph neural network, GNN) entrenada sobre datasets de materiales como OMat24 y MPTrj. Se distribuye en tres variantes de pesos de 10 millones de parametros (`matris_10m_omat`, `matris_10m_oam` y `matris_10m_mp`), cada una entrenada o ajustada sobre una combinacion distinta de datos. La integracion se realiza a traves de la libreria `onescience`, con compatibilidad directa con objetos `ase.Atoms` y `pymatgen.Structure`.

Su relevancia actual radica en que permite sustituir calculos de primeros principios (DFT) por inferencias rapidas manteniendo un coste computacional muy inferior, lo que habilita tareas de cribado de materiales, relajacion estructural a gran escala y preprocesamiento para simulaciones de dinamica molecular. El modelo se publica bajo licencia BSD 3-Clause, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (graph neural network) |
| Parametros totales | 10 millones (variantes `matris_10m_*`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo sobre estructuras cristalinas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (interfaz y documentacion) |
| Licencia | BSD 3-Clause |
| Formato de pesos | no disponible (pesos incluidos en el directorio `weight/` del repositorio) |

## Arquitectura y entrenamiento

MatRIS se basa en una red neuronal de grafos que representa la estructura cristalina como un grafo atomico, donde los nodos corresponden a atomos y las aristas a interacciones locales. A partir de esta representacion predice propiedades fisicas del sistema: energia total (eV), fuerzas (eV/A), tension (eV/A³) y momentos magneticos (µB). El modelo opera sobre objetos `ase.Atoms` o `pymatgen.Structure` y expone una tarea combinada denominada `efsm` (energia, fuerzas, stress y momentos magneticos).

El entrenamiento se realiza sobre datasets de materiales de referencia: OMat24 y MPTrj. Se publican tres variantes de pesos segun la composicion de datos: `matris_10m_omat` (entrenada en OMat24), `matris_10m_oam` (entrenada en OMat24 y ajustada fina sobre sAlex+MPtrj) y `matris_10m_mp` (entrenada en MPTrj). No se especifican en la informacion disponible el numero exacto de tokens o estructuras de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no corresponden a esta familia de modelos.

## Capacidades

- Prediccion de energia total de estructuras cristalinas a partir de ficheros CIF, objetos `pymatgen.Structure` o `ase.Atoms`.
- Prediccion de fuerzas atomicas (eV/A) para relajacion estructural y dinamica molecular.
- Prediccion de tension (stress, eV/A³) del sistema.
- Prediccion de momentos magneticos (µB) dependientes de la estructura mediante la tarea `efsm`.
- Relajacion estructural (optimizacion de posiciones atomicas y celda unidad) mediante `StructOptimizer`.
- Integracion con el ecosistema ASE y pymatgen para pipelines de simulacion.
- Verificacion de conectividad del entorno OneScience MatChem mediante un modelo ligero y `cif_file/demo.cif`.
- No soporta generacion de texto, codigo, vision ni tool calling: es un modelo numerico de simulacion de materiales.

## Casos de uso

- Cribado de materiales a gran escala: predecir energia y estabilidad de miles de estructuras candidatas desde ficheros CIF para priorizar cuales pasan a calculos DFT, reduciendo el coste computacional en ordenes de magnitud.
- Relajacion estructural previa a simulacion: usar `StructOptimizer` para optimizar posiciones atomicas y celdas unidad de cristales candidatos antes de lanzar dinamica molecular o calculos de propiedades electronicas.
- Dinamica molecular acelerada: emplear las fuerzas predichas como potencial interatomico en simulaciones de dinamica molecular, sustituyendo evaluaciones DFT costosas por inferencia de red neuronal.
- Estimacion de tension en materiales bajo deformacion: predecir el tensor de stress para estudiar respuesta mecanica de estructuras cristalinas en estudios de elasticidad.
- Analisis de propiedades magneticas: predecir momentos magneticos por atomo en materiales magneticos para estudios preliminares de ordenamiento magnetico y fases.
- Preprocesamiento en pipelines de descubrimiento de materiales: integrar `MatRISCalculator` como paso intermedio en flujos automatizados que combinan ASE/pymatgen con calculos de mas alto nivel.
- Verificacion de entorno de desarrollo: usar el modelo ligero y `demo.cif` para comprobar que la instalacion de OneScience MatChem (GPU o DCU) funciona correctamente antes de lanzar trabajos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de 10 millones de parametros, el consumo de memoria es muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: se recomienda GPU o DCU; el modelo puede ejecutarse en CPU para comprobaciones de modulo y forward-pass pequenos, aunque la relajacion estructural en CPU es lenta y no se recomienda para inferencia por lotes en produccion.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo (10M de parametros); no se especifican modelos concretos.
- Opciones de despliegue: paquete `onescience` con extras `onescience[matchem-gpu]` o `onescience[matchem-dcu]`; para DCU se requiere DTK 25.04.2 o superior. Compatible con ASE y pymatgen. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni especificaciones detalladas de modelos comparables (por ejemplo, otros MLIP como MACE, CHGNet o M3GNet). Se indica "no disponible" para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MatRIS | 10M | no aplica | BSD 3-Clause | Hugging Face (OneScience-Group/MatRIS) |
| Alternativas MLIP | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en materiales cristalinos: no es un modelo de lenguaje y no genera texto, codigo ni responde a instrucciones en lenguaje natural.
- La calidad de las predicciones depende del dominio de entrenamiento (OMat24, MPTrj, sAlex+MPtrj); estructuras fuera de esa distribucion pueden producir predicciones poco fiables.
- Riesgo de error en propiedades fisicas: al ser un potencial aprendido, las predicciones de energia, fuerzas, stress y momentos magneticos son aproximaciones y deben validarse contra DFT cuando la precision sea critica.
- La relajacion estructural en CPU es lenta y no se recomienda para lotes grandes en produccion; se recomienda GPU o DCU.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior; versiones anteriores pueden no ser compatibles.
- Idioma de la interfaz y documentacion: ingles.
- Licencia BSD 3-Clause: permite uso comercial con atribucion; se debe citar el proyecto original MatRIS y los proyectos OneScience, asi como los datasets y herramientas utilizados.
- No se detallan sesgos en el sentido de modelos de lenguaje; el sesgo relevante es el sesgo de dominio de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/MatRIS
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Dataset PBE: https://huggingface.co/datasets/OneScience-Group/pbe
