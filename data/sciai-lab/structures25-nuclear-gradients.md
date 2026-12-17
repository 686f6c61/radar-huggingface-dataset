# sciai-lab/structures25-nuclear-gradients

## Resumen

`sciai-lab/structures25-nuclear-gradients` no es un modelo de lenguaje, sino un paquete de cuatro modelos de grafos neuronales (Graphormer y eSEN, en version base y en version ajustada con perdida de gradiente nuclear) para teoria del funcional de la densidad orbital-free aprendida por maquina (ML-OFDFT). Lo publica el grupo sciai-lab (Universitat Heidelberg) junto al articulo *Analytic nuclear gradients for machine-learned orbital-free DFT*, publicado en el Journal of Chemical Theory and Computation (DOI 10.1021/acs.jctc.6c01673, 2026).

El problema que resuelve es el calculo de la contribucion cinetica mas intercambio-correlacion del funcional de densidad a partir de coeficientes de densidad centrados en atomo y de la geometria molecular, incluyendo gradientes nucleares analiticos que permiten optimizar geometrias dentro del esquema OFDFT. Es relevante porque sustituye la parte costosa de un calculo Kohn-Sham por una prediccion neuronal diferenciable, manteniendo la consistencia con etiquetas recalculadas a nivel PBE/6-31G(2df,p).

El repositorio ocupa 1,2 GB e incluye pesos en safetensors, ficheros `model.yaml` autocontenidos para inferencia y los hiperparametros originales de cada variante. Se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network: Graphormer y eSEN (dos familias, cada una en variante base y variante NGL con perdida de gradiente nuclear) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos moleculares, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, con `model.yaml`, `hparams.yaml`, `hparams_resolved.yaml` y `SHA256SUMS` por directorio |

## Arquitectura y entrenamiento

El paquete contiene cuatro checkpoints organizados en directorios: `Graphormer/` (modelo base), `Graphormer-NGL/` (ajustado con la perdida de gradiente nuclear), `eSEN/` (modelo base) y `eSEN-NGL/` (ajustado con la perdida de gradiente nuclear). Graphormer es un transformer sobre grafos con codificaciones de distancia y centralidad; eSEN es una arquitectura de red de mensajes equivariante orientada a sistemas moleculares. En ambos casos el modelo recibe coeficientes de densidad centrados en atomo junto con la geometria molecular y predice la contribucion aprendida de energia cinetica mas intercambio-correlacion. La innovacion central del trabajo es la formulacion de gradientes nucleares analiticos, que hace diferenciable la energia respecto a las posiciones atomicas y permite optimizacion de geometria dentro del bucle ML-OFDFT sin diferencias finitas.

El entrenamiento usa 771.447 estructuras moleculares con H, C, N, O y F y como maximo 20 atomos pesados. Todas las etiquetas Kohn-Sham se recalcularon a nivel PBE/6-31G(2df,p). Las fuentes son: QM9 (133.885 estructuras, geometrias de equilibrio), QMugs con 10-15 atomos pesados (24.570, equilibrio), QMugsBin0X (181.898, QMugs perturbadas), el subconjunto `1000` de QM7-X sin S ni Cl (339.856, equilibrio y perturbadas) y la porcion GEOM de OMol25 (91.238, conformeros). Las etiquetas Kohn-Sham no se archivan por su tamano, pero pueden recalcularse con el codigo del repositorio de GitHub del proyecto. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo fisico y no conversacional.

## Capacidades

