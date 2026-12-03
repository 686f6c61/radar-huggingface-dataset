# RNA-Structure-AI-HHMI/nucleo

## Resumen

Nucleo es un modelo de co-folding para ARN y sus complejos, desarrollado por Stanford University, el Howard Hughes Medical Institute (HHMI) y NVIDIA, y publicado bajo el identificador RNA-Structure-AI-HHMI/nucleo. Resuelve el problema de la predicción de la estructura tridimensional del ARN a partir de su secuencia, incorporando opcionalmente alineamientos de ARN, plantillas 3D, mapas de contactos y datos de reactividad química. Su relevancia radica en que mejora la precisión global frente a aproximaciones previas, un punto históricamente problemático en biología estructural computacional del ARN.

El modelo se construye sobre AlphaFold 3 y su reproducción de pesos abiertos Protenix, con decisiones de diseño específicas para ARN: alineamientos de secuencia y plantillas adaptados al ARN, módulos nuevos para condicionar sobre plantillas 3D, restricciones de contactos y reactividad química, además de autodestilación a partir de más de 800.000 estructuras de ARN predichas. Se distribuye como un conjunto de ocho checkpoints de aproximadamente 1,5 GB cada uno (12,4 GB en total) y está pensado para integrarse en un flujo de trabajo denominado Agentic Folding, en el que un agente de IA investiga la literatura del objetivo, cura las entradas del modelo y selecciona entre sus predicciones.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación. El repositorio tiene un tamaño de 12,5 GB y una fecha de creación de finales de 2026, con muy pocas descargas registradas en el momento de la consulta. La información pública disponible se centra en la model card y en los artefactos del repositorio; no se han publicado resultados numéricos de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-folding basada en AlphaFold 3 y Protenix, con modulos especificos para ARN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) con ficheros de configuracion .nucleo_config.yaml asociados |

## Arquitectura y entrenamiento

Nucleo es un modelo de co-folding que predice la estructura 3D de ARN y de sus complejos, junto con una estimacion de confianza y de reactividad química. Parte de la arquitectura de AlphaFold 3 y de su reproduccion de pesos abiertos Protenix, sobre la que introduce adaptaciones especificas para ARN: alineamientos de secuencia y plantillas orientados al ARN, modulos nuevos para condicionar la prediccion sobre plantillas 3D, restricciones de contactos y senales de reactividad química. El modelo acepta como entradas secuencias, ligandos y, de forma opcional, alineamientos de ARN, plantillas 3D, mapas de contactos y reactividad química.

El entrenamiento incluye un proceso de autodestilacion a partir de mas de 800.000 estructuras de ARN predichas, lo que refuerza la senal de entrenamiento mas alla de las estructuras experimentales disponibles. El repositorio distribuye ocho checkpoints: el checkpoint por defecto (Nucleo post-CASP), una flota CASP de cinco checkpoints (PDB-1, PDB-2, Distilled-1, Distilled-2 y Distilled-3) que se ejecutan conjuntamente y se agregan, y dos especialistas (contact y atom template and contacts). Cada checkpoint ronda los 1,5 GB (el post-CASP, 1,6 GB). El codigo lee la configuracion `.nucleo_config.yaml` asociada a cada checkpoint al cargarlo. Se incluye un kernel fusionado de layer-norm precompilado para torch 2.7.1 y CUDA 12.8, opcional, con retroceso a la implementacion de torch si no se usa. Los pesos base de Protenix v1.0.0 no estan en este repositorio y deben obtenerse por separado.

## Capacidades

