# TristanWong/lwc-dvs-gesture

## Resumen

`TristanWong/lwc-dvs-gesture` es un conjunto de checkpoints en PyTorch para reconocimiento de gestos sobre el dataset DVS128 Gesture, publicado por Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie como parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823). El modelo aborda la clasificacion de 11 clases de gestos a partir de flujos de eventos de camara DVS (event camera) sobre una rejilla de 128 x 128, sin depender de una nocion de reloj o de orden temporal estricto entre eventos.

El repositorio agrupa 21 checkpoints: doce corresponden a la comparativa de cuatro variantes (ADD, TM-Sym, EWS-2 y TM-Dir), seis son clasificadores acumulativos y tres son ramas estaticas para fusion. La entrada para los modelos de cuatro ramas consiste en timestamps en microsegundos y una matriz de eventos (x, y, polaridad); la salida son 11 logits evaluados en 16 instantes de lectura entre 50 y 800 ms.

Es relevante porque propone un enfoque "clock-free" para procesar eventos asincronos, un paradigma alternativo a los metodos que discretizan el tiempo en bins. El sistema completo archivado clasifica correctamente 251 de 264 clips del conjunto de test oficial, aunque el checkpoint individual TM-Dir alcanza un 63,13 % de precision media a 50 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (variantes ADD, TM-Sym, EWS-2 y TM-Dir; procesamiento de eventos sin reloj) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (entrada de eventos con 16 instantes de lectura entre 50 y 800 ms) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch float) |
| Idiomas soportados | Ingles (etiqueta `en`; la tarea es clasificacion de gestos, no lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` y verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "Learning Without Clocks" y se centra en la invarianza frente a empates (tie invariance) y en el coste de estado del orden de los eventos. Las cuatro variantes evaluadas (ADD, TM-Sym, EWS-2 y TM-Dir) corresponden a distintos disenos de procesamiento de eventos asincronos, pero la model card no detalla la arquitectura interna de cada una ni el numero de capas o dimensiones ocultas.

La entrada para los modelos de cuatro ramas son timestamps en microsegundos junto con filas (x, y, polaridad) sobre una rejilla de 128 x 128, y la salida son 11 logits en 16 instantes de lectura entre 50 y 800 ms. Los clasificadores acumulativos y las ramas estaticas toman caracteristicas preprocesadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (en cualquier caso, no es un modelo de lenguaje).

## Capacidades

- Clasificacion de 11 clases de gestos a partir de flujos de eventos de camara DVS sobre rejilla 128 x 128.
- Procesamiento de eventos asincronos sin discretizacion temporal basada en reloj ("clock-free events").
- Evaluacion multi-instante: devuelve 11 logits en 16 instantes de lectura entre 50 y 800 ms.
- Variantes acumulativas (clasificadores incrementales) y ramas estaticas para fusion de caracteristicas.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- No se indica soporte multilingue ni capacidades de vision en el sentido convencional (imagenes RGB); la entrada son eventos.

## Casos de uso

- Reconocimiento de gestos en tiempo real con camaras de eventos: el modelo procesa flujos de eventos (x, y, polaridad) con timestamps en microsegundos y devuelve logits en instantes de lectura entre 50 y 800 ms, adecuado para interfaces sin contacto con baja latencia.
- Sistemas de interaccion en entornos de alta dinamica luminica: las camaras DVS son robustas frente a cambios bruscos de iluminacion, por lo que el modelo encaja en aplicaciones de conduccion, robotica o realidad aumentada donde las camaras RGB fallan.
- Investigacion en aprendizaje de eventos asincronos: los checkpoints permiten reproducir la comparativa de las cuatro variantes (ADD, TM-Sym, EWS-2, TM-Dir) y estudiar la invarianza frente a empates y el coste de estado del orden de eventos.
- Clasificacion incremental de gestos: los clasificadores acumulativos permiten actualizar la prediccion conforme llegan eventos, util en escenarios de streaming donde no se conoce el fin de la secuencia.
- Fusion multimodal de ramas: las tres ramas estaticas estan pensadas para combinarse con las ramas dinamicas y mejorar la precision global (el sistema completo clasifica 251 de 264 clips).
- Prototipado en CPU: el ejemplo de la model card ejecuta una entrada sintetica en CPU, lo que facilita la integracion en pipelines de investigacion sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test oficial de 264 clips, a 50 ms:

| Modelo / variante | Precision media (media entre semillas) |
|---|---|
| TM-Dir | 63,13 % |
| TM-Sym | 54,67 % |
| Sistema completo archivado (fusion de ramas) | 251 / 264 clips correctos (95,08 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0,0 GB y no se indican parametros; los checkpoints individuales son archivos `.pt` ligeros).
- GPU recomendadas: no disponible. El ejemplo de la model card se ejecuta en CPU con `torch.inference_mode()`.
- Cabe en GPU consumer: si, segun el ejemplo en CPU; no se especifican requisitos de GPU.
- Opciones de despliegue: PyTorch nativo mediante el paquete `lwc` del repositorio de GitHub (`pip install -e .`), con descarga de checkpoints via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TristanWong/lwc-dvs-gesture (TM-Dir) | Clasificacion de gestos DVS128 (11 clases) | No disponible | Eventos (x, y, polaridad) en 128 x 128, 16 lecturas entre 50 y 800 ms | 63,13 % a 50 ms | No disponible | Hugging Face |
| TristanWong/lwc-dvs-gesture (sistema completo) | Clasificacion de gestos DVS128 (11 clases) | No disponible | Fusion de ramas | 251 / 264 clips | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del repositorio, por lo que el uso comercial queda sin regularizacion explicita.
- Rendimiento individual moderado: el checkpoint TM-Dir alcanza un 63,13 % de precision media a 50 ms; el resultado alto (251/264) corresponde al sistema completo con fusion de ramas, no a un checkpoint individual.
- Reproducibilidad: la model card advierte de que reproducir los resultados reportados requiere los datos originales y el protocolo de evaluacion; no se incluyen grabaciones crudas ni etiquetas individuales de evaluacion.
- Dependencia del repositorio de GitHub: la carga de checkpoints requiere instalar el paquete `lwc` desde el repositorio y verificar SHA-256 mediante el loader del proyecto.
- Entrada especifica: los modelos de cuatro ramas esperan timestamps en microsegundos y eventos (x, y, polaridad) en rejilla 128 x 128; los clasificadores acumulativos y las ramas estaticas requieren caracteristicas preprocesadas.
- Sin soporte de lenguaje natural: no es un modelo de texto; las etiquetas de idioma (`en`) no implican capacidades linguisticas.
- Sesgos y alucinacion: no se reportan sesgos conocidos ni riesgo de alucinacion en la informacion disponible, al tratarse de un clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-dvs-gesture
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada para variantes: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
