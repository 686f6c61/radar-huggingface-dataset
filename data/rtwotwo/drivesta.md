# Rtwotwo/DriveSTA

## Resumen

DriveSTA es un modelo de conduccion autonoma de extremo a extremo orientado a la planificacion de trayectorias, desarrollado por investigadores de la Universidad de Nanjing, la Universidad de Pekin y EABOT.AI (autores: Xinyao Rao, Zecheng Tang, Liuxuan Sun, Zheyuan Lai, Minjun Yu, Xun Cao y Wei Li). Su propuesta central es aprender de varias trayectorias alternativas plausibles para la misma escena en lugar de imitar una unica demostracion humana: se generan trayectorias candidatas offline, se puntuan en simulacion y el modelo aprende a proponer, refinar y seleccionar el plan final.

Tecnicamente es un pipeline de dos etapas sobre caracteristicas de video compartidas: un modelo de propuestas (Stage 1) aprende maniobras diversas y un refinador junto con un scorer (Stage 2) mejoran y eligen el plan. La release "Ultra" de diciembre de 2026 publica checkpoints autocontenidos para inferencia, entrenados sobre 299.580 escenas elegibles (103.263 de Navtrainval y 196.317 de SimScale) de una coleccion de 308.000 escenas.

Es relevante ahora porque reporta resultados de referencia en los benchmarks NAVSIM v1 (NAVTEST con 12.146 escenas, 95,95 PDMS) y HUGSIM en evaluacion en bucle cerrado (57,71 RC y 48,45 HD-Score sobre 345 escenarios), con licencia Apache 2.0 y pesos y codigo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas (propuesta, refinamiento y scoring) sobre caracteristicas de video compartidas; backbone concreto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de conduccion autonoma, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (`.ckpt`) |

## Arquitectura y entrenamiento

DriveSTA plantea un esquema de aprendizaje en dos fases. En la primera, un modelo de propuestas ("Stage 1 · Proposals") aprende maniobras diversas a partir de trayectorias alternativas generadas offline y puntuadas en simulacion. En la segunda ("Stage 2 · Refinement"), un refinador y un scorer que comparten caracteristicas de video mejoran y seleccionan el plan final. El modelo predice ocho poses en el marco del ego a lo largo de cuatro segundos para una escena dada.

Los datos de entrenamiento provienen de una coleccion de 308.000 escenas, de las que 299.580 son elegibles: 103.263 de Navtrainval y 196.317 de SimScale. La release Ultra separa dos checkpoints S2 (NAVTEST y HUGSIM) que parten del mismo checkpoint S1 compartido. No se dispone de informacion sobre el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Planificacion de trayectorias para conduccion autonoma de extremo a extremo: prediccion de ocho poses del ego en cuatro segundos.
- Generacion de propuestas de maniobra diversas (Stage 1) y refinamiento y seleccion de la trayectoria final (Stage 2).
- Uso de caracteristicas de video compartidas entre refinador y scorer.
- Evaluacion en benchmarks NAVSIM v1 (NAVTEST, 12.146 escenas) y HUGSIM en bucle cerrado (345 y 436 escenarios).
- Inferencia sobre GPU CUDA mediante el script `navsim.planning.script.run_inference` del repositorio.
- Soporte de dos perfiles de ejecucion: `scale` para los checkpoints Ultra S2 y `scale_proposal` para Ultra S1.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion en planificacion de trayectorias: reproducir los resultados de NAVTEST (95,95 PDMS) y HUGSIM (57,71 RC / 48,45 HD-Score) como linea base para nuevos metodos de conduccion de extremo a extremo.
- Generacion de trayectorias alternativas de referencia: usar el Stage 1 para producir maniobras diversas en una escena y alimentar pipelines de evaluacion o de aumento de datos.
- Evaluacion en bucle cerrado en simulador: emplear los checkpoints S2 entrenados para HUGSIM sobre los 345 o 436 escenarios publicados como referencia de comparacion entre metodos.
- Seleccion y scoring de planes: integrar el refinador y el scorer en un pipeline que puntue trayectorias candidatas y elija la mas segura antes de ejecutar el control.
- Estudio de metodos de aprendizaje por alternativas puntuadas: utilizar la formulacion "learning from scored trajectory alternatives" como base para experimentos sobre supervision de maniobras.
- Despliegue en entornos de investigacion con OpenScene: ejecutar la inferencia sobre logs de test preparados segun `docs/DATA_PREPARATION.md` y exportar predicciones a JSON para su analisis posterior.