- Prediccion de estructura 3D de ARN a partir de secuencia, con salida de coordenadas atomicas.
- Co-folding de complejos de ARN con ligandos y otras moleculas.
- Prediccion de confianza asociada a la estructura generada.
- Prediccion de reactividad química del ARN.
- Condicionamiento opcional sobre alineamientos de ARN, plantillas 3D, mapas de contactos y datos de reactividad.
- Especialistas dedicados para predicciones que siguen contactos de entrada y para predicciones que siguen plantillas atomicas y contactos.
- Integracion en el flujo Agentic Folding: un agente de IA investiga la literatura del objetivo, cura las entradas y selecciona entre las predicciones.
- Ejecucion conjunta de la flota CASP de cinco checkpoints con agregacion de resultados.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Prediccion de estructura de ARN funcional: dado un ARN no codificante de interes, se introduce su secuencia y el modelo devuelve coordenadas 3D y una medida de confianza, util para priorizar dianas experimentales antes de cristalografia o criomicroscopia.
- Modelado de complejos ARN-ligando: el co-folding permite predecir como se une un ligando pequeno a un ARN, lo que resulta adecuado para cribado virtual y diseno de farmacos dirigidos a ARN.
- Refinamiento con datos experimentales: la incorporacion de reactividad química y mapas de contactos permite condicionar la prediccion con senales de SHAPE o crosslinking, mejorando la coherencia con los datos de laboratorio.
- Integracion de plantillas 3D: cuando existe una estructura homologa, el modulo de plantillas permite guiar la prediccion hacia conformaciones plausibles, util en familias de ARN con miembros ya resueltos.
- Flujo Agentic Folding para dianas nuevas: un agente recopila literatura, cura las entradas y ejecuta el modelo, lo que reduce el trabajo manual en estudios de ARN poco caracterizados.
- Evaluacion comparativa en competiciones CASP: la flota CASP permite ejecutar cinco checkpoints y agregar sus predicciones, adecuado para entornos de evaluacion ciega de estructura de ARN.
- Analisis de reactividad química: la prediccion de reactividad puede usarse para disenar experimentos de sondeo de estructura y para validar modelos de plegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa alrededor de 1,5 GB (1,6 GB el post-CASP), pero el consumo real depende de la longitud de la secuencia y de los modulos de entrada.
- GPU recomendadas: no disponible en la informacion proporcionada; el kernel precompilado esta orientado a CUDA 12.8 y torch 2.7.1, lo que sugiere GPUs NVIDIA compatibles con esa version de CUDA.
- Cabe en GPU de consumo: no confirmado; el tamano de los pesos es reducido, pero la viabilidad depende de la memoria necesaria para las operaciones de co-folding.
- Opciones de despliegue: ejecucion mediante el repositorio de codigo oficial y los scripts `fetch_weights.sh` y `fetch_eval_data.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nucleo | Co-folding de ARN | no disponible | no aplica | Apache 2.0 | Pesos en Hugging Face y codigo en GitHub |
| AlphaFold 3 | Co-folding de proteinas y complejos | no disponible | no aplica | no disponible en la informacion | no disponible en la informacion |
| Protenix | Reproduccion de pesos abiertos de AlphaFold 3 | no disponible | no aplica | Apache 2.0 | Pesos base publicados por ByteDance |

La comparacion con alternativas especificas de prediccion de estructura de ARN no esta disponible en la informacion proporcionada. Nucleo se posiciona como una adaptacion de AlphaFold 3/Protenix orientada al ARN, con modulos y especialistas propios.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni genera texto; las etiquetas think no aplican.
- La informacion publica no incluye datos de sesgo, alucinacion ni evaluaciones de robustez fuera de los objetivos de evaluacion publicos.
- La precision depende de la disponibilidad y calidad de alineamientos, plantillas, contactos y reactividad de entrada; sin estas senales, el rendimiento puede degradarse.
- El repositorio no incluye los pesos base de Protenix v1.0.0, necesarios para entrenar desde cero y para el ejemplo de modelo base del tutorial; deben descargarse por separado.
- El kernel fusionado de layer-norm solo esta precompilado para torch 2.7.1 y CUDA 12.8; en otras versiones hay que compilarlo o aceptar el retroceso a torch.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los avisos de atribucion del fichero NOTICE, que incluye Protenix (ByteDance) y otros proyectos.
- El numero de descargas registrado es muy bajo, por lo que la validacion por parte de la comunidad es limitada en el momento de la consulta.
- No se dispone de informacion sobre limites de longitud de secuencia ni sobre el comportamiento en ARN muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RNA-Structure-AI-HHMI/nucleo
- Paper (PDF): https://daslab.stanford.edu/assets/pdfs/Nucleo.pdf
- Codigo: https://github.com/RNA-Structure-AI-HHMI/nucleo
- Dataset de evaluacion: https://huggingface.co/datasets/RNA-Structure-AI-HHMI/nucleo-eval
- Protenix (pesos base): https://github.com/bytedance/Protenix
- Pesos base de Protenix v1.0.0: https://protenix.tos-cn-beijing.volces.com/checkpoint/protenix_base_20250630_v1.0.0.pt
- Figura de vision general: https://huggingface.co/RNA-Structure-AI-HHMI/nucleo/resolve/main/assets/nucleo_overview.png