- Prediccion de la contribucion aprendida de energia cinetica mas intercambio-correlacion en DFT orbital-free a partir de densidad y geometria.
- Calculo de gradientes nucleares analiticos, lo que habilita optimizacion de geometria molecular diferenciable.
- Optimizacion de densidad dentro del esquema ML-OFDFT, con ajustes de optimizacion de densidad especificos por modelo en los ficheros de hiperparametros resueltos.
- Inferencia sobre moleculas neutras organicas con H, C, N, O y F y hasta 20 atomos pesados.
- Integracion con PyTorch Lightning y con el helper `instantiate_model` del proyecto `mldft`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Optimizacion de geometria molecular en pipelines de quimica computacional: los modelos NGL proporcionan gradientes nucleares analiticos, de modo que un optimizador (BFGS, L-BFGS) puede relajar estructuras sin recurrir a diferencias finitas ni a calculos Kohn-Sham completos en cada paso.
- Cribado conformacional de moleculas organicas neutras: con 771.447 estructuras de entrenamiento que incluyen conformeros de GEOM y estructuras perturbadas de QM7-X y QMugsBin0X, el modelo es adecuado para evaluar energias relativas de conformeros en el regimen quimico cubierto.
- Generacion de densidades iniciales para calculos DFT convencionales: la optimizacion de densidad ML-OFDFT puede producir una densidad de partida cercana a la solucion, reduciendo el numero de iteraciones de autoconsistencia en un calculo Kohn-Sham posterior.
- Estudio de superficies de energia potencial en regiones de equilibrio: al ser diferenciable respecto a coordenadas, el modelo permite explorar gradientes y curvaturas locales alrededor de geometrias de equilibrio de QM9, QMugs y QM7-X.
- Prototipado de funcionales aprendidos en investigacion: los cuatro checkpoints (base y NGL para Graphormer y eSEN) permiten comparar el efecto de anadir la perdida de gradiente nuclear sobre la misma arquitectura y los mismos datos.
- Reproducibilidad de resultados del articulo: el repositorio incluye `SHA256SUMS`, `hparams.yaml` y `hparams_resolved.yaml`, lo que facilita replicar las evaluaciones del paper en el mismo entorno de datos y transformaciones.
- Filtrado previo en bases de datos quimicas: descartar geometrias mal relajadas o fuera de dominio antes de lanzar calculos DFT de alto nivel, usando la energia y el gradiente predichos como criterio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (DOI 10.1021/acs.jctc.6c01673) y a su Supporting Information para las metricas y particiones de evaluacion.

## Requisitos de hardware

- El repositorio completo ocupa 1,2 GB, repartido entre cuatro checkpoints en safetensors; cada checkpoint individual es del orden de cientos de MB.
- La carga documentada en la model card se hace con `device="cpu"`, por lo que la inferencia es viable en CPU para moleculas de hasta 20 atomos pesados.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos, cualquier GPU consumer con 8 GB o mas deberia poder cargar un checkpoint individual sin problemas.
- GPU recomendadas: no se especifican en la documentacion; al ser modelos de grafos de tamano moderado, no requieren A100 ni H100, y una RTX 4090 o similar es mas que suficiente.
- Opciones de despliegue: PyTorch Lightning con el helper `instantiate_model` del paquete `mldft` (repositorio `sciai-lab/structures25-nuclear-gradients` en GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de ML-OFDFT ni con potenciales interatomicos de proposito general; la model card advierte explicitamente de que estos modelos no son potenciales interatomicos generalistas.

## Limitaciones y advertencias

- Dominio quimico restringido: solo moleculas neutras organicas con H, C, N, O y F y como maximo 20 atomos pesados; no cubre S, Cl ni elementos mas alla de esa lista.
- Estructuras muy distorsionadas, reactivas, disociativas o con cambios de conectividad siguen siendo dificiles segun la propia model card.
- No son potenciales interatomicos de proposito general: no deben usarse fuera del esquema ML-OFDFT para el que fueron entrenados.
- Riesgo de extrapolacion fuera del regimen de entrenamiento (PBE/6-31G(2df,p) sobre las cinco fuentes citadas); no se documenta una estimacion cuantitativa de error fuera de dominio en la informacion disponible.
- Las etiquetas Kohn-Sham no se archivan; su recalculo exige ejecutar el codigo del proyecto y disponer de los datos originales de QM9, QMugs, QM7-X y GEOM/OMol25.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las licencias de los datasets de origen (QM9, QMugs, QM7-X, GEOM/OMol25) si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia muy limitada.
- No hay garantia de soporte a largo plazo del codigo `mldft` ni de compatibilidad con versiones futuras de PyTorch Lightning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciai-lab/structures25-nuclear-gradients
- Codigo del proyecto en GitHub: https://github.com/sciai-lab/structures25-nuclear-gradients
- Articulo (J. Chem. Theory Comput., 2026): https://doi.org/10.1021/acs.jctc.6c01673
- Dataset QMugsBin0X: https://huggingface.co/datasets/sciai-lab/qmugsbin0x
- Dataset QM9: https://doi.org/10.1038/sdata.2014.22
- Dataset QMugs: https://doi.org/10.1038/s41597-022-01390-7
- Dataset QM7-X: https://doi.org/10.1038/s41597-021-00812-2
- Dataset GEOM: https://doi.org/10.1038/s41597-022-01288-4
- OMol25 (arXiv): https://doi.org/10.48550/arXiv.2505.08762