## Benchmarks y rendimiento

| Checkpoint | Epoca | NAVTEST PDMS ↑ | HUGSIM 345 RC / HD-Score ↑ | HUGSIM 436 RC / HD-Score ↑ |
|---|---:|---:|---:|---:|
| S1 · Shared proposal | 23 | 95,51 | 55,02 / 46,34 | 51,65 / 43,37 |
| S2 · NAVTEST | 16 | **95,95** | — | — |
| S2 · HUGSIM | 11 | 95,85 | **57,71 / 48,45** | **53,55 / 44,91** |

NAVTEST cubre 12.146 escenas de NAVSIM v1. Las dos columnas de HUGSIM corresponden a evaluaciones en bucle cerrado independientes; cada par indica route completion (RC) seguido de HD-Score, ambos en escala de 0 a 100. El guion indica que para ese benchmark se reporta el otro checkpoint S2. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (169,1 GB) incluye pesos y bancos de trayectorias, no permite derivar la huella en GPU.
- GPU recomendadas: no disponibles; la documentacion solo indica ejecucion con `--device cuda`.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: script propio del repositorio (`python -m navsim.planning.script.run_inference`) sobre PyTorch y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DriveSTA | Propuestas + refinamiento y scoring sobre video | no disponible | no disponible | Apache 2.0 | Pesos y codigo publicados |
| Alternativas de planificacion de extremo a extremo en NAVSIM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene parametros, contexto ni cuantizaciones convencionales, y los campos correspondientes figuran como no disponibles.
- Solo se han publicado resultados en simulador (NAVTEST y HUGSIM); no hay evidencia de validacion en vehiculo real.
- Los dos checkpoints S2 dependen de la campana de evaluacion: el de NAVTEST reporta resultado solo en NAVTEST y el de HUGSIM en HUGSIM, lo que impide usar un unico archivo para todos los benchmarks.
- Los modelos S2 parten de un S1 comun; la arquitectura concreta y el backbone no estan detallados en la model card.
- No se documentan sesgos ni riesgos de alucinacion especificos, pero la planificacion de trayectorias en conduccion tiene implicaciones de seguridad que la licencia no exime de evaluar.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte de produccion.
- El repositorio tiene 0 descargas y 0 likes, y existe desde noviembre de 2026, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rtwotwo/DriveSTA
- Paper (arXiv): https://arxiv.org/abs/2611.27515 (referencia 2611.27515 en los tags)
- Project page: https://rtwotwo.github.io/DriveSTA/
- Demos en video: https://rtwotwo.github.io/DriveSTA/#film
- Codigo en GitHub: https://github.com/Rtwotwo/DriveSTA
- Licencia (repositorio): https://github.com/Rtwotwo/DriveSTA/blob/main/LICENSE
- Checkpoints: https://huggingface.co/Rtwotwo/DriveSTA/tree/main/weights/Checkpoints
- Bancos de trayectorias: https://huggingface.co/Rtwotwo/DriveSTA/tree/main/weights/Trajectories
- Guia de instalacion: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/INSTALL.md
- Preparacion de datos: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/DATA_PREPARATION.md
- Guia de inferencia y evaluacion: https://github.com/Rtwotwo/DriveSTA/blob/main/docs/INFERENCE.md
